# quja' · BOM- und Kostenrahmen R6 modular

Stand: 14.12.2026. M01 ist mit dem ESP32-S3-WROOM-1U-N16R8 bevorzugt. Die
übrigen bisherigen R6-Kostenwerte bleiben historische Planwerte und werden
wegen der festgelegten Scan-MCU, drei statt vier Karten und offenen
M03/M04/M05/M08/M14-Auswahl nicht ungeprüft summiert.

## Kostenbasis

Das Ziel von 75 EUR je Tastatur bei zehn Stück umfasst Kaufteile, A1-/Carrier-
Platinen, Bestückung, Kaufmechanik, Versand und Steuern. Eigener Druck,
Arbeitszeit, Entwicklung, Powerbank und die herausnehmbare Datenstein-Pyramide
sind ausgeschlossen. Der vollständige Akkupackpreis wird in den tatsächlichen
Gesamtkosten geführt und 50 % mit Sternchen auf das 75-EUR-Ziel angerechnet.
Das Dock und seine Schutz-/Kontakt-
elektronik sind enthalten.

Das frühere A1-Angebot bleibt die Basis: 20 bestückte Platinen 82,63 EUR,
Versand 41,62 EUR, Rabatt −9,22 EUR, gesamt 115,03 EUR. Für 30 Platinen ist
dies kein Angebot; 17,25 EUR je Tastatur ist nur eine lineare Orientierung.

## Aktuelle Arbeits-BOM ohne erfundene MPN-Auswahl

| Modul | Zählstatus | Kostenstatus |
|---|---|---|
| M01 ESP32-S3-Hauptcontroller | ESP32-S3-WROOM-1U-N16R8 mit Folienantenne bevorzugt, WROOM-1 Rückfall; SMD auf M14 bevorzugt; Devboard nur Prototyping | Preis, Antenne, Versand/Bestückung offen; der frühere 6-EUR-Wert bezog sich auf WROOM-1 |
| M02 drei A1-Platinen | unverändert; Schalter/FFC-Kabel außerhalb des Angebots | 17,25 EUR Orientierung plus Staffel/USt. offen |
| M03 separater Scan-MCU | STM32G030K8T6, LCSC C431631, LQFP32, SMD auf M14 bevorzugt; CH32V203C8T6 Alternative | **ca. 2 EUR** MCU, Bestückung/Versand offen; noch nicht freigegeben |
| M04 sieben logische LED-Kanäle | 3× rot für USB/Bluetooth/WLAN, 2× choH Amber/Blau, 1× Num Amber, 1× gemeinsame Pyramidenleitung; SN74LVC595A + OE-PWM bevorzugt, ein Ausgang frei, TLC59282 Alternative | technische Qualifikation offen |
| M05 USB + Akku | gemeinsamer USB-C-Daten-/Energieanschluss, MAX77787-Arbeitsbasis, AP4-UVLO/Latch, TPS63802DLAR, U5+U11 für vier Messstellen, geschützter austauschbarer 1S-Pack | AP5-Teiluntergrenze ca. $2,46 aus belegten IC/Kondensator-Indikatoren; MAX77787/Pack/Schutz/Bestückung/Versand/Steuer offen, Pack separat mit 50 %* |
| M07 Ausfallwarnung | entkoppelter 3-V-Piezo, TLV3012B-/Komparatorlogik, vorläufig 6,8 mF Puffer | ca. 1–2 EUR Planbandbreite, nicht verifiziert |
| M06 Audio | MAX98357AETE+T, 3,3 V, I²S ohne MCLK, Mono, austauschbarer 8-Ω-Lautsprecher bevorzugt | vorläufig 4 EUR Planwert; keine bestätigte Einkaufssumme, Lautsprechervariante kann teurer sein |
| M07 Ausfallwarnung | aktiver oder passiver Piezo getrennt ausweisen; beim passiven Piezo ggf. separaten Oszillator berücksichtigen; entkoppelter Puffer | Mehrkosten offen |
| M08 NFC | MFRC522/WS1850S/FM17550/FM17580 zusätzlich untersucht; ST25R3916B/PN7160 als Rückfall | vollständiges Subsystem für 10 Stück, JLCPCB-Bestückbarkeit und Type-4-Nachweis offen; Ziel 2–6 EUR je Tastatur nicht belegt |
| M09 drei aktive microSD | ESP32-direkt, gemeinsamer SPI, drei CS; keine Zusatzcontroller | Karten ausgeschlossen; Sockel separat |
| M10 Dockseite | neun leichte Federstreifen, Panasonic ESE16J001 C79140, Freigabelogik, Load-Switch, SPI-/LED-Schutz | Schalter **ca. 0,50 EUR**; Federstreifen, Logik, Schutz nicht belastbar |
| M11 Pyramide separat | Grundplatine, 3× liegender TF-01A C91145, 9 Kontaktkörper, Leitkleber, NFC-Tag, 4 Seiten-LEDs, Spitzen-LED, Gegenkontakte, Widerstände, Schrauben, Gewichte, optionale Kristalle | **separate Übersicht; nicht im 75-EUR-Ziel**. CNC, Leitkleber, Federkontakte und Zusatzgewichte unbestätigt |
| M12 Schalter/Taster | G-Switch SK-23D07/SK12D07 und Omron B3F-4055 bevorzugt; TE-Rückfalloptionen; JST-PH bevorzugt | Planwert 3,00 EUR je Tastatur: 0,30 + 0,30 + 0,70 + 1,20 + 0,50; Auswahl/Beschaltung/Qualifikation offen |
| M13/M14 Erweiterung/Carrier | optional/offen | nicht einpreisen |

## Historische Werte und Doppelzählung

Die vorherige R6-BOM mit 74HC154, einem 74HC595, vier aktiven Karten und einer
festen Controller-Kostenbreite ist **überholt**. Insbesondere dürfen folgende
Blöcke nicht gleichzeitig aus alten Tabellen und neuen Modulpreisen addiert
werden:

- Scan-MCU und direkte ESP32-/74HC154-Matrix;
- der RGB-/10-Kanal-Ansatz; verbindlicher M04-Stand sind sieben logische Kanäle, ein Registerausgang bleibt frei;
- vier Kartenversorgung/CS sowie die frühere Zwei-Karten-Architektur;
- senkrechte SD-Tochterplatinen, deren Steckverbinder und die alte zwingende UND-Verriegelung;
- PowerPath, Batterie-OV/UV/NTC und Audio-/Warnversorgung, wenn sie im Carrier
  bereits enthalten sind;
- Controller-PCBA und fertiges ESP32-Board samt Trägerplatine.

## Kostenmodell nach Auswahl

Eine neue Summe wird erst nach M04, M05, M08 und M14 sowie der Qualifikation
der M03-Bestückung aus Einzel-
positionen erstellt. Sie muss mindestens getrennt ausweisen:

1. A1-Angebot und Hochrechnung für 30 Platinen;
2. Scan-MCU/Controller und tatsächliche Bestückungspositionen;
3. drei aktive Karten, liegende Sockel, Dockkontakte und Schutz;
4. USB-/PowerPath-/Ladepfad einschließlich akkuspezifischem Träger, NTC-
   Anschluss und Packstecker; Akkuchemie, Pack und Halterdetails bleiben offen;
5. LED-Treiber, Audio und unabhängige Ausfallwarnung;
6. Kaufmechanik, Versand und österreichische Steuern.

Die getrennte Pyramidenseite wird bis zu belastbaren Preisen als Mengenliste
geführt und nicht in eine Scheinsumme überführt. Das Kostenmodell bleibt damit
mit dem unveränderten 75-EUR-Ziel konsistent: Die Pyramide, ihre microSD-Karten
und Powerbank sind ausgeschlossen; der vollständige Akkupackpreis wird separat
geführt und 50 % mit Sternchen angerechnet; das tastaturseitige Dock ist
eingeschlossen.

Bis dahin darf kein Gesamtpreis als erreicht oder als belastbare Überschreitung
behauptet werden. Die 75-EUR-Anforderung bleibt unverändert bestehen.

## Laufende Kostenplanungsregeln

Während der Konzeptentwicklung werden Bandbreiten, Schätzungen, bestätigte
Preise und verbindliche Angebote getrennt geführt. Fehlende Positionen bleiben
als fehlend gekennzeichnet und werden nicht mit null angesetzt. Versand, Steuern,
Bestückung und einmalige Kosten werden ihrer tatsächlichen Zuordnung zugeordnet;
Doppelzählungen sind auszuschließen.

Soweit sinnvoll abgrenzbar, werden neben der Gesamtsumme die Zusatzkosten für
Grundfunktion, WLAN, allgemeines NFC, flexible Energieversorgung, priorisierte
Leistungsaddition, Datenspeicher-Dock und Audio/Sprachausgabe ausgewiesen.
Gemeinsam genutzte Komponenten dürfen dabei nicht mehrfach vollständig
angesetzt werden. Diese Regeln sind methodische Ergänzungen und keine neue
Gesamtkalkulation.

## M05-Akku-Kostenregel und Abgrenzung

Die Teil-BOM bewertet nur die neue Akkuvariante. Ladecontroller,
Referenzbeschaltung, USB-Schutz/Freigabe, NTC-/Latcheschnittstelle,
3,3-V-Buck-Boost, Energiemessung, Steckverbinder, anteilige M14-Bestückung
und der akkuspezifische Träger werden getrennt geführt. Der vollständige
Akkupackpreis zählt zu den tatsächlichen Gesamtkosten; 50 % werden mit
Sternchen (*) auf das 75-EUR-Ziel angerechnet. Preise, Schätzungen und fehlende
Positionen bleiben getrennt. Die frühere 8–13-EUR-Dreiquellenbandbreite ist
historisch und darf nicht als aktuelle Akku-BOM verwendet werden.

### M05 AP5 Teil-BOM (14.12.2026)

Der tatsächliche Arbeitsstand steht in `M05-INTEGRATION-KOSTEN-R6.md` und im
KiCad-Netzlistenexport. Belegte Preisindikatoren sind TPS63802DLAR $0,8506
bei 10 Stück, SN74LVC1G74DCUR $0,4394 bei 10 Stück, INA219BIDR ca. $1,09
als LCSC-Indikator und zwei 22-µF-Murata-Kondensatoren ab ca. $0,0378/Stück.
Die rechnerische Teiluntergrenze von ca. $2,46 ist weder eine vollständige
M05-Summe noch in EUR umgerechnet. TPS3840DL26DBVR, MAX77787HEWX+,
XFL4015-471ME, Schalter, Shunts, Q2/F1, NTC/Stecker, übrige Passivteile,
Pack/Träger, PCB/Bestückung, Versand und Steuer bleiben ausdrücklich offen;
fehlende Positionen werden nicht als null angesetzt.
