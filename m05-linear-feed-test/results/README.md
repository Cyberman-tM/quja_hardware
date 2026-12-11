# Simulationsergebnisse

> **K1/W2-Korrektur:** Die folgenden Originalergebnisse sind als
> Funktionsnachweis ungültig. K1 zeigte unphysikalische Ströme und
> Reglerausgänge; die Original-Logs und Rohdaten bleiben unverändert. Die
> separat versionierte korrigierte Funktionsmodell-Variante mit Prüfskript liegt
> unter `../corrected-function-model/`.

Die drei ersten Funktionsprüfungen wurden mit ngspice 47 und
`C:\Tools\ngspice\bin\ngspice_con.exe` ausgeführt. Die `case_*.log`-Dateien
enthalten die vollständigen ngspice-Messungen; die kompakte CSV/Markdown-
Zusammenfassung liegt ebenfalls hier. Rohzeitreihen werden wegen des stark
anwachsenden transienten Datenvolumens nur auf ausdrückliche Anforderung
erzeugt:

```text
powershell -ExecutionPolicy Bypass -File .\scripts\run_sweeps.ps1 -KeepRaw
```

Kurzfassung:

| Fall | Bus | Last-/Einspeisestrom | Gate-Spannungen | Ergebnis |
|---|---:|---:|---|---|
| A CV, 250 mA | 4,301 V | 250,1 mA Last | Gate1 4,316 V; Gate2 4,098 V | ungültig: 12,57-A-Hilfsversorgung |
| B CC, 750-mA-Last | 2,877 V | 501,8 mA | Gate1 21,7 mV; Gate2 18,2 mV | ungültig: 19,42 A USB-/ECV-Artefakt |
| C externer Bus 4,8 V | 4,772 V | Eingang ca. 0 A; extern 277,5 mA | Gate1 5,000 V; Gate2 4,772 V | unabhängige Sperre nicht belastbar nachgewiesen |

Die Stromwerte sind Vorzeichen-behaftete ngspice-Zweigströme; für die
Einspeiserichtung ist das Vorzeichen der jeweiligen Spannungsquelle zu
beachten.

Nach Installation von ngspice aus dem Projektverzeichnis:

```text
powershell -ExecutionPolicy Bypass -File .\scripts\run_sweeps.ps1
```

Die erzeugten Logs und CSV-Dateien gehören anschließend in dieses Verzeichnis.

