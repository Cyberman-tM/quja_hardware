"""Lock the exact protected separation-line tracks in a PCB candidate."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import pcbnew

def sig(t):
    mm=lambda v: round(float(pcbnew.ToMM(v)), 4)
    return (t.GetNetname(), t.GetLayerName(), round(mm(t.GetWidth()), 4),
            (mm(t.GetStart().x), mm(t.GetStart().y)),
            (mm(t.GetEnd().x), mm(t.GetEnd().y)))

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--board',type=Path,required=True)
    ap.add_argument('--manifest',type=Path,required=True); ap.add_argument('--output',type=Path,required=True)
    a=ap.parse_args(); b=pcbnew.LoadBoard(str(a.board))
    expected={(x['net'],x['layer'],x['width'],tuple(x['start']),tuple(x['end']))
              for x in json.loads(a.manifest.read_text(encoding='utf-8'))['tracks']}
    found=0
    for t in b.GetTracks():
        if type(t).__name__ == 'PCB_TRACK' and sig(t) in expected:
            t.SetLocked(True); found += 1
    if found != len(expected): raise SystemExit(f'locked_tracks=FAIL found={found} expected={len(expected)}')
    pcbnew.SaveBoard(str(a.output), b)
    print(f'locked_tracks=ok count={found}')

if __name__ == '__main__': main()
