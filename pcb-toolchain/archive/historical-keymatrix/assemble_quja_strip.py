"""Join independently routed regions with three perforated FR4-only tabs."""

import argparse
from pathlib import Path

import pcbnew as pcb

from build_quja_keymatrix_placement import add_edge, add_slot_rect, mm
from build_quja_strip_regions import BOTTOM, LEFT, MAIN_EDGE, RIGHT, STRIP_EDGE, TOP, point, save


TAB_CENTRES = (22.8, 59.5, 116.15)
SLOTS = ((25.6, 56.65), (62.35, 113.35))


def add_mouse_bites(board):
    fp = pcb.FOOTPRINT(board)
    fp.SetReference("H1")
    fp.SetValue("Three perforated mechanical tabs")
    fp.SetAttributes(pcb.FP_BOARD_ONLY | pcb.FP_EXCLUDE_FROM_POS_FILES | pcb.FP_EXCLUDE_FROM_BOM)
    fp.Reference().SetVisible(False)
    fp.Value().SetVisible(False)
    board.Add(fp)
    for cy in TAB_CENTRES:
        for x in (MAIN_EDGE, STRIP_EDGE):
            for i in range(-2, 3):
                drill = pcb.PAD(fp)
                drill.SetAttribute(pcb.PAD_ATTRIB_NPTH)
                drill.SetShape(pcb.PAD_SHAPE_CIRCLE)
                drill.SetSize(point(.6, .6))
                drill.SetDrillSize(point(.6, .6))
                drill.SetLayerSet(drill.UnplatedHoleMask())
                drill.SetPosition(point(x, cy + i * .95))
                fp.Add(drill)


def assemble(main, strip, output):
    board = pcb.LoadBoard(str(main))
    right = pcb.LoadBoard(str(strip))
    old_edge = [g for g in board.GetDrawings() if g.GetLayer() == pcb.Edge_Cuts]
    strip_fps = list(right.GetFootprints())
    strip_tracks = list(right.GetTracks())
    strip_zones = [right.GetArea(i) for i in range(right.GetAreaCount())]
    target_nets = {}

    def net(name):
        if name not in target_nets:
            target = board.FindNet(name)
            if target is None:
                target = pcb.NETINFO_ITEM(board, name)
                board.Add(target)
            target_nets[name] = target
        return target_nets[name]

    for fp in strip_fps:
        names = [pad.GetNetname() for pad in fp.Pads()]
        clone = pcb.Cast_to_FOOTPRINT(fp.Duplicate(False))
        board.Add(clone)
        for pad, name in zip(clone.Pads(), names, strict=True):
            if name:
                pad.SetNet(net(name))
    for track in strip_tracks:
        clone = track.Duplicate()
        board.Add(clone)
        clone.SetNet(net(track.GetNetname()))
    for zone in strip_zones:
        clone = zone.Duplicate(False)
        board.Add(clone)
        clone.SetNet(net(zone.GetNetname()))
    add_slot_rect(board, LEFT, RIGHT, TOP, BOTTOM)
    for a, b in SLOTS:
        add_slot_rect(board, MAIN_EDGE, STRIP_EDGE, a, b)
    add_mouse_bites(board)
    for item in old_edge:
        board.Remove(item)
    save(output, board)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("main", type=Path)
    parser.add_argument("strip", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    assemble(args.main, args.strip, args.output)
