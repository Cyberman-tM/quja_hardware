"""Create a full-matrix router base with only power planes and tab tracks.

All pre-existing signal copper is removed so FreeRouting can choose the
global two-layer topology without being trapped by legacy fixed fanouts.
The 30 protected break-line tracks are retained and locked.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(v):
    return pcbnew.ToMM(v)


def boundary(item):
    if type(item).__name__ != "PCB_TRACK":
        return False
    x0, x1 = mm(item.GetStart().x), mm(item.GetEnd().x)
    return ((abs(x0 - 94.9) < 0.01 and abs(x1 - 96.8) < 0.01) or
            (abs(x1 - 94.9) < 0.01 and abs(x0 - 96.8) < 0.01))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.input))
    kept = 0
    for item in list(board.GetTracks()):
        if boundary(item):
            item.SetLocked(True)
            kept += 1
        else:
            board.Remove(item)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"protected_boundary_tracks={kept}")


if __name__ == "__main__":
    main()
