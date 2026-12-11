"""Add rule-area keepouts along the break line, leaving only tab windows."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import pcbnew

def mm(v): return pcbnew.FromMM(v)
def pt(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

def add_keepout(board, layer, ys):
    z=pcbnew.ZONE(board); z.SetLayer(layer); z.SetIsRuleArea(True)
    z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(True); z.SetDoNotAllowZoneFills(True)
    poly=pcbnew.SHAPE_POLY_SET(); poly.NewOutline()
    for x,y in ((95.7,20.6),(96.9,20.6),(96.9,114.6),(95.7,114.6)): poly.Append(pt(x,y),0)
    for y in ys:
        poly.NewHole()
        for x,yy in ((95.7,y-.9),(96.9,y-.9),(96.9,y+.9),(95.7,y+.9)): poly.Append(pt(x,yy),0)
    z.SetOutline(poly); board.Add(z)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',type=Path,required=True); ap.add_argument('--output',type=Path,required=True); ap.add_argument('--manifest',type=Path,required=True); a=ap.parse_args()
    b=pcbnew.LoadBoard(str(a.input)); ys=sorted({round(s['start'][1],4) for s in json.loads(a.manifest.read_text(encoding='utf-8'))['tracks']})
    # Existing experimental COL4 fanouts are deliberately left routable.
    add_keepout(b,pcbnew.F_Cu,ys); add_keepout(b,pcbnew.B_Cu,ys)
    pcbnew.SaveBoard(str(a.output),b); print(f'keepout_windows={len(ys)}')
if __name__=='__main__': main()
