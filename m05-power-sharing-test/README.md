# M05 power-sharing test

Unabhängiges Modell- und Netlist-Projekt zur Prüfung der priorisierten
Dreiquellen-Leistungsaddition. Es verändert keine produktiven Hardware-,
Firmware- oder PCB-Dateien.

## Ausführung

Mit Python 3:

```text
python scripts/simulate.py --out results
```

Das Skript verwendet ausschließlich die Python-Standardbibliothek und erzeugt
CSV-Dateien sowie SVG-Diagramme. Die Netlisten unter `netlists/` wurden mit
ngspice-47 tatsächlich ausgeführt. Die Ergebnisse und Logs liegen unter
`results/`; statische SVG-Auszüge unter `plots/`.

## Modellgrenze

Das Funktionsmodell beschreibt drei entkoppelte Einspeiser als spannungs-
abhängige Stromquellen mit Sollwert, endlichem Droop-Widerstand, Stromlimit
und idealisierter Rückstromsperre. Es ist geeignet, die statische Hypothese
und Quellenwechsel zu falsifizieren, ersetzt aber keine Transistor-/Regler-
und Stabilitätssimulation. A1/A2-Herstellerreglermodelle, USB-C, NTC,
Einzelzellüberwachung, M07 und Recovery sind nicht enthalten.

## Struktur

- `models/`: Modellbeschreibung
- `netlists/`: reproduzierbare ngspice-Netlisten
- `scripts/simulate.py`: statische und dynamische Funktionssimulation
- `tests/`: erwartete Akzeptanzkriterien
- `results/`, `plots/`: erzeugte Artefakte (bei Ausführung)
