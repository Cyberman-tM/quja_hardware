"""Build separate pcbnew routing jobs using the production schematic nets."""

import argparse
import re
from pathlib import Path
from xml.etree import ElementTree

import pcbnew as pcb

from build_quja_keymatrix_placement import add_edge, add_slot_rect, mm


LEFT, TOP, RIGHT, BOTTOM = 20.0, 20.0, 115.25, 118.95
MAIN_EDGE, STRIP_EDGE = 94.7, 96.3
CONNECTOR = "Hirose_FH12-14S-0.5SH_1x14-1MP_P0.50mm_Horizontal"
CONNECTOR_ID = "Connector_FFC-FPC:" + CONNECTOR
STRIP_REFS = {f"{prefix}{i}" for i in range(21, 26) for prefix in ("SW", "D", "C", "LED")}


def point(x, y):
    return pcb.VECTOR2I(mm(x), mm(y))


def save(path, board):
    if not pcb.SaveBoard(str(path), board):
        raise RuntimeError(f"Cannot save {path}")


def netlist(path):
    root = ElementTree.parse(path).getroot()
    components = {c.get("ref"): c for c in root.findall("./components/comp")}
    pads = {(n.get("ref"), n.get("pin")): net.get("name")
            for net in root.findall("./nets/net") for n in net.findall("node")}
    return components, pads


def add_connector(board, lib, ref, x, y):
    fp = pcb.PCB_IO_KICAD_SEXPR().FootprintLoad(str(lib), CONNECTOR)
    if fp is None:
        raise RuntimeError(f"Cannot load {CONNECTOR}")
    fp.SetReference(ref)
    fp.SetPosition(point(x, y))
    board.Add(fp)
    fp.SetLayerAndFlip(pcb.B_Cu)
    fp.SetOrientationDegrees(180)
    fp.Reference().SetVisible(False)
    return fp


def load_nets(board, footprints, components, pads):
    names = {name for (ref, _), name in pads.items() if ref in footprints}
    nets = {}
    for name in sorted(names):
        net = board.FindNet(name)
        if net is None:
            net = pcb.NETINFO_ITEM(board, name)
            board.Add(net)
        nets[name] = net
    for ref, footprint in footprints.items():
        comp = components[ref]
        footprint.SetValue(comp.findtext("value"))
        footprint.SetFPIDAsString(comp.findtext("footprint"))
        path = pcb.KIID_PATH()
        for token in comp.findtext("tstamps").split("/"):
            if token:
                path.append(pcb.KIID(token))
        footprint.SetPath(path)
        for pad in footprint.Pads():
            net = pads.get((ref, pad.GetNumber()))
            if net:
                pad.SetNet(nets[net])
            else:
                pad.SetNetCode(0)
    return nets


def prepare(args):
    board = pcb.LoadBoard(str(args.source))
    components, pads = netlist(args.netlist)
    existing = {fp.GetReference(): fp for fp in board.GetFootprints()}
    is_strip = args.region == "strip"
    keep = STRIP_REFS if is_strip else set(components) - STRIP_REFS - {"J28", "J29"}
    footprints = {ref: existing[ref] for ref in keep}
    ref, x = ("J29", 105.725) if is_strip else ("J28", 67.4 if args.redistribute else 68.4)
    footprints[ref] = add_connector(board, args.connector_lib, ref, x, 116.1)
    load_nets(board, footprints, components, pads)
    if not is_strip:
        footprints["J27"].Reference().SetVisible(False)
        if args.redistribute:
            # Place the complete JST solder anchor inside the FR4. Shift
            # the controller socket slightly to make room for the FFC pair.
            footprints["J26"].SetPosition(point(53.8, 115.95))
            footprints["J27"].SetPosition(point(79.05, 114.55))

    remove = [fp for name, fp in existing.items() if name not in keep]
    remove.extend(g for g in board.GetDrawings() if g.GetLayer() == pcb.Edge_Cuts)
    zones = [board.GetArea(i) for i in range(board.GetAreaCount())]
    remove.extend(z for z in zones if is_strip or z.GetBoundingBox().GetRight() > mm(MAIN_EDGE + 0.4))
    tracks = list(board.GetTracks())
    # Keep the verified 5x4 copper. Trim only known open traces if needed
    # in a later DRC-verified step. The new strip routes from clean placement.
    if is_strip:
        remove.extend(tracks)
    else:
        # J28 occupies the former LED18-19 global routing corridor. The
        # untouched local escapes and all other verified 5x4 nets remain.
        remove.extend(t for t in tracks if t.GetNetname() == "/LED_D18" and not t.IsLocked())
        remove.extend(t for t in tracks if type(t).__name__ == "PCB_TRACK"
                      and t.GetNetname() == "/+5V_LED"
                      and abs(t.GetStart().x - mm(65.942)) < mm(0.002)
                      and t.GetStart().y == mm(114.2))
        if args.redistribute:
            existing_removals = {t.m_Uuid.AsString() for t in remove}
            remove.extend(t for t in tracks if t.m_Uuid.AsString() not in existing_removals
                          and (t.GetNetname() not in {"/+5V_LED", "/GND"}
                               or t.GetBoundingBox().GetBottom() > mm(111.5)))
        # Edit the polygon owned by the zone, preserving its fill settings.
        for zone in zones:
            if zone.GetBoundingBox().GetLeft() < mm(MAIN_EDGE):
                outline = zone.Outline().Outline(0)
                for i in range(outline.PointCount()):
                    vertex = outline.CPoint(i)
                    if vertex.x > mm(94.4):
                        outline.SetPoint(i, pcb.VECTOR2I(mm(94.4), vertex.y))
    x0, x1 = (STRIP_EDGE, RIGHT) if is_strip else (LEFT, MAIN_EDGE)
    add_slot_rect(board, x0, x1, TOP, BOTTOM)
    for item in remove:
        board.Remove(item)
    save(args.output, board)
    print(f"{args.region}: {len(footprints)} footprints")


def export_dsn(board_path, dsn_path, region):
    board = pcb.LoadBoard(str(board_path))
    if not pcb.ExportSpecctraDSN(board, str(dsn_path)):
        raise RuntimeError(f"DSN export failed: {board_path}")
    # FreeRouting interprets the exported outline independently of KiCad's
    # copper-edge DRC. Inset the rectangular *router* boundary by 0.17 mm.
    # The physical board and its 0.2 mm DRC rule are used on SES import.
    left, right = (STRIP_EDGE, RIGHT) if region == "strip" else (LEFT, MAIN_EDGE)
    a, b, c, d = (round(n * 1000) for n in (left + .17, TOP + .17, right - .17, BOTTOM - .17))
    data = dsn_path.read_text(encoding="utf-8")
    data, count = re.subn(r"\(boundary\s+\(path pcb 0 [^()]+\)\s*\)",
                          f"(boundary (path pcb 0 {a} {-b} {c} {-b} {c} {-d} {a} {-d} {a} {-b}))",
                          data, count=1)
    if count != 1:
        raise RuntimeError("Rectangular DSN routing boundary not found")
    dsn_path.write_text(data, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region", choices=("main", "strip"))
    parser.add_argument("source", type=Path)
    parser.add_argument("netlist", type=Path)
    parser.add_argument("connector_lib", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--redistribute", action="store_true")
    args = parser.parse_args()
    prepare(args)


if __name__ == "__main__":
    main()
