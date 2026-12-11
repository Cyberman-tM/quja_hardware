"""Compare a quja schematic XML netlist with an API-generated PCB."""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.etree import ElementTree as ET

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("netlist", type=Path)
    ap.add_argument("board", type=Path)
    ap.add_argument("--ignore-prefix", action="append", default=[],
                    help="ignore test-only footprint references with this prefix")
    args = ap.parse_args()

    root = ET.parse(args.netlist).getroot()
    schematic = {}
    for comp in root.findall("./components/comp"):
        libsource = comp.find("libsource")
        schematic[comp.get("ref")] = {
            "value": comp.findtext("value") or "",
            "uuid": comp.findtext("tstamps") or "",
            "lib": libsource.get("lib") if libsource is not None else "",
            "part": libsource.get("part") if libsource is not None else "",
        }
    expected_nets = {
        net.get("name", ""): sorted(
            (node.get("ref"), node.get("pin")) for node in net.findall("node")
        )
        for net in root.findall("./nets/net")
    }

    board = pcbnew.LoadBoard(str(args.board))
    all_footprints = {fp.GetReference(): fp for fp in board.GetFootprints()}
    footprints = {
        ref: fp for ref, fp in all_footprints.items()
        if not any(ref.startswith(prefix) for prefix in args.ignore_prefix)
    }
    errors = []
    if set(footprints) != set(schematic):
        errors.append(f"reference mismatch: schematic={sorted(schematic)} pcb={sorted(footprints)}")

    actual_nets = {name: [] for name in expected_nets}
    for fp in footprints.values():
        meta = schematic.get(fp.GetReference())
        if meta is None:
            continue
        if fp.GetValue() != meta["value"]:
            errors.append(f"{fp.GetReference()}: value {fp.GetValue()!r} != {meta['value']!r}")
        path = fp.GetPath().AsString().lstrip("/") if fp.GetPath() else ""
        if path != meta["uuid"]:
            errors.append(f"{fp.GetReference()}: UUID path {path!r} != {meta['uuid']!r}")
        for pad in fp.Pads():
            net = pad.GetNet()
            if net is not None and net.GetNetname() in actual_nets:
                # Some MX combined footprints intentionally contain several
                # physical pads with the same electrical pin number.  They
                # represent one schematic pin and must compare as a set.
                actual_nets[net.GetNetname()].append((fp.GetReference(), pad.GetNumber()))

    for name in actual_nets:
        actual_nets[name] = sorted(set(actual_nets[name]))
    if actual_nets != expected_nets:
        errors.append(f"net mismatch: schematic={expected_nets} pcb={actual_nets}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)
    print("parity=ok")
    print(f"references={len(footprints)}")
    if args.ignore_prefix:
        print(f"ignored_prefixes={','.join(args.ignore_prefix)}")
    print(f"nets={len(expected_nets)}")
    print("values=ok")
    print("uuid_paths=ok")
    print("net_pads=ok")


if __name__ == "__main__":
    main()
