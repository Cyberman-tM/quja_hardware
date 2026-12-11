#!/usr/bin/env python3
"""Summarize ngspice wrdata files for the focused M05 dynamic study."""
from __future__ import annotations
import csv, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
SEGMENTS = [(0.0, .05, "initial"), (.05001, .10, "rise_1"), (.10001, .15, "rise_2"), (.15001, .20, "fall_1"), (.20001, .25, "fall_2")]
TARGETS_CC = [0.25, .75, 1.5, .75, .25]
TARGETS_CP = [1.0, 3.0, 6.0, 3.0, 1.0]

def read_wrdata(path: Path, nvec=5):
    rows=[]
    for line in path.read_text(errors="replace").splitlines():
        if not line.strip() or line.lstrip().startswith("No."): continue
        try: vals=[float(x) for x in line.split()]
        except ValueError: continue
        if len(vals) >= 2*nvec: rows.append([vals[2*i+1] for i in range(nvec)])
    return rows

def settle(values, target, absolute_tol):
    tol=max(abs(target)*.01, absolute_tol)
    for i, v in enumerate(values):
        if all(abs(x-target) <= tol for x in values[i:]): return i, tol
    return None, tol

def summarize(path, mode, source_loss=False):
    rows=read_wrdata(path)
    if not rows: return []
    out=[]
    if source_loss:
        segs=[(0,.1,"normal"),(.10001,.2,"data_off"),(.20001,.25,"data_return")]
        for a,b,name in segs:
            part=[r for r in rows if a <= r[0] <= b]
            if part:
                out.append({"file":path.name,"segment":name,"bus_min_V":min(r[1] for r in part),"bus_max_V":max(r[1] for r in part),"i1_A":sum(r[2] for r in part[-10:])/min(10,len(part)),"i2_A":sum(r[3] for r in part[-10:])/min(10,len(part)),"i3_A":sum(r[4] for r in part[-10:])/min(10,len(part)),"settle_s":""})
        return out
    targets=TARGETS_CC if mode=="CC" else TARGETS_CP
    for (a,b,name),target in zip(SEGMENTS,targets):
        part=[r for r in rows if a <= r[0] <= b]
        if not part: continue
        bus=[r[1] for r in part]; currents=[sum(r[2:5]) for r in part]
        idx,tol=settle(currents,target if mode=="CC" else target/max(bus[-1],1e-9), .005 if mode=="CC" else .01)
        out.append({"file":path.name,"mode":mode,"segment":name,"target":target,"bus_min_V":min(bus),"bus_max_V":max(bus),"current_min_A":min(currents),"current_max_A":max(currents),"settle_tolerance":tol,"settle_s":"" if idx is None else part[idx][0]-a,"note":"persistent oscillation/limit or no settling" if idx is None else ""})
    return out

def main():
    rows=[]
    for name in ("tau_10_C_470_CC.csv","tau_100_C_470_CC.csv","tau_100_C_1000_CC.csv","tau_1_C_470_CC.csv"):
        rows += summarize(RESULTS/name,"CC")
    for name in ("tau_10_C_470_CP.csv","tau_100_C_470_CP.csv","tau_100_C_1000_CP.csv","tau_1_C_470_CP.csv"):
        rows += summarize(RESULTS/name,"CP")
    rows += summarize(RESULTS/"source_recovery_100us_470u.csv","CC",True)
    with (RESULTS/"dynamic_transition_analysis.csv").open("w",newline="",encoding="utf-8") as f:
        keys=sorted({k for r in rows for k in r})
        w=csv.DictWriter(f,fieldnames=keys); w.writeheader(); w.writerows(rows)
    print(f"wrote {len(rows)} transition rows")

if __name__ == "__main__": main()
