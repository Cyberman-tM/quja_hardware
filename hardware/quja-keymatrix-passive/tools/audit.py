"""Verify physical copper, schematic parity, panel geometry and matrix operation."""

import argparse
from collections import defaultdict
from pathlib import Path

import pcbnew as pcb

from board import BOTTOM, LEFT, MAIN_EDGE, RIGHT, SOCKETS, STRIP_EDGE, TAB_CENTRES, TOP, netlist, x_region
from schematic import ROOT, cell_number, uid


def require(condition, details):
    if not condition:
        raise ValueError(details)


def identifier(item):
    return item.m_Uuid.AsString()


def footprint_region(ref):
    if ref in SOCKETS:
        return "strip" if ref == "J3" else "main"
    return "strip" if int(ref.removeprefix("SW").removeprefix("D")) > 20 else "main"


def check_outline(board, region):
    edge = [d for d in board.GetDrawings() if d.GetLayer() == pcb.Edge_Cuts]
    segments = [d for d in edge if d.GetShape() == pcb.SHAPE_T_SEGMENT]
    arcs = [d for d in edge if d.GetShape() == pcb.SHAPE_T_ARC]
    p = lambda v: (round(pcb.ToMM(v.x), 5), round(pcb.ToMM(v.y), 5))
    lines = {frozenset((p(d.GetStart()), p(d.GetEnd()))) for d in segments}
    heights = [(25.60, 56.65), (62.35, 113.35)]
    if region == "full":
        rectangles = [(LEFT, TOP, RIGHT, BOTTOM)]
        rectangles += [(MAIN_EDGE, y0, STRIP_EDGE, y1) for y0, y1 in heights]
        expected = set()
        for x0, y0, x1, y1 in rectangles:
            corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            expected.update(frozenset((a, b)) for a, b in zip(corners, corners[1:] + corners[:1]))
        require(lines == expected and len(edge) == 12, "Unexpected panel contour")
        return
    require(len(arcs) == 15 and len(segments) == 19 and len(edge) == 34, "Broken detached outline")
    cut, plain, side = (MAIN_EDGE, LEFT, -1) if region == "main" else (STRIP_EDGE, RIGHT, 1)
    ends = set()
    for arc in arcs:
        centre = p(arc.GetCenter())
        middle = p(arc.GetArcMid())
        require(centre[0] == cut and middle[0] == round(cut + side * .3, 5),
                f"Bad detachment scallop {centre}, {middle}")
        ends.add(centre)
    require(ends == {(cut, round(cy + i * .95, 5))
                     for cy in TAB_CENTRES for i in range(-2, 3)}, "Incorrect scallop coordinates")
    require(frozenset(((plain, TOP), (plain, BOTTOM))) in lines, "Missing outside edge")


def audit(board, xml, region):
    parts, pin_nets = netlist(xml)
    footprints = {fp.GetReference(): fp for fp in board.GetFootprints()}
    expected = set(parts) | ({"H1"} if region == "full" else set())
    require(set(footprints) == expected, "Footprint inventory differs from schematic")
    require(board.GetCopperLayerCount() == 2, "Expected two copper layers")
    require(not list(board.Zones()), "Unexpected zones")
    require(not any(d.GetLayer() in {pcb.F_Cu, pcb.B_Cu} for d in board.GetDrawings()),
            "Unexpected board-level copper graphics")
    check_outline(board, region)

    holes = footprints.pop("H1", None)
    if holes:
        attrs = pcb.FP_BOARD_ONLY | pcb.FP_EXCLUDE_FROM_POS_FILES | pcb.FP_EXCLUDE_FROM_BOM
        require(holes.GetAttributes() & attrs == attrs, "H1 must remain unpopulated")
        actual = set()
        for pad in holes.Pads():
            require(pad.GetAttribute() == pcb.PAD_ATTRIB_NPTH and not pad.GetNetname()
                    and pcb.ToMM(pad.GetDrillSize().x) == .6 and pad.GetSize() == pad.GetDrillSize(),
                    "H1 must contain only Ø0.60 mm copper-free holes")
            pos = pad.GetPosition()
            actual.add((round(pcb.ToMM(pos.x), 5), round(pcb.ToMM(pos.y), 5)))
        require(len(list(holes.Pads())) == 30
                and actual == {(x, round(cy + i * .95, 5)) for x in (MAIN_EDGE, STRIP_EDGE)
                               for cy in TAB_CENTRES for i in range(-2, 3)}, "Perforation geometry")

    groups, tracks = defaultdict(list), defaultdict(list)
    pad_nets, net_regions = {}, {}
    solder_pads = []
    corridor_gaps = []
    for ref, footprint in footprints.items():
        component = parts[ref]
        require(footprint.GetValue() == component.findtext("value"), f"{ref}: inconsistent value")
        fp_id = footprint.GetFPID()
        lib_name = f"{fp_id.GetLibNickname().wx_str()}:{fp_id.GetLibItemName().wx_str()}"
        require(lib_name == component.findtext("footprint"), f"{ref}: inconsistent library")
        require(footprint.GetPath().AsString().lstrip("/") == component.findtext("tstamps") == uid(ref),
                f"{ref}: mismatched schematic link")
        require(footprint.GetLayer() == pcb.B_Cu, f"{ref}: assembly is bottom only")
        require(not any(g.GetLayer() in {pcb.F_Cu, pcb.B_Cu} for g in footprint.GraphicalItems()),
                f"{ref}: unexpected copper graphics")
        for pad in footprint.Pads():
            if pad.GetAttribute() == pcb.PAD_ATTRIB_NPTH:
                require(not pad.GetNetname() and pad.GetSize() == pad.GetDrillSize(),
                        f"{ref}: copper on unplated hole")
                continue
            actual = x_region(pad.GetBoundingBox())
            require(actual == footprint_region(ref), f"Pad of {ref} leaves its module")
            corridor_gaps.append(corridor_gap(pad.GetBoundingBox(), actual))
            pin = (ref, pad.GetNumber())
            name = pad.GetNetname()
            require(name == pin_nets.get(pin, ""), f"Pad {pin} connected to {name}, wrong net")
            if pad.IsOnLayer(pcb.B_Paste):
                solder_pads.append(pad.GetBoundingBox())
            require(not pad.IsOnLayer(pcb.F_Paste), f"Unexpected front paste on {pin}")
            if name:
                pad_nets[pin] = name
                groups[name].append(pad)
                previous = net_regions.setdefault(name, actual)
                require(previous == actual, f"{name} appears on both modules")
    require(pad_nets == pin_nets, "PCB and schematic have different pin coverage")
    for track in board.GetTracks():
        name = track.GetNetname()
        require(name in net_regions and x_region(track.GetBoundingBox()) == net_regions[name],
                f"Copper object leaves its module {name} {identifier(track)}")
        corridor_gaps.append(corridor_gap(track.GetBoundingBox(), net_regions[name]))
        tracks[name].append(track)
        if isinstance(track, pcb.PCB_VIA):
            pos = track.GetPosition()
            radius = track.GetDrillValue() / 2
            for box in solder_pads:
                dx = max(0, box.GetLeft() - pos.x, pos.x - box.GetRight())
                dy = max(0, box.GetTop() - pos.y, pos.y - box.GetBottom())
                require(dx * dx + dy * dy >= radius * radius, "Open via in paste pad")
        if name.startswith("/SW_D"):
            require(track.IsLocked(), f"Local segment or via on {name} is unlocked")

    board.BuildConnectivity()
    connectivity = board.GetConnectivity()
    for name, members in groups.items():
        reached = {identifier(item) for item in connectivity.GetConnectedItems(members[0])}
        reached.add(identifier(members[0]))
        missing = [identifier(item) for item in members + tracks[name] if identifier(item) not in reached]
        require(not missing, f"{name}: isolated copper or pad {missing}")

    cable = {}
    if region == "full":
        for pin in range(1, 7):
            main, strip = pad_nets["J2", str(pin)], pad_nets["J3", str(7 - pin)]
            require(strip == "/X_" + main[1:], f"Wrong crossover on cable conductor {pin}")
            cable[strip] = main
    counted = set()
    for row in range(5):
        columns = {"full": range(5), "main": range(4), "strip": (4,)}[region]
        for col in columns:
            index = cell_number(row, col)
            switch, diode = f"SW{index}", f"D{index}"
            centre = footprints[switch].GetPosition()
            require(abs(pcb.ToMM(centre.x) - (LEFT + (col + .5) * 19.05)) < 1e-6
                    and abs(pcb.ToMM(centre.y) - (TOP + (row + .5) * 19.05)) < 1e-6,
                    f"{switch}: departure from the 19.05 mm pitch")
            row_net = pad_nets[switch, "1"]
            col_net = pad_nets[diode, "1"]
            pair = (row_net, col_net)
            if region == "strip":
                expected_pair = (pad_nets["J3", str(6 - row)], pad_nets["J3", "1"])
            else:
                pair = tuple(cable.get(name, name) for name in pair)
                expected_pair = (pad_nets["J1", str(row + 1)], pad_nets["J1", str(col + 6)])
            require(pair == expected_pair and pair not in counted, f"Wrong scanned key {index}")
            require(pad_nets[switch, "2"] == pad_nets[diode, "2"] == f"/SW_D{index}",
                    f"Wrong switch-to-anode net at key {index}")
            counted.add(pair)
    print(f"region={region} physical_net_groups={len(groups)} keys={len(counted)} fp_parity=ok")
    print(f"reference_count={len(footprints)} pin_assignments={len(pad_nets)} root_uuid={ROOT}")
    print(f"copper_layers=2 zones=0 copper_crossings=0 cable_links={len(cable)} "
          f"nearest_copper_to_corridor_mm={min(corridor_gaps):.4f}")
    print(f"tracks_and_vias={sum(map(len, tracks.values()))} back_paste_pads={len(solder_pads)}")
    print("isolated_copper=0 via_in_paste=0 contour=ok status=ok")


def corridor_gap(box, region):
    if region == "main":
        return MAIN_EDGE - pcb.ToMM(box.GetRight())
    return pcb.ToMM(box.GetLeft()) - STRIP_EDGE


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    parser.add_argument("xml", type=Path)
    parser.add_argument("region", choices=("full", "main", "strip"))
    args = parser.parse_args()
    audit(pcb.LoadBoard(str(args.board)), args.xml, args.region)
