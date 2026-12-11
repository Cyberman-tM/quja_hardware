"""Fit the public EasyEDA 2D footprints to Passive A1 without editing production files."""

import argparse
import csv
import json
import math
import re
import statistics
from collections import defaultdict
from pathlib import Path

import pcbnew as pcb


UNIT = 0.254
SWITCH = "C41430893"
DIODE = "C81598"
CONNECTORS = {"C2856796": 6, "C2856798": 10}


def points(board, footprint):
    paste = defaultdict(list)
    holes = []
    for pad in footprint.Pads():
        point = tuple(pcb.ToMM(pad.GetPosition()))
        if pad.IsOnLayer(pcb.B_Paste):
            paste[pad.GetNumber()].append(point)
        if pad.GetAttribute() == pcb.PAD_ATTRIB_PTH and pad.GetDrillSize().x:
            holes.append(point)
    if footprint.GetLayer() != pcb.B_Cu or board.GetCopperLayerCount() != 2:
        raise ValueError(f"{footprint.GetReference()}: unexpected board side or layer count")
    return paste, holes


def library_points(cache, part):
    source = json.loads((cache / f"{part}.json").read_text(encoding="utf-8-sig"))
    package = source["result"]["packageDetail"]
    data = package["dataStr"]
    head = data["head"]
    anchor = head["x"], head["y"]

    def relative(x, y):
        return (float(x) - anchor[0]) * UNIT, (float(y) - anchor[1]) * UNIT

    pad_positions = defaultdict(list)
    holes = []
    model = None
    for shape in data["shape"]:
        fields = shape.split("~")
        if fields[0] == "PAD":
            label = fields[8]
            if part in CONNECTORS and int(label) > CONNECTORS[part]:
                label = "MP"
            pad_positions[label].append(relative(*fields[2:4]))
        elif fields[0] == "HOLE":
            holes.append(relative(*fields[1:3]))
        elif fields[0] == "SVGNODE":
            attributes = json.loads(shape.split("~", 1)[1])["attrs"]
            model = relative(*attributes["c_origin"].split(","))
    return package["uuid"], pad_positions, holes, model


def fit(design, vendor, angle):
    # Bottom, viewed through the top of the board. Apply the rotation to
    # the public library shape reflected in X. Compare labelled pad centres.
    direction = 1 if angle == 0 else -1
    differences = []
    for label, coords in design.items():
        transformed = sorted((-direction * x, direction * y) for x, y in vendor[label])
        differences.extend((x - u, y - v)
                           for (x, y), (u, v) in zip(sorted(coords), transformed, strict=True))
    origin = tuple(statistics.fmean(axis) for axis in zip(*differences))
    error = max(math.dist(origin, delta) for delta in differences)
    return origin, error


def csv_data(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def audit(project, cache, out):
    fab = project / "fabrication"
    board_path = project / "quja-keymatrix-passive.kicad_pcb"
    board = pcb.LoadBoard(str(board_path))
    if tuple(board.GetDesignSettings().GetAuxOrigin()) != (0, 0):
        raise ValueError("Expected the common absolute Gerber and placement origin")
    footprints = {fp.GetReference(): fp for fp in board.GetFootprints()}
    bom = {ref: row["LCSC Part #"] for row in csv_data(fab / "BOM-JLCPCB.csv")
           for ref in row["Designator"].split(",")}
    native = {row["Ref"]: row for row in csv_data(fab / "positions-bottom-kicad.csv")}
    rows = csv_data(fab / "CPL-JLCPCB.csv")
    expected = ({f"SW{i}": SWITCH for i in range(1, 26)}
                | {f"D{i}": DIODE for i in range(1, 26)}
                | {"J1": "C2856798", "J2": "C2856796", "J3": "C2856796"})
    if (bom != expected or set(native) != set(bom)
            or {row["Designator"] for row in rows} != set(bom) or len(rows) != len(bom)):
        raise ValueError("Unexpected BOM or placement inventory")

    paste = (fab / "gerber/quja-keymatrix-passive-B_Paste.gbp").read_text()
    flashes = {(int(x), -int(y)) for x, y in re.findall(r"^X(-?\d+)Y(-?\d+)D03\*$", paste, re.M)}
    via_and_hole_file = (fab / "drill/quja-keymatrix-passive-PTH.drl").read_text()
    drilled = {(float(x), -float(y)) for x, y in
               re.findall(r"^X(-?[\d.]+)Y(-?[\d.]+)$", via_and_hole_file, re.M)}
    library = {part: library_points(cache, part) for part in set(bom.values())}
    print("ref,part,pcb_x,pcb_y,original_rot,dx_cpl,dy_cpl,public_lib_rot,max_pad_error_mm")
    paste_count = holes_count = 0
    for row in rows:
        ref = row["Designator"]
        part = bom[ref]
        footprint = footprints[ref]
        position = tuple(pcb.ToMM(footprint.GetPosition()))
        if ((float(row["Mid X"]), float(row["Mid Y"])) != (position[0], -position[1])
                or float(row["Rotation"]) != footprint.GetOrientationDegrees()
                or row["Layer"] != "Bottom"
                or [row["Mid X"], row["Mid Y"], row["Rotation"]] !=
                   [native[ref][key] for key in ("PosX", "PosY", "Rot")]):
            raise ValueError(f"{ref}: CPL differs from KiCad's origin/rotation")
        design, pcb_holes = points(board, footprint)
        for coordinate_list in design.values():
            for x, y in coordinate_list:
                if (round(x * 1_000_000), round(y * 1_000_000)) not in flashes:
                    raise ValueError(f"{ref}: pad centre absent from paste Gerber")
                paste_count += 1
        _, vendor, vendor_holes, _ = library[part]
        angle, coords, error = min(((angle, *fit(design, vendor, angle)) for angle in (0, 180)),
                                   key=lambda result: result[2])
        dx, dy = coords[0] - position[0], position[1] - coords[1]
        if part == SWITCH:
            if angle != 180 or error > 0.001 or abs(dx + .635) > .001 or abs(dy - 3.81) > .001:
                raise ValueError(f"{ref}: unexpected C41430893 transform")
            for (x, y), (u, v) in zip(sorted(pcb_holes), sorted(vendor_holes), strict=True):
                if math.dist((x, y), (coords[0] + u, coords[1] - v)) > .001 or (x, y) not in drilled:
                    raise ValueError(f"{ref}: socket hole centring or drill export mismatch")
                holes_count += 1
            row["Mid X"] = f"{position[0] - .635:.6f}"
            row["Mid Y"] = f"{-position[1] + 3.81:.6f}"
        if part == DIODE:
            pins = {pad.GetNumber(): pad.GetNetname() for pad in footprint.Pads()}
            if not pins["1"].startswith(("/COL", "/X_COL")) or pins["2"] != f"/SW_D{ref[1:]}":
                raise ValueError(f"{ref}: incorrect cathode or anode net")
        print(f"{ref},{part},{position[0]:.6f},{position[1]:.6f},{row['Rotation']},"
              f"{dx:.6f},{dy:.6f},{angle},{error:.6f}")
    if paste_count != 128 or holes_count != 50:
        raise ValueError("Expected 128 paste flashes and 50 socket guide holes")
    print(f"paste_flashes={paste_count} socket_holes={holes_count} placements={len(rows)}")
    for part, (uuid, _, _, model) in sorted(library.items()):
        print(f"{part} easyeda_package={uuid} model_offset_xy_mm={tuple(round(v, 6) for v in model)}")
    test = out / "CPL-JLCPCB-SW-ONLY-PREVIEW.csv"
    with test.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("project", "cache", "out"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    audit(args.project, args.cache, args.out)
