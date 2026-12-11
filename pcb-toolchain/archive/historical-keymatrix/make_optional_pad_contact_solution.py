"""Place six real B.Cu contact pads directly at optional-cell handoffs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pcbnew


def mm(v: float) -> int:
    return pcbnew.FromMM(v)


def led_nets(cell: int) -> tuple[str, str]:
    return ("/DOUT20" if cell == 21 else f"/LED_D{cell - 1}",
            "/DOUT25" if cell == 25 else ("/DOUT20" if cell == 20 else f"/LED_D{cell}"))


def remove_graphics(fp) -> None:
    for item in list(fp.GraphicalItems()):
        fp.Remove(item)


def add_track(board, a, b, net_code):
    t = pcbnew.PCB_TRACK(board)
    t.SetStart(pcbnew.VECTOR2I(mm(a[0]), mm(a[1])))
    t.SetEnd(pcbnew.VECTOR2I(mm(b[0]), mm(b[1])))
    t.SetLayer(pcbnew.B_Cu)
    t.SetWidth(mm(0.2))
    t.SetNetCode(net_code)
    board.Add(t)
    t.SetLocked(True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--library", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.board))
    source = pcbnew.LoadBoard(str(args.source))
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    base = {x["pad"]: x["endpoint_mm"] for x in manifest["handoff_points"]}
    source_j1 = next(fp for fp in source.GetFootprints() if fp.GetReference() == "J1")
    nets = board.GetNetsByName()
    for row in range(5):
        ref = f"J{row + 1}"
        old = next(fp for fp in board.GetFootprints() if fp.GetReference() == ref)
        old_value = old.GetValue()
        old_path = old.GetPath()
        board.Remove(old)
        fp = pcbnew.Cast_to_FOOTPRINT(source_j1.Duplicate(False))
        remove_graphics(fp)
        fp.SetReference(ref)
        fp.SetValue(old_value)
        fp.SetFPIDAsString("quja-keymatrix-local:CELL_LOCAL_CONTACTS_6")
        fp.SetPath(old_path)
        fp.SetExcludedFromBOM(True)
        fp.SetExcludedFromPosFiles(True)
        board.Add(fp)
        ox, oy = 96.2, 20.0 + row * 19.05
        fp.SetPosition(pcbnew.VECTOR2I(mm(ox), mm(oy)))
        din, dout = led_nets(21 + row)
        target_nets = {"1": f"/ROW{row}", "2": "/COL4", "3": "/+5V_LED", "4": "/GND", "5": din, "6": dout}
        target_points = {k: (ox + v[0], oy + v[1]) for k, v in base.items()}
        for pad in fp.Pads():
            number = pad.GetNumber()
            if number not in target_points:
                continue
            pos = target_points[number]
            pad_pos = ((pos[0] - 1.0, pos[1]) if number == "6" else
                       (pos[0], pos[1] - 1.0) if number == "3" else pos)
            pad.SetPosition(pcbnew.VECTOR2I(mm(pad_pos[0]), mm(pad_pos[1])))
            pad.SetSize(pcbnew.VECTOR2I(mm(1.0), mm(1.0)))
            pad.SetNetCode(nets[target_nets[number]].GetNetCode())
            if number == "3":
                add_track(board, pad_pos, pos, nets[target_nets[number]].GetNetCode())
            if number == "6":
                add_track(board, pad_pos, pos, nets[target_nets[number]].GetNetCode())
        fp.SetLocked(True)
        args.library.mkdir(parents=True, exist_ok=True)
        pcbnew.FootprintSave(str(args.library), fp)
    pcbnew.SaveBoard(str(args.output), board)
    print("contacts=30")
    print("contact_mode=direct_at_local_handoffs")


if __name__ == "__main__":
    main()
