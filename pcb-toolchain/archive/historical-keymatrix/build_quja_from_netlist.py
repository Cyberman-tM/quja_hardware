from pathlib import Path
from xml.etree import ElementTree as ET
import argparse
import pcbnew

KI = Path(r"C:\Program Files\KiCad\10.0\share\kicad\footprints")
MARBAST = Path("hardware/quja-keycell/vendor/marbastlib/footprints/marbastlib-mx.pretty")
LOCAL = Path("hardware/quja-keycell/quja-local.pretty")

SPECS = {
    "C1": (KI / "Capacitor_SMD.pretty", "C_0603_1608Metric", (15.5, 11.5), 0.0),
    "D1": (KI / "Diode_SMD.pretty", "D_SOD-123", (5.4, 11.6), 0.0),
    "D2": (MARBAST, "LED_MX_6028R", (9.525, 14.605), 0.0),
    "SW1": (MARBAST, "SW_MX_HS_CPG151101S11_1u", (9.525, 9.525), 0.0),
    "J1": (LOCAL, "CELL_INTERCONNECT_6PAD", (0.0, 0.0), 0.0),
}


def add_edge(board, a, b):
    shape = pcbnew.PCB_SHAPE(board)
    shape.SetShape(pcbnew.SHAPE_T_SEGMENT)
    shape.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(a[0]), pcbnew.FromMM(a[1])))
    shape.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(b[0]), pcbnew.FromMM(b[1])))
    shape.SetLayer(pcbnew.Edge_Cuts)
    shape.SetWidth(pcbnew.FromMM(0.05))
    board.Add(shape)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("netlist", type=Path)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    root = ET.parse(args.netlist).getroot()
    net_nodes = {}
    components = {}
    for comp in root.findall("./components/comp"):
        ref = comp.get("ref")
        footprint = comp.findtext("footprint") or ""
        libsource = comp.find("libsource")
        components[ref] = {
            "value": comp.findtext("value") or "",
            "footprint": footprint,
            "lib": libsource.get("lib") if libsource is not None else "",
            "part": libsource.get("part") if libsource is not None else "",
            "uuid": comp.findtext("tstamps") or "",
        }
    for net in root.findall("./nets/net"):
        # Preserve KiCad's hierarchical leading slash.  KiCad's built-in
        # schematic-parity check compares the complete net name.
        name = net.get("name", "")
        net_nodes[name] = [(n.get("ref"), n.get("pin")) for n in net.findall("node")]

    board = pcbnew.BOARD()
    board.SetCopperLayerCount(2)
    net_objects = {}
    for name in net_nodes:
        item = pcbnew.NETINFO_ITEM(board, name)
        board.Add(item)
        net_objects[name] = item

    io = pcbnew.PCB_IO_KICAD_SEXPR()
    refs = {}
    for ref, (lib, name, pos, rotation) in SPECS.items():
        fp = io.FootprintLoad(str(lib), name)
        if fp is None:
            raise RuntimeError(f"Footprint load failed: {lib}:{name}")
        fp.SetReference(ref)
        fp.SetValue(components[ref]["value"])
        fp.SetFPIDAsString(f"{library_nickname(lib, ref)}:{name}")
        path = pcbnew.KIID_PATH()
        path.append(pcbnew.KIID(components[ref]["uuid"]))
        fp.SetPath(path)
        fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(pos[0]), pcbnew.FromMM(pos[1])))
        fp.SetOrientationDegrees(rotation)
        board.Add(fp)
        if ref != "J1":
            fp.SetLayerAndFlip(pcbnew.B_Cu)
        refs[ref] = fp

    for net_name, nodes in net_nodes.items():
        net = net_objects[net_name]
        for ref, pin in nodes:
            fp = refs[ref]
            matched = False
            for pad in fp.Pads():
                if pad.GetNumber() == pin:
                    pad.SetNet(net)
                    matched = True
            if not matched:
                raise RuntimeError(f"No pad {pin} in {ref}")

    add_edge(board, (0, 0), (19.05, 0))
    add_edge(board, (19.05, 0), (19.05, 19.05))
    add_edge(board, (19.05, 19.05), (0, 19.05))
    add_edge(board, (0, 19.05), (0, 0))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    check = pcbnew.LoadBoard(str(args.output))
    if check is None:
        raise RuntimeError("Reload failed")
    dsn = args.output.with_suffix(".dsn")
    if not pcbnew.ExportSpecctraDSN(check, str(dsn)):
        raise RuntimeError("DSN export failed")
    print(f"saved={args.output}")
    print(f"dsn={dsn}")
    print(f"footprints={len(list(check.GetFootprints()))}")
    print(f"nets={check.GetNetCount()}")


def library_nickname(lib: Path, ref: str) -> str:
    if ref == "J1":
        return "quja-local"
    if lib == MARBAST:
        return "marbastlib-mx"
    if lib == KI / "Capacitor_SMD.pretty":
        return "Capacitor_SMD"
    if lib == KI / "Diode_SMD.pretty":
        return "Diode_SMD"
    raise RuntimeError(f"Unknown library path: {lib}")


if __name__ == "__main__":
    main()
