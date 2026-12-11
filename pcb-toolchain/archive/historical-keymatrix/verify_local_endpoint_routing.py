"""Verify local copper connectivity, variants and board-contour containment."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import pcbnew


CU_LAYERS = (pcbnew.F_Cu, pcbnew.B_Cu)


def mm(v: int) -> float:
    return float(pcbnew.ToMM(v))


def cell_number(row: int, col: int) -> int:
    if col == 4:
        return 21 + row
    return row * 4 + col + 1 if row % 2 == 0 else row * 4 + (4 - col)


def led_nets(cell: int) -> tuple[str, str]:
    incoming = "/LED_IN" if cell == 1 else ("/DOUT20" if cell == 21 else f"/LED_D{cell - 1}")
    outgoing = "/DOUT25" if cell == 25 else ("/DOUT20" if cell == 20 else f"/LED_D{cell}")
    return incoming, outgoing


def near(a, b, tol=0.02) -> bool:
    return abs(a[0] - b[0]) <= tol and abs(a[1] - b[1]) <= tol


def point_mm(p) -> tuple[float, float]:
    return (mm(p.x), mm(p.y))


def dist_point_segment(p, a, b) -> float:
    px, py = p
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def layers_for_pad(pad) -> set[int]:
    return {layer for layer in CU_LAYERS if pad.GetLayerSet().Contains(layer)}


def layers_for_item(item) -> set[int]:
    if type(item).__name__ == "PCB_VIA":
        return set(CU_LAYERS)
    return {item.GetLayer()}


def item_points(item) -> list[tuple[float, float]]:
    if type(item).__name__ == "PCB_VIA":
        return [point_mm(item.GetPosition())]
    return [point_mm(item.GetStart()), point_mm(item.GetEnd())]


def item_segment(item):
    if type(item).__name__ == "PCB_TRACK":
        return point_mm(item.GetStart()), point_mm(item.GetEnd())
    return None


def touches(a, b) -> bool:
    if not (layers_for_item(a) & layers_for_item(b)):
        return False
    seg_a, seg_b = item_segment(a), item_segment(b)
    points_a, points_b = item_points(a), item_points(b)
    if any(near(pa, pb) for pa in points_a for pb in points_b):
        return True
    if seg_a and any(dist_point_segment(pb, *seg_a) <= 0.02 for pb in points_b):
        return True
    if seg_b and any(dist_point_segment(pa, *seg_b) <= 0.02 for pa in points_a):
        return True
    return False


def pad_touches(pad, item) -> bool:
    if not (layers_for_pad(pad) & layers_for_item(item)):
        return False
    p = point_mm(pad.GetPosition())
    seg = item_segment(item)
    return any(near(p, q) for q in item_points(item)) or (seg is not None and dist_point_segment(p, *seg) <= 0.12)


def connected_component(start: tuple[str, object], items, pads):
    nodes = [start] + [("item", item) for item in items] + [("pad", pad) for pad in pads]
    seen = {0}
    changed = True
    while changed:
        changed = False
        for i in range(len(nodes)):
            if i not in seen:
                continue
            for j in range(len(nodes)):
                if j in seen:
                    continue
                left, right = nodes[i], nodes[j]
                hit = False
                if left[0] == "pad" and right[0] == "item":
                    hit = pad_touches(left[1], right[1])
                elif left[0] == "item" and right[0] == "pad":
                    hit = pad_touches(right[1], left[1])
                elif left[0] == "item" and right[0] == "item":
                    hit = touches(left[1], right[1])
                if hit:
                    seen.add(j)
                    changed = True
    return [nodes[i] for i in seen]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.board))
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    base = {x["pad"]: x for x in manifest["handoff_points"]}
    all_items = [x for x in board.GetTracks() if type(x).__name__ in {"PCB_TRACK", "PCB_VIA"}]
    fps = {fp.GetReference(): fp for fp in board.GetFootprints()}
    failures = []
    checks = []
    external_checks = 0
    external_failures = []
    local_items_count = 0
    for row in range(5):
        for col in range(5):
            cell = cell_number(row, col)
            din, dout = led_nets(cell)
            ox, oy = 20.0 + col * 19.05, 20.0 + row * 19.05
            x_min, x_max = ox - (2.0 if cell == 20 else 0.05), ox + 19.1
            y_min, y_max = oy - 0.05, oy + 19.1
            local_items = []
            for item in all_items:
                pts = item_points(item)
                if any(x_min <= p[0] <= x_max and y_min <= p[1] <= y_max for p in pts):
                    local_items.append(item)
            local_items_count += len(local_items)
            target_points = {
                "1": (f"/ROW{row}", base["1"]["endpoint_mm"]),
                "2": (f"/COL{col}", base["2"]["endpoint_mm"]),
                "3": ("/+5V_LED", base["3"]["endpoint_mm"]),
                "4": ("/GND", base["4"]["endpoint_mm"]),
                "5": (din, base["5"]["endpoint_mm"]),
                "6": (dout, base["6"]["endpoint_mm"]),
            }
            if cell == 18:
                target_points["5"] = (din, [14.0, 16.3])
                target_points["6"] = (dout, [8.0, 17.1807])
            if cell == 20:
                target_points["1"] = (f"/ROW{row}", [-1.65, 15.5])
            local_pad_refs = {f"SW{cell}", f"D{cell}", f"LED{cell}", f"C{cell}"}
            local_pads = [pad for ref in local_pad_refs for pad in fps[ref].Pads()]
            endpoint_components = {}
            for pad, (net, rel) in target_points.items():
                absolute = (ox + rel[0], oy + rel[1])
                candidates = [item for item in local_items if item.GetNetname() == net and any(near(p, absolute) for p in item_points(item))]
                if not candidates:
                    failures.append(f"cell{cell}:pad{pad}:missing_endpoint")
                    continue
                start = ("item", candidates[0])
                relevant = [item for item in local_items if item.GetNetname() == net]
                relevant_pads = [p for p in local_pads if p.GetNetname() == net]
                component = connected_component(start, relevant, relevant_pads)
                endpoint_components[pad] = component
                expected_refs = {
                    "1": {f"SW{cell}"}, "2": {f"D{cell}"},
                    "3": {f"LED{cell}", f"C{cell}"}, "4": {f"LED{cell}", f"C{cell}"},
                    "5": {f"LED{cell}"}, "6": {f"LED{cell}"},
                }[pad]
                connected_refs = {getattr(node[1], "GetParentFootprint", lambda: None)().GetReference()
                                  for node in component if node[0] == "pad" and getattr(node[1], "GetParentFootprint", lambda: None)() is not None}
                if not expected_refs.issubset(connected_refs):
                    failures.append(f"cell{cell}:pad{pad}:not_connected_to_{sorted(expected_refs)}")
                checks.append(f"cell{cell}:pad{pad}:{net}:ok")
            swd = f"/SW_D{cell}"
            sw_pads = [p for p in fps[f"SW{cell}"].Pads() if p.GetNetname() == swd]
            diode_pads = [p for p in fps[f"D{cell}"].Pads() if p.GetNetname() == swd]
            sw_items = [item for item in local_items if item.GetNetname() == swd]
            if not sw_pads or not diode_pads or not sw_items:
                failures.append(f"cell{cell}:SW_D_missing")
            else:
                comps = [connected_component(("pad", p), sw_items, sw_pads + diode_pads)
                         for p in sw_pads]
                diode_positions = {point_mm(p.GetPosition()) for p in diode_pads}
                if not any(any(kind == "pad" and point_mm(node.GetPosition()) in diode_positions
                               for kind, node in comp) for comp in comps):
                    failures.append(f"cell{cell}:SW_D_switch_diode_disconnected")
            if col == 4:
                # The five real edge-pad groups must still be physically
                # connected to their local copper, independent of global net
                # names.  This is intentionally a separate check.
                jref = f"J{row + 1}"
                jfp = fps[jref]
                for pad in [p for p in jfp.Pads() if p.GetNumber() in {"1", "2", "3", "4", "5", "6"}]:
                    external_checks += 1
                    relevant = [item for item in local_items if item.GetNetname() == pad.GetNetname()]
                    local_pad_set = local_pads + [pad]
                    component = connected_component(("pad", pad), relevant, local_pad_set)
                    connected_refs = set()
                    for kind, node in component:
                        if kind != "pad":
                            continue
                        for ref in local_pad_refs | {jref}:
                            if any(node.GetNetname() == other.GetNetname() and
                                   point_mm(node.GetPosition()) == point_mm(other.GetPosition())
                                   for other in fps[ref].Pads()):
                                connected_refs.add(ref)
                    expected_refs = {
                        "1": {f"SW{cell}"}, "2": {f"D{cell}"},
                        "3": {f"LED{cell}", f"C{cell}"}, "4": {f"LED{cell}", f"C{cell}"},
                        "5": {f"LED{cell}"}, "6": {f"LED{cell}"},
                    }[pad.GetNumber()]
                    if not expected_refs.issubset(connected_refs):
                        external_failures.append(f"{jref}:pad{pad.GetNumber()}:{pad.GetNetname()}")
    outlines = pcbnew.SHAPE_POLY_SET()
    board.GetBoardPolygonOutlines(outlines, True)
    outside = []
    for item in all_items:
        if not item.IsLocked():
            continue
        for p in item_points(item):
            if not outlines.PointInside(pcbnew.VECTOR2I(pcbnew.FromMM(p[0]), pcbnew.FromMM(p[1]))):
                outside.append(f"{item.GetNetname()}@{p}")
    p_refs = [fp.GetReference() for fp in board.GetFootprints() if fp.GetReference().startswith("P")]
    failures.extend(f"outside_contour:{x}" for x in outside)
    failures.extend(f"unexpected_p_footprint:{x}" for x in p_refs)
    failures.extend(f"external_pad_unconnected:{x}" for x in external_failures)
    status = "ok" if not failures else "fail"
    lines = ["# Local endpoint connectivity verification", "", f"status={status}", f"cells=25", f"handoff_checks={len(checks)}", f"external_pad_checks={external_checks}", f"external_pad_failures={len(external_failures)}", f"local_items_seen={local_items_count}", f"sw_d_checks=25", f"p_footprints={len(p_refs)}", f"outside_contour={len(outside)}", ""]
    if failures:
        lines += ["## Failures", *[f"- {x}" for x in failures]]
    else:
        lines += ["All 150 handoff points reach their intended local pads.", "All 30 optional-cell contact pads reach local copper.", "All 25 SW_D switch-diode connections are connected.", "All LED +5V/GND paths reach both LED and C pads.", "All locked local copper points lie inside the actual board outline."]
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"local_endpoint_connectivity={status} handoff_checks={len(checks)} failures={len(failures)} outside_contour={len(outside)} p_footprints={len(p_refs)}")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
