"""Use KiCad DRC UUIDs to remove open stubs from a strip routing candidate."""

import argparse
import json
from pathlib import Path

import pcbnew as pcb

from build_quja_strip_regions import load_nets, netlist, save


def refine(args):
    board = pcb.LoadBoard(str(args.input))
    if args.netlist:
        components, pads = netlist(args.netlist)
        load_nets(board, {f.GetReference(): f for f in board.GetFootprints()}, components, pads)
    report = json.loads(args.report.read_text(encoding="utf-8-sig"))
    dangling = {item["uuid"] for v in report["violations"]
                if v["type"] in {"track_dangling", "via_dangling"}
                for item in v["items"] if "uuid" in item}
    tracks = list(board.GetTracks())
    remove = [t for t in tracks if t.m_Uuid.AsString() in dangling]
    if args.remove_silk:
        for fp in board.GetFootprints():
            if fp.GetReference() in {"J26", "J27", "J28", "J29"}:
                fp.Reference().SetVisible(False)
                graphics = fp.GraphicalItems()
                for i in reversed(range(graphics.size())):
                    it = graphics.begin()
                    for _ in range(i):
                        it.incr()
                    if it.value().GetLayer() == pcb.B_SilkS:
                        graphics.erase(it)
    for item in remove:
        board.Remove(item)
    save(args.output, board)
    print(f"removed_copper_objects={len(remove)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--remove-silk", action="store_true")
    parser.add_argument("--netlist", type=Path)
    refine(parser.parse_args())
