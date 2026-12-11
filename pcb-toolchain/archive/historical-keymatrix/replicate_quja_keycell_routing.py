"""Replicate the verified keycell copper locally into a matrix test board."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(v: float) -> int:
    return pcbnew.FromMM(v)


def cell_number(row: int, col: int) -> int:
    if col == 4:
        return 21 + row
    return row * 4 + col + 1 if row % 2 == 0 else row * 4 + (4 - col)


def led_nets(cell: int) -> tuple[str, str]:
    if cell == 1:
        incoming = "/LED_IN"
    elif cell == 21:
        incoming = "/DOUT20"
    else:
        incoming = f"/LED_D{cell - 1}"
    outgoing = "/DOUT25" if cell == 25 else ("/DOUT20" if cell == 20 else f"/LED_D{cell}")
    return incoming, outgoing


def isolated_net(source_net: str, cell: int) -> str | None:
    """Give every local test cell its own six handoff nets."""
    names = {
        "/ROW": f"/LOCAL{cell}_ROW",
        "/COL": f"/LOCAL{cell}_COL",
        "/+5V_LED": f"/LOCAL{cell}_5V",
        "/GND": f"/LOCAL{cell}_GND",
        "/LED_DIN": f"/LOCAL{cell}_DIN",
        "/LED_DOUT": f"/LOCAL{cell}_DOUT",
        "/SW_D": f"/LOCAL{cell}_SW_D",
    }
    return names.get(source_net)


def ensure_net(board: pcbnew.BOARD, name: str) -> int:
    nets = board.GetNetsByName()
    if name in nets:
        return nets[name].GetNetCode()
    item = pcbnew.NETINFO_ITEM(board, name)
    board.Add(item)
    return item.GetNetCode()


def item_point_mm(item, endpoint: str = "Start") -> tuple[float, float]:
    point = item.GetPosition() if type(item).__name__ == "PCB_VIA" else getattr(item, f"Get{endpoint}")()
    return (round(pcbnew.ToMM(point.x), 4), round(pcbnew.ToMM(point.y), 4))


def add_locked_track(board: pcbnew.BOARD, net: str, a: tuple[float, float],
                     b: tuple[float, float], width: float = 0.2,
                     layer: int = pcbnew.B_Cu) -> None:
    track = pcbnew.PCB_TRACK(board)
    track.SetStart(pcbnew.VECTOR2I(mm(a[0]), mm(a[1])))
    track.SetEnd(pcbnew.VECTOR2I(mm(b[0]), mm(b[1])))
    track.SetLayer(layer)
    track.SetWidth(mm(width))
    track.SetNetCode(ensure_net(board, net))
    board.Add(track)
    track.SetLocked(True)


def assign_isolated_component_nets(board: pcbnew.BOARD, cell: int) -> None:
    refs = {f"SW{cell}", f"D{cell}", f"LED{cell}", f"C{cell}"}
    pad_source_nets = {
        (f"SW{cell}", "1"): "/ROW", (f"SW{cell}", "2"): "/SW_D",
        (f"D{cell}", "1"): "/COL", (f"D{cell}", "2"): "/SW_D",
        (f"LED{cell}", "1"): "/+5V_LED", (f"LED{cell}", "2"): "/LED_DOUT",
        (f"LED{cell}", "3"): "/GND", (f"LED{cell}", "4"): "/LED_DIN",
        (f"C{cell}", "1"): "/+5V_LED", (f"C{cell}", "2"): "/GND",
    }
    fps = {fp.GetReference(): fp for fp in board.GetFootprints()}
    for ref in refs:
        fp = fps[ref]
        for pad in fp.Pads():
            source = pad_source_nets.get((ref, pad.GetNumber()))
            if source:
                pad.SetNetCode(ensure_net(board, isolated_net(source, cell)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--handoff-library", type=Path)
    ap.add_argument("--no-handoff-footprints", action="store_true",
                    help="use open documented endpoints instead of P footprints")
    ap.add_argument("--isolated-nets", action="store_true",
                    help="use per-cell local nets for isolated routing validation")
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.board))
    source = pcbnew.LoadBoard(str(args.source))
    source_items = list(source.GetTracks())
    handoff = None
    if args.handoff_library:
        handoff = pcbnew.FootprintLoad(str(args.handoff_library), "LOCAL_TRANSFER_6")
    added = 0
    mapped = {"/ROW": None, "/COL": None, "/+5V_LED": "/+5V_LED", "/GND": "/GND", "/SW_D": None,
              "/LED_DIN": None, "/LED_DOUT": None}
    left, top = 20.0, 20.0
    for row in range(5):
        for col in range(5):
            cell = cell_number(row, col)
            din, dout = led_nets(cell)
            local = dict(mapped)
            local["/ROW"] = f"/ROW{row}"
            local["/COL"] = f"/COL{col}"
            local["/SW_D"] = f"/SW_D{cell}"
            local["/LED_DIN"] = din
            local["/LED_DOUT"] = dout
            if args.isolated_nets:
                local = {key: isolated_net(key, cell) for key in mapped}
                assign_isolated_component_nets(board, cell)
            dx, dy = mm(left + col * 19.05), mm(top + row * 19.05)
            if handoff is not None and not args.no_handoff_footprints:
                logical = pcbnew.Cast_to_FOOTPRINT(handoff.Duplicate(False))
                logical.SetReference(f"P{cell}")
                logical.SetPosition(pcbnew.VECTOR2I(dx, dy))
                logical.SetExcludedFromBOM(True)
                logical.SetExcludedFromPosFiles(True)
                board.Add(logical)
                # The library footprint is loaded on the front side.  The
                # verified keycell handoff is on B.Cu; use KiCad's regular
                # mirror operation after insertion into the board so the pad
                # coordinates match the source routing and underside.
                logical.SetLayerAndFlip(pcbnew.B_Cu)
                # KiCad retains the library's mirrored local transform when
                # changing the layer.  Reset the footprint orientation after
                # the regular flip; this restores the source keycell's
                # physical pad coordinates (x=2..17, y=18 mm).
                logical.SetOrientationDegrees(0)
                source_j1 = next(fp for fp in source.GetFootprints() if fp.GetReference() == "J1")
                for pad in logical.Pads():
                    source_pad = next((p for p in source_j1.Pads() if p.GetNumber() == pad.GetNumber()), None)
                    target = local.get(source_pad.GetNetname()) if source_pad else None
                    if target and target in board.GetNetsByName():
                        pad.SetNetCode(board.GetNetsByName()[target].GetNetCode())
                logical.SetLocked(True)
            for item in source_items:
                source_net = item.GetNetname()
                target_net = local.get(source_net)
                if not target_net:
                    continue
                # Cell 18 variant: move the DOUT handoff via 9 mm left so it
                # clears J26's pad/hole envelope.
                if (args.no_handoff_footprints and cell == 18 and
                        source_net == "/LED_DOUT" and
                        type(item).__name__ == "PCB_VIA" and
                        item_point_mm(item) == (17.0, 17.1807)):
                    copy = item.Duplicate()
                    copy.SetPosition(pcbnew.VECTOR2I(
                        copy.GetPosition().x - mm(9.0) + dx,
                        copy.GetPosition().y + dy))
                    board.Add(copy)
                    copy.SetNetCode(ensure_net(board, target_net))
                    copy.SetLocked(True)
                    added += 1
                    continue
                if (args.no_handoff_footprints and cell == 18 and
                        source_net == "/LED_DOUT" and
                        type(item).__name__ == "PCB_TRACK"):
                    old = (17.0, 17.1807)
                    start, end = item_point_mm(item, "Start"), item_point_mm(item, "End")
                    if start == old or end == old:
                        copy = item.Duplicate()
                        if start == old:
                            copy.SetStart(pcbnew.VECTOR2I(
                                copy.GetStart().x - mm(9.0), copy.GetStart().y))
                        if end == old:
                            copy.SetEnd(pcbnew.VECTOR2I(
                                copy.GetEnd().x - mm(9.0), copy.GetEnd().y))
                        copy.SetStart(pcbnew.VECTOR2I(copy.GetStart().x + dx, copy.GetStart().y + dy))
                        copy.SetEnd(pcbnew.VECTOR2I(copy.GetEnd().x + dx, copy.GetEnd().y + dy))
                        board.Add(copy)
                        copy.SetNetCode(ensure_net(board, target_net))
                        copy.SetLocked(True)
                        added += 1
                        continue
                # Cell 18 variant: shorten the DIN endpoint so the open
                # handoff clears J26 pad 11 while remaining on B.Cu.
                if (args.no_handoff_footprints and cell == 18 and
                        source_net == "/LED_DIN" and
                        type(item).__name__ == "PCB_TRACK" and
                        item_point_mm(item, "End") == (14.0, 17.105)):
                    copy = item.Duplicate()
                    copy.SetStart(pcbnew.VECTOR2I(copy.GetStart().x + dx, copy.GetStart().y + dy))
                    copy.SetEnd(pcbnew.VECTOR2I(mm(14.0) + dx, mm(16.3) + dy))
                    board.Add(copy)
                    copy.SetNetCode(ensure_net(board, target_net))
                    copy.SetLocked(True)
                    added += 1
                    continue
                # Cell 20 variant: replace the ROW tail through J27's
                # mounting-pad envelope with a side-routed local path.
                if (args.no_handoff_footprints and cell == 20 and
                        source_net == "/ROW" and type(item).__name__ == "PCB_TRACK"):
                    endpoints = {item_point_mm(item, "Start"), item_point_mm(item, "End")}
                    if endpoints in ({(2.165, 6.985), (2.165, 17.835)},
                                     {(2.165, 17.835), (2.0, 18.0)}):
                        continue
                code = ensure_net(board, target_net)
                copy = item.Duplicate()
                if type(item).__name__ == "PCB_VIA":
                    pos = item.GetPosition()
                    copy.SetPosition(pcbnew.VECTOR2I(pos.x + dx, pos.y + dy))
                else:
                    s, e = item.GetStart(), item.GetEnd()
                    copy.SetStart(pcbnew.VECTOR2I(s.x + dx, s.y + dy))
                    copy.SetEnd(pcbnew.VECTOR2I(e.x + dx, e.y + dy))
                board.Add(copy)
                copy.SetNetCode(code)
                copy.SetLocked(True)
                added += 1
            if args.no_handoff_footprints and cell == 20:
                ox, oy = left + col * 19.05, top + row * 19.05
                net = f"/ROW{row}"
                add_locked_track(board, net, (ox + 2.165, oy + 6.985),
                                 (ox - 1.65, oy + 6.985))
                add_locked_track(board, net, (ox - 1.65, oy + 6.985),
                                 (ox - 1.65, oy + 15.5))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"source_items={len(source_items)} replicated_items={added}")
    print("local_routes_locked=yes")


if __name__ == "__main__":
    main()
