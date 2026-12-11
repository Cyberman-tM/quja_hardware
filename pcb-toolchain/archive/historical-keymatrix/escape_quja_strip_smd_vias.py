"""Move five GND vias out of the 0603 solder lands in the main routing."""

import argparse
from pathlib import Path

import pcbnew as pcb

from build_quja_keymatrix_placement import mm
from build_quja_strip_regions import save


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--entry-width", type=float)
    args = parser.parse_args()
    board = pcb.LoadBoard(str(args.input))
    vias = [item for item in board.GetTracks() if isinstance(item, pcb.PCB_VIA)]
    shifts = {"C6": .95, "C7": .95, "C17": .95, "C18": .95, "C19": .95}
    if args.entry_width:
        for item in board.GetTracks():
            if type(item).__name__ != "PCB_TRACK" or item.GetNetname() != "/+5V_LED":
                continue
            start, end = item.GetStart(), item.GetEnd()
            if all(mm(79.54) < p.x < mm(82.49) and mm(113.44) < p.y < mm(113.56)
                   for p in (start, end)):
                item.SetWidth(mm(args.entry_width))
    for fp in board.GetFootprints():
        if fp.GetReference() not in shifts:
            continue
        pad = next(p for p in fp.Pads() if p.GetNumber() == "2")
        pos = pad.GetPosition()
        via = next(v for v in vias if v.GetPosition() == pos and v.GetNetname() == "/GND")
        new = pcb.VECTOR2I(pos.x, pos.y + mm(shifts[fp.GetReference()]))
        via.SetPosition(new)
        for layer in (pcb.F_Cu, pcb.B_Cu):
            track = pcb.PCB_TRACK(board)
            track.SetLayer(layer)
            track.SetNet(pad.GetNet())
            track.SetWidth(mm(.2))
            track.SetStart(pos)
            track.SetEnd(new)
            board.Add(track)
    save(args.output, board)
