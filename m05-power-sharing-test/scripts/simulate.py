#!/usr/bin/env python3
"""Reproducible standard-library functional model for M05.

This is not a transistor or manufacturer-regulator SPICE model.
"""
from __future__ import annotations
import argparse, csv, math
from pathlib import Path

VSET = (4.6, 4.3, 4.0)
RDR = (0.6, 0.6, 0.6)
DEFAULT_ILIM = (0.5, 0.5, 0.5)

def clamp(x, lo, hi):
    return max(lo, min(hi, x))

def currents(vbus, limits=DEFAULT_ILIM):
    return tuple(clamp((s-vbus)/r, 0.0, lim) for s, r, lim in zip(VSET, RDR, limits))

def solve(load, limits=DEFAULT_ILIM, mode="current"):
    """Return the highest valid operating point, or None.

    Constant-power cases are scanned for roots because the power curve can
    have zero, one, or multiple intersections. At the exact total current
    limit the voltage is intentionally reported at the top edge of the
    possible interval, not as a uniquely stable operating point.
    """
    def residual(v):
        demand = load/v if mode == "power" and v > 1e-9 else load
        return sum(currents(v, limits)) - demand
    hi = max(VSET) + 0.2
    if mode == "current":
        total = sum(limits)
        if load > total + 1e-9: return None
        if abs(load-total) <= 1e-9:
            v = min(s-r*l for s,r,l in zip(VSET,RDR,limits) if l > 0)
            return v, currents(v, limits), 0.0
        lo = 0.01
        for _ in range(100):
            mid = (lo + hi) / 2
            if residual(mid) > 0: lo = mid
            else: hi = mid
        v = (lo + hi) / 2
        return v, currents(v, limits), residual(v)
    # Constant-power: find all sign changes, then select the high-voltage root.
    grid=[0.01 + i*(hi-0.01)/20000 for i in range(20001)]
    vals=[residual(v) for v in grid]; roots=[]
    for a,b,fa,fb in zip(grid,grid[1:],vals,vals[1:]):
        if fa == 0: roots.append(a)
        elif fa*fb < 0:
            lo,top=a,b
            for _ in range(80):
                mid=(lo+top)/2
                if residual(lo)*residual(mid) <= 0: top=mid
                else: lo=mid
            roots.append((lo+top)/2)
    if not roots: return None
    v=max(roots)
    return v, currents(v, limits), residual(v)

def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

def svg(path, title, xlab, ylab, series, xmin, xmax, ymin, ymax):
    path.parent.mkdir(parents=True, exist_ok=True)
    W,H,L,B = 900,480,72,48
    def X(x): return L+(x-xmin)/(xmax-xmin)*(W-L-24)
    def Y(y): return H-B-(y-ymin)/(ymax-ymin)*(H-B-24)
    colors=("#b2182b","#2166ac","#4d9221","#762a83")
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">',
         '<rect width="100%" height="100%" fill="white"/>',f'<text x="20" y="25" font-family="sans-serif" font-size="18">{title}</text>',
         f'<text x="{W//2}" y="{H-8}" text-anchor="middle" font-family="sans-serif">{xlab}</text>',
         f'<text transform="translate(16 {H//2}) rotate(-90)" text-anchor="middle" font-family="sans-serif">{ylab}</text>',
         f'<line x1="{L}" y1="{Y(ymin)}" x2="{W-24}" y2="{Y(ymin)}" stroke="black"/><line x1="{L}" y1="{Y(ymin)}" x2="{L}" y2="{Y(ymax)}" stroke="black"/>']
    for idx,(name,pts) in enumerate(series):
        d=" ".join((f"{X(x):.1f},{Y(y):.1f}" for x,y in pts))
        out.append(f'<polyline points="{d}" fill="none" stroke="{colors[idx%len(colors)]}" stroke-width="2"/>')
        out.append(f'<text x="{W-180}" y="{50+idx*18}" fill="{colors[idx%len(colors)]}" font-family="sans-serif">{name}</text>')
    out.append('</svg>'); path.write_text("\n".join(out), encoding="utf-8")

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--out", default="results"); a=ap.parse_args(); out=Path(a.out); plots=Path("plots")
    loads=(.1,.4,.5,.75,1.0,1.2,1.5,1.6)
    rows=[]
    for load in loads:
        z=solve(load)
        row={"load_A":load,"status":"ok" if z else "undervoltage"}
        if z:
            v,ii,_=z; row.update(bus_V=v,source1_A=ii[0],source2_A=ii[1],source3_A=ii[2],sum_A=sum(ii))
        else: row.update(bus_V="",source1_A="",source2_A="",source3_A="",sum_A="")
        rows.append(row)
    fields=list(rows[0]); write_csv(out/"static_constant_current.csv",rows,fields)
    ok=[r for r in rows if r["status"]=="ok"]
    svg(plots/"current_share.svg","M05: Quellenstrom gegen Konstantstromlast","Last [A]","Quellenstrom [A]",
        [(f"Quelle {i}",[(r["load_A"],r[f"source{i}_A"]) for r in ok]) for i in (1,2,3)],0,1.6,0,.55)
    svg(plots/"bus_voltage.svg","M05: Zwischenkreisspannung","Last [A]","Bus [V]",
        [("Zwischenkreis",[(r["load_A"],r["bus_V"]) for r in ok])],0,1.6,3.5,4.7)
    loss=[]; eff=[]
    for r in ok:
        ii=[r[f"source{i}_A"] for i in (1,2,3)]; pbus=r["bus_V"]*r["load_A"]; ploss=sum(i*i*rr for i,rr in zip(ii,RDR))
        loss.append((r["load_A"],ploss)); eff.append((r["load_A"],100*pbus/(pbus+ploss)))
    svg(plots/"path_loss.svg","M05: Modellierte Droop-Verluste","Last [A]","Verlust [W]",[("Einspeisepfade",loss)],0,1.6,0,.5)
    svg(plots/"efficiency.svg","M05: Modellwirkungsgrad ohne Wandlerverluste","Last [A]","Wirkungsgrad [%]",[("Quellenmodell",eff)],0,1.6,85,101)
    pows=[]
    for p in (.5,1.0,2.0,3.0,4.0,5.0,6.0,7.0):
        z=solve(p,mode="power"); pows.append({"power_W":p,"status":"ok" if z else "undervoltage", "bus_V":z[0] if z else "", "source1_A":z[1][0] if z else "", "source2_A":z[1][1] if z else "", "source3_A":z[1][2] if z else ""})
    write_csv(out/"static_constant_power.csv",pows,list(pows[0]))
    matrix=[]
    combinations=((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1),(0,0,0))
    for combo in combinations:
        for usb1 in (.1,.5,1.5,3.0):
            for usb2 in (.1,.5,1.5,3.0):
                lim=tuple((usb1 if i==0 else usb2 if i==1 else .5)*enabled for i,enabled in enumerate(combo))
                z=solve(1.0,lim); matrix.append({"combo":"".join(map(str,combo)),"usb1_limit_A":usb1,"usb2_limit_A":usb2,"status":"ok" if z else "undervoltage","bus_V":z[0] if z else "","source1_A":z[1][0] if z else "","source2_A":z[1][1] if z else "","source3_A":z[1][2] if z else ""})
    write_csv(out/"source_combination_matrix.csv",matrix,list(matrix[0]))
    # Explicit Euler-like event trace, solving each sample electrically.
    dyn=[]
    for n in range(0,1201):
        t=n*1e-5; load=.5 if t<.002 or t>=.008 else 1.2; z=solve(load)
        dyn.append({"time_s":t,"load_A":load,"bus_V":z[0] if z else "","source1_A":z[1][0] if z else "","source2_A":z[1][1] if z else "","source3_A":z[1][2] if z else ""})
    write_csv(out/"dynamic_load_step.csv",dyn,list(dyn[0]))
    svg(plots/"dynamic_step.svg","M05: Lastsprung (quasi-statisches Funktionsmodell)","Zeit [s]","Wert",
        [("Bus [V]",[(r["time_s"],r["bus_V"]) for r in dyn]),("Last [A]",[(r["time_s"],r["load_A"]) for r in dyn])],0,.012,0,5)
    print(f"wrote {len(rows)} static and {len(dyn)} dynamic samples to {out}")

if __name__ == "__main__": main()
