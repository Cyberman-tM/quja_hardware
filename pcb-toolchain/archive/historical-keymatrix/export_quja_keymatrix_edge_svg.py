"""Export only Edge.Cuts and NPTH mouse-bites as a review SVG."""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.sax.saxutils import escape

import pcbnew


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--board", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    board = pcbnew.LoadBoard(args.board)
    bbox = board.GetBoardEdgesBoundingBox()
    scale = 8.0
    margin = 12.0
    width = bbox.GetWidth() / 1e6 * scale + 2 * margin
    height = bbox.GetHeight() / 1e6 * scale + 2 * margin
    x0 = bbox.GetLeft() / 1e6
    y0 = bbox.GetTop() / 1e6

    def sx(x: float) -> float:
        return margin + (x - x0) * scale

    def sy(y: float) -> float:
        return margin + (y - y0) * scale

    lines: list[str] = []
    holes: list[str] = []
    for drawing in board.GetDrawings():
        if drawing.GetLayer() != pcbnew.Edge_Cuts:
            continue
        if hasattr(drawing, "GetStart") and hasattr(drawing, "GetEnd"):
            a, b = drawing.GetStart(), drawing.GetEnd()
            lines.append(
                f'<line x1="{sx(a.x/1e6):.3f}" y1="{sy(a.y/1e6):.3f}" '
                f'x2="{sx(b.x/1e6):.3f}" y2="{sy(b.y/1e6):.3f}" />'
            )
    for fp in board.GetFootprints():
        if fp.GetReference() not in {"J1", "J2", "J3", "J4", "J5"}:
            continue
        for pad in fp.Pads():
            if pad.GetAttribute() != pcbnew.PAD_ATTRIB_NPTH:
                continue
            p = pad.GetPosition()
            holes.append(
                f'<circle cx="{sx(p.x/1e6):.3f}" cy="{sy(p.y/1e6):.3f}" '
                f'r="{pad.GetDrillSize().x/2e6*scale:.3f}" />'
            )
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.1f}" height="{height:.1f}" viewBox="0 0 {width:.1f} {height:.1f}">',
        '<rect width="100%" height="100%" fill="white" />',
        '<g fill="none" stroke="#111" stroke-width="0.5">',
        *lines,
        '</g>',
        '<g fill="#d22" stroke="#700" stroke-width="0.3">',
        *holes,
        '</g>',
        '<text x="12" y="10" font-family="sans-serif" font-size="7">Edge.Cuts + NPTH Mouse-Bites</text>',
        '</svg>',
    ]
    Path(args.output).write_text("\n".join(svg) + "\n", encoding="utf-8")
    print(f"created {args.output}: edge_segments={len(lines)} mousebites={len(holes)}")


if __name__ == "__main__":
    main()
