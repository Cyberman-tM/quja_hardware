"""Merge the routed permanent 5x4 area with the optional fifth column.

The 5x4 board supplies the permanent routing.  Only optional-column
footprints, zones, copper objects and the protected 30 transition tracks are
copied from the full accepted local-power candidate, avoiding reintroduction
of permanent-area experimental fanouts.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(v):
    return pcbnew.ToMM(v)


def x_points(item):
    if type(item).__name__ == "PCB_VIA":
        return [mm(item.GetPosition().x)]
    return [mm(item.GetStart().x), mm(item.GetEnd().x)]


def is_boundary(item):
    if type(item).__name__ != "PCB_TRACK":
        return False
    xs = x_points(item)
    return ((abs(xs[0] - 94.9) < 0.01 and abs(xs[1] - 96.8) < 0.01) or
            (abs(xs[1] - 94.9) < 0.01 and abs(xs[0] - 96.8) < 0.01))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--permanent", type=Path, required=True)
    ap.add_argument("--full", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--copy-optional-copper", action="store_true",
                    help="copy local optional-column copper; default is clean FR reroute")
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.permanent))
    full = pcbnew.LoadBoard(str(args.full))
    full_footprints = list(full.GetFootprints())
    full_drawings = list(full.GetDrawings())
    full_tracks = list(full.GetTracks())
    full_zones = [full.GetArea(i) for i in range(full.GetAreaCount())]

    optional_refs = {f"{p}{n}" for n in range(21, 26) for p in ("SW", "D", "LED", "C")}
    optional_refs |= {f"J{n}" for n in range(1, 6)}
    for fp in full_footprints:
        if fp.GetReference() in optional_refs:
            board.Add(fp.Duplicate(False))

    copied_tracks = 0
    for item in full_tracks:
        xs = x_points(item)
        # Do not import the old optional-column global fanouts.  COL4 and the
        # power nets are intentionally left for the next FreeRouting pass;
        # importing them was the source of the historical ROW/COL4/GND
        # shorts.  The protected six-per-cell transition tracks are kept.
        net = item.GetNetname()
        if not is_boundary(item) and net in {"/COL4", "/GND", "/+5V_LED"}:
            continue
        if is_boundary(item) or (args.copy_optional_copper and min(xs) >= 96.2):
            board.Add(item.Duplicate())
            copied_tracks += 1

    # The detached 5x4 source intentionally retains the project's original
    # twelve power zones outside the reduced contour.  They become active
    # again when the full Edge.Cuts is restored, so duplicating the optional
    # zones here would create overlapping zones with identical priorities.
    copied_zones = 0

    # Restore the complete Edge.Cuts geometry last.  Moving these drawing
    # objects between boards invalidates pcbnew's SWIG wrappers for other
    # source-board iterators, so all source copper is handled first.
    for drawing in list(board.GetDrawings()):
        if drawing.GetLayer() == pcbnew.Edge_Cuts:
            board.Remove(drawing)
    for drawing in full_drawings:
        if drawing.GetLayer() == pcbnew.Edge_Cuts:
            board.Add(drawing)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"optional_footprints={len(optional_refs)}")
    print(f"optional_tracks_and_vias={copied_tracks}")
    print(f"optional_zones={copied_zones}")


if __name__ == "__main__":
    main()
