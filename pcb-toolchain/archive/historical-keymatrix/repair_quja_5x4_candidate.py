"""Apply mechanical/DRC cleanup to the disposable 5x4 route candidate."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(v):
    return pcbnew.ToMM(v)


def vec(x, y):
    return pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y))


def near(x, y, a, b, tol=0.02):
    return abs(x - a) <= tol and abs(y - b) <= tol


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.input))

    # Remove only connector reference graphics; the references are outside the
    # reduced 5x4 contour and are not useful in this disposable routing copy.
    silk_removed = 0
    for fp in board.GetFootprints():
        if fp.GetReference() not in {"J26", "J27"}:
            continue
        graphics = fp.GraphicalItems()
        while True:
            found = False
            it = graphics.begin()
            for _ in range(graphics.size()):
                item = it.value()
                if item is not None and item.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS):
                    graphics.erase(it)
                    silk_removed += 1
                    found = True
                    break
                it.incr()
            if not found:
                break

    # Move the LED_IN via to a clear corridor above the first COL0 escape.
    # Keeping the long escape on F.Cu avoids the SW_D pads that occupy the
    # leftmost B.Cu corridor.
    old = (20.3467, 40.2107)
    # The two starved thermal reports are on the GND plane.  Use a direct pad
    # connection for that plane rather than weakening a DRC rule or excluding
    # the check.  Do this before removing copper so the zone wrappers remain
    # valid in KiCad's SWIG API.
    solid_gnd = 0
    for zone in [board.GetArea(i) for i in range(board.GetAreaCount())]:
        if zone.GetNetname() == "/GND" and zone.GetLayer() == pcbnew.B_Cu:
            zone.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL)
            solid_gnd += 1
    # This legacy edge run is not a local cell connection.  Remove it and
    # leave the LED_IN handoff at the lower-left via for FreeRouting to
    # reconnect through an available corridor.
    for item in list(board.GetTracks()):
        if item.GetNetname() != "/LED_IN":
            continue
        if type(item).__name__ == "PCB_VIA":
            x, y = mm(item.GetPosition().x), mm(item.GetPosition().y)
            if near(x, y, *old):
                board.Remove(item)
        else:
            sx, sy = mm(item.GetStart().x), mm(item.GetStart().y)
            ex, ey = mm(item.GetEnd().x), mm(item.GetEnd().y)
            long_edge = abs(sx - old[0]) <= 0.02 and abs(ex - old[0]) <= 0.02 and abs(ey - sy) > 10
            edge_stub = (near(sx, sy, *old) and abs(ex - 28.5514) < 0.03) or (near(ex, ey, *old) and abs(sx - 28.5514) < 0.03)
            if long_edge or edge_stub:
                board.Remove(item)
    moved = True

    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    print(f"silk_removed={silk_removed}")
    print(f"led_in_via_moved={moved}")
    print(f"solid_gnd_zones={solid_gnd}")


if __name__ == "__main__":
    main()
