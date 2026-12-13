# M05 – Stufe 6e: TPS62130-Referenztest mit korrigiertem Testdeck

Stand: 13.12.2026  
Status: **BLOCKIERT – Modell schaltet und regelt, aber die Leistungsbilanz ist physikalisch unplausibel**

## Umfang

Es wurde ausschließlich der beauftragte TPS62130-Referenztest ausgeführt. Es
gab genau einen Transientenlauf mit dem unveränderten originalen TI-Modell.
Keine weiteren Regler, keine Ersatzmodelle und keine Änderung an der
quja-Regelzelle wurden verwendet.

Simulator: `C:\Tools\ngspice\bin\ngspice_con.exe`, ngspice 47, KLU,
Build 11.08.2026. `set ngbehavior=psa` wurde vor `source` gesetzt; das Log
bestätigt `Compatibility modes selected: ps a`.

Originalarchiv: TI `SLVM436C.ZIP`, SHA-256
`2E2E8ABE16D4EDFB3712487CC78BAF418510928E7358470B7C1517637EF5CACA`.
Die originale LIB wurde nicht verändert und nicht ins Repository übernommen.

## Vorprüfung und korrigierte Zuordnung

Die Original-LIB enthält:

```text
.SUBCKT TPS62130_TRANS PVIN1 PVIN2 AVIN EN SS_TR DEF FSW
+ PGND2 PGND1 ETPAD AGND PG FB VOS SW3 SW2 SW1
```

Die korrigierte XU1-Zeile verwendet exakt 17 Positionen:

| Modellpin | externer Knoten | Begründung |
|---|---|---|
| PVIN1 | PVIN | Eingang |
| PVIN2 | PVIN | Eingang |
| AVIN | PVIN | Analogversorgung aus demselben Referenzeingang |
| EN | EN | stabiles 5-V-Enable |
| SS_TR | SS_TR | 0,5-nF-Softstart |
| DEF | 0 | definierter Moduspegel |
| FSW | 0 | definierter Frequenzpegel |
| PGND2 | 0 | Masse |
| PGND1 | 0 | Masse |
| ETPAD | 0 | Masse |
| AGND | 0 | Masse |
| PG | PG | Pull-up auf 5 V |
| FB | FB | Rückkopplung |
| VOS | VOUT | Ausgangs-Sense |
| SW3 | SW | Schaltknoten |
| SW2 | SW | Schaltknoten |
| SW1 | SW | Schaltknoten |

Die frühere 6d-Zeile war dadurch tatsächlich falsch verschoben. Das korrigierte
Deck verwendet 12 V DC und 5 V DC dauerhaft über den gesamten Lauf, nicht die
früheren 100-µs-Pulse. Der TI-Testbench-Arbeitspunkt bleibt 12 V Eingang,
3,32 V Ausgang und 3 A Last. Verwendet wurden 4,7 µH, 12,5 µF, 31,6 kΩ/10 kΩ
FB-Teiler, 0,5 nF Softstart und 1,1067 Ω Last. Die 500-µs-Dauer deckt den
Softstart und das stationäre Auswertefenster ab.

## Messvektoren und Export

Die Last liegt hinter einer echten 0-V-Messquelle `V_LOAD_SENSE`; der Eingang
besitzt `V_IN_SENSE`. Damit sind Eingangs- und Laststrom als Quellenströme
definiert. Das Deck enthält nur einen `run`-Befehl. Der binäre `write`-Export
erfolgt unmittelbar danach und unabhängig von `print`/`wrdata`.

Der Rohdatenvektor-Check mit ngspice bestätigt jeweils 1.462.738 Werte für:
`time`, `v(pvin)`, `v(en)`, `v(ss_tr)`, `v(def)`, `v(fsw)`, `v(fb)`,
`v(vout)`, `v(sw)`, `v(pg)`, `i(v_in_sense)` und `i(v_load_sense)`.

## Lauf und technische Bewertung

Der Lauf beendet die Analyse bei 500 µs mit `1.462.738` Datenpunkten. Es gibt
keinen Konvergenzabbruch, keine Modellwarnung und keinen `No compatibility`
-Befund. Die stationären Werte am Ende beziehungsweise im Fenster 450–500 µs
sind:

| Größe | Ergebnis |
|---|---:|
| `VOUT_FINAL` | 3,32718 V |
| `VOUT_AVG` (450–500 µs) | 3,32735 V |
| `FB_FINAL` | 0,799791 V |
| `IOUT_FINAL` | 3,00640 A |
| `SW` im stationären Fenster | −2,900 V bis 11,705 V |
| `IIN_FINAL` | 20,538 µA |

VOUT, FB, Laststrom und der Schaltknoten zeigen, dass das Modell aktiv schaltet
und die Ausgangsspannung regelt. Die Leistungsbilanz ist jedoch nicht plausibel:

```text
Pout ≈ 3,32718 V × 3,00640 A = 10,003 W
Pin  ≈ 12 V × 20,538 µA   = 0,000246 W
```

Das entspräche rechnerisch einer Ausgangs-/Eingangsleistungsratio von etwa
40.600. Damit liegt ein Modell- oder Modellkompatibilitätslimit vor; der
Transientenabschluss allein ist kein physikalischer Funktionsnachweis. Eine
Hardwareeffizienz oder einen belastbaren Energiefluss darf daraus nicht
abgeleitet werden. Es wurde kein weiterer Versuch gestartet.

## Artefakte

- Deck: `m05-regelzelle-test/stufe6e/tps62130_ngspice_psa_corrected.cir`
- Startkonfiguration: `m05-regelzelle-test/stufe6e/tps62130_psa_corrected_commands.cir`
- Lauf-Log: `m05-regelzelle-test/stufe6e/tps62130_psa_corrected.log`
- Rohvektorprüfung: `m05-regelzelle-test/stufe6e/raw_vectors_check.log`
- Messauswertung aus dem Rohdatensatz: `m05-regelzelle-test/stufe6e/raw_measurements.log`
- Komprimiertes Rohdaten-/Logarchiv: `m05-regelzelle-test/stufe6e/tps62130_psa_corrected_artifacts.zip`

Das Archiv enthält den binären Rohdatensatz, den ASCII-Export und das
vollständige Lauf-Log. Die unkomprimierten Mehrhundert-MB-Dateien wurden nach
der Archivierung entfernt; der Rohdatensatz bleibt im Archiv unverändert
enthalten.
