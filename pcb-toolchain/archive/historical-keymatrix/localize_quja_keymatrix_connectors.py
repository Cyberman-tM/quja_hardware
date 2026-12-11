"""Make the cleaned edge connectors project-local and library-consistent."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--library", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.board))
    args.library.mkdir(parents=True, exist_ok=True)
    names = {"J26": "J26_HIROSE_FH12_CLEAN", "J27": "J27_JST_PH_CLEAN"}
    changed = 0
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        if ref not in names:
            continue
        fp.SetFPIDAsString(f"quja-keymatrix-local:{names[ref]}")
        pcbnew.FootprintSave(str(args.library), fp)
        changed += 1
    pcbnew.SaveBoard(str(args.output), board)
    print(f"localized={changed}")


if __name__ == "__main__":
    main()
