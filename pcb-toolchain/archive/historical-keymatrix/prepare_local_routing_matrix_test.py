"""Prepare a connector-free matrix board for local-routing validation."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--strip-edge-cuts", action="store_true")
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.input))
    removed = []
    for fp in list(board.GetFootprints()):
        ref = fp.GetReference()
        if ref in {"J1", "J2", "J3", "J4", "J5", "J26", "J27"}:
            removed.append(ref)
            board.Remove(fp)
    if args.strip_edge_cuts:
        board.RemoveAllItemsOnLayer(pcbnew.Edge_Cuts)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"removed={','.join(sorted(removed))}")
    print(f"footprints={len(list(board.GetFootprints()))}")


if __name__ == "__main__":
    main()
