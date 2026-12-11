"""Assign the modern schematic netlist to the unrouted keymatrix placement.

Uses pcbnew's Python API for board mutation. It preserves the mechanical
placement, applies schematic values/footprint IDs/UUID paths, and assigns all
pad nets before parity/DRC checks.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.etree import ElementTree as ET

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", required=True)
    ap.add_argument("--netlist", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    root = ET.parse(args.netlist).getroot()
    components = {}
    for comp in root.findall("./components/comp"):
        ref = comp.get("ref")
        libsource = comp.find("libsource")
        components[ref] = {
            "value": comp.findtext("value") or "",
            "footprint": comp.findtext("footprint") or "",
            "uuid": comp.findtext("tstamps") or "",
            "lib": libsource.get("lib") if libsource is not None else "",
            "part": libsource.get("part") if libsource is not None else "",
        }
    nets = {}
    for net in root.findall("./nets/net"):
        nets[net.get("name", "")] = [(n.get("ref"), n.get("pin")) for n in net.findall("node")]

    board = pcbnew.LoadBoard(str(Path(args.board)))
    footprints = {fp.GetReference(): fp for fp in board.GetFootprints()}
    missing = sorted(set(components) - set(footprints))
    if missing:
        raise RuntimeError(f"missing PCB footprints: {missing}")

    net_objects = {}
    for name in nets:
        item = pcbnew.NETINFO_ITEM(board, name)
        board.Add(item)
        net_objects[name] = item

    for ref, meta in components.items():
        fp = footprints[ref]
        fp.SetValue(meta["value"])
        fp.SetFPIDAsString(meta["footprint"])
        path = pcbnew.KIID_PATH()
        uuid_text = meta["uuid"].lstrip("/")
        path.append(pcbnew.KIID(uuid_text))
        fp.SetPath(path)
        for pad in fp.Pads():
            pad.SetNetCode(0)

    for name, nodes in nets.items():
        net = net_objects[name]
        for ref, pin in nodes:
            if ref not in footprints:
                raise RuntimeError(f"net {name}: missing reference {ref}")
            matches = [p for p in footprints[ref].Pads() if p.GetNumber() == pin]
            if not matches:
                raise RuntimeError(f"net {name}: {ref} has no pad {pin}")
            for pad in matches:
                pad.SetNet(net)

    pcbnew.SaveBoard(str(Path(args.output)), board)
    check = pcbnew.LoadBoard(str(Path(args.output)))
    print(f"saved={args.output}")
    print(f"footprints={len(list(check.GetFootprints()))}")
    print(f"nets={check.GetNetCount()}")


if __name__ == "__main__":
    main()
