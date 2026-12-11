"""Create a real local-routing template with six electrical via handoffs."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.source))
    j1 = next(fp for fp in board.GetFootprints() if fp.GetReference() == "J1")
    handoffs = [(p.GetNumber(), p.GetNetCode(), p.GetPosition()) for p in j1.Pads() if p.GetNetname()]
    board.Remove(j1)
    for number, netcode, pos in handoffs:
        via = pcbnew.PCB_VIA(board)
        via.SetPosition(pos)
        via.SetNetCode(netcode)
        via.SetWidth(pcbnew.FromMM(0.6))
        via.SetDrill(pcbnew.FromMM(0.3))
        via.SetLocked(True)
        board.Add(via)
    for item in board.GetTracks():
        item.SetLocked(True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"handoff_vias={len(handoffs)}")


if __name__ == "__main__":
    main()
