"""Create an unrouted 5x5 mechanical placement from the validated keycell.

This is intentionally a placement-only artifact. It uses pcbnew's Python API,
does not edit KiCad files as text, and clears electrical nets until the 5x5
schematic is established. The five optional-column cells receive J1..J5,
six exposed contact pads each; these pad banks are excluded from BOM and
position files.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(value: float) -> int:
    return pcbnew.FromMM(value)


def add_edge(board: pcbnew.BOARD, a: tuple[float, float], b: tuple[float, float]) -> None:
    shape = pcbnew.PCB_SHAPE(board)
    shape.SetShape(pcbnew.SHAPE_T_SEGMENT)
    shape.SetStart(pcbnew.VECTOR2I(mm(a[0]), mm(a[1])))
    shape.SetEnd(pcbnew.VECTOR2I(mm(b[0]), mm(b[1])))
    shape.SetLayer(pcbnew.Edge_Cuts)
    shape.SetWidth(mm(0.05))
    board.Add(shape)


def add_outline_with_optional_notches(
    board: pcbnew.BOARD,
    left: float,
    top: float,
    right: float,
    bottom: float,
    notch_x: float,
    notch_ys: list[float],
    half_width: float = 0.5,
) -> None:
    """Create one closed outline with four open-to-edge separation notches.

    Each notch is a milled opening from the right edge to ``notch_x``. The
    remaining material between the key field and notch_x is the deliberate
    breakaway bridge. Keeping the notches in the single outline avoids the
    invalid-outline errors produced by independent Edge.Cuts rectangles that
    touch the perimeter.
    """
    add_edge(board, (left, top), (right, top))
    current_y = top
    for y in notch_ys:
        add_edge(board, (right, current_y), (right, y - half_width))
        add_edge(board, (right, y - half_width), (notch_x, y - half_width))
        add_edge(board, (notch_x, y - half_width), (notch_x, y + half_width))
        add_edge(board, (notch_x, y + half_width), (right, y + half_width))
        current_y = y + half_width
    add_edge(board, (right, current_y), (right, bottom))
    add_edge(board, (right, bottom), (left, bottom))
    add_edge(board, (left, bottom), (left, top))


def add_slot_rect(board: pcbnew.BOARD, x0: float, x1: float, y0: float, y1: float) -> None:
    """Add a closed routed slot along the permanent/optional boundary."""
    for a, b in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)),
                 ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        add_edge(board, a, b)





def clear_nets(fp: pcbnew.FOOTPRINT) -> None:
    for pad in fp.Pads():
        pad.SetNetCode(0)


def clean_review_silkscreen(fp: pcbnew.FOOTPRINT) -> None:
    """Hide review-only silk graphics that would obscure solder areas."""
    fp.Reference().SetVisible(False)


def hide_footprint_silkscreen(fp: pcbnew.FOOTPRINT) -> None:
    """Hide connector silk that cannot fit inside the edge-mounted envelope."""
    clean_review_silkscreen(fp)
    for item in list(fp.GraphicalItems()):
        if item.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS):
            fp.Remove(item)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    source = pcbnew.LoadBoard(str(Path(args.source)))
    source_fps = {fp.GetReference(): fp for fp in source.GetFootprints()}
    cell_pads = pcbnew.FootprintLoad(
        str(Path(args.source).parent.parent / "quja-keymatrix" / "quja-keymatrix.pretty"),
        "CELL_EDGE_PADS_6",
    )
    cell_pads_last = pcbnew.FootprintLoad(
        str(Path(args.source).parent.parent / "quja-keymatrix" / "quja-keymatrix.pretty"),
        "CELL_EDGE_PADS_6_LAST",
    )
    ctrl_connector = pcbnew.FootprintLoad(
        r"C:\Program Files\KiCad\10.0\share\kicad\footprints\Connector_FFC-FPC.pretty",
        "Hirose_FH12-14S-0.5SH_1x14-1MP_P0.50mm_Horizontal",
    )
    pwr_connector = pcbnew.FootprintLoad(
        r"C:\Program Files\KiCad\10.0\share\kicad\footprints\Connector_JST.pretty",
        "JST_PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical",
    )
    board = pcbnew.BOARD()
    board.SetDesignSettings(source.GetDesignSettings())
    board.SetLayerName(pcbnew.F_Cu, "F.Cu")
    board.SetLayerName(pcbnew.B_Cu, "B.Cu")

    # Keep the 19.05 mm switch origins unchanged. The permitted extension is
    # only below the key field so the left/right mating edges remain canonical.
    left, top = 20.0, 20.0
    width = height = 5 * 19.05
    right, bottom = left + 95.25, top + 98.95
    # The horizontal row separations meet the vertical boundary at the
    # nominal permanent-area edge x=96.2 mm.
    optional_left = left + 4 * 19.05
    add_outline_with_optional_notches(
        board, left, top, right, bottom, optional_left,
        [top + row * 19.05 for row in range(1, 5)],
    )
    # Three tabs per optional cell.  The 3 mm-wide boundary corridor is
    # interrupted by two milled slots; each 2.5 mm tab carries two signals on
    # each copper layer (six functions total across the three tabs).
    # A 1.5 mm tab corridor remains on the permanent side of x=96.2 mm. The
    # existing switch/LED geometry on the optional side leaves no safe
    # 0.2-mm copper corridor there without moving the 19.05-mm cell grid.
    boundary_x0, boundary_x1 = optional_left - 1.5, optional_left
    for row in range(5):
        y0 = top + row * 19.05
        add_slot_rect(board, boundary_x0, boundary_x1, y0 + 3.5, y0 + 8.25)
        add_slot_rect(board, boundary_x0, boundary_x1, y0 + 10.75, y0 + 15.5)

    sources = ["SW1", "D1", "D2", "C1"]
    for row in range(5):
        for col in range(5):
            if col == 4:
                cell = 21 + row
            elif row % 2 == 0:
                cell = row * 4 + col + 1
            else:
                cell = row * 4 + (4 - col)
            origin_x = left + col * 19.05
            origin_y = top + row * 19.05
            for source_ref in sources:
                fp = pcbnew.Cast_to_FOOTPRINT(source_fps[source_ref].Duplicate(False))
                fp.SetReference({
                    "SW1": f"SW{cell}",
                    "D1": f"D{cell}",
                    "D2": f"LED{cell}",
                    "C1": f"C{cell}",
                }[source_ref])
                old = source_fps[source_ref].GetPosition()
                fp.SetPosition(pcbnew.VECTOR2I(
                    old.x + mm(origin_x), old.y + mm(origin_y)
                ))
                clear_nets(fp)
                if source_ref == "SW1":
                    clean_review_silkscreen(fp)
                board.Add(fp)

            # Only the optional fifth column receives six exposed pads. No
            # connector is fitted on the matrix PCB.
            if col == 4:
                fp = pcbnew.Cast_to_FOOTPRINT((cell_pads_last if row == 4 else cell_pads).Duplicate(False))
                fp.SetReference(f"J{row + 1}")
                fp.SetValue("CELL_EDGE_PADS_6_LAST" if row == 4 else "CELL_EDGE_PADS_6")
                old = pcbnew.VECTOR2I(0, 0)
                fp.SetPosition(pcbnew.VECTOR2I(
                    old.x + mm(origin_x + 18.0), old.y + mm(origin_y + 5.0)
                ))
                clear_nets(fp)
                clean_review_silkscreen(fp)
                fp.SetExcludedFromBOM(True)
                fp.SetExcludedFromPosFiles(True)
                board.Add(fp)

    # Central solderless interfaces. They are kept inside the canonical board
    # envelope, in the lower perimeter zone, and are regular-flipped to B.Cu.
    for template, ref, value, pos in [
        (ctrl_connector, "J26", "J_CTRL / Hirose FH12 14P FPC", (55.0, bottom - 3.0)),
        (pwr_connector, "J27", "J_PWR / JST PH B2B-PH-SM4-TB", (80.0, bottom - 2.1)),
    ]:
        fp = pcbnew.Cast_to_FOOTPRINT(template.Duplicate(False))
        fp.SetReference(ref)
        fp.SetValue(value)
        board.Add(fp)
        fp.SetLayerAndFlip(pcbnew.B_Cu)
        if ref == "J27":
            fp.SetOrientationDegrees(270)
        fp.SetPosition(pcbnew.VECTOR2I(mm(pos[0]), mm(pos[1])))
        clear_nets(fp)


    board.SetCopperLayerCount(2)
    settings = board.GetDesignSettings()
    settings.m_CopperEdgeClearance = mm(0.2)
    board.SetDesignSettings(settings)
    pcbnew.SaveBoard(str(Path(args.output)), board)
    print(f"created {args.output}: {len(list(board.GetFootprints()))} footprints, unrouted")


if __name__ == "__main__":
    main()
