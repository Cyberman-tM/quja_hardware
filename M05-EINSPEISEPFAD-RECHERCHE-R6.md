# M05 – Einstellbarer, strombegrenzter Einspeisepfad R6

Stand: 11.12.2026. Gezielte Bauteilrecherche für **einen** 5-V-Einspeisepfad;
keine Entscheidung über die Dreiquellenversorgung, kein Schaltplan und keine
Fertigungsfreigabe. `REQUIREMENTS.md` und `reviews/archive/R6-superseded/M05-M07-ENERGIE-RECHERCHE-R6.md`
bleiben vorrangig.

## Ergebnis

Der beste Ein-Chip-Arbeitskandidat ist **ADI LT3033EUDC#PBF**. Er bietet eine
einstellbare CV-Regelung, 3 A, programmierbare Strombegrenzung, externe
Freigabe und dokumentierten Reverse-Current-Schutz. Er ist jedoch linear:
bei 5 V Eingang und 4,0 V/3 A entstehen ungefähr 3,1 W Verlustleistung
(inklusive typischem GND-Strom), bei 4,6 V/3 A ungefähr 1,3 W. Er ist deshalb
technisch vollständig, aber thermisch und energetisch nur für einen gut
gekühlten Pfad attraktiv.

Für einen effizienteren Pfad ist ein **TPS62133RGTR + MAX17613AATP+T**-Verbund
interessant: der TPS62133 erzeugt die einstellbare Ausgangsspannung, der
MAX17613A übernimmt die kontinuierliche Strombegrenzung und Rückstromsperre.
Der MAX17613A ist für 0,15–3 A spezifiziert; 100 mA ist damit nicht erfüllt.
Der Verbund braucht außerdem bei 5 V Eingang ausreichenden Spannungsabstand,
weil Begrenzer und Kabelverluste vor dem gemeinsamen Bus liegen.

**Keiner der geprüften Standardkandidaten erfüllt ohne Zusatzbereich alle fünf
Stromwerte 100/500/900/1500/3000 mA mit gleichzeitigem CV-Betrieb und
Rückstromsperre.** Für 100 mA ist entweder ein separater Low-Range-Schalter
(z. B. TPS2551-Q1, 100 mA–1,1 A) oder eine eigene Sense-/Regelschleife nötig.

## Vorschlag A – LT3033 als einfacher Referenzpfad

```text
USB 5 V ── Eingangskondensator ── LT3033 ── Bus
                         │
              ADJ: CV-Sollwert 4,0–4,6 V
              ILIM: R_ILIM, SHDN: externe Freigabe
```

Der LT3033 regelt ADJ auf 200 mV. Für die Strombegrenzung gilt die
Herstellerformel `R_ILIM = 2650 · (0,198 V / I_LIMIT) − 14 Ω`.

| Zielstrom | berechneter R_ILIM | Status |
|---:|---:|---|
| 100 mA | 5,22 kΩ | aus Formel abgeleitet, nicht als eigener Grenzwert charakterisiert |
| 500 mA | 1,04 kΩ | aus Formel abgeleitet, nicht als eigener Grenzwert charakterisiert |
| 900 mA | 569 Ω | aus Formel abgeleitet, nicht als eigener Grenzwert charakterisiert |
| 1.500 mA | 336 Ω | nahe Datenblattbeispiel 332 Ω / 1,5 A |
| 3.000 mA | 161 Ω | nahe Datenblattbeispiel 162 Ω / 3 A |

Die Regelung ist ein linearer Normalbetrieb mit sinkender Ausgangsspannung bei
Überlast, kein Hiccup-Konzept. Der Datenblattnachweis für die programmierbare
Grenze liegt explizit bei 1,5 A und 3 A; 100/500/900 mA bleiben Messwerte, bis
die tatsächliche Genauigkeit und Stabilität mit dem realen Layout geprüft sind.
Der LT3033 begrenzt den Rückstrom bei erzwungenem höherem OUT laut Datenblatt
auf typischerweise unter 30 µA, bei geerdetem IN auf unter 5 µA.

**Rechenwerte:** bei 5 V Eingang und 3 A sind etwa 1,3 W bei 4,6 V bzw. 3,1 W
bei 4,0 V zu erwarten. Die ideale Nutzwirkungsgradgrenze ist damit 92 % bzw.
80 %; reale Werte liegen wegen GND-Strom und Regelabweichung etwas darunter.
Bei 100 mA und 4,0 V sind es nur etwa 0,10 W.

**Bauteile:** LT3033EUDC#PBF, Keramik-Eingang und -Ausgang mindestens 10 µF,
REF/BYP typ. 10 nF, ADJ-Teiler, R_ILIM, SHDN-Pull-up, optional CFF und PWRGD-
Pull-up. LCSC führt den IC als **C666550**, QFN-20-EP 3×4 mm, zuletzt
8 Stück sofort verfügbar, 8,16 USD bei Einzelbezug bzw. 7,01 USD bei zehn
Stück. JLCPCB-Basic-Bestückung wurde nicht bestätigt; QFN-20 ist als
Extended-/Private-Part zu behandeln, bis die konkrete Assembly-Library
geprüft ist.

**Ausschlussrisiken:** thermische SOA bei 3 A und niedriger Busspannung,
USB-Kabelabfall, die nicht separat charakterisierten 100/500/900-mA-Werte,
QFN-Wärmeabfuhr und mögliche Wechselwirkung mehrerer linearer Pfade am
gemeinsamen Bus. LT3033 ist in LTspice verfügbar; das Modell ersetzt keinen
Nachweis der Parallelpfad-Stabilität.

## Vorschlag B – Schaltregler plus MAX17613A

```text
USB 5 V ── TPS62133RGTR ── einstellbare CV 4,0–4,8 V
                              │
                         MAX17613A ── gemeinsamer Bus
```

Der TPS62133RGTR ist ein synchroner 3-A-Abwärtsregler mit 3–17 V Eingang,
0,9–6 V einstellbarem Ausgang, 100-%-Duty-Cycle-Modus und PSpice-Modell. Der
interne Überstromschutz ist hier **nicht** der gewünschte externe
Stromregelzustand; er bleibt nur als Schutz. Der MAX17613A wird in
Continuous-Current-Limit-Konfiguration betrieben. Der Hersteller dokumentiert
0,15–3 A, ±3,5 %, drei Modi (Autoretry, Continuous, Latchoff), externe
Freigabe, OV/UV und Rückstromsperre.

Für `R_SETI = 4500 / I_LIMIT[mA]` ergeben sich 9,0 kΩ / 500 mA, 5,0 kΩ /
900 mA, 3,0 kΩ / 1,5 A und 1,5 kΩ / 3 A. 100 mA liegt außerhalb des
spezifizierten Bereichs. Der MAX17613A hat typ. 130 mΩ interne FETs; bei 3 A
sind überschlägig 0,39 V und 1,17 W zu erwarten. Der Wert ist bei 5 V und über
Temperatur gesondert zu messen.

**Bauteile und Kostenindikator:** TPS62133RGTR, LCSC **C73973**, etwa 2,10 USD
bei zehn Stück; MAX17613AATP+T, LCSC **C3198161**, etwa 8,71 USD bei zehn
Stück. Mit Induktivität, Kondensatoren, Widerständen und thermischer Fläche
liegt der Pfad grob bei 12–16 USD vor Bestückung, Versand und Steuer. Beide
LCSC-Werte sind Momentaufnahmen und kein Angebot. JLCPCB-Basic-Status und
Bestückbarkeit beider konkreter Varianten sind nicht bestätigt.

**100-mA-Ergänzung:** TPS2551-Q1 ist als separater Low-Range-Pfad interessant:
100 mA–1,1 A, Continuous-Current-Limit, Reverse-Voltage-Abschaltung und
2,5–6,5 V Versorgung. Er erreicht aber nicht 1,5/3 A und würde daher einen
umschaltbaren Strompfad oder zwei unabhängige Begrenzer benötigen.

**Ausschlussrisiken:** 4,6 V am Bus bei nominal 5 V ist bei 3 A wegen Buck-
Regelreserve, MAX17613A-Spannungsabfall und USB-Kabel nicht belastbar zugesagt;
der TPS62133 muss eventuell oberhalb der Bus-Sollspannung eingestellt werden.
Ausgangskapazität, Start in einen bereits höheren Bus und die
Continuous-Limit-Dissipation müssen auf dem Prüfstand verifiziert werden.

## Vorschlag C – LT8613 plus externe Ideal-Diode

Der LT8613 ist ein 6-A-Synchron-Buck mit ISP/ISN-Sense, IMON und ICTRL. Der
Hersteller zeigt 5-V-Anwendungen mit einstellbarer Ausgangsstrombegrenzung und
stellt ein LTspice-Modell bereit. Dahinter kann ein LM74700-Q1 mit externem
N-MOSFET als verlustarmer Rückstromblock eingesetzt werden; er regelt etwa
20 mV Vorwärtsspannung und reagiert laut Datenblatt unter 0,75 µs auf
Rückstrom.

```text
USB 5 V ── LT8613 CV/CC-Buck ── LM74700-Q1 + N-MOSFET ── Bus
```

Das ist der leistungsfähigste Schaltansatz, aber für diesen 5-V-Eingang nicht
der bevorzugte Erstaufbau: die LT8613-Referenzanwendung für 5 V beginnt bei
5,8 V Eingang, und die niedrige Eingang-Ausgangsreserve bei 4,6 V ist kritisch.
Die direkte Abbildung 100/500/900 mA auf ICTRL als präziser Dauerstrom ist
zudem aus den gefundenen Datenblatteigenschaften nicht abgeleitet. LM74700-Q1
löst nur die Rückstromsperre, nicht die Strombegrenzung.

**Bauteile:** LT8613IUDE#TRPBF, LM74700QDBVRQ1 (LCSC C2941042), externer
N-MOSFET, Sense-Widerstand und die vollständige Buck-Peripherie. Der LM74700-
Q1-Preisindikator lag bei etwa 1,34 USD bei zehn Stück. LT8613 und MOSFET
wurden für LCSC/JLC in dieser Recherche nicht verifiziert.

## Verworfen oder nur als Vergleich

- **TPS25947 allein:** sehr guter 5,5-A-eFuse mit echter Rückstromsperre und
  aktivem Dauerstromlimit, aber kein einstellbarer CV-Regler und spezifiziert
  erst ab etwa 0,5 A. `R_ILM = 3334 / I[A]`; 100 mA ist außerhalb des Bereichs.
  In einer späteren Variante bleibt er als robuster Begrenzer hinter einem
  separaten Buck interessant.
- **TPS62133 allein:** CV und 3 A, aber sein interner Überstromschutz ist kein
  frei einstellbarer, kontinuierlicher Bus-Einspeisestromregler.
- **TPS2120/TPS2121:** Power-MUX/ORing, keine Lösung für CV/CC und keine
  Dreiquellen-Leistungsaddition.
- **TPS65281-1:** integriert Buck, Rückstromschutz und 75 mA–2,7 A-Limit, die
  dokumentierte Auto-Recovery-/Latch-Off-Fehlerbehandlung ist aber kein
  nachgewiesener kontinuierlicher Normal-Regelbetrieb; deshalb kein Favorit.

## Vorläufige Rangfolge

1. **LT3033** für den ersten Funktionsprototyp und die Prüfung des
   Priorisierungsprinzips; kleinste Regelarchitektur und sauberer
   100-mA-Pfad als berechnete Hypothese.
2. **TPS62133 + MAX17613A** für den Effizienzvergleich; 100 mA benötigt einen
   separaten Bereich, 4,6 V/3 A muss mit Kabelabfall getestet werden.
3. **LT8613 + LM74700-Q1** nur als leistungsfähige Schaltregler-Alternative,
   falls eine belastbare Eingangsreserve oberhalb von 5 V verfügbar wird.

## Prüfplan für den nächsten Arbeitsschritt

1. LT3033-Evaluationsaufbau mit 4,0/4,3/4,6 V, 100/500/900/1500/3000 mA,
   470 µF Buskapazität und realer 5-V-Quelle.
2. Stromlimit-Genauigkeit, Ausgangsdroop, Rückstrom bei Busspannung
   `V_BUS > V_SET`, Einschaltverhalten und thermischer stationärer Zustand
   messen.
3. Den gleichen Test mit TPS62133 + MAX17613A für 500/900/1500/3000 mA
   durchführen; 100 mA als bewusst fehlenden Bereich dokumentieren.
4. Erst danach eine der beiden Topologien als wiederverwendbaren M05-Pfad
   weiterführen. Keine Änderung an REQUIREMENTS.md, A1, KiCad oder Toolchain.

## Ergänzung 11.12.2026 – diskreter linearer Untersuchungskandidat

Der eigenständige Testaufbau `m05-linear-feed-test/` untersucht zusätzlich
einen diskreten linearen Pfad. Er verwendet zwei back-to-back-P-MOSFETs, einen
20-mΩ-Kelvin-Shunt, INA181 als High-Side-Strommessverstärker, zwei endliche
CV/CC-Regelschleifen mit Dioden-Zusammenführung und eine separate
Rückstrom-/Enable-Abschaltung. Das ist ein Untersuchungskandidat und keine
endgültige Bauteil- oder Fertigungsentscheidung.

Wichtige Korrekturen für diesen Kandidaten:

- TPS62133 ist die feste 3,3-V-Variante; TPS62130/TPS62130A sind die
  einstellbaren Varianten.
- MAX17613A benötigt mindestens 4,5 V Eingangsspannung; hinter einem auf 4,0
  oder 4,3 V eingestellten Regler ist die frühere Anordnung ungeeignet.
- Der lineare CV/CC-Pfad ist ein zusätzlicher Untersuchungskandidat; LT3033
  bleibt Referenz und mögliche Rückfalllösung.
- USB- und Batteriepfad dürfen unterschiedliche Schaltungsprinzipien nutzen.

Die Netlist enthält endliche Regelverstärker, Shunt, MOSFET-Leistungspfad,
Dioden-OR, Gatekapazität und Rückstrompfad. Hersteller-Makromodelle,
ngspice-Läufe, DC-SOA, thermische Daten, Livepreise und JLCPCB-Bestückbarkeit
sind noch nicht verifiziert. Es wurde deshalb keine endgültige Bauteilauswahl
dokumentiert. Übergabe: `m05-linear-feed-test/` und
`M05-LINEAR-FEED-CHATGPT-UEBERGABE.zip`.

K1/W2 hat die vorhandenen ersten Läufe nachträglich als unphysikalisch und
damit als Funktionsnachweis ungültig gekennzeichnet. Die Originaldaten bleiben
erhalten; eine separat versionierte korrigierte Funktionsmodell-Variante mit
Plausibilitätschecks liegt unter
`m05-linear-feed-test/corrected-function-model/`. Keine Variante ist damit als
reale Bauteil-, Thermik- oder Fertigungsqualifikation nachgewiesen.

## Quellen

- [ADI LT3033 Produktseite](https://www.analog.com/en/products/lt3033.html)
- [ADI LT3033 Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/lt3033.pdf)
- [ADI DC2362A](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/dc2362a.html)
- [LCSC LT3033EUDC#PBF C666550](https://www.lcsc.com/product-detail/C666550.html)
- [TI TPS62133 Produktseite und Modelle](https://www.ti.com/product/TPS62133)
- [TI TPS62133 Datenblatt](https://www.ti.com/lit/ds/symlink/tps62133.pdf)
- [LCSC TPS62133RGTR C73973](https://www.lcsc.com/product-detail/dc-dc-converters_ti-tps62133rgtr_C73973.html)
- [ADI MAX17613A/B/C Produktseite](https://www.analog.com/en/products/max17613b.html)
- [ADI MAX17613A/B/C Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17613A-MAX17613C.pdf)
- [LCSC MAX17613AATP+T C3198161](https://www.lcsc.com/product-detail/C3198161.html)
- [TI TPS25947 Produktseite](https://www.ti.com/product/TPS25947)
- [TI TPS25947 Datenblatt](https://www.ti.com/lit/ds/symlink/tps25947.pdf)
- [TI TPS2551-Q1 Produktseite](https://www.ti.com/product/TPS2551-Q1)
- [ADI LT8613 Produktseite und LTspice](https://www.analog.com/en/products/lt8613.html)
- [ADI LT8613 Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/LT8613.pdf)
- [TI LM74700-Q1 Datenblatt](https://www.ti.com/lit/ds/symlink/lm74700-q1.pdf)
- [LCSC LM74700QDBVRQ1 C2941042](https://www.lcsc.com/product-detail/ORing-Controllers_TI-LM74700QDBVRQ1_C2941042.html)

## Ergänzung 11.12.2026 – LT3033-Referenztest

Das eigenständige Projekt `m05-lt3033-feed-test/` wurde angelegt. Es enthält
die Herstellerkonfiguration für 5 V Eingang, 4,3 V Sollwert, zunächst 500 mA,
10 µF Mindestkapazität und zusätzliche 470 µF Buskapazität sowie die geplanten
CV/CC-, Rückstrom-, Spannungsreserve- und Thermiktests.

ADI weist ein offizielles LTspice-Modell aus. Auf dem Prüfhost ist LTspice
nicht installiert; das offizielle DC2362A-Archiv war in dieser Runde nicht
zuverlässig abrufbar. Ein autorisiertes, mit ngspice 47 ausführbares Modell
war damit nicht verfügbar. Es wurde weder ein Ersatzmodell erstellt noch
eine Modellkonvertierung durchgeführt. Die Simulation ist daher sauber
blockiert; es gibt keine LT3033-Simulationsergebnisse oder Erfolgsaussagen.
Modellherkunft, Lizenzvorbehalt und der konkrete Laborplan stehen in
`m05-lt3033-feed-test/docs/model-provenance.md` und `docs/bench-plan.md`.
Die ausgeführte CSV enthält ausschließlich R_ILIM- und Verlustleistungs-
Berechnungen und ist kein Nachweis realer Regelung.

## Fortsetzung 11.12.2026 – LTspice installiert

Das offizielle ADI-Modell `LT3033.sub`, das Symbol `LT3033.asy` und das
Herstellerbeispiel `LT3033.asc` wurden in der lokalen LTspice-Installation
gefunden. Die Pinreihenfolge wurde aus dem Symbol verifiziert. Ein nativer
Batch-Smoke-Test mit dem Modell wurde angesetzt, erzeugte auf dem Prüfhost
jedoch weder Log noch Raw-Datei; daher bleiben CV, CC, Rückstrom und
Zeitreihen unnachgewiesen. Die Berechnung wurde korrigiert: Dropoutfälle
werden als nicht erreichbar markiert, negative Verlustleistungen entfallen,
typischer GND-Strom wird ausgewiesen und 3,3-V-Lasten werden mit expliziter
85-%-Wandlerannahme auf den 4,3-V-Bus umgerechnet.

## Fortsetzung 11.12.2026 – manueller LTspice-Test

Das unveränderte ADI-Herstellerbeispiel lief manuell mit LTspice 26.2.1,
Direct Newton iteration und 0,028 s Laufzeit; das Modell wurde aus der
lokalen `LT3033.sub` geladen. Ein frischer korrekt quotierter Batch-Aufruf
des Beispiels erzeugte in dieser Umgebung dagegen keine auswertbaren neuen
Dateien. Die eigene Netlist wurde deshalb als interaktiv ausführbare
`m05-lt3033-feed-test/spice/lt3033_native_tests.cir` mit CV-, CC- und
Rückstromfall angelegt. Eigene Simulationsergebnisse liegen weiterhin nicht
vor; Anleitung und Messkriterien stehen in `docs/manual-run.md`.
