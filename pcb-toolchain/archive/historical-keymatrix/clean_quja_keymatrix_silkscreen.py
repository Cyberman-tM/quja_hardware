"""Remove only the two edge-connector silk graphics that exceed the outline."""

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
    removed = 0
    for fp in board.GetFootprints():
        if fp.GetReference() not in {"J26", "J27"}:
            continue
        graphics = fp.GraphicalItems()
        while True:
            found = False
            it = graphics.begin()
            for _ in range(graphics.size()):
                item = it.value()
                if item is not None and item.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS):
                    graphics.erase(it)
                    removed += 1
                    found = True
                    break
                it.incr()
            if not found:
                break
    pcbnew.SaveBoard(str(args.output), board)
    print(f"removed_silk={removed}")


if __name__ == "__main__":
    main()
