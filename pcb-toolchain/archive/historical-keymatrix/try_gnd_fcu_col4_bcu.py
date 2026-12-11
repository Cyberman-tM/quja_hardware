"""Experimental split-layer boundary fanout: GND on F.Cu, COL4 on B.Cu."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import pcbnew

def mm(v): return pcbnew.FromMM(v)
def pt(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

def add_track(b,net,layer,a,c,w=.2):
    t=pcbnew.PCB_TRACK(b); t.SetStart(pt(*a)); t.SetEnd(pt(*c)); t.SetLayer(layer); t.SetWidth(mm(w)); t.SetNetCode(net); t.SetLocked(True); b.Add(t)
def add_via(b,net,x,y):
    v=pcbnew.PCB_VIA(b); v.SetPosition(pt(x,y)); v.SetLayerPair(pcbnew.F_Cu,pcbnew.B_Cu); v.SetWidth(mm(.8)); v.SetDrill(mm(.4)); v.SetNetCode(net); v.SetLocked(True); b.Add(v)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',type=Path,required=True); ap.add_argument('--output',type=Path,required=True); ap.add_argument('--manifest',type=Path,required=True); a=ap.parse_args()
    b=pcbnew.LoadBoard(str(a.input)); nm=b.GetNetsByName(); col4=nm['/COL4'].GetNetCode(); gnd=nm['/GND'].GetNetCode()
    expected=json.loads(a.manifest.read_text(encoding='utf-8'))['tracks']
    # Remove old experimental COL4 fanouts and old GND bridges only.
    remove=[]
    for t in list(b.GetTracks()):
        if type(t).__name__!='PCB_TRACK': continue
        s,e=t.GetStart(),t.GetEnd()
        if t.GetNetname()=='/COL4' and ((abs(s.x-mm(96.8))<mm(.01) and (abs(e.x-mm(99.5))<mm(.01) or abs(e.x-mm(102.5))<mm(.01))) or abs(s.x-mm(99.5))<mm(.01) or abs(s.x-mm(102.5))<mm(.01)):
            remove.append(t)
        if t.GetNetname()=='/GND':
            # all four old bridge segments are recognized by their x/y span
            if (abs(s.x-mm(96.8))<mm(.01) or abs(e.x-mm(96.8))<mm(.01)) and abs(s.x-e.x)<mm(.2): remove.append(t)
            elif (abs(s.x-mm(96.7))<mm(.01) or abs(e.x-mm(96.7))<mm(.01)): remove.append(t)
            elif (abs(s.x-mm(114.9))<mm(.01) or abs(e.x-mm(114.9))<mm(.01)): remove.append(t)
    for t in remove: b.Remove(t)
    # Restore exactly one copy of every manifest boundary segment.
    for s in expected:
        found=False
        for t in b.GetTracks():
            if type(t).__name__=='PCB_TRACK' and t.GetNetname()==s['net'] and t.GetLayerName()==s['layer'] and abs(t.GetStart().x-mm(s['start'][0]))<mm(.01) and abs(t.GetEnd().x-mm(s['end'][0]))<mm(.01) and abs(t.GetStart().y-mm(s['start'][1]))<mm(.01):
                t.SetLocked(True); found=True; break
        if not found: add_track(b,nm[s['net']].GetNetCode(),pcbnew.F_Cu if s['layer']=='F.Cu' else pcbnew.B_Cu,s['start'],s['end'],s['width'])
    # COL4 first four rows: B.Cu corridor outside the switch pad.
    for row in range(4):
        y=22.25+19.05*row; y2=32.5+19.05*row
        add_track(b,col4,pcbnew.B_Cu,(96.8,y),(99.5,y))
        add_track(b,col4,pcbnew.B_Cu,(99.5,y),(99.5,y2))
        add_track(b,col4,pcbnew.B_Cu,(99.5,y2),(100.35,y2))
    # GND: short B.Cu pickup, then F.Cu vertical, then B.Cu plane bridge.
    for row in range(4):
        y=29.5+19.05*row; cy=y-8.5
        add_via(b,gnd,98.5,y); add_via(b,gnd,98.5,cy)
        add_track(b,gnd,pcbnew.B_Cu,(96.8,y),(98.5,y))
        add_track(b,gnd,pcbnew.F_Cu,(98.5,y),(98.5,cy))
        add_track(b,gnd,pcbnew.B_Cu,(98.5,cy),(114.9,cy))
        add_track(b,gnd,pcbnew.B_Cu,(114.9,cy),(114.9,y+3.17))
        add_track(b,gnd,pcbnew.B_Cu,(114.9,y+3.17),(109.618,y+3.17))
    pcbnew.SaveBoard(str(a.output),b); print('split_layer_boundary=created')
if __name__=='__main__': main()
