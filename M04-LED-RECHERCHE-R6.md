# M04 – LED-Ansteuerung und Beleuchtung

Stand: 11.12.2026. M04 ist verbindlich auf sieben logische Kanäle festgelegt; technische Qualifikation, keine Fertigungsfreigabe. REQUIREMENTS.md und bestehende PCB-/Softwaredateien bleiben unverändert.

## Kurzfazit

Für den Prototyp ist ein 8-bit-Register mit 3,3-V-Logik, externen Vorwiderständen, OE-PWM und einem zusätzlichen N-Kanal-MOSFET für die gemeinsame Pyramidenleitung die günstigste Lösung. Kandidat: SN74LVC595A. Für eine Kleinserie ist TLC59282DBQ elektrisch robuster, weil jeder Sinkstrom über einen Referenzwiderstand definiert wird. Ein I²C-Expander ist funktional möglich, aber für sieben reine Ausgänge kein guter Kosten- oder Robustheitsgewinn: keine geeignete gemeinsame PWM, zusätzliche Buslast und keine Konstantstromquelle.

## Kanaldefinition

| Kanal | Funktion |
|---|---|
| LED0–LED2 | USB-, BLE-, WLAN-Emblem, rot |
| LED3–LED4 | choH, Amber und Blau; nie gleichzeitig erforderlich |
| LED5 | Num, Amber |
| LED6 | gemeinsame Pyramidenleitung |

Die Pyramidenleitung schaltet bis zu fünf LEDs. Jede Pyramiden-LED erhält einen eigenen Vorwiderstand; sie dürfen nicht ohne Strombegrenzung parallel betrieben werden.

## Architekturvergleich

| Architektur | Vorteile | Nachteile / Befund |
|---|---|---|
| 74LVC595 + Widerstände | 3 GPIOs für DATA/CLK/LATCH plus OE-PWM; SPI-nahe Ansteuerung; sehr billig; ein Ausgang bleibt frei; Ausgänge abschaltbar | keine Konstantstromregelung; 3,3-V-Reserve bei Blau/Weiß knapp; Summenstrom und Temperatur müssen gemessen werden |
| 74HC/HCT595 | verfügbar und bekannt | HC bei 3,3 V nur mit passender VIH-Spezifikation; HCT ist 5-V-Logik und nicht die bevorzugte ESP32-S3-Direktlösung |
| PCA9534/MCP23008/PCF8574 | I²C, keine SPI-Pins; 8 Ausgänge | Ausgänge sind keine Konstantstromquellen; I²C-PWM unnötig; PCF8574 hat schwache High-Source-Eigenschaften |
| TLC59282 | 16 Konstantstrom-Sinks, ein R-IREF, 3,0–5,5 V, BLANK für globales Aus; 3,3-V-CMOS | größere Bauform; On/Off statt integrierter PWM; Power-on-Latch muss mit BLANK/Reset abgesichert werden |
| Diskrete MOSFET-Sinks | sehr billig, geringe Ruheströme | mehr Bauteile, Strom hängt von MOSFET/LED/Widerstand ab, schlechtere Reproduzierbarkeit |

## Treiberkandidaten

Preise sind beobachtete LCSC-Preise in USD ohne Versand, österreichische USt., Bestückung und Gebühren. Basic/Extended muss vor dem Auftrag im aktuellen BOM-Checker erneut geprüft werden.

| Bauteil | Versorgung / Lastdaten | PWM / Reset | LCSC / Preisindikator | Bewertung |
|---|---|---|---|---|
| TI SN74LVC595A, TSSOP-16 | 1,1–3,6 V; bei 3 V Datenblattwerte bis 24 mA Sink/Source, aber mit VOL/VOH-Abfall; kein Dauerwert für alle Pins daraus ableiten | OE aktiv-low, Ausgänge hochohmig; OE-Pull-up empfohlen; Power-on nicht als Sicherheits-Aus behandeln | genaue LCSC-MPN/Preis vor Auswahl verifizieren; TI-Datenblatt verfügbar | billigster Prototyp; 1–2 mA je Kanal anstreben |
| TI PCA9534PWR, TSSOP-16 | 2,3–5,5 V; 8 push-pull GPIO; LCSC nennt bis 10 mA Output-High, aber nur unter Datenblattbedingungen | Power-on Reset, Ports zunächst Eingänge/no glitch; keine OE/PWM | C133803; ca. $2,03 bei 1, $1,75 bei 10; in stock laut LCSC | möglich, aber teuer und ohne PWM-Vorteil |
| Microchip MCP23008 | 1,8–5,5 V; 8 GPIO; Datenblatt: bis 8,5 mA Sink bei 4,5 V, VOL max. 0,6 V; VOH min. VDD–0,7 V bei –3 mA/4,5 V | Standby max. 1 µA; Resetregister prüfen; keine OE/PWM | konkrete LCSC-Variante/Preis offen | nur sinnvoll, wenn freie I²C-Peripherie wichtiger ist |
| TI TLC59282DBQ, SSOP-24 | 3,0–5,5 V; 16 Konstantstrom-Sinks; bei VCC ≤3,6 V 2–35 mA einstellbar; typ. 0,31 V Sättigung bei 20 mA; LED-Seite bis 17 V | LAT übernimmt Daten; BLANK schaltet alle Ausgänge; Power-on-Latch nicht definiert | C129352; LCSC-Produkt vorhanden, aktueller Preis/JLC-Klasse verifizieren | elektrisch beste Wahl für gleiche Helligkeit |

Beim 595 werden DATA/CLK möglichst mit ESP32-SPI-MOSI/SCLK geteilt; LATCH und OE bleiben zusätzliche GPIOs. Die microSD-CS-Leitungen bleiben getrennt. Ein eigener Chip-Select für das Register oder eine getrennte SPI-Instanz ist erforderlich. TLC59282 benötigt SIN, SCLK, LAT und BLANK. Der I²C-Expander teilt SDA/SCL mit dem Matrixcontroller.

## Globale Helligkeit

Beim 595: OE aktiv-low mit einer ESP32-PWM verbinden und etwa 10 kΩ nach 3,3 V ziehen. DATA/CLK/LATCH schalten nur die einzelnen Kanäle. Beim TLC59282 kann BLANK-PWM als globale Helligkeit dienen; Flanken und EMV sind zu messen. Die Pyramiden-PWM darf nur bei gültiger Dock-Freigabe anliegen.

## Pyramidenbeleuchtung

Empfohlene Topologie: 3,3 V → fünf getrennte Vorwiderstände → LED-Anoden; gemeinsame Kathodenseite → Drain eines N-Kanal-MOSFET; Source → GND. Gate mit etwa 100 kΩ nach GND. Die M10-Hardwarefreigabe muss vor dem Gate liegen und beim Abheben unabhängig von Firmware low erzwingen. Keine Rückspeisung über die LED-Leitung.

Für 5–25 mA ist 2N7002 ausreichend; AO3400A ist elektrisch überdimensioniert, aber unkritisch. Konkrete Indikatoren: Slkor 2N7002 C350313, SOT-23, 60 V/115 mA, etwa $0,018 bei Kleinmengen; AO3400A-Varianten liegen je nach Hersteller grob bei $0,02–0,04.

Vorwiderstand: R = (3,3 V − VF − VDS)/IF. Bei weiß, typ. 2,8 V, sind 470 Ω bei 1 mA und 240 Ω bei 2 mA Startwerte. Bei VF nahe 3,3 V ist der Strom nicht garantiert. Der IN-S63AT-Datensatz nennt für Blau typ. 3,0 V und max. 3,6 V sowie für Weiß 2,8–3,9 V; daher zunächst 1 mA vermessen und nicht 5 mA als Serienwert voraussetzen.

## LED-Kandidaten

| MPN / Hersteller | Farbe / Bauform | Datenblatt-/Lieferantendaten | LCSC / Befund |
|---|---|---|---|
| KT-0603R, Hubei KENTO | Rot, 0603, 120° | 615–630 nm, VF 1,8–2,4 V, 300 mcd bei 20 mA | C2286, ab etwa $0,0075 bei 100; Basic-SMT laut LCSC |
| IN-S63AT5A, Inolux | Amber, 0603, 120° | 605–609 nm, VF typ. 1,9 V, 45 mcd bei 5 mA | C5656657, etwa $0,128 bei 5 bzw. $0,113 bei 50 |
| IN-S63AT5B, Inolux | Blau, 0603, 120° | typ. 468 nm, VF typ. 3,0 V, Bereich 2,8–3,6 V, 56 mcd bei 5 mA | C5356674; Preis/Bestückklasse prüfen |
| IN-S63AT5UW, Inolux | Weiß, 0603, 120° | typ. 2,8–3,0 V, max. 3,9 V, 900 mcd bei 5 mA im Datenblatt; LCSC-Produktwert 285 mcd | C7207730; Preis/Bestückklasse prüfen |

0603 reduziert Platz und Kosten. 0805/1206 können mechanisch heller wirken, sind aber bei 1–2 mA nicht automatisch besser. Für choH sind zwei getrennte LEDs (Amber/Blau) elektrisch flexibler als eine antiparallele Zweipin-LED; sie benötigen aber zwei Positionen und Widerstände. Eine gemeinsame-Anode/-Kathode-LED ist nur sinnvoll, wenn der Treiber Teilbeleuchtung sicher beherrscht.

## Spitzen-LED und Federkontakte

Für die Spitze wird eine bedrahtete LED oder SMD-LED mit werkseitig angelöteten Drähten empfohlen. Die Haube braucht dann eine kleine manuelle Zugentlastung; eine fertige LED-Platine ist für 5–25 mA wirtschaftlich nicht nötig.

| Kandidat | Mechanische Daten | Befund |
|---|---|---|
| Harwin P70-5000045R | freie Höhe 2,4 mm, normale Arbeitshöhe 1,9 mm, 1 A, 10.000 Zyklen, Gold | SMT; Preis und LCSC/JLC-Status offen |
| Harwin P70-6000045R | freie Höhe 2,8 mm, normale Arbeitshöhe 2,1 mm, 0,39 N, 1 A, 10.000 Zyklen, Gold | beste Toleranzreserve; Preis/Basic-Status offen |
| Harwin P70-7000045 | freie Höhe 2,5 mm, normale Arbeitshöhe 2,0 mm, 0,68 N, 2 A, 10.000 Zyklen, Gold | robuste SMT-Option; Preis/Basic-Status offen |
| JLC Kinghelm KH-205580-DZ | 1-poliger 8-mm-SMD-Gold-Pogo; JLC führt SMT Assembly | Federweg/Kraft/Lebensdauer vor Auswahl nachfordern |

Für zwei Kontakte bei kleinen LED-Strömen ist P70-6000045R der beste erste mechanische Vergleichskandidat, sofern die freie Höhe passt. In der gedruckten Haube genügen zwei bündige verzinnte oder vernickelte Messing-/Kupferflächen, bevorzugt kleine eingepresste Messingnieten oder M2-Unterlegscheiben mit angelötetem Draht. Leitkleber ist nicht nötig; die Kontaktflächen müssen größer als der Pogo-Kopf sein.

## Strom- und Kostenrahmen

Bei sieben Kanälen und 1 mA pro Anzeige liegen die aktiven Tastatur-LEDs bei maximal etwa 7 mA; die Pyramide addiert 5, 10 oder 25 mA. Der Treiber-Ruhestrom ist beim LVC595 laut Datenblatt max. 40 µA unter den angegebenen Bedingungen, beim MCP23008 max. 1 µA Standby und beim PCA9534 etwa 1 µA Standby. I²C-Pull-ups, MOSFET-Gate-Fehler, LED-Leckströme und aktive PWM sind darin nicht enthalten.

| Block | 595-Variante | TLC59282-Variante |
|---|---:|---:|
| Treiber | Ziel ca. $0,15–0,60; konkrete LCSC-Variante offen | Ziel grob $1–3; Preis verifizieren |
| sechs Tastatur-LEDs | etwa $0,05–0,70 je nach Mix | gleich |
| Widerstände | etwa $0,02–0,10 | ähnlich |
| Pyramiden-MOSFET/Gate | etwa $0,03–0,10 | gleich |
| zwei Hauben-Federkontakte | Angebot erforderlich; oft teurer als LEDs | gleich |
| Bestückung/Extended-Gebühr | unbekannt | unbekannt |

Pyramiden-LEDs, Spitzen-LED, Federkontakte, Gegenkontakte und Widerstände werden separat kalkuliert. M10-Dockschutz und Anwesenheitslogik dürfen nicht doppelt angesetzt werden.

## Empfehlung und Tests

1. Prototyp: SN74LVC595A, OE-PWM, 2N7002 und IN-S63AT5UW als weiße Referenz; Blau und Weiß bei 1 mA vermessen.
2. Kleinserie: TLC59282 nur übernehmen, wenn Verfügbarkeit und Mehrpreis akzeptabel sind; BLANK, Power-on und Dockfreigabe testen.
3. Jede LED bei 1 mA und 2 mA vermessen; 5-mA-Daten nicht ungeprüft extrapolieren.
4. SD-Aktivität prüfen: Register und SD-Transfer dürfen nicht dieselben Busdaten auswerten.
5. Dock abheben, schräg aufsetzen und Prellen simulieren; die Leitung muss sofort low/hochohmig werden.
6. Federkontakte mit gedruckter Haube auf Toleranz, 1000 Steckzyklen, Widerstand und Flackern prüfen.

## Offene Punkte

- Verbindliche R6-Kanalzahl: sieben; ein Ausgang des 8-bit-Registers bleibt frei.
- Konkrete JLCPCB-Basic-/Extended-Klassifikation für Treiber, LEDs und Federkontakte.
- Garantierte 1–2-mA-Lichtstärke und tatsächliche VF bei 3,3 V.
- M10-Freigabe-Latch, OE/BLANK-Verschaltung und Resetverhalten.
- Mechanische Arbeitshöhe der Federkontakte nach Hauben-/PCB-Toleranzen.

## Quellen

- [TI SN74LVC595A Datenblatt](https://www.ti.com/lit/ds/symlink/sn74lvc595a.pdf)
- [TI TLC59282 Produktseite](https://www.ti.com/product/TLC59282)
- [Microchip MCP23008 Datenblatt](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP23008-and-MCP23008-Data-Sheet-DS20001919.pdf)
- [NXP PCA9534 Produktseite](https://www.nxp.com/products/interfaces/ic-spi-i3c-interface-devices/general-purpose-i-o-gpio/8-bit-ic-bus-and-smbus-low-power-i-o-port-with-interrupt:PCA9534)
- [LCSC PCA9534PWR C133803](https://www.lcsc.com/product-detail/C133803.html)
- [LCSC KT-0603R C2286](https://www.lcsc.com/product-detail/C2286.html)
- [LCSC Inolux IN-S63AT5A C5656657](https://www.lcsc.com/product-detail/C5656657.html)
- [LCSC Inolux IN-S63AT5B C5356674](https://www.lcsc.com/product-detail/C5356674.html)
- [LCSC Inolux IN-S63AT5UW C7207730](https://www.lcsc.com/product-detail/C7207730.html)
- [Inolux IN-S63AT-Datenblatt](https://datasheet.lcsc.com/lcsc/2411011303_Inolux-IN-S63AT5YG_C6879331.pdf)
- [LCSC 2N7002 C350313](https://www.lcsc.com/product-detail/MOSFETs_Slkor-SLKORMICRO-Elec-2N7002_C350313.html)
- [Harwin P70 Vergleichstabelle](https://www.tti.com/content/dam/ttiinc/manufacturers/harwin/doc/harwin-smt-spring-loaded-pogo-pin-comparison-chart.pdf)
- [JLCPCB Kinghelm KH-205580-DZ](https://jlcpcb.com/partdetail/Shenzhen_KinghelmElec-KH_205580DZ/C530677)

