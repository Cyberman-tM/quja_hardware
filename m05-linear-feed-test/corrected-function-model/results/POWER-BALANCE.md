# K1/W2 – stationäre Bilanz und Transienten

Die folgenden Werte stammen aus den tatsächlich ausgeführten Logs bei 40 ms beziehungsweise 80 ms. `I(VUSB)` und `I(VEXT_SRC)` folgen der ngspice-Zweigstromkonvention; ein negatives Vorzeichen bedeutet Quellenabgabe. Die Kondensatorströme werden über die unveränderten 0-V-Messquellen `VCBUS` und `VCOUT` erfasst.

| Fall | Zeitpunkt | VBUS | Laststrom | USB-Quellenstrom | externer Quellenstrom | I(CBUS) | I(COUT) | Einordnung |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| CV 250 mA | 40 ms | 4,30000 V | 0,25000 A | −0,25000 A | ~0 A | 0,4 pA | 3,9 pA | stationär, CV |
| CV 250 mA | 80 ms | 4,30000 V | 0,25000 A | −0,25000 A | ~0 A | −0,7 pA | 5,0 pA | stationär, CV |
| CC 500 mA | 40 ms | 2,86650 V | 0,50000 A | −0,50000 A | ~0 A | 2,7 pA | −2,7 pA | stationär, ILIM |
| CC 500 mA | 80 ms | 2,86650 V | 0,50000 A | −0,50000 A | ~0 A | 0,3 pA | −0,3 pA | stationär, ILIM |
| Quellenverlust | 80 ms | 4,77225 V | 0,27746 A | 0 A | −0,27746 A | — | — | `revok=0`, USB gesperrt |

Für CV und CC beträgt die Eingangsbilanz bei stationärem Zustand jeweils `P_USB = 5 V · (−I(VUSB))`; die Last erhält `P_LAST = VBUS · ILOAD`. Die Differenz ist der im Funktionsmodell implizite Passverlust: etwa 0,175 W bei CV und 1,067 W bei CC. Im Quellenverlustfall wird die externe Bilanz gegen Lastleistung plus 0,1-Ohm-REXT-Verlust geprüft; der USB-Pfad liefert keinen Strom zurück.

Die vollständigen transienten Zeitreihen liegen in den drei CSV-Dateien. Die Plausibilitätsprüfung bewertet stationäre Zeitpunkte, Stromlimit, Kondensatorstrom, Reverse-Sperre und externe Leistungsbilanz. Sie behauptet keine Stabilität, DC-SOA, Thermik oder reale Bauteilfunktion.

Der CV-Lauf benötigte nach fehlgeschlagenem dynamischem und echtem GMIN-
Stepping erfolgreiches Source-Stepping. Dies ist eine numerische
Konvergenzwarnung des Funktionsmodells, kein positiver Nachweis der realen
Reglerstabilität.
