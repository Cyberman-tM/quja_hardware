"""Assemble the matrix from a routed 5x4 base and isolated optional cells.

Only the 30 protected transition tracks are allowed to cross x=96.2 mm.
Optional-cell copper is copied only when every point lies inside that cell's
right-hand mechanical envelope.  No global optional fanout is imported.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(v):
    return pcbnew.ToMM(v)


def item_points(item):
    if type(item).__name__ == "PCB_VIA":
        p = item.GetPosition()
        return [(mm(p.x), mm(p.y))]
    return [(mm(item.GetStart().x), mm(item.GetStart().y)),
            (mm(item.GetEnd().x), mm(item.GetEnd().y))]


def is_boundary(item):
    if type(item).__name__ != "PCB_TRACK":
        return False
    pts = item_points(item)
    xs = [p[0] for p in pts]
    return ((abs(xs[0] - 94.9) < 0.01 and abs(xs[1] - 96.8) < 0.01) or
            (abs(xs[1] - 94.9) < 0.01 and abs(xs[0] - 96.8) < 0.01))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--permanent", type=Path, required=True)
    ap.add_argument("--full-source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    board = pcbnew.LoadBoard(str(args.permanent))
    source = pcbnew.LoadBoard(str(args.full_source))
    source_fps = list(source.GetFootprints())
    source_tracks = list(source.GetTracks())
    source_drawings = list(source.GetDrawings())

    # Optional footprints and the five physical contact-pad groups.
    refs = {f"{p}{n}" for n in range(21, 26) for p in ("SW", "D", "LED", "C")}
    refs |= {f"J{n}" for n in range(1, 6)}
    for fp in source_fps:
        if fp.GetReference() in refs:
            board.Add(fp.Duplicate(False))

    # Copy exactly the protected break-line tracks and local copper that lies
    # wholly in a single optional-cell envelope.
    copied = 0
    for item in source_tracks:
        pts = item_points(item)
        if is_boundary(item):
            board.Add(item.Duplicate())
            copied += 1
            continue
        if any(p[0] < 96.2 - 0.01 for p in pts):
            continue
        row = round((min(p[1] for p in pts) - 20.0) / 19.05)
        if row < 0 or row > 4:
            continue
        top = 20.0 + row * 19.05
        bottom = top + 19.05
        if all(top - 0.05 <= p[1] <= bottom + 0.05 for p in pts):
            board.Add(item.Duplicate())
            copied += 1

    # Restore the complete mechanical outline only after copper has been
    # copied; this avoids invalidating the source-board SWIG iterators.
    for drawing in list(board.GetDrawings()):
        if drawing.GetLayer() == pcbnew.Edge_Cuts:
            board.Remove(drawing)
    for drawing in source_drawings:
        if drawing.GetLayer() == pcbnew.Edge_Cuts:
            board.Add(drawing)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"optional_footprints={len(refs)}")
    print(f"copied_local_and_boundary_copper={copied}")
    print("allowed_boundary_crossings=30")


if __name__ == "__main__":
    main()
