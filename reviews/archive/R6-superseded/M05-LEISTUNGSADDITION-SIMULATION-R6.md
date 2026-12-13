# M05 – Simulation priorisierter Dreiquellen-Leistungsaddition R6

Stand: 11.12.2026. Gezielte Untersuchung, keine Hardware-, Firmware- oder Fertigungsfreigabe. Die 0,6-Ω-Referenz unter `m05-power-sharing-test/` blieb unverändert; ergänzt wurde `variant_0p02_continuous/`.

## Ergebnis A: variable Stromlimits

Ja, im idealisierten 0,02-Ω-Modell lässt sich die gewünschte Priorisierung auch bei individuellen Limits erreichen. Sollwerte blieben 4,6/4,3/4,0 V.

| Last | Limits Quelle 1/2/3 | I1 | I2 | I3 | Bus | Status |
|---:|---:|---:|---:|---:|---:|---|
| 1,0 A | 3,0/0,5/0 A | 1,0 | 0 | 0 | 4,580 V | OK |
| 1,0 A | 0,1/0,5/1,5 A | 0,1 | 0,5 | 0,4 | 3,992 V | OK |
| 1,0 A | 0,5/0,5/0 A | 0,5 | 0,5 | 0 | — | mehrdeutige Gesamtgrenze |
| 1,0 A | 0,1/0,1/0,1 A | 0,1 | 0,1 | 0,1 | — | Unterversorgung |
| 0 A | 3,0/0,5/0,5 A | 0 | 0 | 0 | 4,6 V Solverrandwert | Null-Last |

Der reproduzierte Referenzfehler (`3 A`, `0,5 A`, `1 A` → `0,75/0,25 A`) verschwindet: Quelle 1 liefert 1 A. Das ist eine Eigenschaft des idealisierten Modells, kein Nachweis realer Regler.

## Ergebnis B: Regelgeschwindigkeit und Buskapazität

Die dynamische Simulation wurde über 100 ms verlängert. Konstantstromsprünge (0,5→1,2→0,5 A) und Konstantleistungssprünge (2,5→5,5→2,5 W) wurden für 10 µs/100 µs/1 ms und 100/470/1000 µF ausgeführt.

| τ | Cbus | CC min..max | CP min..max | Beobachtung |
|---:|---:|---:|---:|---|
| 10 µs | 100 µF | 4,300..4,742 V | 4,300..4,743 V | geringes Überschwingen |
| 10 µs | 470 µF | 4,300..4,611 V | 4,300..4,606 V | gering |
| 10 µs | 1000 µF | 4,300..4,600 V | 4,300..4,600 V | gering |
| 100 µs | 100 µF | 4,300..4,997 V | 4,299..5,066 V | deutliches Überschwingen |
| 100 µs | 470 µF | 4,300..4,786 V | 4,300..4,780 V | moderat |
| 100 µs | 1000 µF | 4,300..4,702 V | 4,300..4,698 V | moderat |
| 1 ms | 100 µF | 3,696..7,252 V | −2,56e6..7,737 V | numerisch instabil |
| 1 ms | 470 µF | 4,300..5,156 V | 4,297..5,227 V | Überschwingen |
| 1 ms | 1000 µF | 4,300..5,014 V | 4,299..5,039 V | Überschwingen |

Die 1-ms-/100-µF-/CP-Kombination ist kein physikalisch verwertbarer Zustand: Das negative Minimum ist ein Solver-/Modellartefakt einer instabilen Simulation. Größere Cbus reduziert die Spitzen, während τ und Cbus gemeinsam die Schwingneigung bestimmen.

Eine formale Einschwingzeit mit festem ±1-%-Kriterium wurde nicht als Hardwaregröße ausgegeben: bei instabilen Fällen existiert sie nicht, und bei stabileren Fällen hängt sie vom betrachteten Lastsegment ab. Die vollständigen Zeitreihen liegen als 18 ngspice-CSV-Dateien vor; die 100-ms-Simulationsdauer reicht zur Beurteilung des Endverhaltens dieses idealisierten Modells.

## Python-Korrekturen und Reproduktion

`variant_0p02_continuous/scripts/simulate.py` erkennt das exakte Konstantleistungsmaximum stückweise analytisch, auch bei tangentialem Kontakt ohne Vorzeichenwechsel. `zero_load`, `undervoltage`, `ambiguous_limit` und `ambiguous_maximum` werden getrennt geführt. Python war auf dem Prüfhost nur als Windows-App-Alias vorhanden und konnte nicht gestartet werden; die ngspice-Läufe wurden mit ngspice-47 ausgeführt. Die Python-Korrektur ist für unabhängige Ausführung enthalten.

Alle Netlisten, Logs, CSVs, Diagramme, Skripte und Übergabedokumente liegen in `M05-SIMULATION-CHATGPT-UEBERGABE.zip`.

## Modellgrenzen

Es handelt sich um Sollwert-/Droop-/Limit-Funktionsmodelle ohne Hersteller-IC-Modelle, MOSFETs, Eingangsquellen, USB-C, Thermik, SOA oder reale Rückstrom- und Ausgangskondensatormodelle. Die Ergebnisse sind Hypothesen und ersetzen weder Bauteilauswahl noch Hardwaretest.

## Ergebnis C: gezielte dynamische Nachuntersuchung

Die frühere Lastmatrix wurde nicht wiederholt. Mit denselben Sollwerten und 0,02 Ω wurden nur 10 µs/470 µF, 100 µs/470 µF, 100 µs/1000 µF und 1 ms/470 µF untersucht. Die Konstantstromfolge war 0,25 → 0,75 → 1,5 → 0,75 → 0,25 A, die Konstantleistungsfolge 1 → 3 → 6 → 3 → 1 W; jedes Segment dauerte 50 ms.

Bei 10 µs und 100 µs werden die stationären Stromziele erreicht. Für 100 µs/470 µF lagen die Busminima bei 3,963 V (CC) beziehungsweise 3,962 V (CP), die Maxima bei 4,612 V beziehungsweise 4,617 V. Das langsamere 1-ms-Modell erfüllte bei der 6-W-Stufe das ±1-%-Kriterium nicht und ist als anhaltendes Modell-/Regelproblem markiert.

Für CP wird zusätzlich die ausdrücklich hypothetische Begrenzung `I=P/max(Vbus,3,0 V)` verwendet. Das alte unlimitierte CP-Modell bleibt als `dynamic_parameterized_reference.cir` erhalten; die Begrenzung ist keine Eigenschaft eines realen Wandlers.

Der Quellenverlusttest bei 0,75 A mit 100 µs/470 µF ergab in den letzten 5 ms: Normalbetrieb 0,500/0,250/0,000 A, Daten-USB aus 0,000/0,500/0,250 A, Daten-USB wieder verfügbar 0,500/0,250/0,000 A. Die Batterie wurde nach Wiederkehr vollständig entlastet. Details stehen in `dynamic_transition_analysis.csv`; Zeitreihen und Logs sind in der Übergabe-ZIP enthalten.

