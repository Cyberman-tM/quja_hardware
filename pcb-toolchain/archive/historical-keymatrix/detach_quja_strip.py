"""Derive a single broken-off region from the assembled board, including bites."""

import argparse
from pathlib import Path

import pcbnew as pcb

from assemble_quja_strip import TAB_CENTRES
from build_quja_keymatrix_placement import add_edge, mm
from build_quja_strip_regions import BOTTOM, LEFT, MAIN_EDGE, RIGHT, STRIP_EDGE, TOP, STRIP_REFS, point, save
from verify_quja_strip import side


def scalloped_edge(board, x, direction):
    a = TOP
    for cy in TAB_CENTRES:
        for i in range(-2, 3):
            y = cy + .95 * i
            add_edge(board, (x, a), (x, y - .3))
            arc = pcb.PCB_SHAPE(board)
            arc.SetShape(pcb.SHAPE_T_ARC)
            arc.SetArcGeometry(point(x, y - .3), point(x + direction * .3, y), point(x, y + .3))
            arc.SetLayer(pcb.Edge_Cuts)
            arc.SetWidth(mm(.05))
            board.Add(arc)
            a = y + .3
    add_edge(board, (x, a), (x, BOTTOM))


def detach(source, output, region):
    board = pcb.LoadBoard(str(source))
    remove = []
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        fp_side = "strip" if ref in STRIP_REFS or ref == "J29" else "main"
        if ref == "H1" or fp_side != region:
            remove.append(fp)
    for item in list(board.GetTracks()) + list(board.Zones()):
        actual = side(item.GetBoundingBox())
        if actual == "corridor":
            raise RuntimeError(f"Unexpected copper on tear line: {item.m_Uuid.AsString()}")
        if actual != region:
            remove.append(item)
    remove.extend(g for g in board.GetDrawings() if g.GetLayer() == pcb.Edge_Cuts)
    x0, x1 = (LEFT, MAIN_EDGE) if region == "main" else (STRIP_EDGE, RIGHT)
    for y in (TOP, BOTTOM):
        add_edge(board, (x0, y), (x1, y))
    outer = x0 if region == "main" else x1
    add_edge(board, (outer, TOP), (outer, BOTTOM))
    scalloped_edge(board, x1 if region == "main" else x0, -1 if region == "main" else 1)
    for item in remove:
        board.Remove(item)
    save(output, board)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("region", choices=("main", "strip"))
    args = parser.parse_args()
    detach(args.board, args.output, args.region)
