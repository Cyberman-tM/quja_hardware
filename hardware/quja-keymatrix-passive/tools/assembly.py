"""Export an Economic Assembly BOM and check that all placements match it."""

import argparse
import csv
from pathlib import Path

import pcbnew as pcb


PARTS = (
    (tuple(f"D{i}" for i in range(1, 26)), "ST(Semtech)", "1N4148W", "C81598"),
    (tuple(f"SW{i}" for i in range(1, 26)), "HanElectricity", "CPG151101S11-16", "C41430893"),
    (("J1",), "XUNPU", "FPC-05F-10PH20", "C2856798"),
    (("J2", "J3"), "XUNPU", "FPC-05F-6PH20", "C2856796"),
)


def export(board_path, positions):
    board = pcb.LoadBoard(str(board_path))
    expected = {ref for refs, *_ in PARTS for ref in refs}
    fps = {fp.GetReference(): fp for fp in board.GetFootprints()
           if fp.GetLayer() == pcb.B_Cu and not fp.GetAttributes() & pcb.FP_BOARD_ONLY}
    with positions.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    if set(fps) != expected or len(rows) != len(expected) or {row["Ref"] for row in rows} != expected:
        raise ValueError(f"Board, BOM and CPL must agree on {len(expected)} designators")
    if any(row["Side"] != "bottom" for row in rows):
        raise ValueError("Unexpected placement side")
    paste = sum(pad.IsOnLayer(pcb.B_Paste) for fp in fps.values() for pad in fp.Pads())
    front = sum(pad.IsOnLayer(pcb.F_Paste) for fp in fps.values() for pad in fp.Pads())
    if paste != 128 or front:
        raise ValueError("Expected 128 bottom and zero top paste pads")
    with positions.with_name("BOM-JLCPCB.csv").open("w", encoding="utf-8", newline="") as file:
        bom = csv.writer(file)
        bom.writerow(["Comment", "Designator", "Footprint", "LCSC Part #",
                      "Manufacturer", "MPN", "Quantity"])
        for refs, manufacturer, mpn, code in PARTS:
            ids = {fps[ref].GetFPID().GetLibItemName().wx_str() for ref in refs}
            values = {fps[ref].GetValue() for ref in refs}
            if len(ids) != 1 or values != {mpn}:
                raise ValueError(f"Inconsistent footprints or values for {mpn}")
            bom.writerow([mpn, ",".join(refs), ids.pop(), code, manufacturer, mpn, len(refs)])
    with positions.with_name("CPL-JLCPCB.csv").open("w", encoding="utf-8", newline="") as file:
        cpl = csv.writer(file)
        cpl.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for row in rows:
            cpl.writerow([row["Ref"], row["PosX"], row["PosY"], "Bottom", row["Rot"]])
    print(f"bom_rows={len(PARTS)} placed_bottom={len(rows)} back_paste_pads={paste} front_paste_pads={front}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    parser.add_argument("positions", type=Path)
    args = parser.parse_args()
    export(args.board, args.positions)
