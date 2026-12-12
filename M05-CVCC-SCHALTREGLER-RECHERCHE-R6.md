# M05 – CV/CC-Schaltregler-Recherche R6

Stand: 12.12.2026. Stufe 2 der Machbarkeitsprüfung für die direkte
Leistungsaddition. Dies ist eine begrenzte Bauteilrecherche, keine
Architekturfreigabe, keine Bestellung und kein Hardware- oder Simulations-
Nachweis. Die vorläufige Batterie-Planungsbasis ist 6S AA; 6,0–9,6 V sind
nur illustrative Arbeitswerte, ein Fehlbestückungsfall mit sechs 4,2-V-Zellen
ergibt 25,2 V.

## Bewertungsgrenzen

Beide USB-Pfade bleiben 5 V nominal und werden hardwareseitig für 3 A
dimensioniert. Tatsächlich zulässige USB-Ströme hängen von CC-Angebot,
Enumeration, Suspend, Hub, Kabel und Powerbank ab. 100/500/900 mA sowie
1,5/3 A sind Prüf- und Auslegungsfälle, keine pauschale USB-Berechtigung.

Gesucht sind entweder echte kontinuierliche CV/CC-Schaltregler oder eine
überschaubare Kombination aus CV-Regler, Eingangs-/Ausgangsstromregelung und
Rückstromschutz. Ein Schalter-Peaklimit, Hiccup, Foldback oder thermische
Abschaltung wird nicht als kontinuierliche CC-Regelung gewertet. Eingangsstrom
und Ausgangsstrom sind getrennte Größen.

## Spannungsstaffel und Reserve

Die folgenden Sollwerte bleiben rein illustrativ:

| Staffel | nominale Nachbarlücke | garantierte Lücke bei ±0,5 % | bei ±1 % | bei ±2 % |
|---|---:|---:|---:|---:|
| 3,15 / 3,30 / 3,45 V | 150 mV | 116,25 mV | 82,5 mV | 15,0 mV |
| 3,20 / 3,30 / 3,40 V | 100 mV | 66,5 mV | 33,0 mV | −34,0 mV |

Berechnung konservativ über beide Nachbarpaare: `V_high · (1−t) − V_low · (1+t)`,
jeweils mit dem ungünstigeren Paar. Eine negative Zahl bedeutet,
dass Bauteiltoleranzen allein die Prioritätsreihenfolge überdecken können;
Ripple, Lastsprung, Quellenwechsel, Kabel-/Kontaktabfall und Rückstrompfad
sind darin noch nicht enthalten. Bei einem 3,0–3,6-V-Versorgungsfenster des
ESP32-S3 beträgt die statische äußere Reserve für 3,15 V bei ±2 % nur 87 mV
unten und für 3,45 V nur 81 mV oben. Das ist kein dynamischer Nachweis.

Ein lokaler 3,3-V-Regler am 6S-Batteriepfad benötigt bei 6,0–9,6 V zunächst
einen Buck; bei anderen Zwischenbusspannungen kann Buck-Boost erforderlich
werden. Direkte Addition verschiedener Sollspannungen beeinflusst Stromteilung,
Rückspeisung und die gemeinsame Lastregelung.

## Kandidatenmatrix

| Kandidat / Pfad | Herstellerdaten und CV/CC-Befund | Rückstrom, Prebias, Eingangslimit | 6S-/USB-Eignung und Ausschlussrisiken |
|---|---|---|---|
| **MPS MP2110** – USB, Einzelchip | 3,3–5,4 V kontinuierlicher Eingang, 0,6–5 V einstellbarer Ausgang, bis 3 A; programmierbare durchschnittliche Eingangsstrombegrenzung 0,3–3 A. Datenblatt Rev. 1.11, S. 1, 3, 10. Das Datenblatt beschreibt bei ausgelöstem Eingangslimit ein Halten des Ausgangsstroms bis zur Thermikabschaltung; das ist der beste direkte USB-CV/CC-Arbeitskandidat, aber die 100-mA-Stufe liegt außerhalb. | Unabhängige Enable-Pins und OVP-Klemme sind belegt. Eine explizite, für den gemeinsamen Bus ausreichende Rückstromsperre bei ausgeschaltetem/fehlendem Eingang und ein vollständiger Prebias-Nachweis wurden in den geprüften Herstellerseiten nicht belegt; externe Rückstromsperre erforderlich, falls nicht im vollständigen Datenblatt nachgewiesen. | **USB-Kandidat**, nicht für die 6S-Batterie: kontinuierliche Eingangsspannung endet bei 5,4 V, 12 V nur transient. 5-V-zu-3,3/3,4-V-Betrieb muss mit Kabelabfall und 100-%-Duty-Cycle qualifiziert werden. QFN-14, externe Induktivität/Kondensatoren/RSET. |
| **TPS62130A + MAX17613AATP+T** – USB, Zweichip | Korrigierter Herstellerabgleich: TPS62130/TPS62130A ist die einstellbare 3–17-V-/0,9–6-V-/3-A-Buckvariante; TPS62132 ist fest 3,3 V, TPS62133 fest 5,0 V. MAX17613A: programmierbare 0,15–3-A-Grenze im Continuous-Modus, OV/UV, Enable und Rückstromsperre. Der Verbund trennt CV und CC; 100 mA bleibt außerhalb des MAX17613A-Bereichs. | MAX17613A ist für Continuous/Autoretry/Latchoff dokumentiert; die Auslegung muss prüfen, ob der Begrenzer hinter dem CV-Regler bei Prebias und Bus-Überspannung stabil bleibt. Der zuvor dokumentierte Einwand bleibt: bei 4,0/4,3 V Bus liegt die Mindestversorgung des MAX17613A problematisch nahe bzw. darunter. | **USB-Arbeitskandidat**, kein 6S-Direktpfad. 5-V-Eingang, 4,6-V-Bus und Kabelabfall sind nicht zugesagt. 100 mA braucht separaten Low-Range-Pfad oder eigene Sense-Schleife. |
| **LTC3789** mit externer Leistungshalbleiterstufe – 6S-Batterie bzw. breiter Eingang | 4–38 V Buck-Boost-Controller; externer Sense-Widerstand programmiert Eingangs- oder Ausgangsstromlimit. Datenblatt, Rev. C, S. 1 und 16. CV plus begrenzter Strom ist möglich, aber die Regelung und vier Schalter sind extern. | Hersteller dokumentiert „no reverse current during start-up“; Abschaltzustand, fremdgespeister Ausgang und Rückstrom im laufenden Betrieb müssen mit der konkreten MOSFET-/Treiberbeschaltung separat nachgewiesen werden. Kein integrierter USB-CC-Handshake. | **Batterie-/breiter Eingangs-Kandidat** und 25,2-V-Schutzpfad mit ausreichender Nennspannung, aber deutlich komplexer, größer und kosten-/layoutkritischer. Kein fertiger 3-A-USB-Pfad. |
| **TPS62130A + externer Stromregler/Ideal-Diode** – USB | Effizienter einstellbarer CV-Buck plus getrennte Strommessung und Rückstromsperre. Die interne Schalterstrombegrenzung ist kein frei programmierter kontinuierlicher Eingangs-CC-Regler. Ein Zusatzregler muss USB-Eingangsstrom, nicht nur Ausgangsstrom, erfassen. | MAX17613A bleibt dafür die bereits untersuchte Variante; eine Ideal-Diode allein begrenzt keinen Strom. Prebias, Ausgang oberhalb Sollwert und Abschalten bei fehlendem Eingang bleiben Prüfstandsfragen. | **Minimaler realistischer Verbund**, aber 100 mA, 4,6 V/3 A und Kabelabfall bleiben offen; keine neue Auswahl getroffen. |
| **LM61480-Q1 bzw. LM70660 mit externer CC-Schleife** – 6S-Batterie | Hochspannungs-Buckfamilien mit 36/42-V-Transientenfähigkeit und mehreren Ampere Ausgangsklasse; der Regler selbst bietet CV und Schalter-/Überstromschutz, aber keine projektbezogene kontinuierliche Eingangs-CC-Regelung. | Rückstrom, Prebias und externes CC-Regelverhalten hängen von der konkreten Topologie ab; die Datenblätter belegen nicht automatisch die geforderte Busfunktion. | **Nur Architekturbaustein**, kein fertiger CV/CC-Nachweis. Attraktiv als 6S-Buck, falls ein externer Sense-/CC-/Rückstromblock zulässig ist; wegen 25,2-V-Fehlbestückung ist die komplette SOA trotzdem zu prüfen. |

## Begründete Ausschlüsse und Einordnung

- **TPS25810** ist ein USB-Type-C-DFP-/Power-Switch für das Bereitstellen von
  VBUS, nicht der geforderte USB-Sink-Einspeiseregler. Er belegt zwar 5-V-/3-A-
  Power-Switch-Daten, reverse leakage und Strombegrenzung, löst aber weder
  die CV-Regelung der gemeinsamen Verbraucherschiene noch die USB-Eingangs-
  freigabe des Tastaturpfads.
- **LT3033** bleibt als linearer Referenzpfad mit CV, programmierbarer CC und
  Rückstrombegrenzung dokumentiert, ist aber kein Schaltregler und bei hoher
  USB-Leistung thermisch/energetisch ungünstig. Die blockierte LT3033-
  Simulation wird nicht wieder aufgenommen.
- **TPS25947 allein** ist ein eFuse-/Rückstromschutzbaustein, kein CV-Regler;
  **TPS63070 allein** ist CV-Buck-Boost, aber kein frei programmierter
  kontinuierlicher USB-Eingangs-CC-Regler. Beide bleiben mögliche Bausteine
  in einer Kombination, nicht Einzelnachweise.
- Ein Kandidat mit nur Peak-Schalterlimit, Hiccup/Foldback oder thermischem
  Abschalten wird nicht als Lösung für 100/500/900/1500/3000 mA geführt.

## Vorläufiges Ergebnis

Für die USB-Pfade ist der **MP2110** der kompakte neue Arbeitskandidat für
programmierbare Eingangsstrombegrenzung ab etwa 0,3 A; der **TPS62130A +
MAX17613A**-Verbund bleibt der
besser dokumentierte, aber komplexere
CV/Continuous-CC-Kandidat ab 0,15 A. Beide benötigen einen Nachweis des
Rückstrom- und Prebias-Verhaltens und lösen 100 mA nicht ohne Zusatzbereich.

Für die 6S-Batterie ist ein **LTC3789-basierter Buck-Boost** technisch breit
genug, aber kein einfacher Einzelchip. Ein LM61480-Q1/LM70660-Buck mit
externer CC-/Rückstromschleife ist eine mögliche 6S-Alternative, deren
geforderte kontinuierliche CC-Funktion noch nicht durch das Reglerdatenblatt
belegt ist. Es wird keine MPN ausgewählt und keine Spannungsstaffel bestätigt.

Kosten bleiben nur als qualitative Bandbreite offen: MP2110 ist ein einzelner
QFN-Regler mit Induktivität, Sense-/RSET- und Schutzpassiven; der
TPS62133/MAX17613A-Verbund und der LTC3789 mit vier Leistungsschaltern,
Sense-Widerständen und Gate-/Schutzteilen sind jeweils deutlich aufwendiger.
Aktuelle Einkaufspreise und Bestückbarkeit wurden in dieser Stufe nicht als
belastbare Werte erhoben.

## Noch erforderliche Nachweise

1. Herstellerkonforme Prüfplatine oder Labormuster für MP2110 und
   TPS62133/MAX17613A: 100/500/900/1500/3000 mA als getrennte Fälle, echte
   Eingangsstrommessung inklusive Eigenverbrauch, 5-V-Kabelabfall und
   USB-Suspend/Pre-Enumeration.
2. CV/CC-Übergang, dynamischer Lastsprung, Eingangsstromregelung,
   Ausgangsstrom und Leistungsbilanz getrennt erfassen; keine Endspannung als
   Erfolgsnachweis.
3. Fremdgespeister Ausgang, fehlender Eingang, Enable aus, Prebias und
   Rückstrom einschließlich stationärer Leckströme und Abschalttransienten.
4. Für den Batteriepfad: 6,0–9,6 V-Arbeitsbereich und 25,2-V-Fehlbestückung
   mit vollständiger SOA-/OVLO-/NTC-/Messpfadprüfung; 24 V reicht nicht als
   oberer Testwert.

## Quellen

- [MPS MP2110 Produktseite](https://www.monolithicpower.com/en/products/power-management/mp2110.html) – kontinuierlicher Eingang 3,3–5,4 V, 3 A, programmierbares Eingangslimit.
- [MPS MP2110 Datenblatt Rev. 1.11](https://www.monolithicpower.com/en/documentview/productdocument/index/version/2/document_type/Datasheet/lang/en/sku/MP2110/document_id/872) – S. 1, 3, 8, 10; CC-/Limit-/Enable-/OVP-Angaben.
- [TI TPS6213x Datenblatt Rev. F](https://www.ti.com/lit/ds/symlink/tps62133.pdf) – S. 3/5: TPS62130/TPS62130A einstellbar, TPS62133 fest 5,0 V; die konkrete Bestellvariante muss gegen die gewünschte Ausgangsspannung geprüft werden.
- [TI TPS62130 Produktseite](https://www.ti.com/product/TPS62130) – einstellbare Variante und TPS62130EVM.
- [ADI MAX17613A/B/C Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17613A-MAX17613C.pdf) – bestehender Continuous-Current-Limit-Kandidat; genaue Revision im vorhandenen M05-Bericht.
- [ADI LTC3789 Datenblatt Rev. C](https://www.analog.com/media/en/technical-documentation/data-sheets/3789fc.pdf) – S. 1 und 16; 4–38 V, Eingangs-/Ausgangsstromlimit, Start-Rückstromverhalten.
- [TI LM61480-Q1 Produktseite](https://www.ti.com/product/LM61480-Q1) – 3–36 V und 42-V-Transientenklasse; keine automatische CC-Freigabe ableiten.
- [TI TPS25810 Datenblatt Rev. C](https://www.ti.com/lit/ds/symlink/tps25810.pdf) – S. 1, 5–6; DFP/Power-Switch, 5-V-/3-A-Klasse, Rückleckstrom und Strombegrenzung.
