# M05 – Stufe 5: Reviewkorrekturen und Einzelzellen-Funktionssimulation

Stand: 12.12.2026. Dies ist ein begrenztes Ergebnis für genau eine
USB-Daten-Regelzelle; keine Gesamtarchitektur-, Hardware- oder
Fertigungsfreigabe.

## Korrekturen

K1/K2: echter begrenzter PI-Arbeitsansatz, fester FB-Teiler 31,6 kΩ/10 kΩ
und RINJ 22 kΩ. K3/K4: LM74702-Q1 entfernt; TPS25947 als Arbeitskandidat
für die Ausgangssperre, FB-Abgriff vor diesem Element. K5: TLV3012B durch
TLV3011B mit Open-Drain ersetzt. K6/R7/R12: definierte Pull-down-/Aus-
Grundzustände, niedrigste I_SEL-Stufe und idealisiertes Startfenster.
R8/R9/R10/R11/R13 wurden als konkrete Arbeitswerte bzw. Modellgrenzen
nachgeführt. Details stehen in `m05-regelzelle-test/NETLIST.md`.

## Herstellerprüfung und Simulation

TPS62933, TPS25947, INA186A1, TLV3011B, TLV703 und LM4040 wurden gegen die
aktuellen TI-Datenblätter geprüft. Die verfügbaren TPS62933-/INA186A1-
Makromodelle sind in ngspice nicht belastbar ausführbar; deshalb verwendet
die Simulation ein separates, endliches Funktionsmodell. Es behauptet keine
Hersteller-Modellwerte, PFM-Stabilität oder reale Bauteilfunktion.

Mit ngspice 47 bestanden:

| Fall | Ergebnis |
|---|---|
| CV, 17,2 Ω | 4,300 V / 250 mA |
| CC, 5,733 Ω | 0,500 A bei 2,8665 V |
| externer Bus 4,8 V, VIN-Verlust | 0 A USB, Reverse-Sperre aktiv, Bus 4,77225 V |

Die Plausibilitätsprüfung umfasst stationäre Ströme, Kapazitätsstrom,
positive Passverlustleistung und getrennte Rückstromabschaltung. Vollständige
Zeitreihen, Logs und Skripte liegen unter
`m05-regelzelle-test/simulation/results/`.

## Grenzen / offen

Nicht nachgewiesen sind die echte TPS62933-PFM-Schleife, Kompensation,
Prebias/Inrush, USB-C-CC/Suspend, TPS25947-SOA/Thermik, MOSFET-SOA,
Toleranzecken, OVP-Verriegelung und Messung am realen Bauteil. Die
Stromabsenkung bleibt bei Konstantleistungslast physikalisch brownout-gefährdet.
