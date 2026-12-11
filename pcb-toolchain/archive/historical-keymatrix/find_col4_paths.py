"""A conservative grid search for optional-column COL4 fanouts."""
from __future__ import annotations
import argparse, heapq, math, json
from pathlib import Path
import pcbnew

STEP=0.25; X0=96.5; X1=114.25; Y0=20.75; Y1=114.25; CLEAR=0.22
def mm(v): return pcbnew.FromMM(v)
def key(x,y,l): return (round(x/STEP),round(y/STEP),l)
def xy(k): return (k[0]*STEP,k[1]*STEP)
def pt(x,y): return pcbnew.VECTOR2I(pcbnew.FromMM(x),pcbnew.FromMM(y))
def dist_point_seg(px,py,ax,ay,bx,by):
    dx=bx-ax; dy=by-ay
    if dx==dy==0:return math.hypot(px-ax,py-ay)
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
    return math.hypot(px-(ax+t*dx),py-(ay+t*dy))

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--board',type=Path,required=True); ap.add_argument('--output',type=Path); ap.add_argument('--manifest',type=Path); a=ap.parse_args()
    b=pcbnew.LoadBoard(str(a.board)); obstacles={0:set(),2:set()}
    def block(layer, x,y,r):
        ix0=max(0,int(math.floor((x-r-X0)/STEP))); ix1=min(int((X1-X0)/STEP),int(math.ceil((x+r-X0)/STEP)))
        iy0=max(0,int(math.floor((y-r-Y0)/STEP))); iy1=min(int((Y1-Y0)/STEP),int(math.ceil((y+r-Y0)/STEP)))
        for ix in range(ix0,ix1+1):
            for iy in range(iy0,iy1+1):
                px=X0+ix*STEP; py=Y0+iy*STEP
                if math.hypot(px-x,py-y)<=r: obstacles[layer].add((ix,iy))
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetNetname()=='/COL4': continue
            pos=p.GetPosition(); x=float(pcbnew.ToMM(pos.x)); y=float(pcbnew.ToMM(pos.y)); sx=float(pcbnew.ToMM(p.GetSize().x)); sy=float(pcbnew.ToMM(p.GetSize().y)); r=max(sx,sy)/2+CLEAR
            for l in (0,2):
                if p.GetLayerSet().Contains(pcbnew.F_Cu if l==0 else pcbnew.B_Cu): block(l,x,y,r)
    for t in b.GetTracks():
        if t.GetNetname()=='/COL4': continue
        l=0 if t.GetLayer()==pcbnew.F_Cu else 2
        a1=t.GetStart(); b1=t.GetEnd(); ax=float(pcbnew.ToMM(a1.x)); ay=float(pcbnew.ToMM(a1.y)); bx=float(pcbnew.ToMM(b1.x)); by=float(pcbnew.ToMM(b1.y)); r=float(pcbnew.ToMM(t.GetWidth()))/2+CLEAR
        for ix in range(int((X1-X0)/STEP)+1):
            for iy in range(int((Y1-Y0)/STEP)+1):
                px=X0+ix*STEP; py=Y0+iy*STEP
                if dist_point_seg(px,py,ax,ay,bx,by)<=r: obstacles[l].add((ix,iy))
    # Keep the fixed boundary entries available as start points.
    paths=[]
    for row in range(4):
        sy=22.25+19.05*row; gy=32.5+19.05*row
        start=(round((96.8-X0)/STEP),round((sy-Y0)/STEP),2); goal=(round((100.35-X0)/STEP),round((gy-Y0)/STEP),2)
        for l in (0,2): obstacles[l].discard(start[:2]); obstacles[l].discard(goal[:2])
        openq=[(0,start)]; came={start:None}; cost={start:0}; found=None
        while openq:
            _,cur=heapq.heappop(openq)
            if cur==goal: found=cur; break
            ix,iy,l=cur
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                nx,ny=ix+dx,iy+dy
                if nx<0 or ny<0 or nx>int((X1-X0)/STEP) or ny>int((Y1-Y0)/STEP) or (nx,ny) in obstacles[l]: continue
                nxt=(nx,ny,l); nc=cost[cur]+(1.0 if dx==0 or dy==0 else 1.414)
                if nc<cost.get(nxt,1e9): cost[nxt]=nc; came[nxt]=cur; heapq.heappush(openq,(nc+math.hypot(nx-goal[0],ny-goal[1]),nxt))
            nl=0 if l==2 else 2; nxt=(ix,iy,nl)
            if (ix,iy) not in obstacles[nl] and cost[cur]+5<cost.get(nxt,1e9): cost[nxt]=cost[cur]+5; came[nxt]=cur; heapq.heappush(openq,(cost[nxt],nxt))
        if not found: print('row',row+1,'no_path'); continue
        path=[]; q=found
        while q is not None:path.append(q);q=came[q]
        path.reverse(); paths.append((row,path)); print('row',row+1,'steps',len(path),'cost',round(cost[found],1),'start',xy(path[0]),'end',xy(path[-1]))
        print(' '.join(f'{xy(q)}/{"F" if q[2]==0 else "B"}' for q in path[::max(1,len(path)//12)]))
    if a.output:
        net=b.GetNetsByName()['/COL4']; code=net.GetNetCode()
        expected=json.loads(a.manifest.read_text(encoding='utf-8'))['tracks'] if a.manifest else []
        have={(t.GetNetname(),t.GetLayerName(),round(float(pcbnew.ToMM(t.GetStart().x)),4),round(float(pcbnew.ToMM(t.GetStart().y)),4)) for t in b.GetTracks()}
        for s in expected:
            if s['net']=='/COL4' and (s['net'],s['layer'],s['start'][0],s['start'][1]) not in have:
                t=pcbnew.PCB_TRACK(b); t.SetStart(pt(*s['start']));t.SetEnd(pt(*s['end']));t.SetLayer(pcbnew.B_Cu);t.SetWidth(pcbnew.FromMM(.2));t.SetNetCode(code);t.SetLocked(True);b.Add(t)
        for row,path in paths:
            y=22.25+19.05*row; y2=32.5+19.05*row
            coords=[(96.8,y,path[0][2])]+[(X0+q[0]*STEP,Y0+q[1]*STEP,q[2]) for q in path[1:-1]]+[(100.35,y2,path[-1][2])]
            last=None
            for (x1,y1,l1),(x2,y2_,l2) in zip(coords,coords[1:]):
                if l1!=l2:
                    v=pcbnew.PCB_VIA(b);v.SetPosition(pt(x1,y1));v.SetLayerPair(pcbnew.F_Cu,pcbnew.B_Cu);v.SetWidth(pcbnew.FromMM(.8));v.SetDrill(pcbnew.FromMM(.4));v.SetNetCode(code);v.SetLocked(True);b.Add(v)
                t=pcbnew.PCB_TRACK(b);t.SetStart(pt(x1,y1));t.SetEnd(pt(x2,y2_));t.SetLayer(pcbnew.F_Cu if l1==0 else pcbnew.B_Cu);t.SetWidth(pcbnew.FromMM(.2));t.SetNetCode(code);t.SetLocked(True);b.Add(t)
            v=pcbnew.PCB_VIA(b);v.SetPosition(pt(100.35,y2));v.SetLayerPair(pcbnew.F_Cu,pcbnew.B_Cu);v.SetWidth(pcbnew.FromMM(.8));v.SetDrill(pcbnew.FromMM(.4));v.SetNetCode(code);v.SetLocked(True);b.Add(v)
        pcbnew.SaveBoard(str(a.output),b); print('col4_astar_board=created')
if __name__=='__main__': main()
