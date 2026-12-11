"""Add a first, explicit two-layer LED supply to the accepted local-routing board."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(value: float) -> int:
    return pcbnew.FromMM(value)


def point(x: float, y: float):
    return pcbnew.VECTOR2I(mm(x), mm(y))


def track(board, net, layer, a, b, width, locked=True):
    item = pcbnew.PCB_TRACK(board)
    item.SetStart(point(*a))
    item.SetEnd(point(*b))
    item.SetLayer(layer)
    item.SetWidth(mm(width))
    item.SetNetCode(net.GetNetCode())
    board.Add(item)
    item.SetLocked(locked)
    return item


def via(board, net, x, y, locked=True):
    item = pcbnew.PCB_VIA(board)
    item.SetPosition(point(x, y))
    item.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
    item.SetWidth(mm(1.2))
    item.SetDrill(mm(0.6))
    item.SetNetCode(net.GetNetCode())
    board.Add(item)
    item.SetLocked(locked)
    return item


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    board = pcbnew.LoadBoard(str(args.input))
    nets = board.GetNetsByName()
    pwr = nets["/+5V_LED"]
    gnd = nets["/GND"]

    # Remove only old, unlocked global power fragments. Locked local routing is untouched.
    for item in list(board.GetTracks()):
        if item.GetNetname() in ("/+5V_LED", "/GND") and not item.IsLocked():
            board.Remove(item)

    led_x = [26.8, 45.85, 64.9, 83.95, 103.0]
    led_gnd_x = [32.25, 51.3, 70.35, 89.4, 108.45]
    # Keep the trunks away from the MX mounting holes (the previous trial at
    # y=29.5 intersected the holes).  The two nets use different copper layers
    # and a 2 mm vertical separation.
    pwr_y = [25.0 + 19.05 * row for row in range(5)]
    gnd_y = [27.0 + 19.05 * row for row in range(5)]

    # Main trunks stay in the permanent 5x4 area.  0.8 mm is the preliminary
    # width for the 25-LED supply; the short local branches use 0.4 mm.
    track(board, pwr, pcbnew.F_Cu, (21.5, pwr_y[0]), (21.5, pwr_y[-1]), 0.8)
    track(board, gnd, pcbnew.B_Cu, (23.0, gnd_y[0]), (23.0, gnd_y[-1]), 0.8)
    for y in pwr_y:
        track(board, pwr, pcbnew.F_Cu, (21.5, y), (94.5, y), 0.8)
    for y in gnd_y:
        track(board, gnd, pcbnew.B_Cu, (23.0, y), (94.5, y), 0.8)

    # Each LED pad is picked up locally; the via avoids a via-in-pad construction.
    for row, y in enumerate([33.855 + 19.05 * r for r in range(5)]):
        for x, gx in zip(led_x, led_gnd_x):
            via(board, pwr, x, pwr_y[row])
            track(board, pwr, pcbnew.B_Cu, (x, pwr_y[row]), (x, y), 0.4)
            track(board, gnd, pcbnew.B_Cu, (23.0, gnd_y[row]), (gx, gnd_y[row]), 0.4)
            track(board, gnd, pcbnew.B_Cu, (gx, gnd_y[row]), (gx, y), 0.4)

    # J27 is the single LED supply entry.  It feeds the two permanent-area trunks.
    via(board, pwr, 80.5, 114.5)
    track(board, pwr, pcbnew.B_Cu, (80.5, 115.85), (80.5, 114.5), 0.6)
    track(board, pwr, pcbnew.F_Cu, (21.5, 114.5), (80.5, 114.5), 0.8)
    track(board, pwr, pcbnew.F_Cu, (21.5, pwr_y[-1]), (21.5, 114.5), 0.8)
    track(board, gnd, pcbnew.B_Cu, (80.5, 117.85), (80.5, 117.0), 0.6)
    track(board, gnd, pcbnew.B_Cu, (23.0, 117.0), (80.5, 117.0), 0.8)
    track(board, gnd, pcbnew.B_Cu, (23.0, gnd_y[-1]), (23.0, 117.0), 0.8)

    # One intentional +5V and one intentional GND branch per optional cell.
    # These are the only new power crossings of the separation line.
    for row in range(5):
        y5 = 35.5 + 19.05 * row
        yg = 39.5 + 19.05 * row
        track(board, pwr, pcbnew.F_Cu, (94.5, pwr_y[row]), (94.5, y5), 0.5)
        via(board, pwr, 104.042, y5)
        track(board, pwr, pcbnew.F_Cu, (94.5, y5), (104.042, y5), 0.5)
        track(board, pwr, pcbnew.B_Cu, (104.042, y5), (104.042, 37.0 + 19.05 * row), 0.5)

        via(board, gnd, 94.5, yg)
        via(board, gnd, 106.683, yg)
        track(board, gnd, pcbnew.B_Cu, (94.5, gnd_y[row]), (94.5, yg), 0.5)
        track(board, gnd, pcbnew.F_Cu, (94.5, yg), (106.683, yg), 0.5)
        track(board, gnd, pcbnew.B_Cu, (106.683, yg), (106.683, 37.483 + 19.05 * row), 0.5)

    board.BuildConnectivity()
    pcbnew.SaveBoard(str(args.output), board)
    print("power_topology=added")
    print("main_width_mm=0.8")
    print("branch_width_mm=0.4/0.5")
    print("optional_power_crossings=10")


if __name__ == "__main__":
    main()
