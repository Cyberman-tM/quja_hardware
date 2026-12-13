# M05 – Stufe 7a: TPS62130 bei USB-nahen Eingangsspannungen

Stand: 13.12.2026  
Status: **Drei CV-Referenzläufe abgeschlossen; alle drei Arbeitspunkte regeln im
Originalmodell**

## Umfang und unveränderte Modellbasis

Es wurden genau drei getrennte ngspice-47-Transientenläufe ausgeführt. Es gab
keine externe Stromregelung, keine Rückstromsperre, keine USB-Steuerlogik und
keine Änderung der TI-LIB. Die Testschaltung ist eine isolierte CV-
Referenzschaltung, nicht die quja-Regelzelle.

- TI-Quelle: `SLVM436C.ZIP`, offizieller Download `https://www.ti.com/lit/zip/SLVM436`
- ZIP-SHA-256: `2E2E8ABE16D4EDFB3712487CC78BAF418510928E7358470B7C1517637EF5CACA`
- ngspice: 47, KLU, Build 11.08.2026
- Kompatibilität: temporäre lokale Startkonfiguration mit `set ngbehavior=psa`
  vor dem Netlist-Parsing; jedes Log bestätigt `Compatibility modes selected:
  ps a`.
- Originale 17-Pin-Zuordnung: `PVIN PVIN PVIN EN SS_TR DEF FSW 0 0 0 0 PG FB
  VOUT SW SW SW`
- Gemeinsame Werte: 31,6 kΩ/10 kΩ FB-Teiler, rechnerischer Sollwert etwa
  3,328 V, 4,7 µH, 12,5 µF Ausgang, 22 µF Eingang, 0,5 nF Softstart.
  EN und PG wurden jeweils auf den stabilen Eingangspegel gezogen (5 V bzw.
  4 V). Die Lastwiderstände wurden aus 3,328 V/Nennstrom gebildet.

## Zeitgewichtete Auswertung

Die Rohvektoren wurden direkt aus den komprimierten Laufarchiven gelesen. Für
jedes Fenster wurden variable Zeitschritte trapezförmig integriert; die
Fenstergrenzen wurden linear zwischen benachbarten Rohpunkten interpoliert.
`Iin = i(v_in_sense)` und `Iout = i(v_load_sense)` werden mit ihrer im Deck
festgelegten Richtung verwendet. Die Leistungen sind punktweise
`Pin(t)=v(PVIN)·Iin(t)` und `Pout(t)=v(VOUT)·Iout(t)` vor der Integration.
Der Hauptvergleich nutzt 450–500 µs; das benachbarte 400–450-µs-Fenster und
ein auf steigende SW-Flanken abgestimmtes Ganzperiodenfenster wurden ebenfalls
berechnet.

| Test | VIN | Last | VOUT zeitgewichtet | Ripple pp | Iin zeitgewichtet | Pin zeitgewichtet | Pout zeitgewichtet | Pout/Pin |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 5 V | 0,3 A | 3,32734 V | 1,01 mV | 0,20294 A | 1,01468 W | 0,99801 W | 98,36 % |
| B | 5 V | 3,0 A | 3,32735 V | 1,17 mV | 2,22285 A | 11,11423 W | 9,98012 W | 89,80 % |
| C | 4 V | 3,0 A | 3,32735 V | 3,38 mV | 2,75990 A | 11,03960 W | 9,98011 W | 90,40 % |

Die jeweiligen zeitgewichteten Ausgangsströme im Hauptfenster betragen
0,29994 A, 2,99942 A und 2,99942 A. Die Rohstromspitzen liegen bei etwa
0,410 A (A), 3,296 A (B) und 3,270 A (C). Die Ganzperiodenfenster umfassen
jeweils viele vollständige Schaltperioden; die erkannten dominanten Perioden
liegen bei etwa 610 ns (A), 705 ns (B) und 2,261 µs (C). Der 4-V-Lauf zeigt
damit gegenüber 5 V eine erhöhte Restwelligkeit und niedrigere Schaltfrequenz,
aber in diesem Arbeitspunkt weiterhin CV-Regelung.

## Einzelbefunde

### A – 5 V / 0,3 A

Der Leichtlastlauf bleibt im stationären Fenster geregelt. VOUT liegt bei
3,32734 V, IOUT bei 0,29994 A und die zeitgewichtete externe Bilanz bei etwa
98,36 %. Der Schaltknoten reicht von ungefähr −0,705 V bis 4,978 V; die
Schaltperiode beträgt etwa 610 ns. Ein Endwert des Eingangsstroms wurde nicht
als Bilanz verwendet.

### B – 5 V / 3 A

Der Nennlastlauf regelt auf 3,32735 V bei 2,99942 A. Die Restwelligkeit beträgt
etwa 1,17 mVpp, die zeitgewichtete Eingangsleistung 11,114 W und die
Ausgangsleistung 9,980 W. Der Schaltknoten liegt im stationären Fenster bei
−2,872…4,688 V.

### C – 4 V / 3 A

Der Wandler erreicht trotz niedriger Eingangsspannung 3,32735 V bei 2,99942 A.
Die Restwelligkeit steigt auf etwa 3,38 mVpp; Pin beträgt 11,040 W, Pout
9,980 W und das Verhältnis etwa 90,40 %. Der Schaltknoten liegt bei
−2,870…3,685 V und die dominante Periode beträgt etwa 2,261 µs. In diesem
einzelnen 4-V-Arbeitspunkt ist kein Regelverlust/Dropout sichtbar. Das ist
kein Eingangsspannungs-Sweep und keine Aussage über USB-Steckerabfall,
Strombegrenzung oder Dauerbetrieb außerhalb dieses Modellpunkts.

## Artefakte und Grenzen

Die komprimierten Archive enthalten jeweils den vollständigen RAW-Datensatz
und das vollständige ngspice-Log:

- `m05-regelzelle-test/stufe7a/tps62130_5v_03a_artifacts.zip` – SHA-256
  `636964D11AD65D776EBC5B796911CEF50B2B06BA12ACD77CC85E121A7EECF880`
- `m05-regelzelle-test/stufe7a/tps62130_5v_3a_artifacts.zip` – SHA-256
  `7481604E53B4B8386D0897B9B127D09E0896B6A8D8EB56131148978D4463E78A`
- `m05-regelzelle-test/stufe7a/tps62130_4v_3a_artifacts.zip` – SHA-256
  `71F61C50A39E2CEC5AB01853F5A76C633A111055DF1EDAF9DB55D47557F2D0A6`

Decks, Startbefehle, das Auswertungsskript und die JSON-/CSV-Ergebnisse liegen
unter `m05-regelzelle-test/stufe7a/`. Die unkomprimierten RAW-/Log-Dateien
wurden nach der Archivierung entfernt; das Auswertungsskript liest die ZIP-
Archive direkt.

Nicht exportierte interne Modellzweige, FB-Teilerstrom und vollständige
gespeicherte Energieänderungen bleiben Bilanzgrenzen. Die Ergebnisse sind
Referenzmodell- und Arbeitspunktbefunde, keine Hardwareeffizienz, USB-
Konformität, thermische/SOA-Freigabe oder endgültige Reglerauswahl.
