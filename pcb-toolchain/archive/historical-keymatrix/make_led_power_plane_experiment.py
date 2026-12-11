"""Experiment with permanent-area copper planes for the LED supply."""

from __future__ import annotations

import argparse
from pathlib import Path
import pcbnew


def mm(v):
    return pcbnew.FromMM(v)


def vec(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))


def add_track(board, net, layer, a, b, width=0.3):
    t = pcbnew.PCB_TRACK(board)
    t.SetStart(vec(*a)); t.SetEnd(vec(*b)); t.SetLayer(layer)
    t.SetWidth(mm(width)); t.SetNetCode(net.GetNetCode()); t.SetLocked(True)
    board.Add(t)


def add_via(board, net, x, y):
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(vec(x, y)); v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
    v.SetWidth(mm(1.0)); v.SetDrill(mm(0.5)); v.SetNetCode(net.GetNetCode())
    v.SetLocked(True); board.Add(v)


def add_zone(board, net, layer, left, top, right, bottom):
    z = pcbnew.ZONE(board)
    z.SetLayer(layer); z.SetNetCode(net.GetNetCode()); z.SetLocalClearance(mm(0.2))
    outline = pcbnew.SHAPE_POLY_SET()
    outline.NewOutline()
    for x, y in ((left, top), (right, top), (right, bottom), (left, bottom)):
        outline.Append(vec(x, y), 0)
    z.SetOutline(outline)
    board.Add(z)
    return z


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', type=Path, required=True)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.input))
    nets = board.GetNetsByName(); pwr = nets['/+5V_LED']; gnd = nets['/GND']
    # Replace only unlocked legacy power copies. All local signal routing is
    # intentionally left untouched for parity with the accepted V10 base.
    for item in list(board.GetTracks()):
        if (item.GetNetname() == '/COL4'
                and abs(item.GetStart().x - pcbnew.FromMM(94.9)) < pcbnew.FromMM(0.01)
                and abs(item.GetEnd().x - pcbnew.FromMM(96.8)) < pcbnew.FromMM(0.01)):
            item.SetLocked(True)
        if item.GetNetname() in ('/+5V_LED', '/GND') and not item.IsLocked():
            board.Remove(item)
    # Match the already protected tab segments: +5V is F.Cu, GND is B.Cu.
    # The permanent plane stops before the separation line.  Each optional
    # cell gets its own plane island, joined only through its existing tab
    # segments.
    add_zone(board, pwr, pcbnew.F_Cu, 21.0, 21.0, 95.0, 118.0)
    add_zone(board, gnd, pcbnew.B_Cu, 21.0, 21.0, 95.0, 118.0)
    for row in range(5):
        top = 20.5 + 19.05 * row
        bottom = top + 18.05
        add_zone(board, pwr, pcbnew.F_Cu, 96.6, top, 114.5, bottom)
        add_zone(board, gnd, pcbnew.B_Cu, 96.6, top, 114.5, bottom)

    # One offset via per LED/C +5V network; no via-in-pad.  GND pads are on
    # B.Cu and connect directly to the B.Cu plane.
    for row in range(5):
        cy = 31.5 + 19.05 * row
        for col, cx in enumerate([36.275, 55.325, 74.375, 93.425, 112.475]):
            dx, dy = 1.5, 0.0
            # The fourth-column split geometry is at x=94.7 mm; route its
            # power tap vertically instead of into that Edge.Cuts segment.
            if col == 3:
                dx, dy = 0.0, 1.5
            # The bottom-row ROW4 escape occupies the default via location.
            if row == 4:
                dx, dy = (0.0, 2.5) if col == 3 else (1.5, 2.5)
            if row == 4 and col == 2:
                # Move the tap below the local capacitor, while staying left
                # of the ROW4 vertical escape and away from the LED DOUT pad.
                add_via(board, pwr, 74.375, 109.0)
                add_track(board, pwr, pcbnew.B_Cu, (cx, cy), (74.375, 109.0), 0.3)
            else:
                add_via(board, pwr, cx + dx, cy + dy)
                add_track(board, pwr, pcbnew.B_Cu, (cx, cy), (cx + dx, cy + dy), 0.3)
    # Existing protected power crossings, unchanged in geometry and the only
    # power crossings of the separation line.
    for row in range(5):
        y = 29.5 + 19.05 * row
        add_track(board, pwr, pcbnew.F_Cu, (94.9, y), (96.8, y), 0.6)
        add_track(board, gnd, pcbnew.B_Cu, (94.9, y), (96.8, y), 0.6)
        # GND bridge around the top of the switch holes and local escapes.
        corridor_y = y - 8.5
        edge_x = 114.9
        via_x = 109.618
        via_y = y + 3.17
        left_x = 96.7
        if row < 4:
            add_track(board, gnd, pcbnew.B_Cu, (96.8, y), (left_x, corridor_y), 0.2)
            add_track(board, gnd, pcbnew.B_Cu, (left_x, corridor_y), (edge_x, corridor_y), 0.2)
            add_track(board, gnd, pcbnew.B_Cu, (edge_x, corridor_y), (edge_x, via_y), 0.2)
            add_track(board, gnd, pcbnew.B_Cu, (edge_x, via_y), (via_x, via_y), 0.2)
    # J27 is a bottom-side SMT connector, so explicitly transition its +5V
    # pad to the F.Cu plane without using via-in-pad.
    add_via(board, pwr, 82.0, 115.85)
    add_track(board, pwr, pcbnew.B_Cu, (80.5, 115.85), (82.0, 115.85), 0.5)
    pcbnew.SaveBoard(str(args.output), board)
    print('power_plane_experiment=created')


if __name__ == '__main__':
    main()
