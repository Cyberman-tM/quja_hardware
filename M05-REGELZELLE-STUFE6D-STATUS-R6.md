# M05 – Stufe 6d: zwei verbleibende Herstellermodelle testen

Stand: 12.12.2026  
Status: **BLOCKIERT – kein Kandidat liefert einen vollständig auswertbaren Hersteller-Referenzlauf**

## Umfang

Es wurden ausschließlich die beiden im Auftrag genannten Originalmodelle
getestet. TPS62933 und TPS62933P wurden nicht erneut ausgeführt. Es wurden
keine Ersatzmodelle, keine neuen Regler, keine neue Regelzelle und keine
Änderung an einer Hersteller-LIB verwendet.

Simulator: `C:\Tools\ngspice\bin\ngspice_con.exe`, ngspice 47, KLU,
Build 11.08.2026. In beiden Befehlsdateien wurde vor dem Einlesen des
Originalmodells gesetzt:

```text
set ngbehavior=psa
source <testdeck>
```

Beide Logs bestätigen `Compatibility modes selected: ps a`.

## Modellidentität und Referenzpunkte

| Kandidat | Originalarchiv / SHA-256 | Original-`.SUBCKT`-Pinfolge | TI-Testbench-Betriebspunkt |
|---|---|---|---|
| TPS62130 | `SLVM436C.ZIP` / `2E2E8ABE16D4EDFB3712487CC78BAF418510928E7358470B7C1517637EF5CACA` | `PVIN1 PVIN2 AVIN EN SS_TR DEF FSW PGND2 PGND1 ETPAD AGND PG FB VOS SW3 SW2 SW1` | 12 V Eingang, 3,32 V Ausgang, 3 A Last; im TI-DSN als Testbench-Konfiguration dokumentiert |
| TPS563300 | `SLUM820.ZIP` / `CD9D51162229F425891B97C09A84AE218DF6089B687E2F21D5970195F559EDBF` | `BST EN FB GND NC0 NC1 SW VIN` | 24 V Eingang, 5 V Ausgang, 3 A Last; im TI-DSN als Testbench-Konfiguration dokumentiert |

Die Archive wurden nur temporär entpackt und nach dem Lauf entfernt. Die
Original-LIBs wurden nicht versioniert. Die Testdecks enthalten jeweils den
zugehörigen Original-`.include`, die Modellpinfolge und eine externe
Buck-Referenzbeschaltung am jeweiligen TI-Testbench-Arbeitspunkt; sie sind
keine Schaltung des quja-Regelzellenentwurfs.

## TPS62130 – genau ein Lauf

Deck: `m05-regelzelle-test/stufe6d/tps62130_ngspice_psa.cir`  
Log: `m05-regelzelle-test/stufe6d/tps62130_ngspice_psa.log`

Verwendet wurden 12 V Eingang, 4,7 µH, 12,5 µF Ausgangskapazität gemäß
TI-Testbench-Hinweis, 31,6 kΩ/10 kΩ FB-Teiler, 1,1067 Ω Last (3 A), 0,5 nF
Softstart und die modellseitigen Steuerpins gemäß Pinfolge.

Ergebnis: ngspice beendet die Transientenanalyse mit `No. of Data Rows:
20935`; es gibt keinen Konvergenzabbruch und das Log bestätigt `ps a`. Der
Deck-Messausdruck enthält jedoch irrtümlich `v(VOS)`, obwohl der externe
Knoten nach der XU1-Verbindung `VOUT` heißt. Dadurch entstehen `Error: no such
vector VOS` und die `wrdata`-Ausgabe wird nicht erzeugt. Der Simulationslauf
selbst wurde nicht wiederholt, weil genau ein Lauf pro Kandidat beauftragt war.

Damit ist die reine Modellladung und Transientenbeendigung nachgewiesen, aber
kein belastbarer Ausgangswert, Verlauf oder Leistungsnachweis aus diesem Lauf
ableitbar. Status für eine nutzbare Referenzsimulation: **nicht bestanden**.

## TPS563300 – genau ein Lauf

Deck: `m05-regelzelle-test/stufe6d/tps563300_ngspice_psa.cir`  
Log: `m05-regelzelle-test/stufe6d/tps563300_ngspice_psa.log`  
Teilrohdatei: `m05-regelzelle-test/stufe6d/tps563300_ngspice_psa.csv`

Verwendet wurden 24 V Eingang, 10 µH, 100 µF Ausgangskapazität, 52,3 kΩ/10 kΩ
FB-Teiler und 1,6667 Ω Last (3 A), Bootstrap-Kondensator sowie die beiden
modellseitigen NC-Pins gemäß Original-Pinfolge.

Ergebnis: `Compatibility modes selected: ps a` wird bestätigt. Der Lauf
bricht bei `102 µs` und `timestep = 2.5e-20` am internen Modellknoten
`xu1.isample` ab. Vorher meldet ngspice singuläre interne ABM-Matrixknoten
sowie fehlgeschlagenes gmin- und source-stepping. Die CSV enthält deshalb nur
Teilrohwerte bis zum Abbruch; es gibt keinen stationären Ausgangswert und
keinen vollständigen Leistungsnachweis. Status: **BLOCKIERT**.

## Vergleich und Schlussfolgerung

| Kandidat | Modell geladen | Transientenlauf | Auswertbarer Referenznachweis |
|---|---:|---:|---:|
| TPS62130 | ja | formal beendet | nein – fehlerhafte externe Messvektor-Referenz, keine Rohdatei |
| TPS563300 | ja | nein – `xu1.isample`, 102 µs | nein |

Keiner der beiden Kandidaten erfüllt damit die Stufe-6d-Erfolgskriterien
„abgeschlossener, plausibler und auswertbarer Hersteller-Referenzlauf“.
Weitere TI-Regler oder zusätzliche Versuche werden nicht gestartet. Als
grundsätzlich andere spätere Ansätze bleiben nur eine praktisch verfügbare
Hersteller-Simulationsumgebung bzw. ein unabhängiger Mess-/Prototypentest;
beides wird hier nicht begonnen. Das Ergebnis ist kein Hardware- oder
Architekturnachweis.
