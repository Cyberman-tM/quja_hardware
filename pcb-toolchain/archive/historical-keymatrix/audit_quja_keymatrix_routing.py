"""Audit breakaway crossings and LED supply trace inventory."""

from __future__ import annotations

import argparse
import collections
import math
from pathlib import Path

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.board))
    lines = ["# Routing-Audit", "", f"Board: `{args.board.name}`", ""]
    lines += ["## Trennlinienquerungen", "", "Gezählt wird genau ein Schnittpunkt je Leiterbahnsegment mit x=96,2 mm. Die Zeile wird aus der tatsächlichen Schnitt-Y-Koordinate bestimmt; ein langes Segment wird nicht mehreren Zellbereichen zugerechnet.", "", "| Zeile | Anzahl | Netze |", "|---:|---:|---|"]
    row_nets = [collections.Counter() for _ in range(5)]
    total = 0
    protected = 0
    for item in board.GetTracks():
        if type(item).__name__ != "PCB_TRACK":
            continue
        x0, y0 = pcbnew.ToMM(item.GetStart().x), pcbnew.ToMM(item.GetStart().y)
        x1, y1 = pcbnew.ToMM(item.GetEnd().x), pcbnew.ToMM(item.GetEnd().y)
        crosses = (x0 < 96.2 < x1) or (x1 < 96.2 < x0)
        if not crosses and abs(x0 - 96.2) > .001 and abs(x1 - 96.2) > .001:
            continue
        if abs(x1 - x0) < .000001:
            yc = (y0 + y1) / 2
        else:
            yc = y0 + (96.2 - x0) * (y1 - y0) / (x1 - x0)
        row = int((yc - 20.0) // 19.05)
        if not 0 <= row < 5:
            continue
        row_nets[row][item.GetNetname()] += 1
        total += 1
        if abs(x0 - 94.9) < .01 and abs(x1 - 96.8) < .01:
            protected += 1
    for row, nets in enumerate(row_nets):
        lines.append(f"| {row} | {sum(nets.values())} | {', '.join(f'{k} ({v})' for k, v in sorted(nets.items()))} |")
    lines += ["", f"**Gesamt: {total} geometrische Schnittpunkte; davon {protected} geschützte und {total - protected} zusätzliche Querungen.**", "", "Sollwert: exakt 30 geschützte Übergänge. Jede weitere Querung ist ein Routingfehler.", ""]
    lines += ["## LED-Versorgung", "", "| Netz | Segmente | Breiten | Gesamtlänge | Vias |", "|---|---:|---|---:|---:|"]
    for net in ("/ +5V_LED",):
        pass
    for net in ("/+5V_LED", "/GND"):
        widths = collections.Counter(); length = 0.0; count = 0; vias = 0
        for item in board.GetTracks():
            if item.GetNetname() != net:
                continue
            if type(item).__name__ == "PCB_VIA":
                vias += 1
                continue
            count += 1
            widths[round(pcbnew.ToMM(item.GetWidth()), 3)] += 1
            x0, y0 = pcbnew.ToMM(item.GetStart().x), pcbnew.ToMM(item.GetStart().y)
            x1, y1 = pcbnew.ToMM(item.GetEnd().x), pcbnew.ToMM(item.GetEnd().y)
            length += math.hypot(x1 - x0, y1 - y0)
        lines.append(f"| `{net}` | {count} | {dict(widths)} | {length:.1f} mm | {vias} |")
    lines += ["", "### Abschätzung", "", "Bei 25 SK6812 mit 60 mA Worst-Case pro LED ergibt sich 1,5 A. Die aktuelle globale Versorgung besteht überwiegend aus 0,2-mm-Leiterbahnen; nur die fünf Stegsegmente je Netz sind 0,6 mm breit. Für 1 oz Kupfer ist das keine belastbare Freigabe: Stromaufteilung, Temperatur und Spannungsabfall müssen mit einer breiteren Versorgungstrasse bzw. Kupferflächen neu ausgelegt und danach erneut geprüft werden. Der lineare Widerstandsansatz `R = ρ·l/(b·t)` dient nur als Warnindikator, nicht als Fertigungsfreigabe.", ""]
    args.output.write_text("\n".join(lines), encoding="utf-8")
    print(f"crossings={total}")


if __name__ == "__main__":
    main()
