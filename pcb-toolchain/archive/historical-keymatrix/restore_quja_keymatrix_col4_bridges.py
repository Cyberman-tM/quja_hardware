"""Restore the four protected COL4 separation bridges through pcbnew."""

from __future__ import annotations

import argparse
import pcbnew


def mm(v):
    return pcbnew.FromMM(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(args.input)
    net = board.GetNetsByName()['/COL4']
    for y in (22.25, 41.3, 60.35, 79.4):
        t = pcbnew.PCB_TRACK(board)
        t.SetStart(pcbnew.VECTOR2I(mm(94.9), mm(y)))
        t.SetEnd(pcbnew.VECTOR2I(mm(96.8), mm(y)))
        t.SetLayer(pcbnew.B_Cu)
        t.SetWidth(mm(0.2))
        t.SetNetCode(net.GetNetCode())
        t.SetLocked(True)
        board.Add(t)
    print('col4_added', sum(1 for item in board.GetTracks() if item.GetNetname() == '/COL4'))
    pcbnew.SaveBoard(args.output, board)


if __name__ == '__main__':
    main()
