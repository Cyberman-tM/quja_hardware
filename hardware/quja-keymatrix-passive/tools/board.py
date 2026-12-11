"""Prepare independent routing boards and combine them with copper-free tabs."""

import argparse
import re
from pathlib import Path
from xml.etree import ElementTree as ET

import pcbnew as pcb

from schematic import connector_id


LEFT, TOP, RIGHT, BOTTOM = 20.0, 20.0, 115.25, 118.95
MAIN_EDGE, STRIP_EDGE = 94.7, 96.3
TAB_CENTRES = (22.8, 59.5, 116.15)
SOCKETS = {"J1": (10, 53.8), "J2": (6, 67.4), "J3": (6, 105.725)}


def point(x, y):
    return pcb.VECTOR2I(pcb.FromMM(x), pcb.FromMM(y))


def shape(owner, kind, layer, start, end, width=.05):
    item = pcb.PCB_SHAPE(owner)
    item.SetShape(kind)
    item.SetStart(point(*start))
    item.SetEnd(point(*end))
    item.SetLayer(layer)
    item.SetWidth(pcb.FromMM(width))
    owner.Add(item)


def edge(board, start, end):
    shape(board, pcb.SHAPE_T_SEGMENT, pcb.Edge_Cuts, start, end)


def rect(board, x0, y0, x1, y1):
    vertices = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for start, end in zip(vertices, vertices[1:] + vertices[:1]):
        edge(board, start, end)


def contour(board, region):
    if region == "full":
        rect(board, LEFT, TOP, RIGHT, BOTTOM)
        rect(board, MAIN_EDGE, 25.6, STRIP_EDGE, 56.65)
        rect(board, MAIN_EDGE, 62.35, STRIP_EDGE, 113.35)
        pattern = pcb.FOOTPRINT(board)
        pattern.SetReference("H1")
        pattern.SetValue("30 non-plated mouse bites")
        pattern.SetAttributes(pcb.FP_BOARD_ONLY | pcb.FP_EXCLUDE_FROM_POS_FILES
                              | pcb.FP_EXCLUDE_FROM_BOM)
        pattern.Reference().SetVisible(False)
        pattern.Value().SetVisible(False)
        board.Add(pattern)
        for x in (MAIN_EDGE, STRIP_EDGE):
            for cy in TAB_CENTRES:
                for index in range(-2, 3):
                    pad = pcb.PAD(pattern)
                    pad.SetAttribute(pcb.PAD_ATTRIB_NPTH)
                    pad.SetShape(pcb.PAD_SHAPE_CIRCLE)
                    pad.SetSize(point(.6, .6))
                    pad.SetDrillSize(point(.6, .6))
                    pad.SetLayerSet(pad.UnplatedHoleMask())
                    pad.SetPosition(point(x, cy + index * .95))
                    pattern.Add(pad)
        return
    a, b = (LEFT, MAIN_EDGE) if region == "main" else (STRIP_EDGE, RIGHT)
    cut, plain, side = (b, a, -1) if region == "main" else (a, b, 1)
    if region == "route-main" or region == "route-strip":
        rect(board, LEFT if region.endswith("main") else STRIP_EDGE, TOP,
             MAIN_EDGE if region.endswith("main") else RIGHT, BOTTOM)
        return
    for y in (TOP, BOTTOM):
        edge(board, (a, y), (b, y))
    edge(board, (plain, TOP), (plain, BOTTOM))
    prev = TOP
    for cy in TAB_CENTRES:
        for index in range(-2, 3):
            y = cy + index * .95
            edge(board, (cut, prev), (cut, y - .30))
            arc = pcb.PCB_SHAPE(board)
            arc.SetShape(pcb.SHAPE_T_ARC)
            arc.SetArcGeometry(point(cut, y - .30), point(cut + side * .30, y),
                               point(cut, y + .30))
            arc.SetLayer(pcb.Edge_Cuts)
            arc.SetWidth(pcb.FromMM(.05))
            board.Add(arc)
            prev = y + .30
    edge(board, (cut, prev), (cut, BOTTOM))


def footprint_file(library_path, count):
    fp = pcb.FOOTPRINT(None)
    library_id = connector_id(count)
    fp.SetFPIDAsString(library_id)
    fp.SetReference("J")
    fp.SetValue(library_id.split(":")[1])
    fp.SetAttributes(pcb.FP_SMD)
    fp.SetLibDescription("XUNPU FPC-05F-NPH20, horizontal bottom contact ZIF")
    fp.Reference().SetVisible(False)
    fp.Value().SetVisible(False)
    layers = pcb.LSET()
    for layer in (pcb.F_Cu, pcb.F_Paste, pcb.F_Mask):
        layers.AddLayer(layer)
    half_row = (count - 1) * .25
    locations = [(str(i + 1), -half_row + i * .5, -2.80, .30, 1.25)
                 for i in range(count)]
    locations += [("MP", sign * (half_row + 1.69), -.225, 2.00, 2.50)
                  for sign in (-1, 1)]
    for number, x, y, w, h in locations:
        pad = pcb.PAD(fp)
        pad.SetNumber(number)
        pad.SetAttribute(pcb.PAD_ATTRIB_SMD)
        pad.SetShape(pcb.PAD_SHAPE_RECT)
        pad.SetSize(point(w, h))
        pad.SetPosition(point(x, y))
        pad.SetLayerSet(layers)
        fp.Add(pad)
    for layer, extra_x, half_y in ((pcb.F_Fab, 2.45, 2.56), (pcb.F_CrtYd, 2.94, 3.70)):
        x = half_row + extra_x
        upper = 2.56 if layer == pcb.F_Fab else 2.82
        shape(fp, pcb.SHAPE_T_RECT, layer, (-x, -half_y), (x, upper))
    shape(fp, pcb.SHAPE_T_SEGMENT, pcb.F_Fab, (-half_row, -3.49), (-half_row, -3.85), .12)
    library_path.mkdir(parents=True, exist_ok=True)
    pcb.PCB_IO_KICAD_SEXPR().FootprintSave(str(library_path), fp)


def netlist(path):
    tree = ET.parse(path)
    parts = {node.get("ref"): node for node in tree.findall("./components/comp")}
    pads = {(node.get("ref"), node.get("pin")): net.get("name")
            for net in tree.findall("./nets/net") for node in net.findall("node")}
    return parts, pads


def net(board, name):
    item = board.FindNet(name)
    if item is None:
        item = pcb.NETINFO_ITEM(board, name)
        board.Add(item)
    return item


def load_components(board, footprints, parts, pads):
    for ref, footprint in footprints.items():
        component = parts[ref]
        footprint.SetValue(component.findtext("value"))
        footprint.SetFPIDAsString(component.findtext("footprint"))
        path = pcb.KIID_PATH()
        for guid in component.findtext("tstamps").split("/"):
            if guid:
                path.append(pcb.KIID(guid))
        footprint.SetPath(path)
        for pad in footprint.Pads():
            name = pads.get((ref, pad.GetNumber()))
            if name:
                pad.SetNet(net(board, name))
            else:
                pad.SetNetCode(0)


def x_region(box):
    if box.GetRight() <= pcb.FromMM(MAIN_EDGE):
        return "main"
    if box.GetLeft() >= pcb.FromMM(STRIP_EDGE):
        return "strip"
    return "corridor"


def build(source, xml, library_path, output, region):
    board = pcb.LoadBoard(str(source))
    parts, pads = netlist(xml)
    keep = {f.GetReference(): f for f in board.GetFootprints()
            if f.GetReference() in parts and f.GetReference() not in SOCKETS}
    old = [f for f in board.GetFootprints() if f.GetReference() not in keep]
    wanted_local = set(pads.values())
    old.extend(t for t in board.GetTracks()
               if not t.GetNetname().startswith("/SW_D") or t.GetNetname() not in wanted_local)
    old.extend(board.Zones())
    old.extend(x for x in board.GetDrawings() if x.GetLayer() == pcb.Edge_Cuts)
    for ref, (count, x) in SOCKETS.items():
        if ref not in parts:
            continue
        fp = pcb.FootprintLoad(str(library_path), connector_id(count).split(":")[1])
        board.Add(fp)
        fp.SetReference(ref)
        fp.SetLayerAndFlip(pcb.B_Cu)
        fp.SetOrientationDegrees(180)
        fp.SetPosition(point(x, 116.45))
        fp.Reference().SetVisible(False)
        keep[ref] = fp
    for track in board.GetTracks():
        if track.GetNetname().startswith("/SW_D"):
            track.SetLocked(True)
    load_components(board, keep, parts, pads)
    contour(board, "full" if region == "full" else f"route-{region}")
    for item in old:
        board.Remove(item)
    if not pcb.SaveBoard(str(output), board):
        raise RuntimeError(f"Cannot save {output}")


def export(source, region):
    board = pcb.LoadBoard(str(source))
    dest = source.with_suffix(".dsn")
    if not pcb.ExportSpecctraDSN(board, str(dest)):
        raise RuntimeError(f"DSN export failed: {dest}")
    text = dest.read_text(encoding="utf-8")
    x0, x1 = (LEFT, MAIN_EDGE) if region == "main" else (STRIP_EDGE, RIGHT)
    a, b, c, d = (round(m * 1000) for m in (x0 + .22, TOP + .22, x1 - .22, BOTTOM - .22))
    boundary = f"(boundary (path pcb 0 {a} {-b} {c} {-b} {c} {-d} {a} {-d} {a} {-b}))"
    text, changed = re.subn(r"\(boundary\s+\(path pcb 0 [^()]+\)\s*\)", boundary, text, count=1)
    if changed != 1:
        raise ValueError(f"No rectangular routing boundary: {dest}")
    barriers = []
    for footprint in board.GetFootprints():
        for pad in footprint.Pads():
            if pad.GetAttribute() == pcb.PAD_ATTRIB_SMD and pad.IsOnLayer(pcb.B_Paste):
                box = pad.GetBoundingBox()
                x1, y1, x2, y2 = (round(v / 1000) for v in
                                  (box.GetLeft(), box.GetTop(), box.GetRight(), box.GetBottom()))
                barriers.append(f'    (via_keepout "" (rect signal {x1} {-y2} {x2} {-y1}))')
    rules = "    (control (via_at_smd off))\n" + "\n".join(barriers) + "\n"
    if "    (via " not in text:
        raise ValueError(f"Missing via definitions: {dest}")
    dest.write_text(text.replace("    (via ", rules + "    (via ", 1), encoding="utf-8")


def import_routes(source, ses, output):
    board = pcb.LoadBoard(str(source))
    if not pcb.ImportSpecctraSES(board, str(ses)):
        raise RuntimeError(f"SES import failed: {ses}")
    if not pcb.SaveBoard(str(output), board):
        raise RuntimeError(f"Cannot save {output}")


def merge(source, main, strip, output):
    board = pcb.LoadBoard(str(source))
    for region, path in (("main", main), ("strip", strip)):
        other = pcb.LoadBoard(str(path))
        for item in other.GetTracks():
            name = item.GetNetname()
            if name.startswith("/SW_D"):
                continue
            if x_region(item.GetBoundingBox()) != region or board.FindNet(name) is None:
                raise ValueError(f"Unexpected copper on {name} outside {region}: {item.GetPosition()}")
            clone = item.Duplicate()
            board.Add(clone)
            clone.SetNet(board.FindNet(name))
    if not pcb.SaveBoard(str(output), board):
        raise RuntimeError(f"Cannot save {output}")


def detach(source, output, region):
    board = pcb.LoadBoard(str(source))
    removed = [f for f in board.GetFootprints() if f.GetReference() == "H1"]
    # Infer the region from the component anchor. The independent connectivity
    # audit checks that all copper, including pad bounds, stays in that region.
    removed.extend(f for f in board.GetFootprints() if f.GetReference() != "H1"
                   and ("main" if f.GetPosition().x < pcb.FromMM(MAIN_EDGE) else "strip") != region)
    removed.extend(t for t in board.GetTracks() if x_region(t.GetBoundingBox()) != region)
    removed.extend(d for d in board.GetDrawings() if d.GetLayer() == pcb.Edge_Cuts)
    contour(board, region)
    for item in removed:
        board.Remove(item)
    if not pcb.SaveBoard(str(output), board):
        raise RuntimeError(f"Cannot save {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command, implementation, names in (
        ("build", build, "source xml library_path output region"),
        ("export", export, "source region"),
        ("import", import_routes, "source ses output"),
        ("merge", merge, "source main strip output"),
        ("detach", detach, "source output region"),
    ):
        sub = commands.add_parser(command)
        for name in names.split():
            sub.add_argument(name, type=str if name == "region" else Path)
        sub.set_defaults(run=implementation)
    library = commands.add_parser("library")
    library.add_argument("directory", type=Path)
    args = vars(parser.parse_args())
    command = args.pop("command")
    if command == "library":
        for count in (6, 10):
            footprint_file(args["directory"], count)
    else:
        args.pop("run")(**args)
