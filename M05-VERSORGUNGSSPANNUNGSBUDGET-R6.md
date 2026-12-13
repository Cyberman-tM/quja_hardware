# M05 – Versorgungsspannungsbudget R6

Stand: 12.12.2026. Stufe 1 der Machbarkeitsprüfung zur direkten
Leistungsaddition auf der Verbraucherschiene. Dies ist eine vorläufige
Dokumentenanalyse, keine Simulation, keine Reglerauswahl, keine
Architekturentscheidung und keine Hardwarefreigabe.

## Ergebnis in Kürze

Die verbindliche zentrale Zielschiene bleibt 3,3 V mit 2 A Dauerstrom plus
Transientenreserve. Die illustrative direkte Staffelung 3,45/3,30/3,15 V ist
für die bereits festgelegten digitalen IC-Kandidaten grundsätzlich plausibel,
aber nicht freigegeben. Der ESP32-S3-WROOM-1-N16R8 ist der engste gemeinsame
Grenzfall: bei 3,15 V und ±2 % Reglertoleranz bleiben nur 87 mV bis zur
Untergrenze 3,0 V; bei 3,45 V und ±2 % bleiben nur 81 mV bis zur Obergrenze
3,6 V. Leitungsabfall, Rückstromsperre, Ripple, Lastsprung und Temperatur
verbrauchen diese Marge.

Die direkte Addition ist deshalb nur dann vorläufig machbar, wenn die
Verbraucher entweder eine gemeinsame 3,3-V-Nachregelung erhalten oder die
Staffelung mit nachgewiesenen Worst-Case-Grenzen betrieben wird. microSD-Karten,
M07, konkrete NFC-Module, LED-VF/Logikpegel, M10-Load-Switches und M14-
Peripherie verhindern derzeit eine belastbare Gesamtfreigabe.

## Status- und Quellenregeln

| Kennzeichnung | Bedeutung |
|---|---|
| festgelegt | aus `REQUIREMENTS.md`/R6-Architektur verbindlich oder als aktueller Arbeitsstand festgelegt |
| bevorzugt | Arbeitskandidat, noch nicht qualifiziert |
| Alternative | ausdrücklich genannte Rückfall-/Vergleichsoption |
| unbekannt | keine belastbare MPN, kein garantierter Bereich oder keine Betriebsdaten vorhanden |
| absolute Maximum Ratings | Schadensgrenze, nicht als Betriebsfenster verwendet |
| typisch/abgeleitet | Planungswert, kein garantierter Nachweis |

Die M05-Budgetwerte in `POWER-BUDGET-R6.md` sind Arbeitswerte und keine
Herstellerfreigaben. Modulgrenzen, IC-Grenzen und die Grenzen konkreter
Breakout-/Fertiggeräte werden getrennt behandelt.

## Verbraucher und Versorgungsschienen

| Verbraucher/Block | Status und MPN | vorgesehene Schiene | belastbares Fenster bzw. Planungsgrenze | Budgetbewertung |
|---|---|---|---|---|
| M01 Hauptcontroller | festgelegt: ESP32-S3-WROOM-1-N16R8; WROOM-1U Alternative | zentrale 3,3-V-Schiene | Espressif-Produktselektor: 3,0–3,6 V für das Modul. Die Modul-Datenblattversion im R6-Dokument ist noch nicht festgeschrieben. | **kritischer gemeinsamer Grenzfall**; bei 3,15 V ±2 % nur 3,087–3,213 V, bei 3,45 V ±2 % 3,381–3,519 V. Drop/Ripple/Transienten benötigen jeweils ≤87 mV bzw. ≤81 mV Restmarge. |
| M03 Scan-MCU | bevorzugt: STM32G030K8T6; CH32V203C8T6 Alternative | 3,3-V-Schiene | STM32G030K8 Produktseite: 2,0–3,6 V, -40…85 °C; POR/PDR integriert. CH32V-Bereich für die Alternative noch nicht im aktiven R6-Nachweis fixiert. | Für 3,15–3,45 V nicht spannungsbegrenzend; Alternative separat verifizieren. ADC-/GPIO-Logik und Resetverhalten bleiben zu prüfen. |
| M04 Logiktreiber | bevorzugt: TI SN74LVC595A; TLC59282DBQ Alternative | 3,3-V-Schiene | SN74LVC595A Datenblatt Rev. A, §5.3/S. 5: VCC 1,1–3,6 V; bei VCC 3,0 V sind ±24 mA als Ausgangskennwert angegeben, nicht pauschal für alle Kanäle/Dauerlast. | Spannungsfenster passt. LED-VF, Ausgangs- und Summenstrom sowie OE/Reset bleiben die eigentliche Grenze. 3,45 V verändert LED-Ströme, 3,15 V verschärft Blau/Weiß-Headroom. |
| M04 LEDs/MOSFETs | festgelegt: sieben logische Kanäle; konkrete LEDs unbekannt; 2N7002/AO3400A Arbeitskandidaten | direkte 3,15/3,30/3,45-V-Schiene nur als Untersuchung | LED-VF, Helligkeit bei 1–2 mA und MOSFET-Ansteuerung sind nicht durch eine gemeinsame MPN abgesichert. | Keine harte Ausschlussentscheidung möglich. Vorwiderstände und niedrige Standardhelligkeit müssen je Staffelspannung vermessen werden. |
| M06 Audio | bevorzugt: MAX98357AETE+T | bevorzugt 3,3 V | MAX98357A/MAX98357B Datenblatt Rev. 16: Single Supply 2,5–5,5 V; I²S 8–96 kHz; kein MCLK; 2,4 mA Ruhestrom typisch. | 3,15–3,45 V liegt im IC-Fenster. Lautsprecherstrom/Leistung, BTL-Ausgang, SD_MODE und tatsächliche 8-Ω-Sprachlast bleiben zu messen; Pegel-/Reset-Interaktion mit ESP-Schiene offen. |
| M07 Warnung | bevorzugt entkoppelter 3-V-Piezo; konkrete Ausführung/Komparator offen | eigene Warnschiene hinter Puffer | `reviews/archive/R6-superseded/M05-M07-ENERGIE-RECHERCHE-R6.md` nennt 3 V, ca. 3 mA und 6,8 mF als Arbeitswerte; Herstellerfenster des konkreten Piezo-/Treiberpaares fehlt. | 3,15 V ist nicht automatisch ein zulässiger 3-V-Piezo-Betrieb. Lokale Begrenzung oder eigener Regler ist möglich, aber nicht entschieden. Warnung darf nicht von ESP/MAX98357A abhängen. |
| M08 NFC – PN7160 | Untersuchungskandidat, konkretes Fertigmodul bevorzugt | 3,3 V bzw. Modul-VANT getrennt | NXP PN7160-Daten: Hostversorgung 2,8–5,5 V, RF-Treiberversorgung 2,7–5,25 V, RF-Treiber bis 250 mA; Modul-/VANT-Konfiguration und tatsächliche Bibliothek offen. | 3,15–3,45 V liegt nominell im IC-Fenster, aber 3,15-V-Drop/RF-Last und Fertigmodul-Power-Pfad müssen separat geprüft werden. Keine Freigabe für Type-4-Last. |
| M08 NFC – ST25R3916B | Untersuchungskandidat, Modulrevision offen | 3,3 V oder 5-V-RF-Pfad je Konfiguration | ST DS13541 Rev. 11, Tabelle 123/S. 144: VDD/VDD_TX 2,6–5,5 V bei -40…105 °C bzw. 2,4–5,5 V bei -20…105 °C; sup3V-Konfiguration 2,6–3,6 V bzw. 2,4–3,6 V. VDD_IO 1,65–5,5 V. | 3,15–3,45 V ist nur in passender sup3V-/Temperatur-/RF-Konfiguration plausibel. RF-Treiberstrom, Antenne und Modulversorgung bleiben offene Grenzfälle. |
| M09 microSD, Karte 1/2 | zwei Karten festgelegt, konkrete Kartentypen unbekannt | gemeinsame 3,3-V-Schiene; gemeinsamer SPI, getrennte CS | Kartenabhängige Betriebs-/I/O-Grenzen, Einschaltstrom, Busy-Zeit und zulässiger Ripple sind nicht festgelegt. `POWER-BUDGET-R6.md` arbeitet mit 20–65 mA typisch und ca. 200 mA vorläufig je Karte. | **Budget- und Rückspeisungsblocker für eine Freigabe.** 3,15 V darf nicht aus generischem SD-Wissen als garantiert abgeleitet werden. Kartenklasse, simultane Last und lokale Entkopplung messen/definieren. |
| M10 Dockschutz/Anwesenheit | Panasonic ESE16J001 bevorzugt; Load-Switch/Logik unbekannt | 3,3 V für Logik/Enable, Dockkontakte führen 3,3 V und Signale | ESE ist ein passiver Schalter; Versorgungsspannungsfenster der noch ungewählten Load-Switch-/Treiberkette fehlt. | Kein Verbraucherfenster ohne konkrete Schutzbauteile. Abheben muss 3,3-V-/SPI-/LED-Freigabe hardwareseitig sperren; Kontaktabfall als Budgetposten offen. |
| M11 Pyramide/LEDs/NFC-Tag | passiv; zwei SD, passive NFC-Konfiguration, optionale LEDs | Dock-3,3 V und gemeinsame LED-Leitung | keine eigene Versorgung; reale Kontakt-/NFC-/LED-Last hängt von M10/M11-Kontakten und M04 ab. | Passive Pyramide ist kein eigener Reglerverbraucher, aber Kontaktabfall und LED-Spitzenlast müssen in die 3,3-V-Schiene. |
| M05 Mess-/Schutz-/Steuerbausteine | konkrete Topologie offen; LT3033/TPS63070/TPS25947/TPS62133 nur Arbeits-/Vergleichskandidaten | Eingang, Zwischenbus und/oder zentrale 3,3 V | LT3033 Rev. A: 0,95–10 V Eingang, Dropout max. 240 mV bei 3 A; TPS63070 Rev. B: 2,0–16 V Eingang, 2,5–9 V Ausgang, 2 A nur unter Datenblattbedingungen. | Diese Daten begrenzen mögliche Versorgungstopologien, wählen aber keinen Regler aus. M05-Eingangs-/Ausgangsreserve, CC, Rückstrom und USB-Suspend bleiben separate Arbeitspakete. |
| M12 Schalter/Taster | bevorzugt SK-23D07/SK12D07/B3F-4055; passive Kontakte | Logik-Pull-ups typ. 3,3 V | konkrete MPN/Beschaltung offen; kein eigener nennenswerter Versorgungskanal | Spannung nicht begrenzend; Verwechslungsschutz zu M06 und Recovery-Hardware bleiben offen. |
| M13/M14 | optional/offen; Carrier noch nicht festgelegt | unbekannt | keine verbindliche MPN, keine GPIO-/Versorgungsliste | **nicht in die gemeinsame Schnittmenge einrechenbar**; jede Aussage bleibt parametrisch. |

## Betriebsmodi und gleichzeitige Lasten

| Modus | gleichzeitig vorgesehene Verbraucher | Spannungseinschränkung |
|---|---|---|
| PC-USB | ESP32-S3, Scan-MCU, M04, M06, M07, NFC, zwei SD nach Freigabelogik, Dock-/M05-Logik, WLAN/BLE und USB-Daten | Worst Case umfasst WLAN-RF, Audio-Spitze, NFC-RF, SD-Anlauf und Dockkontaktabfall. 3,3 V/2 A bleibt Ziel, aber keine belastbare Lastsumme. |
| USB-Netzteil/Powerbank ohne Daten | BLE, WLAN/Web, NFC, Pyramide, Status, Audio; USB-Daten entfallen | NFC/SD/Audio können gleichzeitig die zentrale Schiene belasten; M09-Start und M08-RF sind offen. |
| Batterie | BLE, Matrix, erforderliche Statusanzeigen, Audio; WLAN/NFC/Pyramide aus | 3,15-V-Direktaddition muss auch bei Batterie-Wandlerabfall und Audio-Spitze sicher bleiben; M07-Warnung separat. |
| Recovery | USB-only, Bluetooth/WLAN aus | Recovery-Schiene/Reset und M05-Abschaltung sind nicht durch die Verbraucherfenster allein nachgewiesen. |

## Schnittmengen und drei Konzepte

### A – bisheriger Zwischenbus mit zentralem 3,3-V-Regler

Die Verbraucher werden auf einer geregelten 3,3-V-Schiene versorgt. Für die
festgelegten ICs ist das die robusteste Schnittmenge: ESP32 3,0–3,6 V, M03
2,0–3,6 V, SN74LVC595A 1,1–3,6 V, MAX98357A 2,5–5,5 V und die untersuchten
NFC-Kandidaten werden nominell erreicht. Die zentrale Versorgung muss jedoch
2 A plus Reserve liefern; M05 muss dabei Eingangsspannung, Kabelabfall,
Rückstromsperre und Quellenaddition separat nachweisen. Dies ist eine
Budgetbewertung, keine Auswahl des zentralen Reglers.

### B – direkte Addition mit illustrativen Sollwerten 3,45/3,30/3,15 V

Die drei Schienen liegen nominal in der IC-Schnittmenge. Mit ±2 % ergeben sich
3,381–3,519 V, 3,234–3,366 V und 3,087–3,213 V. Der kritische Rand ist nicht
M03 oder M04, sondern M01: 3,15 V darf am ESP32-Pin nicht unter 3,0 V fallen,
3,45 V nicht über 3,6 V steigen. Bei 3,15 V bleiben nur 87 mV für Leitungs-,
Kontakt-, Rückstromsperr-, Ripple- und Transientenverluste; bei 3,45 V nur
81 mV für Überschwingen und Toleranzen. Ein 3,3-V-I²C-/SPI-Verbund über drei
Schienen benötigt zusätzlich Pegel-/Pull-up- und Rückspeisungsnachweise.

Die direkte Addition ist daher **vorläufig nicht ausgeschlossen, aber nicht
freigegeben**. Die Spannungsstaffelung selbst ist nur ein illustratives
Prüfszenario.

### C – Mischvariante mit lokaler Nachregelung empfindlicher Verbraucher

ESP32-S3, SD und gegebenenfalls NFC erhalten eine lokale 3,3-V-Nachregelung;
LEDs, Audio oder weniger empfindliche Verbraucher könnten an einer
direkten Staffel-Schiene verbleiben. Das erhöht Bauteilzahl und Verlustleistung
und kann bei 3,15 V Eingang einen Buck-Boost statt eines einfachen Buck/LDO
erfordern. Es reduziert jedoch die gemeinsame M01-/SD-Marge und entkoppelt
Audio-/LED-Lastsprünge. Diese Variante ist als Vergleich sinnvoll, nicht als
Entscheidung.

## Worst-Case-Grenzwerte und offene Nachweise

| Prüffall | Erforderlicher Nachweis/zulässige Grenze | Status |
|---|---|---|
| M01 low rail | Verbraucherpin mindestens 3,0 V inklusive ±2 %, Temperatur, Ripple, Kontakt/Leitung und Lastsprung; bei 3,15-V-Soll nominal höchstens 87 mV Gesamtverlust | offen |
| M01 high rail | Verbraucherpin höchstens 3,6 V inklusive ±2 %, Überschwingen und Quellenwechsel; bei 3,45-V-Soll nominal höchstens 81 mV Gesamtüberschwingen | offen |
| M03/M04 | 2,0–3,6 V bzw. 1,1–3,6 V einhalten; Logikpegel und Ausgangsstrom unter Staffelspannung messen | offen |
| M06 | 2,5–5,5 V einhalten; Audio-Spitzenstrom, SD_MODE-Reset und BTL-Last bei 3,15/3,45 V messen | offen |
| M08 | konkretes Modul, RF-Versorgung, VANT/VDDIO, Type-4-Last und Startstrom festlegen | offen |
| M09 | konkrete Kartenklasse, 2-Karten-Startprofil, Busy-/Schreiblast, Rückspeisung und Entkopplung messen | offen |
| M07 | konkreten Piezo/Treiber mit 3-V-Arbeitsbereich und Puffergrenzen nachweisen | offen |
| M10/M11 | Kontaktabfall, Load-Switch-UVLO, Abhebesequenz und LED-Spitzenlast unter realer Mechanik prüfen | offen |
| M13/M14 | Versorgung/GPIO/Peripherie erst nach Ressourcenprüfung festlegen | offen |

## Quellen

- Espressif, **ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8 (02.03.2026)** und Produktselektor: [Technical Documents](https://www.espressif.com/en/support/download/documents/modules?field_type_tid%5B%5D=838), [Product Selector](https://products.espressif.com/product-selector). Versorgung des gewählten Moduls im Selektor: 3,0–3,6 V.
- STMicroelectronics, **STM32G030K8 Produktseite**, Versorgung 2,0–3,6 V und POR/PDR: [STM32G030K8](https://www.st.com/content/st_com/en/products/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus/stm32-mainstream-mcus/stm32g0-series/stm32g0x0-value-line/stm32g030k8.html).
- Texas Instruments, **SN74LVC595A Datasheet Rev. A (SCASE93A, revised October 2025)**, §5.3/S. 5: [PDF](https://www.ti.com/lit/ds/symlink/sn74lvc595a.pdf).
- Analog Devices, **MAX98357A/MAX98357B Datasheet Rev. 16 (29.07.2019)**: [Product page and datasheet](https://www.analog.com/en/products/MAX98357A.html).
- NXP, **PN7160/PN7161 product information and PN7160A1EV parameters**, host 2,8–5,5 V, RF 2,7–5,25 V: [PN7160](https://www.nxp.com/products/PN7160).
- STMicroelectronics, **ST25R3916B/17B/19B Datasheet DS13541 Rev. 11**, Table 123/S. 144: [PDF](https://www.st.com/resource/en/datasheet/st25r3916b.pdf).
- Analog Devices, **LT3033 Datasheet Rev. A**, S. 3, elektrische Kennwerte: [PDF](https://www.analog.com/media/en/technical-documentation/data-sheets/LT3033.pdf).
- Texas Instruments, **TPS63070 Datasheet Rev. B (SLVSC58B)**, §7.5/S. 6: [PDF](https://www.ti.com/lit/ds/symlink/tps63070.pdf).

## Abgrenzung

Dieser Bericht ändert keine Anforderungen, keine Architektur, keine Bauteil-
oder Reglerentscheidung, keine BOM und keine Hardware-/Firmwaredatei. Die
direkte Addition bleibt ein zu untersuchender Vorschlag. Für die nächste Stufe
sind konkrete Karten, NFC-Modulrevision, M07-Treiber, M10-Load-Switch,
Temperatur-/Toleranzannahmen und Messprofile zu entscheiden oder ausdrücklich
als Parameter zu führen.
