"""Test mixed-layer permanent/optional LED power planes."""
from __future__ import annotations
import argparse
from pathlib import Path
import pcbnew

def mm(v): return pcbnew.FromMM(v)
def vec(x, y): return pcbnew.VECTOR2I(mm(x), mm(y))

def track(board, net, layer, a, b, width=0.3):
    t = pcbnew.PCB_TRACK(board); t.SetStart(vec(*a)); t.SetEnd(vec(*b))
    t.SetLayer(layer); t.SetWidth(mm(width)); t.SetNetCode(net.GetNetCode())
    t.SetLocked(True); board.Add(t)

def via(board, net, x, y):
    v = pcbnew.PCB_VIA(board); v.SetPosition(vec(x, y))
    v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); v.SetWidth(mm(1.0)); v.SetDrill(mm(0.5))
    v.SetNetCode(net.GetNetCode()); v.SetLocked(True); board.Add(v)

def zone(board, net, layer, left, top, right, bottom):
    z = pcbnew.ZONE(board); z.SetLayer(layer); z.SetNetCode(net.GetNetCode())
    z.SetLocalClearance(mm(0.2)); poly = pcbnew.SHAPE_POLY_SET(); poly.NewOutline()
    for p in ((left, top), (right, top), (right, bottom), (left, bottom)):
        poly.Append(vec(*p), 0)
    z.SetOutline(poly); board.Add(z)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--input', type=Path, required=True)
    ap.add_argument('--output', type=Path, required=True); args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.input)); nets = board.GetNetsByName()
    pwr, gnd = nets['/+5V_LED'], nets['/GND']
    for item in list(board.GetTracks()):
        if item.GetNetname() in ('/+5V_LED', '/GND') and not item.IsLocked(): board.Remove(item)

    # Permanent 5x4: +5V on F.Cu, GND on B.Cu.
    zone(board, pwr, pcbnew.F_Cu, 21.0, 21.0, 95.0, 118.0)
    zone(board, gnd, pcbnew.B_Cu, 21.0, 21.0, 95.0, 118.0)
    # Optional cells: swap plane layers to keep local pad escapes short.
    for row in range(5):
        top, bottom = 20.5 + 19.05 * row, 38.55 + 19.05 * row
        zone(board, pwr, pcbnew.B_Cu, 97.2, top, 114.5, bottom)
        zone(board, gnd, pcbnew.F_Cu, 97.2, top, 114.5, bottom)

    # Permanent +5V pickup at capacitor pad 1; bottom row uses the known
    # LED19 escape around the ROW4 vertical.
    for row in range(5):
        cy = 31.5 + 19.05 * row
        for col, cx in enumerate([36.275, 55.325, 74.375, 93.425]):
            if row == 4 and col == 2:
                via(board, pwr, 66.4, 112.0)
                track(board, pwr, pcbnew.B_Cu, (64.9, 110.055), (64.9, 111.0), 0.3)
                track(board, pwr, pcbnew.B_Cu, (64.9, 111.0), (66.4, 112.0), 0.3)
            else:
                dx, dy = (0.0, 1.5) if col == 3 else (1.5, 0.0)
                if row == 4: dy = 2.5
                via(board, pwr, cx + dx, cy + dy)
                track(board, pwr, pcbnew.B_Cu, (cx, cy), (cx + dx, cy + dy), 0.3)

    # Optional +5V lands directly on its B.Cu island; optional GND picks up
    # the local capacitor pad through one via to the F.Cu island.
    for row in range(5):
        cy = 31.5 + 19.05 * row
        via(board, gnd, 109.4, cy)
        track(board, gnd, pcbnew.B_Cu, (110.925, cy), (109.4, cy), 0.3)

    # Recreate the ten existing power tab segments, then transition each
    # layer to the corresponding optional plane just outside the break zone.
    for row, y in enumerate([29.5 + 19.05 * r for r in range(5)]):
        track(board, pwr, pcbnew.F_Cu, (94.9, y), (96.8, y), 0.6)
        track(board, gnd, pcbnew.B_Cu, (94.9, y), (96.8, y), 0.6)
        via(board, pwr, 97.4, y); track(board, pwr, pcbnew.F_Cu, (96.8, y), (97.4, y), 0.3)
        via(board, gnd, 98.8, y); track(board, gnd, pcbnew.B_Cu, (96.8, y), (98.8, y), 0.3)

    # J27 is bottom-side SMT; transition +5V to the permanent F.Cu plane.
    via(board, pwr, 82.0, 115.85)
    track(board, pwr, pcbnew.B_Cu, (80.5, 115.85), (82.0, 115.85), 0.5)
    pcbnew.SaveBoard(str(args.output), board)
    print('mixed_power_planes=created')

if __name__ == '__main__': main()
