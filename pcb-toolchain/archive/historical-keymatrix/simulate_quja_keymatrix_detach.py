"""Create temporary 5x4 and single-cell detach simulation boards."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def ref_num(ref: str, prefix: str) -> int | None:
    if not ref.startswith(prefix):
        return None
    try:
        return int(ref[len(prefix):])
    except ValueError:
        return None


def remove_item(board: pcbnew.BOARD, item) -> None:
    board.Remove(item)


def add_edge(board: pcbnew.BOARD, a: tuple[float, float], b: tuple[float, float]) -> None:
    shape = pcbnew.PCB_SHAPE(board)
    shape.SetShape(pcbnew.SHAPE_T_SEGMENT)
    shape.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(a[0]), pcbnew.FromMM(a[1])))
    shape.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(b[0]), pcbnew.FromMM(b[1])))
    shape.SetLayer(pcbnew.Edge_Cuts)
    shape.SetWidth(pcbnew.FromMM(0.05))
    board.Add(shape)


def replace_contour(board: pcbnew.BOARD, left: float, top: float, right: float, bottom: float, drawings) -> None:
    for drawing in drawings:
        if drawing.GetLayer() == pcbnew.Edge_Cuts:
            board.Remove(drawing)
    add_edge(board, (left, top), (right, top))
    add_edge(board, (right, top), (right, bottom))
    add_edge(board, (right, bottom), (left, bottom))
    add_edge(board, (left, bottom), (left, top))


def clip_segment(x0: float, y0: float, x1: float, y1: float,
                 xmin: float, ymin: float, xmax: float, ymax: float):
    """Liang-Barsky clip; return endpoints or None."""
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - xmin), (dx, xmax - x0),
                 (-dy, y0 - ymin), (dy, ymax - y0)):
        if abs(p) < 1e-12:
            if q < 0:
                return None
            continue
        t = q / p
        if p < 0:
            if t > t1:
                return None
            t0 = max(t0, t)
        else:
            if t < t0:
                return None
            t1 = min(t1, t)
    return (x0 + t0 * dx, y0 + t0 * dy, x0 + t1 * dx, y0 + t1 * dy)


def rebuild_tracks(board: pcbnew.BOARD, tracks, xmin, ymin, xmax, ymax, keep_nets=None) -> None:
    copies = []
    for item in tracks:
        if keep_nets is not None and item.GetNetname() not in keep_nets:
            continue
        if type(item).__name__ == "PCB_VIA":
            pos = item.GetPosition()
            x, y = pcbnew.ToMM(pos.x), pcbnew.ToMM(pos.y)
            if not (xmin <= x <= xmax and ymin <= y <= ymax):
                continue
            copy = item.Duplicate()
            copies.append(copy)
            continue
        x0, y0 = pcbnew.ToMM(item.GetStart().x), pcbnew.ToMM(item.GetStart().y)
        x1, y1 = pcbnew.ToMM(item.GetEnd().x), pcbnew.ToMM(item.GetEnd().y)
        clipped = clip_segment(x0, y0, x1, y1, xmin, ymin, xmax, ymax)
        if clipped is None:
            continue
        copy = item.Duplicate()
        copy.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(clipped[0]), pcbnew.FromMM(clipped[1])))
        copy.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(clipped[2]), pcbnew.FromMM(clipped[3])))
        copies.append(copy)
    for item in list(board.GetTracks()):
        board.Remove(item)
    for copy in copies:
        board.Add(copy)


def make_5x4(src: pcbnew.BOARD, out: Path) -> None:
    board = pcbnew.LoadBoard(str(src))
    tracks = list(board.GetTracks())
    # The full matrix contains the six transition tracks for each optional
    # cell.  They are deliberately removed from the 5x4 test copy: at the
    # reduced board edge they would otherwise be clipped onto Edge.Cuts and
    # become false fixed-trace/outline violations in FreeRouting.
    rebuild_tracks(board, tracks, -1000.0, -1000.0, 96.2, 1000.0)
    out.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(out), board)
    board = pcbnew.LoadBoard(str(out))
    # Reset pcbnew's SWIG wrappers before touching footprints and drawings.
    pcbnew.SaveBoard(str(out), board)
    board = pcbnew.LoadBoard(str(out))
    for fp in list(board.GetFootprints()):
        ref = fp.GetReference()
        if any(ref == f"{p}{n}" for p in ("SW", "D", "LED", "C") for n in range(21, 26)) or ref in {"J1", "J2", "J3", "J4", "J5"}:
            remove_item(board, fp)
    pcbnew.SaveBoard(str(out), board)
    board = pcbnew.LoadBoard(str(out))
    drawings = list(board.GetDrawings())
    replace_contour(board, 20.0, 20.0, 96.2, 118.95, drawings)
    pcbnew.SaveBoard(str(out), board)


def make_cell(src: pcbnew.BOARD, row: int, out: Path) -> list[str]:
    board = pcbnew.LoadBoard(str(src))
    tracks = list(board.GetTracks())
    drawings = list(board.GetDrawings())
    cell = 21 + row
    keep = {f"SW{cell}", f"D{cell}", f"LED{cell}", f"C{cell}", f"J{row + 1}"}
    nets = [f"/ROW{row}", "/COL4", "/+5V_LED", "/GND", f"/SW_D{21 + row}", f"/LED_D{20 + row}" if row else "/DOUT20", f"/DOUT25" if row == 4 else f"/LED_D{21 + row}"]
    y0 = 20.0 + row * 19.05
    rebuild_tracks(board, tracks, 94.7, y0, 115.25, y0 + 19.05, set(nets))
    for fp in list(board.GetFootprints()):
        if fp.GetReference() not in keep:
            remove_item(board, fp)
    replace_contour(board, 96.2, y0, 115.25, y0 + 19.05, drawings)
    out.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(out), board)
    return nets


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--outdir", type=Path, required=True)
    ap.add_argument("--row", type=int, choices=range(5), help="create only one optional-cell copy")
    args = ap.parse_args()
    if args.row is None:
        five = args.outdir / "quja-keymatrix-5x4-detach-test.kicad_pcb"
        make_5x4(args.board, five)
        print(f"created={five}")
    else:
        out = args.outdir / f"quja-keymatrix-cell-{args.row + 1}-detach-test.kicad_pcb"
        nets = make_cell(args.board, args.row, out)
        print(f"created={out} nets={','.join(nets)}")


if __name__ == "__main__":
    main()
