"""Create a new pad-only logical handoff footprint and local template."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def remove_graphics(fp) -> None:
    graphics = fp.GraphicalItems()
    while True:
        found = False
        it = graphics.begin()
        for _ in range(graphics.size()):
            item = it.value()
            if item is not None:
                graphics.erase(it)
                found = True
                break
            it.incr()
        if not found:
            break


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--library", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.source))
    old = next(fp for fp in board.GetFootprints() if fp.GetReference() == "J1")
    fp = pcbnew.Cast_to_FOOTPRINT(old.Duplicate(False))
    fp.SetReference("P_LOCAL")
    fp.SetValue("LOCAL_TRANSFER_6")
    fp.SetFPIDAsString("quja-keymatrix-local:LOCAL_TRANSFER_6")
    fp.SetExcludedFromBOM(True)
    fp.SetExcludedFromPosFiles(True)
    remove_graphics(fp)
    board.Remove(old)
    board.Add(fp)
    args.library.mkdir(parents=True, exist_ok=True)
    pcbnew.FootprintSave(str(args.library), fp)
    pcbnew.SaveBoard(str(args.output), board)
    print("template=pad-only-logical-handoff")
    print("handoff_pads=6")


if __name__ == "__main__":
    main()
