"""Add optional-side break-line keepouts to a KiCad-exported DSN.

This constrains FreeRouting only; the KiCad PCB remains the authoritative
geometry and is checked again after SES import.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--dsn',type=Path,required=True); ap.add_argument('--output',type=Path,required=True); ap.add_argument('--manifest',type=Path,required=True); a=ap.parse_args()
    text=a.dsn.read_text(encoding='utf-8')
    ys=sorted({round(float(s['start'][1]),4) for s in json.loads(a.manifest.read_text(encoding='utf-8'))['tracks']})
    margin=1.2; spans=[]
    low=20.0
    for y in ys:
        high=y-margin
        if high>low: spans.append((low,high))
        low=y+margin
    if low<115.0: spans.append((low,115.0))
    blocks=[]
    for top,bottom in spans:
        y1=int(round(-bottom*1000)); y2=int(round(-top*1000))
        blocks.append(f'    (keepout "" (polygon signal 0  96200 {y1}  97000 {y1}  97000 {y2}  96200 {y2}  96200 {y1}))')
    marker='  (placement\n'
    if marker not in text: raise RuntimeError('DSN placement section not found')
    text=text.replace(marker,'\n'.join(blocks)+'\n'+marker,1)
    a.output.write_text(text,encoding='utf-8'); print(f'dsn_keepouts_added={len(blocks)}')
if __name__=='__main__': main()
