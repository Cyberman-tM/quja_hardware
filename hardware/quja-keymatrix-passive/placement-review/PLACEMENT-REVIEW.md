# JLCPCB-Platzierungsprüfung für Passive A1

Stand 6. Dezember 2026. Geprüft sind die 53 Bauteile der
Vollplatine. PCB, Layout, Gerber, Bohrdaten, BOM und der
ursprüngliche A1-CPL sind durch diese Untersuchung unverändert.
Die separat erzeugte Vorschau-CPL ändert ausschließlich die
Positionen von SW1–SW25.

## Koordinaten und gemeinsamer Ursprung

KiCad exportiert bei A1 im nativen Positions-CSV für alle
Bauteile den jeweiligen Footprint-Ursprung. `assembly.py`
überträgt die Werte unverändert in `Mid X`, `Mid Y` und
`Rotation`. Alle 53 Zeilen stehen auf `Bottom` mit
`180°`. Beim Vergleich mit der KiCad-Ansicht von oben gilt
`Mid X = X` und `Mid Y = −Y`. Ein negatives Y ist damit
erwartet. Für die Unterseite bleibt die absolute X-Koordinate
im CPL erhalten. Die Spiegelung des Bauteils in der
Vorschau ist eine davon getrennte Frage.

Der Vergleich hat alle 128 Zentren der SMD-Pastenöffnungen
im ausgelieferten B.Paste-Gerber und 50 Bohrmittelpunkte
der versetzten Sockelaufnahmen im PTH-Excellon wiedergefunden.
Ein globaler Versatz der Dateien ist dadurch ausgeschlossen.
[EasyEDA Pick-and-Place-Export](https://docs.easyeda.com/en/PCB/Export-Coordinate/index.html)
· [JLCPCB CPL-Format](https://jlcpcb.com/help/article/46-pick-place-file-for-pcb-assembly).

## SW1–SW25 und C41430893

Das marbastlib-Landmuster kombiniert den mechanischen MX-Taster
mit seinem SMD-Sockel. Sein Ursprung sitzt auf dem mittleren
MX-Stiftloch. Der exportierte A1-CPL verwendet diesen Ursprung
auch für das Maschinenbauteil C41430893. Der öffentliche
EasyEDA-Footprint `SMD_KEYBOARD-SW` für genau dieses Teil
liegt mit seinem Ursprung in der Mitte der beiden Lötflächen
und zugleich der beiden Aufnahmen des Sockels.

Bei SW1 liegt die im PCB benötigte Sockelmitte in der
KiCad-Ansicht von oben 0,635 mm links und 3,810 mm oberhalb
der Mitte des Tasters. Entsprechend muss eine CPL für den
öffentlichen Sockelursprung alle 25 Werte um
**ΔX = −0,635 mm und ΔY = +3,810 mm** verschieben.
Die Sockelrotation bleibt in diesem Abgleich 180°.

| Referenz | A1 Mid X / Mid Y in mm | Sockel-Mid-X / Mid-Y in mm | Rotation |
|---|---|---|---|
| SW1 | 29,525 / −29,525 | 28,890 / −25,715 | 180° |
| SW25 | 105,725 / −105,725 | 105,090 / −101,915 | 180° |

Der Versatz wurde an beiden Lötflächen jedes Sockels
ausgerechnet und an seinen beiden Bohrmittelpunkten
überprüft. Der größte Padmittelpunkt-Restfehler nach der
Transformation beträgt 0,00010 mm. Im Beispiel SW1 liegen
die Pastenöffnungen in Gerber/CPL-Koordinaten bei
(22,165 / −26,985) und (35,615 / −24,445). Die beiden
Aufnahmen liegen bei (25,715 / −26,985) und
(32,065 / −24,445). Die Loszeichnung bestätigt die
6,35 mm und 2,54 mm Achsabstände der Aufnahmen.
[JLCPCB C41430893](https://jlcpcb.com/partdetail/HanElectricity-CPG151101S1116/C41430893)
· [JLCPCB-Angebotsfootprint](https://jlcpcb.com/user-center/lcsvg/svg.html?code=C41430893&detail=1)
· [HanElectricity-Zeichnung via LCSC](https://www.lcsc.com/product-detail/C41430893.html).

## Verhältnis zur 3D-Vorschau

Der öffentliche C41430893-Datensatz verankert seine
3D-Kontur in X/Y am selben Punkt wie den Footprint.
Seine veröffentlichte Modelltransformation weist damit
keinen zusätzlichen XY-Versatz aus. Die Abweichung
zwischen Tasterursprung und Sockelursprung erklärt
bereits einen nach unten versetzt erscheinenden Sockel
bei unveränderter CPL.

Die konkrete JLCPCB-Component-Placements-Sitzung war
hier nicht einsehbar. Welches Modell die Angebotsvorschau
für die aktuellen Positionen tatsächlich verwendet und
welche lokalen Korrekturen JLCPCB bei der Maschinenaufbereitung
anwendet, ist durch den öffentlichen Datensatz allein
nicht belegt. Zur Abnahme in der 2D-Bestückungsansicht die
beiden Sockelbeine und Aufnahmen gegen die tatsächlichen
Pastenöffnungen und Bohrungen vergleichen. JLCPCB nennt
für SMD die 2D-Produktionsdatei als Prüfreferenz.
[JLCPCB Assembly-Hinweise](https://jlcpcb.com/help/article/terms-and-conditions-of-jlcpcb-assembly-service).

## Diodenpolarität

Alle D1–D25 führen Pad 1 zur Spalte, Pad 2 zum jeweiligen
`SW_D`. Das Datenblatt des konkreten C81598 weist
Pin 1 als Kathode aus. Der Kathodenstrich muss daher
bei allen Dioden auf die Seite mit größerem PCB-X
zeigen, in der normal gespiegelten Unterseitenansicht links.
Beispiel D1.1 liegt bei X = 24,150 mm, D1.2 bei
X = 20,850 mm. Der Lötflächenmittelpunkt liegt bereits am
CPL-Ursprung. Das EasyEDA-Landmuster hat etwas größeren
Padabstand, beide Mittel weichen um jeweils 0,085 mm ab.

Der geometrische Vergleich mit der öffentlichen
EasyEDA-Nullrichtung liefert für die Dioden **0°**,
während A1 **180°** übergibt. Mit der plausiblen
Unterseitentransformation des öffentlichen Modells würde
180° die beiden Pole vertauschen. Eine mittig angezeigte
Diode belegt ihre Polarität daher nicht. Entscheidend für
den konkreten JLC-Upload ist die sichtbare Kathodenmarkierung
auf Pad 1 in der 2D-Ansicht. Die Vorschau-CPL lässt die
Dioden für diesen Vergleich bei ihren ursprünglichen Werten.
[Semtech-Datenblatt C81598](https://datasheet.lcsc.com/lcsc/1811061725_ST-Semtech-1N4148W_C81598.pdf)
· [JLCPCB-Vorschau und Polarität](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2).

## FFC-Ausrichtung

J1, J2 und J3 öffnen zur unteren Platinenkante. Im
PCB-Koordinatensystem hat Pin 1 jeweils das größte X.
Der Vergleich mit den nummerierten Pads und den separaten
Haltepads der beiden XUNPU-Teile ergibt folgende
Referenzpunkte im öffentlichen Bibliotheksmodell.
Der berechnete Winkel setzt dessen Nullrichtung voraus.

| Anschluss | Pin 1 im PCB X/Y, mm | A1 Mid X / Mid Y, mm | Bibliotheksabgleich Mid X / Mid Y, mm | Bibliothekswinkel |
|---|---|---|---|---|
| J1, C2856798 | 56,050 / 113,650 | 53,800 / −116,450 | 53,800 / −114,938 | 0° |
| J2, C2856796 | 68,650 / 113,650 | 67,400 / −116,450 | 67,400 / −114,938 | 0° |
| J3, C2856796 | 106,975 / 113,650 | 105,725 / −116,450 | 105,725 / −114,938 | 0° |

Der öffentliche 3D-Ursprung der XUNPU-Datensätze
ist zusätzlich in der lokalen Modell-Y-Achse um
1,121 mm (10-polig) bzw. 1,150 mm (6-polig) vom
Footprint-Anker versetzt. Beim Vergleich der Modelle
Signalpadreihe, Haltepads und Stecköffnung zusammen
beurteilen. Falls ein JLC-Modell die Kontaktreihe zur
Platinenaußenkante zeigt, ist es für dieses Layout um
180° verdreht. Der Öffnungsschlitz gehört zur Außenkante,
die Signalpadreihe nach innen. Im SW-Vorschau-CSV
verbleiben alle drei FFCs bei den unveränderten A1-Werten.
[JLCPCB C2856798](https://jlcpcb.com/partdetail/XUNPU-FPC_05F10PH20/C2856798)
· [JLCPCB C2856796](https://jlcpcb.com/partdetail/XUNPU-FPC_05F6PH20/C2856796).

## Dateien und Wiederholung

- `CPL-JLCPCB-SW-ONLY-PREVIEW.csv` dient als
  Vorschauvergleich für die 25 Positionskorrekturen.
  Sie ist ein Diagnosekandidat. Druck- und Bestückungsdaten
  des bisherigen Fertigungssatzes bleiben getrennt verfügbar.
- `PLACEMENT-AUDIT.txt` enthält den Abgleich aller
  Designatoren. Die Spalten `dx_cpl`, `dy_cpl` und
  `public_lib_rot` beschreiben die rechnerische Anpassung
  an die öffentlichen Landmuster.
- `check_placement.py PROJEKTORDNER JSON_CACHE AUSGABEORDNER`
  läuft mit KiCads Python. In `JSON_CACHE` liegen die vier
  öffentlichen Antworten `C41430893.json`, `C81598.json`,
  `C2856798.json` und `C2856796.json`. Quelle ist die
  **JLCEDA/EasyEDA Official Library**. Die verwendeten
  Koordinaten kommen aus den öffentlichen Produktantworten unter
  `easyeda.com/api/products/<C-Nummer>/components?version=6.4.19.5`.
  [EasyEDA](https://easyeda.com/)
  · [JLCEDA](https://lceda.cn/)
  · [EasyEDA Format und Einheiten](https://docs.easyeda.com/en/DocumentFormat/3-EasyEDA-PCB-File-Format/)
  · [Referenz zur Unterseitenrotation](https://github.com/Bouni/kicad-jlcpcb-tools/blob/main/fabrication.py).
