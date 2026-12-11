# Schnittstellen und Montage

## FFC-Anschlüsse

| Stecker | Pins | Funktion in aufsteigender Pinreihenfolge |
|---|---|---|
| J1, Controller, 10-polig | 1–5 | ROW0, ROW1, ROW2, ROW3, ROW4 |
| J1, Controller, 10-polig | 6–10 | COL0, COL1, COL2, COL3, COL4 |
| J2, Hauptbereich, 6-polig | 1–6 | ROW0, ROW1, ROW2, ROW3, ROW4, COL4 |
| J3, Streifen, 6-polig | 1–6 | X_COL4, X_ROW4, X_ROW3, X_ROW2, X_ROW1, X_ROW0 |

Alle Stecker sind horizontale XUNPU-ZIF-Buchsen mit Kontakten
zur PCB-Seite. FFC mit 0,50 mm Raster, 0,30 ±0,03 mm
Einsteckdicke, mindestens 3 mm Kontaktlänge und 6 mm
Anschlussverstärkung. Das konfektionierte GCT-Kabel
`05-06-A-0076-A-4-06-4-T` mit 76 mm und Typ A hat blanke
Kontakte auf derselben Seite beider Enden. In der U-Führung
zur gemeinsamen unteren PCB-Kante muss gelten:

| Verbindung | Signal |
|---|---|
| J2.1 ↔ J3.6 | ROW0 |
| J2.2 ↔ J3.5 | ROW1 |
| J2.3 ↔ J3.4 | ROW2 |
| J2.4 ↔ J3.3 | ROW3 |
| J2.5 ↔ J3.2 | ROW4 |
| J2.6 ↔ J3.1 | COL4 |

Die Positionen sind im PCB-Koordinatensystem angegeben.
Pin 1 hat bei allen drei Buchsen das größte X. Beim Blick
von der Bestückungsseite mit dem oberen Tastenrand oben
erscheint er entsprechend auf der linken Seite der Buchse.
Die Steckeröffnungen zeigen zur unteren PCB-Kante.

| Buchse | Mittelpunkt X/Y | Pin 1 X/Y | Körperbreite |
|---|---|---|---|
| J1 | 53,800 / 116,450 mm | 56,050 / 113,650 mm | 9,40 mm |
| J2 | 67,400 / 116,450 mm | 68,650 / 113,650 mm | 7,40 mm |
| J3 | 105,725 / 116,450 mm | 106,975 / 113,650 mm | 7,40 mm |

J1 und J2 haben 5,20 mm nominalen seitlichen Körperabstand.
Der im Fab-Layer modellierte Körper ist 5,12 mm tief und
steht an der Unterkante nominal 0,06 mm über. Bauhöhe
geschlossen nominal 2 mm. Für Bügel, Finger und Kabel mindestens
6 mm Arbeitsraum auf der Bestückungsseite und mindestens
12 mm geraden Einführraum vor der Öffnung vorsehen. Der
Mittelpunktabstand J2–J3 beträgt 38,325 mm. Das 3,50 mm
breite, 76 mm lange FFC wird in zwei weichen Bögen geführt
und am Gehäuse zugentlastet. Beide verstärkten Enden sitzen
gerade in den Buchsen. Der konkrete Kabelbogen und freie
Verriegelungsweg sind am aufgebauten Muster zu prüfen.
[XUNPU-Familienzeichnung](https://datasheet.lcsc.com/datasheet/pdf/6fd84522a451f9337b3a9bc9b697da73.pdf?productCode=C2856800)
· [GCT 6-polig](https://www.digikey.at/de/products/detail/gct/05-06-A-0076-A-4-06-4-T/21266265).

## Betriebsarten

1. Zum Montieren den Controller abziehen. Hot-Swap-Sockel beim
   erstmaligen Einsetzen der 3- oder 5-Pin-MX-Taster von unten
   abstützen. Gerade Kontaktstifte prüfen und den Taster von
   oben in die Montageplatte und den Sockel drücken.
2. Für **5×5** die Platine zusammenlassen. Steckerbügel öffnen,
   das sechspolige FFC mit blanken Kontakten zur Platine vollständig
   einführen und beide Bügel schließen. J1 mit dem zugehörigen
   Controller-Port verbinden.
3. Für **5×4** an den perforierten Stegen mit ausgesteckten
   Leitungen trennen. Beide Bereiche nahe am Steg flach abstützen
   und Platinenreste entfernen. J1 trägt die 20 Tasten. COL4 ist
   ohne Streifen an J2 zugänglich und hat keine zugehörige Taste.
4. Der abgetrennte **5×1-Streifen** kann über J3 an einen
   passend belegten Controlleranschluss angeschlossen werden.
   Die fünf X_ROW-Leitungen und X_COL4 sind die vollständige
   Schnittstelle des fünften Tastensatzes.

## Sollbruchstelle und Einbau

Die Fräsfenster liegen bei X 94,70…96,30 mm und Y
25,60…56,65 mm bzw. 62,35…113,35 mm. Die drei Stege messen
5,60 / 5,70 / 5,60 mm in Y. Jede Seite trägt pro Steg fünf
Ø0,60-mm-NPTH mit 0,95 mm Raster. Die nominellen abgetrennten
Außenmaße sind 74,70 × 98,95 mm und 18,95 × 98,95 mm. Die
Trennkopien modellieren die verbleibenden Halbbohrungen. Die
reale Bruchkante und die nötige Entgratung werden am Muster
bewertet.

Beim seitlichen Aneinanderfügen richtet die Montageplatte
die Tastenmittelpunkte aus. Die Kante des abgetrennten 5×4
ist um 1,50 mm nach innen gegenüber der nominalen Grenze
bei X = 96,20 mm versetzt, die Streifenkante um 0,10 mm.
Für die ursprüngliche Ausrichtung der beiden getrennten
Teile ergibt sich 1,60 mm nominaler Kantenspalt. Unterhalb
der letzten Tastenreihe stehen zusätzlich 3,70 mm für die
Anschlüsse zur Verfügung.

## Abnahme vor einer Serie

- Los und Profil für die vier PCBA-Teile, Fräserbreite,
  zwei Designs im gemeinsamen Nutzen, etwaige Prozessränder
  und Fiducials mit dem Fertiger abstimmen.
- Die Dioden-Kathodenmarkierung und der Steckerkontakt Pin 1
  müssen im angezeigten Bestückungsbild den Pads entsprechen.
  Den MX-Sockel anhand seiner beiden versetzten Aufnahmen
  ausrichten. Drehwinkel der Dienstleister anhand der realen
  Gehäuseansicht bestätigen.
- Am unbestückten und am bestückten Muster Trennkraft,
  Absplitterung und Restgrate prüfen. Hauptbereich und Streifen
  mit 19,05-mm-Montageraster am Gehäuse einsetzen. Einen
  Schalter jeder Befestigungsart ein- und ausbauen.
- Unbestromt den Durchgang aller sechs montierten FFC-Adern
  und aller zehn Leitungen zum Controller prüfen. In beiden
  Betriebsarten und am separat betriebenen Streifen alle
  Tasten, Mehrfachtastendrücke und die Entprellung testen.
  Zugentlastung und Zugang zu den drei ZIF-Verschlüssen am
  eingebauten Gehäuse prüfen.
- Statusanzeigen in der vorgesehenen Kappenbestückung auf
  Ablesbarkeit, beide Farben, Blink- und Dauerlicht prüfen.
  Eine Tastenkappe und einen Switch neben jeder LED bei
  montierter LED und montiertem Kabel aus- und wieder einbauen.
