# M05 – Stufe 6f: zeitgewichtete TPS62130-Rohdatenauswertung

Stand: 13.12.2026  
Status: **Nachauswertung abgeschlossen – stationäre Leistungsbilanz für den
ausgewerteten Referenzarbeitspunkt plausibel**

## Umfang und Datenquelle

Es wurde keine Simulation gestartet, kein `run` ausgeführt und weder Modell
noch Testdeck geändert. Verwendet wurde ausschließlich der bereits archivierte
Stufe‑6e-Rohdatensatz:

- Archiv: `m05-regelzelle-test/stufe6e/tps62130_psa_corrected_artifacts.zip`
- ZIP-SHA-256: `80A4136B3C2D1973A75D88DAF4DDB556C61A4132393025D3470F9288963548D1`
- RAW-Eintrag: `tps62130_psa_corrected.raw`
- RAW-Eintrag SHA-256: `2395899539B00CED8037212733CE477D6232E1649833F6C47655359581FFC322`
- 1.462.738 Punkte, Zeitbereich 0–500 µs, 12 Vektoren, alle Werte finite

Das RAW-Archiv ist ein textuelles ngspice-Rohdatenformat trotz der Dateiendung
`.raw`. Der vorhandene ASCII-`wrdata`-Export wurde nicht als Stromquelle der
Auswertung verwendet, weil er die beiden Stromvektoren nicht enthielt.

## Vorzeichen und Berechnung

Aus dem unveränderten korrigierten Deck ergibt sich:

- `V_IN_SENSE VIN_SRC PVIN 0`: `i(v_in_sense)` ist positiv vom Eingang in
  Richtung PVIN und damit der Eingangsstrom.
- `V_LOAD_SENSE VOUT LOAD_SENSE 0`: `i(v_load_sense)` ist positiv von VOUT
  durch den Messsensor in Richtung Last und damit der Last-/Ausgangsstrom.
- Die ASCII-Ausgabe verwendet ausdrücklich `-i(V_IN_SENSE)` und
  `-i(V_LOAD_SENSE)`; das ist eine positive Exportdarstellung und keine
  Begründung für eine nachträgliche Betragsbildung im RAW.

Für jede Größe wurde mit variablen Simulationszeitschritten trapezintegriert.
Die Fenstergrenzen wurden durch lineare Interpolation auf die benachbarten
Rohdatenpunkte gelegt. Für die Leistung wurden punktweise
`Pin(t) = v(PVIN) · i(v_in_sense)` und
`Pout(t) = v(VOUT) · i(v_load_sense)` gebildet und anschließend integriert.

## Ergebnisse

| Fenster | Iin zeitgewichtet | Iout zeitgewichtet | Pin zeitgewichtet | Pout zeitgewichtet | Pout/Pin |
|---|---:|---:|---:|---:|---:|
| 400–450 µs | 0,92685 A | 3,00683 A | 11,1222 W | 10,0057 W | 89,96 % |
| 450–500 µs | 0,93295 A | 3,00655 A | 11,1954 W | 10,0039 W | 89,36 % |
| 450,3649–499,8799 µs, ganze Perioden | 0,92852 A | 3,00655 A | 11,1422 W | 10,0039 W | 89,78 % |

Das letzte Fenster umfasst 134 vollständige erkannte Schaltperioden. Der
dominante Abstand der steigenden Schaltknotenflanken beträgt 369,6 ns; zwei
offensichtliche numerische Schwellen-Rekreuzungen wurden für die
Ganzperiodenabgrenzung verworfen. Im Fenster 450–500 µs lagen die Rohwerte bei
`Iin = 0…3,47264 A` und `SW = −2,90010…11,70536 V`; der Momentanwert am
Laufende ist deshalb kein geeigneter Ersatz für den zeitgewichteten
Eingangsstrom.

Die integrierten Energien im Fenster 450–500 µs betragen 0,559769 mJ Eingang
und 0,500193 mJ Ausgang. Damit verschwindet der frühere scheinbare Faktor von
etwa 40.600: Der im Stufe‑6e-Bericht verwendete Wert `IIN_FINAL = 20,538 µA`
war ein einzelner Ausschalt-/Momentanwert und nicht der Mittelwert über die
Schaltperioden.

## Gemeinsamer Zeitverlauf

Der gemeinsame Zeitverlauf von Schaltknotenspannung und Eingangsstrom über
10 µs (480–490 µs, mehrere Schaltperioden) ist abgelegt als:

- `m05-regelzelle-test/stufe6f/tps62130_sw_iin_480_490us.svg`
- `m05-regelzelle-test/stufe6f/tps62130_sw_iin_480_490us.csv`

Die reproduzierbare Auswertung liegt in
`m05-regelzelle-test/stufe6f/analyze_tps62130_raw.py`; die numerischen Ergebnisse
stehen zusätzlich in
`m05-regelzelle-test/stufe6f/tps62130_time_weighted_results.json`.

## Grenzen und Einordnung

Die Bilanz bezieht sich nur auf die exportierten externen Messpunkte. Ströme
der internen Modellzweige, EN/PG/DEF/FSW-Versorgung, FB-Teiler und mögliche
Änderungen gespeicherter Energie in Eingangs-/Ausgangskondensator und Spule
sind nicht vollständig als eigene Vektoren vorhanden. Daher ist das Ergebnis
eine plausible zeitgewichtete Referenzmodellbilanz für diesen Arbeitspunkt,
keine Hardwareeffizienz, USB-Qualifikation, vollständige Verlustaufteilung
oder Freigabe der Regelzelle.

Der ursprüngliche Bericht `M05-REGELZELLE-STUFE6E-STATUS-R6.md` bleibt als
zeitgenössische Stufe‑6e-Dokumentation unverändert. Diese Stufe‑6f-Datei
präzisiert ausschließlich dessen Leistungsbilanzbefund.
