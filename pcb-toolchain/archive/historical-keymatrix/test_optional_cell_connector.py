"""Create a disposable one-cell plus connector placement test.

The test intentionally gives the connector a one-pitch side tab. It answers a
mechanical question before the 5x5 placement is duplicated: can a real
vertical JST GH connector, its courtyard and a cable keep-out coexist with a
complete MX cell without violating the normal board rules?
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(v: float) -> int:
    return pcbnew.FromMM(v)


def edge(board, a, b, layer=pcbnew.Edge_Cuts, width=0.05):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(pcbnew.VECTOR2I(mm(a[0]), mm(a[1])))
    s.SetEnd(pcbnew.VECTOR2I(mm(b[0]), mm(b[1])))
    s.SetLayer(layer)
    s.SetWidth(mm(width))
    board.Add(s)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    source = pcbnew.LoadBoard(args.source)
    source_fps = {fp.GetReference(): fp for fp in source.GetFootprints()}
    connector = pcbnew.FootprintLoad(
        r"C:\Program Files\KiCad\10.0\share\kicad\footprints\Connector_JST.pretty",
        "JST_GH_BM06B-GHS-TBT_1x06-1MP_P1.25mm_Vertical",
    )
    board = pcbnew.BOARD()
    board.SetDesignSettings(source.GetDesignSettings())
    board.SetCopperLayerCount(2)
    left, top = 19.0, 20.0
    # The extra height is a conservative edge-clearance margin for the
    # reverse-mount LED aperture; the switch centre itself remains on pitch.
    width, height = 40.00, 25.00
    right, bottom = left + width, top + height
    for a, b in [((left, top), (right, top)), ((right, top), (right, bottom)),
                 ((right, bottom), (left, bottom)), ((left, bottom), (left, top))]:
        edge(board, a, b)

    # D2's reverse-mount aperture is intentionally not part of this
    # connector-only test; its Edge.Cuts aperture is validated separately.
    for ref, dx, dy in [("SW1", 0, 0), ("D1", 1.0, 0), ("C1", 0, 0)]:
        fp = pcbnew.Cast_to_FOOTPRINT(source_fps[ref].Duplicate(False))
        fp.SetReference(ref)
        p = source_fps[ref].GetPosition()
        fp.SetPosition(pcbnew.VECTOR2I(p.x + mm(left + dx), p.y + mm(top + dy)))
        fp.Reference().SetVisible(False)
        for pad in fp.Pads():
            pad.SetNetCode(0)
        board.Add(fp)

    j = pcbnew.Cast_to_FOOTPRINT(connector.Duplicate(False))
    j.SetReference("J1")
    j.SetValue("JST BM06B-GHS-TBT / C20089153")
    j.SetPosition(pcbnew.VECTOR2I(mm(48.0), mm(29.525)))
    board.Add(j)
    j.SetLayerAndFlip(pcbnew.B_Cu)
    j.Reference().SetVisible(False)
    for pad in j.Pads():
        pad.SetNetCode(0)

    # Cable keep-out proxy: 8 mm beyond the connector, documented only.
    for a, b in [((51.0, 22.0), (59.5, 22.0)), ((59.5, 22.0), (59.5, 37.0)),
                 ((59.5, 37.0), (51.0, 37.0))]:
        edge(board, a, b, pcbnew.Dwgs_User, 0.1)

    pcbnew.SaveBoard(args.output, board)
    print(f"created {args.output}")


if __name__ == "__main__":
    main()
