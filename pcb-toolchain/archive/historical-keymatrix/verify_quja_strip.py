"""Verify copper isolation, real pad continuity, and the cabled configuration."""

import argparse
from collections import defaultdict
from pathlib import Path

import pcbnew as pcb

from build_quja_keymatrix_placement import mm
from build_quja_strip_regions import MAIN_EDGE, STRIP_EDGE, STRIP_REFS


def side(box):
    if box.GetRight() <= mm(MAIN_EDGE):
        return "main"
    if box.GetLeft() >= mm(STRIP_EDGE):
        return "strip"
    return "corridor"


def audit(board, region):
    board.BuildConnectivity()
    conn = board.GetConnectivity()
    problems = []
    pads = {}
    smd_pads = defaultdict(list)
    nets = defaultdict(list)
    sides = defaultdict(set)
    footprints = list(board.GetFootprints())
    for fp in footprints:
        ref = fp.GetReference()
        expected = "strip" if ref in STRIP_REFS or ref == "J29" else "main"
        for pad in fp.Pads():
            if pad.GetAttribute() == pcb.PAD_ATTRIB_NPTH:
                continue
            actual = side(pad.GetBoundingBox())
            if actual != expected:
                problems.append(f"{ref}.{pad.GetNumber()} copper on {actual}, expected {expected}")
            name = pad.GetNetname()
            pad_id = ref, pad.GetNumber()
            pads.setdefault(pad_id, pad)
            if name and not name.startswith("unconnected-"):
                nets[name].append(pad)
                sides[name].add(actual)
                if pad.GetAttribute() == pcb.PAD_ATTRIB_SMD:
                    smd_pads[name].append((ref, pad))
    for item in board.GetTracks():
        name = item.GetNetname()
        actual = side(item.GetBoundingBox())
        if actual == "corridor" or (name in sides and actual not in sides[name]):
            problems.append(f"Track or via {item.m_Uuid.AsString()} on {actual}, net {name}")
        if isinstance(item, pcb.PCB_VIA):
            position = item.GetPosition()
            radius = item.GetDrillValue() / 2
            for ref, pad in smd_pads[name]:
                box = pad.GetBoundingBox()
                dx = max(0, box.GetLeft() - position.x, position.x - box.GetRight())
                dy = max(0, box.GetTop() - position.y, position.y - box.GetBottom())
                if dx * dx + dy * dy < radius * radius:
                    problems.append(f"Via drill intersects solder pad {ref}.{pad.GetNumber()}")
    for zone in board.Zones():
        if zone.GetIsRuleArea():
            continue
        actual = side(zone.GetBoundingBox())
        if actual == "corridor" or actual not in sides[zone.GetNetname()]:
            problems.append(f"Zone {zone.GetNetname()} on {actual}")
        for layer in (pcb.F_Cu, pcb.B_Cu):
            if zone.IsOnLayer(layer):
                if not zone.HasFilledPolysForLayer(layer):
                    problems.append(f"Empty or unfilled zone {zone.GetNetname()}")
                    continue
                polys = zone.GetFilledPolysList(layer)
                for i in range(polys.OutlineCount()):
                    if side(polys.Outline(i).BBox()) != actual:
                        problems.append(f"Filled copper crosses regional bounds on {zone.GetNetname()}")
    for item in board.GetDrawings():
        if item.GetLayer() in {pcb.F_Cu, pcb.B_Cu}:
            if side(item.GetBoundingBox()) == "corridor":
                problems.append(f"Copper drawing in corridor: {item.m_Uuid.AsString()}")

    def id_of(p):
        return p.m_Uuid.AsString()

    disconnected = []
    for name, members in sorted(nets.items()):
        reached = {id_of(p) for p in conn.GetConnectedItems(members[0]) if isinstance(p, pcb.PAD)}
        reached.add(id_of(members[0]))
        for p in members:
            if id_of(p) not in reached:
                disconnected.append((name, p.GetParentFootprint().GetReference(), p.GetNumber()))
        if len(sides[name]) != 1:
            problems.append(f"PCB net {name} extends across domains")
    for name, ref, pin in disconnected:
        problems.append(f"Disconnected pad {ref}.{pin} ({name})")

    if region == "full":
        name_pairs = [
            ("/+5V_LED", "/+5V_STRIP"),
        ] * 3 + [
            None, ("/DOUT20", "/X_LED_IN"),
            ("/DOUT25", "/X_LED_OUT"), ("/GND", "/GND_STRIP"), ("/COL4", "/X_COL4"),
        ] + [(f"/ROW{i}", f"/X_ROW{i}") for i in range(5)] + [("/GND", "/GND_STRIP")]
        for pin, pair in enumerate(name_pairs, 1):
            actual = tuple(pads[ref, str(n)].GetNetname()
                           for ref, n in (("J28", pin), ("J29", 15 - pin)))
            if pair is None and all(not n or n.startswith("unconnected-") for n in actual):
                continue
            if pair != actual:
                problems.append(f"Cable J28.{pin} to J29.{15 - pin}: {actual}, expected {pair}")
    else:
        expected = STRIP_REFS | {"J29"} if region == "strip" else (
            {f"{p}{i}" for i in range(1, 21) for p in ("SW", "D", "C", "LED")} |
            {"J26", "J27", "J28"})
        if {f.GetReference() for f in footprints} != expected:
            problems.append(f"{region}: footprint inventory differs")

    led_indices = list(range(1, 21) if region == "main" else range(21, 26) if region == "strip" else range(1, 26))
    for i in led_indices:
        incoming = {1: "/LED_IN", 21: "/X_LED_IN"}.get(i, f"/LED_D{i-1}")
        outgoing = {20: "/DOUT20", 25: "/X_LED_OUT"}.get(i, f"/LED_D{i}")
        rail, ground = ("/+5V_LED", "/GND") if i <= 20 else ("/+5V_STRIP", "/GND_STRIP")
        for ref, pin, name in [(f"LED{i}", "1", rail), (f"LED{i}", "2", outgoing),
                               (f"LED{i}", "3", ground), (f"LED{i}", "4", incoming),
                               (f"C{i}", "1", rail), (f"C{i}", "2", ground)]:
            if pads[ref, pin].GetNetname() != name:
                problems.append(f"{ref}.{pin}: expected {name}")
    for ref, pin, name in [("J26", "12", "/DOUT20"), ("J26", "13", "/DOUT25")]:
        if region != "strip" and pads[ref, pin].GetNetname() != name:
            problems.append(f"{ref}.{pin}: expected {name}")
    print(f"region={region} physical_net_groups={len(nets)} led_supply_pairs={len(led_indices)}")
    if region == "full":
        print("cable_pairs_checked=14")
    for problem in problems:
        print(problem)
    print(f"status={'FAIL' if problems else 'ok'} disconnected_pads={len(disconnected)}")
    return not problems


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    parser.add_argument("region", choices=("main", "strip", "full"))
    args = parser.parse_args()
    raise SystemExit(0 if audit(pcb.LoadBoard(str(args.board)), args.region) else 1)
