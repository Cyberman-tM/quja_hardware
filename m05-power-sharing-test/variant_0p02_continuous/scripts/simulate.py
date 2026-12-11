#!/usr/bin/env python3
"""Pure-Python checker for the 0.02-ohm idealized M05 model."""
from __future__ import annotations
import argparse, csv, math
from pathlib import Path

VSET=(4.6,4.3,4.0); R=(.02,.02,.02)

def clamp(x,lo,hi): return max(lo,min(hi,x))
def currents(v, limits): return tuple(clamp((s-v)/r,0.0,lim) for s,r,lim in zip(VSET,R,limits))

def _breakpoints(limits):
    pts={0.0, max(VSET)+.5}
    for s,r,lim in zip(VSET,R,limits):
        if lim>0: pts.add(s); pts.add(s-r*lim)
    return sorted(p for p in pts if p>=0)

def power_maximum(limits):
    """Exact piecewise-quadratic maximum of V*sum(Ik(V))."""
    pts=_breakpoints(limits); cand=[]
    for a,b in zip(pts,pts[1:]):
        x=(a+b)/2; ii=currents(x,limits)
        active=[(s,r) for s,r,lim in zip(VSET,R,limits) if 0 < (s-x)/r < lim]
        const=sum(lim for s,r,lim in zip(VSET,R,limits) if (s-x)/r>=lim)
        A=sum(s/r for s,r in active)+const; B=sum(1/r for s,r in active)
        if B: cand.append(clamp(A/(2*B),a,b))
        cand.extend((a,b))
    vals=[(v,v*sum(currents(v,limits))) for v in cand]
    return max(vals,key=lambda z:z[1]) if vals else (0.0,0.0)

def solve(load, limits, mode="current"):
    total=sum(limits)
    if load==0: return {"status":"zero_load","v":None,"i":(0,0,0)}
    if mode=="current":
        if load>total+1e-9: return {"status":"undervoltage","v":None,"i":()}
        if abs(load-total)<=1e-9: return {"status":"ambiguous_limit","v":None,"i":()}
        lo,hi=0.0,max(VSET)
        for _ in range(120):
            mid=(lo+hi)/2
            if sum(currents(mid,limits))>load: lo=mid
            else: hi=mid
        v=(lo+hi)/2; return {"status":"ok","v":v,"i":currents(v,limits)}
    vmax,pmax=power_maximum(limits)
    if load>pmax+1e-8: return {"status":"undervoltage","v":None,"i":()}
    # Find all roots on each piece, including tangencies without a sign change.
    roots=[]; pts=_breakpoints(limits)
    def f(v): return v*sum(currents(v,limits))-load
    for a,b in zip(pts,pts[1:]):
        fa,fb=f(a),f(b)
        if abs(fa)<1e-8: roots.append(a)
        if abs(fb)<1e-8: roots.append(b)
        if fa*fb<0:
            lo,hi=a,b
            for _ in range(100):
                m=(lo+hi)/2
                if f(lo)*f(m)<=0: hi=m
                else: lo=m
            roots.append((lo+hi)/2)
    roots=sorted(set(round(x,12) for x in roots))
    if not roots: return {"status":"ambiguous_tangent","v":None,"i":()}
    v=max(roots); status="ok" if load < pmax-1e-7 else "ambiguous_maximum"
    return {"status":status,"v":v,"i":currents(v,limits)}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--out',default='results'); a=ap.parse_args(); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for lim in ((3,.5,0),(3,.5,.5),(.1,.5,1.5),(.1,.1,.1),(0,0,0)):
        for load in (0,0.5,1.0,1.5,3.0):
            z=solve(load,lim); rows.append({'load_A':load,'limit1_A':lim[0],'limit2_A':lim[1],'limit3_A':lim[2],'status':z['status'],'bus_V':'' if z['v'] is None else z['v'],'source1_A':'' if not z['i'] else z['i'][0],'source2_A':'' if not z['i'] else z['i'][1],'source3_A':'' if not z['i'] else z['i'][2]})
    with (out/'python_static_check.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
    p=[]
    for lim in ((3,.5,0),(3,.5,.5)):
        vmax,pmax=power_maximum(lim); p.append({'limits_A':','.join(map(str,lim)),'maximum_power_W':pmax,'at_bus_V':vmax})
    with (out/'python_constant_power_maxima.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=p[0]); w.writeheader(); w.writerows(p)
    print(f'wrote {len(rows)} static checks and {len(p)} exact power maxima')
if __name__=='__main__': main()

