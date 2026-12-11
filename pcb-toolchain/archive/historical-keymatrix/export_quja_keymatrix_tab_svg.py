"""Export the breakaway boundary, mouse-bites and tab transition tracks."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--board", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    board = pcbnew.LoadBoard(args.board)
    scale = 12.0
    x0, x1, y0, y1 = 93.5, 99.0, 19.0, 118.0
    margin = 16.0
    width, height = (x1 - x0) * scale + 2 * margin, (y1 - y0) * scale + 2 * margin

    def sx(x: float) -> float:
        return margin + (x - x0) * scale

    def sy(y: float) -> float:
        return margin + (y - y0) * scale

    edge: list[str] = []
    holes: list[str] = []
    copper_f: list[str] = []
    copper_b: list[str] = []
    for drawing in board.GetDrawings():
        if drawing.GetLayer() != pcbnew.Edge_Cuts:
            continue
        if hasattr(drawing, "GetStart") and hasattr(drawing, "GetEnd"):
            a, b = drawing.GetStart(), drawing.GetEnd()
            ax, ay, bx, by = a.x / 1e6, a.y / 1e6, b.x / 1e6, b.y / 1e6
            if max(ax, bx) >= x0 and min(ax, bx) <= x1:
                edge.append(f'<line x1="{sx(ax):.3f}" y1="{sy(ay):.3f}" x2="{sx(bx):.3f}" y2="{sy(by):.3f}" />')
    for fp in board.GetFootprints():
        if fp.GetReference() not in {"J1", "J2", "J3", "J4", "J5"}:
            continue
        for pad in fp.Pads():
            if pad.GetAttribute() != pcbnew.PAD_ATTRIB_NPTH:
                continue
            p = pad.GetPosition()
            holes.append(f'<circle cx="{sx(p.x/1e6):.3f}" cy="{sy(p.y/1e6):.3f}" r="{pad.GetDrillSize().x/2e6*scale:.3f}" />')
    for track in board.GetTracks():
        if type(track).__name__ != "PCB_TRACK" or track.GetNetname() == "":
            continue
        a, b = track.GetStart(), track.GetEnd()
        ax, ay, bx, by = a.x / 1e6, a.y / 1e6, b.x / 1e6, b.y / 1e6
        if max(ax, bx) < x0 or min(ax, bx) > x1:
            continue
        line = f'<line x1="{sx(ax):.3f}" y1="{sy(ay):.3f}" x2="{sx(bx):.3f}" y2="{sy(by):.3f}" stroke-width="{track.GetWidth()/1e6*scale:.3f}" />'
        (copper_f if track.GetLayer() == pcbnew.F_Cu else copper_b).append(line)
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.1f}" height="{height:.1f}" viewBox="0 0 {width:.1f} {height:.1f}">',
        '<rect width="100%" height="100%" fill="white" />',
        '<text x="16" y="11" font-family="sans-serif" font-size="8">quja breakaway tabs: Edge.Cuts + NPTH + F.Cu/B.Cu transition routing</text>',
        '<g fill="none" stroke="#111" stroke-width="0.6">', *edge, '</g>',
        '<g fill="#d22" stroke="#700" stroke-width="0.3">', *holes, '</g>',
        '<g fill="none" stroke="#d22">', *copper_f, '</g>',
        '<g fill="none" stroke="#16c">', *copper_b, '</g>',
        '</svg>',
    ]
    Path(args.output).write_text("\n".join(svg) + "\n", encoding="utf-8")
    print(f"created {args.output}: edge={len(edge)} holes={len(holes)} tracks={len(copper_f)+len(copper_b)}")


if __name__ == "__main__":
    main()
