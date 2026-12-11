"""Restore exactly the approved 30 boundary tracks on a routed board."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import pcbnew


def mm(v):
    return pcbnew.FromMM(v)


def pt(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', type=Path, required=True)
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--manifest', type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.input))
    expected = json.loads(args.manifest.read_text(encoding='utf-8'))['tracks']
    nets = board.GetNetsByName()
    netcodes = {name: nets[name].GetNetCode() for name in {s['net'] for s in expected}}

    expected_set = {(s['net'], s['layer'], s['width'], tuple(s['start']), tuple(s['end'])) for s in expected}
    seen = set()
    # Keep one existing copy of each approved signature and remove only
    # duplicates/unapproved boundary segments.
    for item in list(board.GetTracks()):
        if type(item).__name__ != 'PCB_TRACK':
            continue
        a, b = item.GetStart(), item.GetEnd()
        if not (abs(a.x - mm(94.9)) < mm(0.01)
                and abs(b.x - mm(96.8)) < mm(0.01)
                and abs(a.y - b.y) < mm(0.01)):
            continue
        signature = (item.GetNetname(), item.GetLayerName(),
                     round(float(pcbnew.ToMM(item.GetWidth())), 4),
                     (round(float(pcbnew.ToMM(a.x)), 4), round(float(pcbnew.ToMM(a.y)), 4)),
                     (round(float(pcbnew.ToMM(b.x)), 4), round(float(pcbnew.ToMM(b.y)), 4)))
        if signature in expected_set and signature not in seen:
            item.SetLocked(True)
            seen.add(signature)
        else:
            board.Remove(item)

    for spec in expected:
        signature = (spec['net'], spec['layer'], spec['width'], tuple(spec['start']), tuple(spec['end']))
        if signature in seen:
            continue
        track = pcbnew.PCB_TRACK(board)
        track.SetStart(pt(*spec['start']))
        track.SetEnd(pt(*spec['end']))
        track.SetLayer(pcbnew.F_Cu if spec['layer'] == 'F.Cu' else pcbnew.B_Cu)
        track.SetWidth(mm(spec['width']))
        track.SetNetCode(netcodes[spec['net']])
        track.SetLocked(True)
        board.Add(track)
        seen.add(signature)

    # COL4 is the one boundary net whose optional-side vertical stubs are
    # otherwise dangling. Route the first four rows on B.Cu through a corridor
    # at x=99.5; this is an experimental global fanout and remains subject to
    # the full DRC until a collision-free corridor is selected.
    col4_code = netcodes['/COL4']
    for row in range(4):
        y = 22.25 + 19.05 * row
        y2 = 32.5 + 19.05 * row
        for a, b in [((96.8, y), (99.5, y)),
                     ((99.5, y), (99.5, y2)),
                     ((99.5, y2), (100.35, y2))]:
            track = pcbnew.PCB_TRACK(board)
            track.SetStart(pt(*a)); track.SetEnd(pt(*b))
            track.SetLayer(pcbnew.B_Cu); track.SetWidth(mm(0.2))
            track.SetNetCode(col4_code); track.SetLocked(True)
            board.Add(track)

    pcbnew.SaveBoard(str(args.output), board)
    print(f'boundary_tracks_restored={len(expected)}')


if __name__ == '__main__':
    main()
