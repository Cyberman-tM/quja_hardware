"""Estimate DC voltage drop on filled PCB copper at uniform full-white load.

The sheet model uses an orthogonal mesh sampled from the actual board, with
via barrel resistance and separate cable conductors. Repeat at a finer
resolution to assess sensitivity to sampling of narrow tracks and thermals.
"""

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
import pcbnew as pcb


RAILS = ("/+5V_LED", "/GND", "/+5V_STRIP", "/GND_STRIP")
LAYERS = (pcb.F_Cu, pcb.B_Cu)
COPPER_RHO_60C = 1.99e-8


def mm(point):
    return np.array((point.x, point.y)) / 1e6


class Mesh:
    def __init__(self, step):
        self.step = step
        self.origin = np.array((19.0, 19.0))
        self.shape = (int(102 / step), int(98 / step))
        self.masks = {layer: np.zeros(self.shape, dtype=bool) for layer in LAYERS}

    def coord(self, point):
        return (point - self.origin) / self.step

    def index(self, point):
        return tuple(np.rint(self.coord(point)).astype(int)[::-1])

    def paint(self, layer, lo, hi, hit):
        x0, y0 = np.floor(self.coord(lo)).astype(int)
        x1, y1 = np.ceil(self.coord(hi)).astype(int)
        yy, xx = np.mgrid[y0:y1+1, x0:x1+1] * self.step
        self.masks[layer][y0:y1+1, x0:x1+1] |= hit(xx+self.origin[0], yy+self.origin[1])

    def capsule(self, layer, a, b, radius):
        delta = b-a
        norm = delta @ delta

        def hit(x, y):
            px, py = x-a[0], y-a[1]
            t = np.clip((px*delta[0]+py*delta[1])/norm, 0, 1) if norm else 0
            return (px-t*delta[0])**2 + (py-t*delta[1])**2 <= radius**2

        self.paint(layer, np.minimum(a,b)-radius, np.maximum(a,b)+radius, hit)

    def fill(self, zone, layer):
        polygons = zone.GetFilledPolysList(layer)
        picture = Image.new("1", self.shape[::-1])
        draw = ImageDraw.Draw(picture)

        def points(chain):
            return [tuple(np.rint(self.coord(mm(chain.CPoint(i)))).astype(int))
                    for i in range(chain.PointCount())]

        for i in range(polygons.OutlineCount()):
            draw.polygon(points(polygons.Outline(i)), fill=1)
            for h in range(polygons.HoleCount(i)):
                draw.polygon(points(polygons.Hole(i, h)), fill=0)
        self.masks[layer] |= np.asarray(picture)

    def pads_and_tracks(self, board, nets):
        pads, vias = {}, []
        for fp in board.GetFootprints():
            for pad in fp.Pads():
                if pad.GetNetname() not in nets:
                    continue
                bb = pad.GetBoundingBox()
                lo, hi = mm(bb.GetOrigin()), mm(bb.GetEnd())
                for layer in LAYERS:
                    if pad.IsOnLayer(layer):
                        self.paint(layer, lo, hi, lambda x, y: (x >= lo[0]) & (x <= hi[0]) &
                                   (y >= lo[1]) & (y <= hi[1]))
                        pads[fp.GetReference(), pad.GetNumber()] = (layer, mm(pad.GetPosition()))
        for item in board.GetTracks():
            if item.GetNetname() not in nets:
                continue
            if isinstance(item, pcb.PCB_VIA):
                position = mm(item.GetPosition())
                for layer in LAYERS:
                    self.capsule(layer, position, position, pcb.ToMM(item.GetWidth(layer)) / 2)
                vias.append((position, pcb.ToMM(item.GetDrillValue())))
            else:
                self.capsule(item.GetLayer(), mm(item.GetStart()), mm(item.GetEnd()),
                             pcb.ToMM(item.GetWidth()) / 2)
        return pads, vias

    def graph(self, sheet_r):
        indices = {}
        edges = []
        offset = 0
        for layer, mask in self.masks.items():
            ids = np.full(mask.shape, -1, dtype=int)
            count = np.count_nonzero(mask)
            ids[mask] = np.arange(offset, offset+count)
            offset += count
            indices[layer] = ids
            neighbours = [(ids[:, :-1], ids[:, 1:], None, 1),
                          (ids[:-1, :], ids[1:, :], None, 1)]
            # A narrow diagonal may sample only corner-adjacent cells.
            reverse = ids[:, ::-1]
            for cells in (ids, reverse):
                active = (cells[1:, :-1] < 0) & (cells[:-1, 1:] < 0)
                neighbours.append((cells[:-1, :-1], cells[1:, 1:], active, .5))
            for a, b, flag, factor in neighbours:
                valid = (a >= 0) & (b >= 0)
                if flag is not None:
                    valid &= flag
                edges.append((a[valid], b[valid], np.full(valid.sum(), factor/sheet_r)))
        return indices, edges, offset


def solve(edges, n, sources, loads, groups, coarse_scale):
    left, right, conductance = (np.concatenate(e) for e in zip(*edges))
    a = np.r_[left, right]
    b = np.r_[right, left]
    g = np.r_[conductance, conductance]
    diagonal = np.bincount(a, weights=g, minlength=n)
    diagonal[sources] = 1
    diagonal[diagonal == 0] = 1
    current = np.zeros(n)
    for node, value in loads:
        current[node] += value

    def multiply(x):
        out = diagonal*x - np.bincount(a, weights=g*x[b], minlength=n)
        out[sources] = 0
        return out

    # A coarse grid gives the iterative solver a correction over the length
    # of the board. The residual is always evaluated on the detailed mesh.
    n_coarse = int(groups.max()) + 1
    matrix = np.zeros((n_coarse, n_coarse))
    a_coarse, b_coarse = groups[a], groups[b]
    cross = a_coarse != b_coarse
    np.add.at(matrix, (a_coarse[cross], b_coarse[cross]), -g[cross])
    d_coarse = -matrix.sum(axis=1)
    matrix[np.diag_indices(n_coarse)] = d_coarse + 1e-2
    ground = groups[sources]
    matrix[ground, :] = 0
    matrix[:, ground] = 0
    matrix[ground, ground] = 1
    coarse_inverse = np.linalg.inv(matrix) * coarse_scale

    def precondition(r):
        cr = np.bincount(groups, weights=r, minlength=n_coarse)
        cr[ground] = 0
        out = r/diagonal + (coarse_inverse @ cr)[groups]
        out[sources] = 0
        return out

    value = np.zeros(n)
    r = current.copy()
    z = precondition(r)
    p = z.copy()
    dot = (r*z).sum()
    for iteration in range(1, 9001):
        change = multiply(p)
        denom = (p*change).sum()
        if denom <= 0:
            break
        alpha = dot / denom
        value += alpha*p
        r -= alpha*change
        if np.max(np.abs(r)) < 2.5e-4:
            return value, iteration, np.max(np.abs(r))
        z = precondition(r)
        new = (r*z).sum()
        p = z + (new/dot)*p
        dot = new
    raise RuntimeError(f"Mesh did not converge. Max residual {np.abs(r).max():.4g} A")


def rail_drop(board, positive, step, led_current, cable_r):
    nets = {RAILS[0], RAILS[2]} if positive else {RAILS[1], RAILS[3]}
    mesh = Mesh(step)
    for zone in board.Zones():
        if zone.GetNetname() in nets:
            for layer in LAYERS:
                if zone.IsOnLayer(layer):
                    mesh.fill(zone, layer)
    pads, vias = mesh.pads_and_tracks(board, nets)
    indices, edges, size = mesh.graph(COPPER_RHO_60C / 35e-6)

    def node(layer, position):
        i = indices[layer][mesh.index(position)]
        if i < 0:
            raise RuntimeError(f"Mesh misses terminal at {position}")
        return i

    def pad_node(ref, pin):
        return node(*pads[ref, str(pin)])

    def add(a, b, resistance):
        edges.append((np.atleast_1d(a), np.atleast_1d(b), np.atleast_1d(1/resistance)))

    for position, drill in vias:
        barrel = COPPER_RHO_60C * .0016 / (np.pi * drill * 1e-3 * 20e-6)
        add(node(pcb.F_Cu, position), node(pcb.B_Cu, position), barrel)
    for pin in ([1, 2, 3] if positive else [7, 14]):
        add(pad_node("J28", pin), pad_node("J29", 15-pin), cable_r)
    sources = [pad_node("J27", 1 if positive else 2)]
    led_nodes = [pad_node(f"LED{i}", 1 if positive else 3) for i in range(1, 26)]
    span = round(3 / step)
    groups = []
    for k, ids in enumerate(indices.values()):
        ys, xs = np.nonzero(ids >= 0)
        groups.extend((k * 10000 + (ys // span) * 100 + xs // span).tolist())
    _, groups = np.unique(groups, return_inverse=True)
    values, iterations, residual = solve(edges, size, sources,
                                         [(i, led_current) for i in led_nodes], groups, span)
    return values[led_nodes], iterations, residual


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    parser.add_argument("--step", type=float, default=.15, help="mesh pitch in mm")
    parser.add_argument("--current", type=float, default=.06, help="full-white current per LED in A")
    parser.add_argument("--cable-r", type=float, default=.30, help="one conductor incl. both contacts in ohms")
    args = parser.parse_args()
    board = pcb.LoadBoard(str(args.board))
    pairs = [rail_drop(board, pol, args.step, args.current, args.cable_r) for pol in (True, False)]
    drop = pairs[0][0] + pairs[1][0]
    print(f"mesh_mm={args.step:.3f} copper_um=35 copper_C=60 cable_path_ohm={args.cable_r:.3f}")
    print(f"current_A={25*args.current:.3f} mesh_iterations={[p[1] for p in pairs]}")
    print(f"max_residual_A={max(p[2] for p in pairs):.6g}")
    print(f"max_drop_mV={1000*drop.max():.1f} led={drop.argmax()+1}")
    print(f"main_max_mV={1000*drop[:20].max():.1f} strip_max_mV={1000*drop[20:].max():.1f}")
    print("LED,positive_drop_mV,ground_drop_mV,total_drop_mV")
    for i, total in enumerate(drop):
        print(f"{i+1},{1000*pairs[0][0][i]:.2f},{1000*pairs[1][0][i]:.2f},{1000*total:.2f}")
