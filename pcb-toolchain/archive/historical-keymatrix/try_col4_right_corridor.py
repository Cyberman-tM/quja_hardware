"""Try a right-side B.Cu fanout for the four optional COL4 boundary links."""
from __future__ import annotations
import argparse
from pathlib import Path
import pcbnew

def mm(v): return pcbnew.FromMM(v)
def pt(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',type=Path,required=True); ap.add_argument('--output',type=Path,required=True); a=ap.parse_args()
    b=pcbnew.LoadBoard(str(a.input)); netmap=b.GetNetsByName(); net=netmap['/COL4']; code=net.GetNetCode(); gnd_code=netmap['/GND'].GetNetCode()
    # Remove only the previous experimental fanout segments, not the five
    # manifest boundary tracks or the existing vertical COL4 stubs.
    remove=[]
    for t in list(b.GetTracks()):
        if t.GetNetname()!='/COL4' or type(t).__name__!='PCB_TRACK': continue
        s,e=t.GetStart(),t.GetEnd()
        if ((abs(s.x-mm(96.8))<mm(.01) and abs(e.x-mm(99.5))<mm(.01)) or
            (abs(s.x-mm(99.5))<mm(.01) and abs(e.x-mm(99.5))<mm(.01)) or
            (abs(s.x-mm(99.5))<mm(.01) and abs(e.x-mm(100.35))<mm(.01))):
            remove.append(t)
        if t.GetNetname()=='/GND' and type(t).__name__=='PCB_TRACK':
            s,e=t.GetStart(),t.GetEnd()
            if (abs(s.x-pcbnew.FromMM(96.8))<pcbnew.FromMM(.01) or abs(e.x-pcbnew.FromMM(96.8))<pcbnew.FromMM(.01)):
                remove.append(t)
    for t in remove: b.Remove(t)
    for row in range(4):
        y=22.25+19.05*row; y2=32.5+19.05*row
        for a1,b1 in [((96.8,y),(104.5,y)),((104.5,y),(104.5,y2)),((104.5,y2),(100.35,y2))]:
            t=pcbnew.PCB_TRACK(b); t.SetStart(pt(*a1)); t.SetEnd(pt(*b1)); t.SetLayer(pcbnew.B_Cu); t.SetWidth(mm(.2)); t.SetNetCode(code); t.SetLocked(True); b.Add(t)
        gc=gnd_code
        for x,yy in ((114.9,y),(114.9,y-8.5)):
            v=pcbnew.PCB_VIA(b); v.SetPosition(pt(x,yy)); v.SetLayerPair(pcbnew.F_Cu,pcbnew.B_Cu); v.SetWidth(mm(.8)); v.SetDrill(mm(.4)); v.SetNetCode(gc); v.SetLocked(True); b.Add(v)
        for a1,b1,layer in [((96.8,y),(114.9,y),pcbnew.F_Cu),((114.9,y),(114.9,y-8.5),pcbnew.F_Cu),((114.9,y-8.5),(109.618,y-8.5),pcbnew.B_Cu),((109.618,y-8.5),(109.618,y+3.17),pcbnew.B_Cu)]:
            t=pcbnew.PCB_TRACK(b); t.SetStart(pt(*a1)); t.SetEnd(pt(*b1)); t.SetLayer(layer); t.SetWidth(mm(.2)); t.SetNetCode(gc); t.SetLocked(True); b.Add(t)
    pcbnew.SaveBoard(str(a.output),b)
    print('col4_right_corridor=created')
if __name__=='__main__': main()
