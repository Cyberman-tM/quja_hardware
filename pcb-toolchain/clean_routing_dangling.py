"""Remove isolated copper stubs from a disposable routing test board.

Only track/via trees with no connection to a footprint pad are removed.  This
does not touch footprints, zones, or any item that reaches a real pad, so open
global nets remain available for later integration.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import pcbnew


def mm(v: int) -> float:
    return float(pcbnew.ToMM(v))


def point(item):
    p = item.GetPosition() if type(item).__name__ == "PCB_VIA" else None
    return (mm(p.x), mm(p.y)) if p is not None else None


def endpoints(item):
    if type(item).__name__ == "PCB_VIA":
        return [point(item)]
    return [(mm(item.GetStart().x), mm(item.GetStart().y)),
            (mm(item.GetEnd().x), mm(item.GetEnd().y))]


def layers(item):
    if type(item).__name__ == "PCB_VIA":
        return {pcbnew.F_Cu, pcbnew.B_Cu}
    return {item.GetLayer()}


def dist_segment(p, a, b):
    px, py = p
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def touches(a, b) -> bool:
    if not layers(a) & layers(b) or a.GetNetname() != b.GetNetname():
        return False
    ea, eb = endpoints(a), endpoints(b)
    if type(a).__name__ == "PCB_VIA":
        return any(dist_segment(e, *eb) <= 0.03 for e in ea) if len(eb) == 2 else any(math.hypot(e[0]-q[0], e[1]-q[1]) <= 0.03 for e in ea for q in eb)
    if type(b).__name__ == "PCB_VIA":
        return any(dist_segment(e, *ea) <= 0.03 for e in eb)
    return any(math.hypot(p[0]-q[0], p[1]-q[1]) <= 0.03 for p in ea for q in eb)


def pad_touches(pad, item) -> bool:
    if pad.GetNetname() != item.GetNetname():
        return False
    pad_layers = {l for l in (pcbnew.F_Cu, pcbnew.B_Cu) if pad.GetLayerSet().Contains(l)}
    if not pad_layers & layers(item):
        return False
    p = (mm(pad.GetPosition().x), mm(pad.GetPosition().y))
    if type(item).__name__ == "PCB_VIA":
        return math.hypot(p[0] - point(item)[0], p[1] - point(item)[1]) <= 0.13
    return dist_segment(p, *endpoints(item)) <= 0.13


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.input))
    removed = 0
    while True:
        items = [x for x in board.GetTracks() if type(x).__name__ in {"PCB_TRACK", "PCB_VIA"}]
        pads = [p for fp in board.GetFootprints() for p in fp.Pads()]
        keep = set()
        for i, item in enumerate(items):
            if any(pad_touches(p, item) for p in pads):
                keep.add(i)
                continue
            if any(i != j and touches(item, other) for j, other in enumerate(items)):
                keep.add(i)
        removable = [item for i, item in enumerate(items) if i not in keep]
        if not removable:
            break
        for item in removable:
            board.Remove(item)
        removed += len(removable)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"removed_isolated_copper={removed}")


if __name__ == "__main__":
    main()
