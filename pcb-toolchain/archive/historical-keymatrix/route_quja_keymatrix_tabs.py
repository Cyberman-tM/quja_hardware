"""Add the deliberate transition-only routing across the five tab sets."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(value: float) -> int:
    return pcbnew.FromMM(value)


def add_trace(board: pcbnew.BOARD, net_name: str, layer: int, y: float, width: float) -> None:
    nets = board.GetNetsByName()
    lookup = net_name if net_name in nets else f"/{net_name}"
    code = board.GetNetcodeFromNetname(lookup)
    if not code:
        raise ValueError(f"missing net {net_name}")
    track = pcbnew.PCB_TRACK(board)
    # Keep the transition inside the validated 1.5 mm permanent-side
    # corridor while crossing the nominal boundary at x=96.2 mm.
    track.SetStart(pcbnew.VECTOR2I(mm(94.9), mm(y)))
    track.SetEnd(pcbnew.VECTOR2I(mm(96.8), mm(y)))
    track.SetLayer(layer)
    track.SetWidth(mm(width))
    track.SetNetCode(code)
    board.Add(track)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--board", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    board = pcbnew.LoadBoard(args.board)
    top = 20.0
    for row in range(5):
        y0 = top + row * 19.05
        cell = 21 + row
        data_in = "DOUT20" if row == 0 else f"LED_D{cell - 1}"
        data_out = "DOUT25" if row == 4 else f"LED_D{cell}"
        add_trace(board, f"ROW{row}", pcbnew.F_Cu, y0 + 2.25, 0.2)
        add_trace(board, "COL4", pcbnew.B_Cu, y0 + 2.25, 0.2)
        add_trace(board, "+5V_LED", pcbnew.F_Cu, y0 + 9.5, 0.6)
        add_trace(board, "GND", pcbnew.B_Cu, y0 + 9.5, 0.6)
        add_trace(board, data_in, pcbnew.F_Cu, y0 + 16.75, 0.2)
        add_trace(board, data_out, pcbnew.B_Cu, y0 + 16.75, 0.2)
    pcbnew.SaveBoard(str(Path(args.output)), board)
    print("added 30 tab-transition tracks")


if __name__ == "__main__":
    main()
