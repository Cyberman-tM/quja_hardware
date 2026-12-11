# Prüfstand A1

KiCad 10.0.8. Jedes der drei Prüfobjekte besteht aus einer
`.kicad_pcb`, `.kicad_sch` und `.kicad_pro` mit gemeinsamem
Basisnamen. Die ERC-/DRC-Regeln entsprechen Strip V2 und
sind über alle drei Prüfobjekte gleich. Mindestabstand
Kupfer zur Platinenkante 0,20 mm. Für ERC und DRC sind
null Kategorien ignoriert und null Einzelausschlüsse gesetzt.

| Prüfobjekt | ERC Fehler / Warnungen | DRC Fehler / Warnungen | Offene Pads | Paritätsfehler | Elektrische Netzgruppen | Tasten geprüft |
|---|---:|---:|---:|---:|---:|---:|
| Vollplatine 5×5 | 0 / 0 | 0 / 1 | 0 | 0 | 41 | 25 |
| Abgetrennter 5×4-Hauptbereich | 0 / 0 | 0 / 0 | 0 | 0 | 30 | 20 |
| Abgetrennter 5×1-Streifen | 0 / 0 | 0 / 0 | 0 | 0 | 11 | 5 |

Die DRC-Warnung `missing_courtyard` betrifft H1.
H1 enthält 30 reine, unplattierte Perforationsbohrungen
ohne bestückten Bauteilkörper. Die Prüfung bleibt aktiv.
H1 ist als Board-only markiert und aus BOM und Positionsdatei
ausgeschlossen. Für alle 53 SMD-Positionen sind Courtyards
vorhanden.

## Kupfer und Konnektivität

- Für jedes physische Netz prüft das API-Audit über KiCads
  Kupfergraph sämtliche Padkörper, Leiterbahnen und Vias
  einschließlich mehrfach physisch ausgeführter Hot-Swap-Pins.
  Es findet null isolierte Kupferobjekte und null offene
  Via-Bohrungen in Pastenöffnungen. Die Prüfungen vergleichen
  Werte, Bibliotheks-IDs, UUIDs und 122 logische Netz-Pin-
  Zuordnungen mit dem vollständigen Schaltplan.
- Die 25 Schalter-Dioden-Routen sind aus Strip V2 übernommen
  und gesperrt. Die sechs virtuellen FFC-Brücken sind in
  der vollständigen Matrix einzeln geprüft. Mit dem Kabel
  erreicht jede Taste genau die erwartete Kombination aus
  Zeile und Spalte am Hauptanschluss. Die Einzelprüfungen
  bestätigen alle 20 bzw. fünf Switch-Dioden-Routen über
  die vorgesehenen Schnittstellen. COL4 verbindet im
  5×4 weiterhin J1.10 und J2.6. Es hängt in diesem Modus
  keine Taste dran.
- Null Kupferquerungen oder Kupferzonen. Die kleinsten
  geometrischen Abstände von Kupfer zur Trennzone
  X 94,70…96,30 mm betragen 0,660 mm im Hauptbereich
  und 0,300 mm im Streifen. Beide abgetrennten CAD-Kopien
  sind aus dem fertigen PCB mit neu geschlossenen
  Kanten und 15 Halbbohrungen je Kante erzeugt.
- Zwei Kupferlagen, 0,20-mm-Signaltracks und 56 Vias mit
  Ø0,30-mm-Bohrungen. Der Excellon-Export weist 30
  Ø0,60-mm-NPTH der Sollbruchstellen und 75 weitere
  NPTH für die Tastermechanik aus. Alle Schalterzentren
  auf der Vollplatine entsprechen dem 19,05-mm-Raster.

## Landmuster und Pinbelegung

- Die HanElectricity-Zeichnung für C41430893 nennt Ø3,00 mm
  für die beiden Aufnahmen, 6,35 mm X- und 2,54 mm Y-Versatz
  sowie 2,55 × 2,50 mm je SMD-Lötfläche. Der kombinierte
  marbastlib-Footprint besitzt diese Maße. Die beiden
  SMD-Lötflächen je Sockel sitzen unten. Die plattierten
  Aufnahmen aus dem Bibliothekselement gehören zum MX-
  Sockellandmuster, die Stückliste führt einen SMT-Sockel
  je Schalter. [Herstellerzeichnung via LCSC](https://www.lcsc.com/product-detail/C41430893.html)
  · [marbastlib](https://github.com/ebastler/marbastlib).
- Für C81598 ist SOD-123 Pin 1 die Kathode und Pin 2 die
  Anode. Auf der Platine liegt die Anode an SW_D und
  die Kathode an der Spalte. Der CAD-Report folgt der
  physischen Padnummer. [Semtech Datenblatt](https://datasheet.lcsc.com/lcsc/1811061725_ST-Semtech-1N4148W_C81598.pdf).
- J1 bis J3 verwenden XUNPU FPC-05F-NPH20 mit 0,50 mm
  Pitch, Signalpad 0,30 × 1,25 mm und je zwei
  2,00 × 2,50 mm großen SMD-Halteflächen. Die Halteflächen
  haben 0,70 mm Längsabstand zur Signalpad-Reihe. Alle
  drei Buchsen wurden mit KiCads regulärer Flip-Operation
  auf B.Cu platziert. DRC erkennt null Bibliotheksabweichungen
  und null Courtyard-Überlappungen der elektronischen Bauteile.
  [XUNPU Zeichnung](https://datasheet.lcsc.com/datasheet/pdf/6fd84522a451f9337b3a9bc9b697da73.pdf?productCode=C2856800).

Die Rohberichte stehen in [reports](reports/). Fertigungsfreigabe
setzt die in [MONTAGE.md](MONTAGE.md) beschriebene Prüfung am
physischen Muster und die Abstimmung des Nutzens voraus.
