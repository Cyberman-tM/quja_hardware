# Schnittstellen zur Steuerplatine

## Drei passive Tastenplatinen

Je Modul ein eigener 10-poliger 0,50-mm-FFC-Port. Die Pinbelegung
aus [MONTAGE.md](MONTAGE.md) gilt an J1 der Matrix. Die Steuerplatine
legt die Pinabbildung ihres Gegenstücks nach dessen Orientierung und
dem endgültigen Kabeltyp fest. Für gleich ausgerichtete Stecköffnungen
und die U-Führung aus dem Erweiterungsanschluss würde ein Typ-A-Kabel
die Reihenfolge umkehren. Die Leiterzuordnung und -länge am konkreten
Controller-Einbau vor der Freigabe mit einem Durchgangstest bestätigen.
Für die Kalkulation wird das vorkonfektionierte 76-mm-FFC
`05-10-A-0076-A-4-06-4-T` angesetzt. Für das Gehäuse die verlegte
Distanz einschließlich Biegeradien, Verstärkungen und Zugentlastung
messen und bei Bedarf auf eine längere Konfektion derselben Spezifikation
wechseln.

Die drei Module können sich fünf ROW-Eingänge teilen. Jedes Modul
erhält seine eigenen fünf COL-Ausgänge oder die entsprechende
separat selektierte Expander-Gruppe. Bei zwei 5×5 und einem 5×4 sind
14 Spalten und fünf Reihen aktiv. Für drei voll bestückte Ports
15 Spalten und fünf Reihen vorsehen. Der einzelne abgetrennte
Streifen ist über die sechs Netze von J3 eigenständig scanbar.

Scanrichtung entsprechend der physischen Diode `ROW → SW → SW_D
→ Anode → Kathode → COL`. Die fünf Reihen am Controller mit je
10 kΩ an 3,3 V ziehen. Jeweils eine Spalte aktiv auf Low setzen,
übrige Spalten hochohmig lassen und die Reihen nach dem Einschwingen
lesen. Unbestücktes COL4 kann in der Modulkonfiguration ausgeblendet
werden. Je belegter Taste fließen bei 10 kΩ weniger als 0,33 mA,
je aktive Spalte mit fünf gedrückten Tasten weniger als 1,65 mA.
Die XUNPU-Kontakte sind mit 0,5 A spezifiziert, der Sockel mit
10 mA maximal. Als Planungswerte für das Controller-Muster gelten
1 ms je kompletter Abfrage und 5 ms Entprellung. Dabei den
Eingangs-Low-Pegel inklusive Diodenflussspannung, ESD-Schutz und
eventueller längerer Kabel verifizieren. [XUNPU](https://jlcpcb.com/partdetail/XUNPU-FPC_05F10PH20/C2856798)
· [Diode C81598](https://datasheet.lcsc.com/lcsc/1811061725_ST-Semtech-1N4148W_C81598.pdf).

## choH und Num

Je Taste eine separate, vorkonfektionierte zweipolige Rot/Grün-Anzeige
auf Basis Kingbright WP937EGW. Die LED steckt in der späteren
gedruckten Montageplatte. Der zweipolige Kabelsatz kommt
konfektioniert mit je einer isolierten Verbindung pro LED-Bein,
Zugentlastung und einem verriegelten Gegenstück, z. B. JST PH.
Controller-Planung mit zwei JST-PH-SMT-Buchsen
`B2B-PH-SM4-TB(LF)(SN)` und einem 330-Ω-Reihenwiderstand je Lampe.
`LED_A` der Buchse führt zu LED-Pin 1 über den Widerstand,
`LED_B` zu LED-Pin 2. Die Schaltung benötigt vier GPIO, die
bei 3,3 V sowohl Strom liefern als auch aufnehmen können.
[Kingbright-Datenblatt](https://www.kingbrightusa.com/images/catalog/SPEC/WP937EGW.pdf)
· [JST-PH-Datenblatt](https://www.jst.com/wp-content/uploads/2025/06/ePH.pdf).

| Zustand | LED_A an Pin 1 | LED_B an Pin 2 |
|---|---|---|
| Aus / Reset | hochohmig | hochohmig |
| Grün | High | Low |
| Rot | Low | High |
| Blinken | gewählte Farbe periodisch einschalten | Aus-Intervall über hochohmige GPIO |

Mit 330 Ω und 3,3 V liegt der Strom als erste Näherung im Bereich
3–5 mA pro Anzeige, abhängig von Farbe, Flussspannung und GPIO.
Für beide Anzeigen zusammen 10 mA bei Dauerlicht einplanen.
Sichtbarkeit bei diesem Strom am physischen Modell prüfen
und den Widerstand bei Bedarf an dessen GPIO-Grenzen anpassen.
Die Elektronik auf der zentralen Steuerplatine versorgt die beiden
Anzeigen. Die späteren Statusfunktionen von Config, BT und Profile
sind eigenständige Funktionen der Steuerplatine.

### Mechanische Freiräume für die Montageplatte

- Linse nominal Ø2,90 mm, Kragen Ø3,20 mm und Körperlänge
  5,10 ±0,50 mm. Für den LED-Körper Ø4,0 mm × 6,0 mm
  reservieren. Der spätere Druckhalter erhält Raum für Wandstärke,
  Fixierung und Drucktoleranz zusätzlich.
- Hinter dem Körper mindestens 3 mm geraden Beinabschnitt
  bis zur ersten Umformung des Anschlussbeins. Für isolierte
  Verbindung und Richtungswechsel mindestens 5 mm Kabelraum
  zusätzlich einplanen. Den tatsächlichen Strang mit Schrumpfschlauch
  und Zugentlastung am Druckmuster nachmessen.
- Vorzugsweise seitlich zur Taste auf eine sichtbare Stelle der
  Montageplatte neben der Kappe abstrahlen, bei enger Anordnung
  mit einem kurzen passiven Lichtleiter. Bei beispielsweise
  18,0 mm breiten Kappen bleiben im 19,05-mm-Raster nominell
  1,05 mm Zwischenraum. Der LED-Körper liegt außerhalb dieses
  Spalts. Die Lichtaustrittsstelle aus der realen Kappengeometrie
  ableiten. Die vorhandenen Tastenkappen bleiben Teil der
  normalen Wechselmechanik.
- Die Halter- und Kabelvolumen außerhalb des Switch-Clipbereichs,
  des vollen Kappenhubs und der senkrechten Auszugs- und Werkzeugbahn
  platzieren. Als Freiraum zum tatsächlichen Bewegungs- und
  Werkzeugvolumen zunächst mindestens 0,5 mm vorsehen. Die
  Endpositionen und Haltermaße sind mit dem späteren Montageplatten-CAD
  und den konkreten Switches und Keycaps zu bemustern.
