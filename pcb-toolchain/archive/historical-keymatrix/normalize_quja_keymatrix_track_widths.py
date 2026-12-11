"""Normalize FreeRouting neckdowns below the project's 0.2 mm minimum."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.board))
    changed = 0
    for item in board.GetTracks():
        if type(item).__name__ == "PCB_TRACK" and pcbnew.ToMM(item.GetWidth()) < 0.2 - 1e-6:
            item.SetWidth(pcbnew.FromMM(0.2))
            changed += 1
    pcbnew.SaveBoard(str(args.output), board)
    print(f"normalized={changed}")


if __name__ == "__main__":
    main()
