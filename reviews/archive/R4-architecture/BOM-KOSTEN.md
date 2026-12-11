# R4 · Controller-BOM und Kosten

Stand 6. Dezember 2026. USD netto, einseitige Standard-PCBA mit selektivem Werkslack. Jeder Typ erscheint einmal. K = R3-Katalogstaffel zum selben Stichtag, S = vorläufige Spezifikation mit Preisreserve. Die R3-Bezeichnungen in der letzten Tabelle dienen der Rückverfolgung. Es liegen weder ein CAM-Angebot noch eine bestellreife Stückliste vor.

Planstand je Controller: **70 Typen, 218 Bestückungspositionen, 847 Lötstellen**. R3 hatte 80 Typen, 260 Positionen, 1.046 Lötstellen. Ein SMT-Pad/Schirmanschluss zählt als eine geplante Stelle.

| Typ / Beschaffungs-ID | Funktion oder Spezifikation | Anzahl | Stellen/Stk. | Quelle | Preis/Stk. bei 6 / 10 / 20 |
| --- | --- | --- | --- | --- | --- |
| C19725033 BQ25185DLHR | BQ25185DLHR · LiFePO₄-Lader/Power Path | 1 | 11 | K | 1.64 / 1.37 / 1.37 |
| C2845237 TPS63802DLAR | TPS63802DLAR · SYS auf 3V3 | 1 | 11 | K | 0.96 / 0.81 / 0.81 |
| C2913202 ESP32-S3-WROOM-1-N16R8 | ESP32-S3-WROOM-1-N16R8 · ESP32-S3 N16R8 | 1 | 41 | K | 5.45 / 4.79 / 4.79 |
| C132554 TUSB320LAIRWBR | TUSB320LAIRWBR · CC nur UFP | 1 | 12 | K | 1.45 / 1.25 / 1.25 |
| C111738 TPS2553DBVR-1 | Je ein latched 3V3-Schalter für NFC und Karten | 2 | 6 | K | 0.36 / 0.36 / 0.32 |
| C165948 TYPE-C-31-M-12 | TYPE-C-31-M-12 · USB-C Eingang | 1 | 16 | K | 0.19 / 0.19 / 0.19 |
| C131941 TPS22918DBVR | Nur gemeinsame Lichtfreigabe | 1 | 6 | K | 0.34 / 0.34 / 0.34 |
| C2856798 FPC-05F-10PH20 | FPC-05F-10PH20 · A1-Matrix FFC | 3 | 12 | K | 0.12 / 0.12 / 0.09 |
| C2868382 TLV6700DDCR | TLV6700DDCR · Fenster für Zelltemperatur/Spannung | 2 | 6 | K | 1.74 / 1.74 / 1.62 |
| C7519 USBLC6-2SC6 | Nur USB D± am Eingang | 1 | 6 | K | 0.17 / 0.17 / 0.17 |
| C148077 AW9523BTQR | AW9523BTQR · GPIO/Licht | 2 | 25 | K | 0.33 / 0.33 / 0.33 |
| C2827321 S4-3528RGBTA-A | S4-3528RGBTA-A · RGB gemeinsame Anode | 7 | 4 | K | 0.03 / 0.03 / 0.03 |
| C160352 B2B-PH-SM4-TB(LF)(SN) | B2B-PH-SM4-TB(LF)(SN) · choH/Num | 2 | 4 | K | 0.21 / 0.21 / 0.21 |
| C160353 B3B-PH-SM4-TB(LF)(SN) | B3B-PH-SM4-TB(LF)(SN) · Akku+NTC; Kontakte qualifizieren | 1 | 5 | K | 0.25 / 0.25 / 0.25 |
| C160354 B4B-PH-SM4-TB(LF)(SN) | B4B-PH-SM4-TB(LF)(SN) · NFC-Kabel | 1 | 6 | K | 0.28 / 0.28 / 0.28 |
| C105188 TLV3201AIDBVR | TLV3201AIDBVR · schneller Abschaltkomparator | 1 | 5 | K | 0.87 / 0.75 / 0.75 |
| C404027 TLV75533PDBVR | TLV75533 · nur CC/Schutz/Standby an 3,3 V, unabhängig vom App-Schalter | 1 | 5 | K | 0.12 / 0.12 / 0.12 |
| C25804 0603WAF1002T5E | Pull-ups für Eingänge und Freigaben | 20 | 2 | K | 0.00 / 0.00 / 0.00 |
| C14663 CC0603KRX7R9BB104 | Entkopplung der verbleibenden ICs | 20 | 2 | K | 0.01 / 0.01 / 0.01 |
| R3-S04 | Schaltreglerspule SYS, z. B. 0,47 µH nach TI und Isat | 1 | 2 | S | 0.22–0.70 / 0.22–0.70 / 0.22–0.70 |
| R3-S05 | Effektive 10 µF X7R an VIN/SYS/BAT und Reglern | 6 | 2 | S | 0.03–0.12 / 0.03–0.12 / 0.03–0.12 |
| R3-S06 | 22 µF X7R für Lastsprünge hinter Softstart | 3 | 2 | S | 0.05–0.22 / 0.05–0.22 / 0.05–0.22 |
| R3-S07 | 1 µF im Schutz-/Reglerzweig | 5 | 2 | S | 0.01–0.04 / 0.01–0.04 / 0.01–0.04 |
| R3-S08 | Keramik-Kleinwert für Filter/Hysterese, zu bemessen | 4 | 2 | S | 0.00–0.03 / 0.00–0.03 / 0.00–0.03 |
| R3-S09 | 5,1 kΩ 1% VSET/ILIM | 1 | 2 | S | 0.00–0.02 / 0.00–0.02 / 0.00–0.02 |
| R3-S10 | 866 Ω 1% ISET | 1 | 2 | S | 0.00–0.02 / 0.00–0.02 / 0.00–0.02 |
| R3-S11 | 5 Reihen, 15 Spalten und Reserve für Signaldämpfung | 21 | 2 | S | 0.00–0.02 / 0.00–0.02 / 0.00–0.02 |
| R3-S12 | Farbkanal-Widerstand nach Vf; Start 220 Ω | 21 | 2 | S | 0.00–0.02 / 0.00–0.02 / 0.00–0.02 |
| R3-S13 | choH/Num Strombegrenzung pro Ader ca. 165 Ω | 4 | 2 | S | 0.00–0.03 / 0.00–0.03 / 0.00–0.03 |
| R3-S14 | I²C Pull-up, z. B. 4,7 kΩ | 6 | 2 | S | 0.00–0.02 / 0.00–0.02 / 0.00–0.02 |
| R3-S15 | 100 kΩ EN/Pulldown | 10 | 2 | S | 0.00–0.02 / 0.00–0.02 / 0.00–0.02 |
| R3-S16 | Hochspannungsfeste CC-ESD/OV-Stufe für beide CC | 1 | 8 | S | 0.25–1.25 / 0.25–1.25 / 0.25–1.25 |
| R3-S17 | VBUS TVS/Transientenschutz, mit OVP koordinieren | 1 | 2 | S | 0.09–0.40 / 0.09–0.40 / 0.09–0.40 |
| R3-S18 | Pack-Verpolschutz und rücksperrender Startpfad | 2 | 6 | S | 0.12–0.55 / 0.12–0.55 / 0.12–0.55 |
| R3-S21 | Eine unabhängige Referenz für 3V3-OV | 1 | 3 | S | 0.12–0.50 / 0.12–0.50 / 0.12–0.50 |
| R3-S27 | Timer/Reset/Hardware-Watchdog für ESP und sichere Freigaben | 1 | 8 | S | 0.22–0.95 / 0.22–0.95 / 0.22–0.95 |
| R3-S28 | Ein Fehlerspeicher; Neustart durch bewusste Freigabe | 1 | 8 | S | 0.08–0.40 / 0.08–0.40 / 0.08–0.40 |
| R3-S29 | Budget und Pilot/Watchdog/CE | 2 | 14 | S | 0.08–0.40 / 0.08–0.40 / 0.08–0.40 |
| R3-S31 | UVLO/EN und Pufferfreigabe | 1 | 8 | S | 0.12–0.65 / 0.12–0.65 / 0.12–0.65 |
| R3-S34 | Geschaltete Restentladung | 1 | 2 | S | 0.01–0.03 / 0.01–0.03 / 0.01–0.03 |
| R3-S35 | Packpfad-/Leitungssicherung, Abschaltvermögen abgleichen | 1 | 2 | S | 0.10–0.55 / 0.10–0.55 / 0.10–0.55 |
| R3-S36 | 10-kΩ-NTC Packauflage/Board, eigener Sensor je Stelle | 2 | 2 | S | 0.03–0.20 / 0.03–0.20 / 0.03–0.20 |
| R3-S37 | Unabhängiger rückstellender Board-Temperaturschalter | 1 | 5 | S | 0.25–1.10 / 0.25–1.10 / 0.25–1.10 |
| R3-S38 | Ioff-NFC-Busisolator | 1 | 8 | S | 0.20–0.80 / 0.20–0.80 / 0.20–0.80 |
| R3-S39 | ESD Arrays Matrix/SPI/Service | 5 | 6 | S | 0.06–0.35 / 0.06–0.35 / 0.06–0.35 |
| R3-S40 | Stecker für optionalen Leckagesensor (Sensor extern) | 1 | 4 | S | 0.10–0.28 / 0.10–0.28 / 0.10–0.28 |
| R3-S41 | Ein/Aus-Schalter für Enable, kein Schalten der Ladeleitung | 1 | 4 | S | 0.15–0.75 / 0.15–0.75 / 0.15–0.75 |
| R3-S42 | Config, BT, Profile, BOOT und RESET | 5 | 4 | S | 0.05–0.20 / 0.05–0.20 / 0.05–0.20 |
| R3-S43 | TUSB320LAI VBUS_DET 887 kΩ/1% nach TI | 1 | 2 | S | 0.00–0.02 / 0.00–0.02 / 0.00–0.02 |
| R3-S46 | Kartenstromlimit an 3V3 | 1 | 2 | S | 0.01–0.04 / 0.01–0.04 / 0.01–0.04 |
| R3-S47 | ILIM-Widerstand NFC | 1 | 2 | S | 0.01–0.04 / 0.01–0.04 / 0.01–0.04 |
| R3-S48 | OVP/UV/NTC Teiler weitere Werte, Wert A | 3 | 2 | S | 0.01–0.04 / 0.01–0.04 / 0.01–0.04 |
| R3-S49 | OVP/UV/NTC Teiler weitere Werte, Wert B | 3 | 2 | S | 0.01–0.04 / 0.01–0.04 / 0.01–0.04 |
| R3-S50 | OVP/UV/NTC Teiler weitere Werte, Wert C | 3 | 2 | S | 0.01–0.04 / 0.01–0.04 / 0.01–0.04 |
| R3-S51 | OVP/UV/NTC Teiler weitere Werte, Wert D | 3 | 2 | S | 0.01–0.04 / 0.01–0.04 / 0.01–0.04 |
| R3-S52 | Statusleuchten-Ausgangsfreigabe bidirektional choH/Num | 1 | 8 | S | 0.12–0.50 / 0.12–0.50 / 0.12–0.50 |
| C130204 TCA9535PWR | TCA9535PWR · Matrix, 0x20 | 1 | 24 | S | 0.90–1.60 / 0.90–1.60 / 0.90–1.60 |
| USB-ILIM | TPS22950 (WCSP, Grundtyp) · USB-Gesamtlimit | 1 | 6 | S | 0.45–1.25 / 0.45–1.25 / 0.45–1.25 |
| R-BOOT | 14 kΩ ca. · Startlimit, qualifizieren | 1 | 2 | S | 0.00–0.03 / 0.00–0.03 / 0.00–0.03 |
| R-CONFIG | Parallelwiderstand für konfigurierten USB-Zustand | 1 | 2 | S | 0.00–0.03 / 0.00–0.03 / 0.00–0.03 |
| R-CC | Parallelwiderstand für 1,5-/3-A-Klasse | 1 | 2 | S | 0.00–0.03 / 0.00–0.03 / 0.00–0.03 |
| MOS-CTRL | Kleinsignal-Doppel-MOS für Limitwahl/Entladung | 2 | 6 | S | 0.04–0.20 / 0.04–0.20 / 0.04–0.20 |
| SPI-OE | SN74LVC125A mit Ioff · 7 SPI-Leitungen, gesperrt bei Dock-Aus | 2 | 14 | S | 0.12–0.40 / 0.12–0.40 / 0.12–0.40 |
| SPI-R | 33 Ω Startwert · Serienabschluss SPI inkl. CS | 7 | 2 | S | 0.00–0.03 / 0.00–0.03 / 0.00–0.03 |
| PILOT | Fensterkomparator für kodierten voreilend öffnenden Pilot | 1 | 6 | S | 0.25–1.30 / 0.25–1.30 / 0.25–1.30 |
| DOCK-IF | verriegelte mehrpolige interne Dockverbindung, ESP-Seite | 1 | 17 | S | 0.25–1.35 / 0.25–1.35 / 0.25–1.35 |
| CAP | Versuchsreserve für einen Low-ESR-Elko nach Messung | 1 | 2 | S | 0.15–1.50 / 0.15–1.50 / 0.15–1.50 |
| CAP-LIMIT | integrierte Vorlade-/Überbrückungsstufe, mit Fehlerabschaltung dimensionieren | 1 | 6 | S | 0.20–0.95 / 0.20–0.95 / 0.20–0.95 |
| VBUS-DET | stromsparender VBUS-Detektor, resetfester Ausgang | 1 | 5 | S | 0.10–0.50 / 0.10–0.50 / 0.10–0.50 |
| C3662793 TPS259470LRPWR | TPS259470LRPWR · echte VBUS-Rückstromsperre und einstellbare OV-Abschaltung | 1 | 11 | S | 1.50–12.13 / 1.50–12.13 / 1.50–12.13 |

## Fertigung und Vergleich

| USD je Board außer Los | 6 | 10 | 20 |
| --- | --- | --- | --- |
| Katalogteile | 17.68 | 16.27 | 15.88 |
| Schätzteile | 7.86–39.55 | 7.86–39.55 | 7.86–39.55 |
| Material gesamt | 25.54–57.23 | 24.13–55.82 | 23.74–55.44 |
| Rohplatine 2 Lagen | 2.48–6.80 | 1.75–4.80 | 1.20–3.30 |
| Einrichtung / Schablone | 4.26 / 1.37 | 2.56 / 0.82 | 1.28 / 0.41 |
| Feeder | 17.85 | 10.71 | 5.36 |
| Bestückung (SMT / ggf. 20 manuelle Stellen) | 1.36–1.65 | 1.36–1.65 | 1.36–1.65 |
| Röntgen, Verpackung, ggf. Vorrichtung + Handrüsten | 2.14–5.48 | 2.14–4.14 | 1.32–2.32 |
| Werkslack | 1.59 | 1.16 | 0.84 |
| R4 je Controller | 56.59–96.23 | 44.62–81.66 | 35.50–70.60 |
| R4 Los | 339.52–577.37 | 446.24–816.65 | 710.09–1411.91 |
| R4 inkl. modellierter Fracht/EUSt pro Controller | 72.90–126.47 | 56.55–104.60 | 44.11–88.01 |
| R3 je Controller | 69.41–105.09 | 55.02–87.38 | 44.42–74.27 |
| R3−R4, unteres / oberes Szenario | 12.82 / 8.86 | 10.40 / 5.72 | 8.92 / 3.67 |
| Davon gleich bepreister Katalogkern, vor neuen Schätzteilen | 8.51 | 7.72 | 7.45 |
| Davon Feederdifferenz | 2.55 | 1.53 | 0.77 |
| Davon angenommener Lagen-/Rohplatinenwechsel | 1.85–4.53 | 1.25–3.20 | 0.80–2.20 |

Kernteildifferenz, entfallene Feeder und angenommene Rohplatinenänderung sind bereits im Gesamtvergleich enthalten. Neue Teile wie der TCA9535 und der Eingangslimiter stehen in den Schätzteilen. Der Katalogvergleich allein überschätzt deshalb den Materialgewinn. Gleiche R3-Ansätze für Lack (75 cm² als Rechengröße), Röntgen (ein Modul), Einrichtgebühr, Schablone, 1,53 USD je Feeder und Los sowie Arbeit. Preisbasis 2-Lagen-Modell 11–30 USD je Los plus 0,65–1,80 USD/Board. Bei vier Lagen die ausgewiesene Rohplatinendifferenz wieder addieren. Für die zweite Kostengrenze sind 16,42 USD Vorrichtung und 3,58 USD Handrüsten pro Los enthalten. Die WLCSP-/QFN-Auswahl kann weitere Röntgenprüfungen auslösen. Fracht 25–55 USD/Los, Österreich-Modell 20 % auf Ware plus Fracht, Abwicklung/Zoll und reale Lieferkonditionen offen. Economic ist erst mit freigegebenen Bauteilen und Lackprozess sinnvoll vergleichbar. Standard rechnet Basic und Extended pro Feeder ab.

Die hohe Kostengrenze enthält 12,13 USD je TPS259470L (LCSC-Kleinmengen-Referenz, 10+: 11,76 USD). Die günstige Variante mit 1,50 USD ist eine Beschaffungsannahme, kein bestätigter JLC-Preis. Bei 2 USD tatsächlichem Preis fällt die hohe Rechnung um 10,13 USD/Board. Die entfernte R3-Klemmvariante ist im Katalogkern enthalten, der neue OVLO-Typ zählt unter Schätzteilen. [LCSC-Referenz](https://www.lcsc.com/product-image/C3662793.html) · [JLC-Bestückbarkeit](https://jlcpcb.com/partdetail/TexasInstruments-TPS259470LRPWR/C3662793)

## Austauschbare Baugruppen pro Gerät

| Baugruppe | preisseitige Annahme | je 6 / 10 / 20 Stück (Los) |
| --- | --- | --- |
| NFC PV532 | 12 USD + 0,50–2 USD Kabel | 75–84 / 125–140 / 250–280 USD |
| NFC BerryBase als Alternative | 7,20 EUR inkl. USt. plus Kabel | 43,20 / 72 / 144 EUR ohne Kabel |
| geschützter LFP-Pack mit NTC/PCM und Kabel | 12–25 EUR Schätzung | 72–150 / 120–250 / 240–500 EUR |
| Aufnahme samt Kabel und Führungen | 14 Federkontakte × 0,18–0,45 USD + Träger, Gegenstecker, Kabel, Zusammenbau 2–6 USD | 27,12–73,80 / 45,20–123,00 / 90,40–246,00 USD |
| passive Pyramide ohne Karten | 4 Sockel × 0,20–0,85 USD, Platinen/Passiva 1,50–4,50, Tag 0,30–1,50, Mechanik/Montage 1,50–5,00 | 24,60–86,40 / 41,00–144,00 / 82,00–288,00 USD |

Aufnahme somit 4,52–12,30 USD, Cartridge 4,10–14,40 USD je Stück. Karten, Entwicklung, Gehäusewerkzeuge, externe Tastenkappen/A1-Baugruppen und ggf. Einfuhr auf getrennte Sendungen separat. R3 setzte für eine aktive Pyramide ohne Karten 8,30–26,50 USD an; R4 braucht dafür die Kontaktaufnahme. R3 weist deren Mechanik nicht gleichwertig aus. Daraus folgt kein verlässlicher Systempreisvorteil dieser Höhe.

## Prüfung der 80 R3-Einkaufspositionen

| R3-Typ / alte Funktion | R3 → R4 Stk. | Entscheidung |
| --- | --- | --- |
| C19725033 · BQ25185DLHR · LiFePO₄-Lader/Power Path | 1 → 1 | Gleiche Funktion |
| C2845237 · TPS63802DLAR · SYS auf 3V3 | 1 → 1 | Gleiche Funktion |
| C2913202 · ESP32-S3-WROOM-1-N16R8 · ESP32-S3 N16R8 | 1 → 1 | Gleiche Funktion |
| C633333 · USB2512B-AEZG · USB2512B; zwei Downstream-Ports | 1 → 0 | Hub samt DS-Pfaden entfällt |
| C132554 · TUSB320LAIRWBR · CC nur UFP | 1 → 1 | Gleiche Funktion |
| C111738 · TPS2553DBVR-1 · Dock/NFC mit getrennt dimensionierten Stromgrenzen | 2 → 2 | Je ein latched 3V3-Schalter für NFC und Karten |
| C165948 · TYPE-C-31-M-12 · USB-C Eingang | 1 → 1 | Gleiche Funktion |
| C456016 · AF 10.0 QT-ZB6.8 · geschützte interne Dock-Kabelbuchse; verriegeln | 1 → 0 | USB-Dockkabel entfällt |
| C114218 · DM3AT-SF-PEJM5 · interne microSD | 1 → 0 | Vier Sockel ausschließlich in der Cartridge |
| C7809 · SN74LVC07APWR · Open Drain 16 Spalten | 3 → 0 | Spalten über TCA9535 |
| C273642 · SN74HC595PWR · HC595 Matrix | 2 → 0 | Spalten über TCA9535 |
| C131941 · TPS22918DBVR · SD, Licht, Logikdomäne/Sequenz | 3 → 1 | Nur gemeinsame Lichtfreigabe |
| C2856798 · FPC-05F-10PH20 · A1-Matrix FFC | 3 → 3 | Gleiche Funktion |
| C2870148 · TPS259472LRPWR · Eingangs-eFuse; Niedrigstrom separat | 1 → 0 | Feste Klemmvariante durch einstellbare OVLO-Abschaltvariante C3662793 ersetzt |
| C2868382 · TLV6700DDCR · Fenster für Zelltemperatur/Spannung | 2 → 2 | Gleiche Funktion |
| C7519 · USBLC6-2SC6 · HS-ESD am Eingang und Dock | 2 → 1 | Nur USB D± am Eingang |
| C148077 · AW9523BTQR · GPIO/Licht | 2 → 2 | Gleiche Funktion |
| C2827321 · S4-3528RGBTA-A · RGB gemeinsame Anode | 7 → 7 | Gleiche Funktion |
| C160352 · B2B-PH-SM4-TB(LF)(SN) · choH/Num | 2 → 2 | Gleiche Funktion |
| C160353 · B3B-PH-SM4-TB(LF)(SN) · Akku+NTC; Kontakte qualifizieren | 1 → 1 | Gleiche Funktion |
| C160354 · B4B-PH-SM4-TB(LF)(SN) · NFC-Kabel | 1 → 1 | Gleiche Funktion |
| C41430893 · CPG151101S11-16 · Gerätetaster-Sockel | 3 → 0 | Gerätetasten als Taster |
| C81598 · 1N4148W · Gerätetaster-Dioden | 3 → 0 | Drei Gerätetasten liegen außerhalb der Scanmatrix |
| C105188 · TLV3201AIDBVR · schneller Abschaltkomparator | 1 → 1 | Gleiche Funktion |
| C404027 · TLV75533PDBVR · USB-3V3 Hub/Hilfslogik | 1 → 1 | TLV75533 · nur CC/Schutz/Standby an 3,3 V, unabhängig vom App-Schalter |
| C25804 · 0603WAF1002T5E · 10 kΩ Pull-ups/Standardlogik | 18 → 20 | Pull-ups für Eingänge und Freigaben |
| C14663 · CC0603KRX7R9BB104 · 100 nF X7R Abblockung | 30 → 20 | Entkopplung der verbleibenden ICs |
| R3-S00 · 24-MHz-Quarz, USB-Hub | 1 → 0 | Hub entfällt |
| R3-S01 · C0G Quarzlast, paarweise gleich | 2 → 0 | Hubquarz entfällt |
| R3-S02 · 24C02 mit A0, zwei Profilimages, ein selektierter 0x50 | 2 → 0 | Hubprofile entfallen |
| R3-S03 · USB-Hub RBIAS 12 kΩ/1% | 1 → 0 | Hub entfällt |
| R3-S04 · Schaltreglerspule SYS, z. B. 0,47 µH nach TI und Isat | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S05 · Effektive 10 µF X7R an VIN/SYS/BAT und Reglern | 9 → 6 | Weiterverwendet / Stückzahl angepasst |
| R3-S06 · 22 µF X7R für Lastsprünge hinter Softstart | 5 → 3 | Weiterverwendet / Stückzahl angepasst |
| R3-S07 · 1 µF X7R für Hub, LDO, Reset | 8 → 5 | 1 µF im Schutz-/Reglerzweig |
| R3-S08 · Keramik-Kleinwert für Filter/Hysterese, zu bemessen | 4 → 4 | Weiterverwendet / Stückzahl angepasst |
| R3-S09 · 5,1 kΩ 1% VSET/ILIM | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S10 · 866 Ω 1% ISET | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S11 · 47 Ω Schutz/Matrix/Kabel | 22 → 21 | 5 Reihen, 15 Spalten und Reserve für Signaldämpfung |
| R3-S12 · Farbkanal-Widerstand nach Vf; Start 220 Ω | 21 → 21 | Weiterverwendet / Stückzahl angepasst |
| R3-S13 · choH/Num Strombegrenzung pro Ader ca. 165 Ω | 4 → 4 | Weiterverwendet / Stückzahl angepasst |
| R3-S14 · I²C Pull-up, z. B. 4,7 kΩ | 4 → 6 | Weiterverwendet / Stückzahl angepasst |
| R3-S15 · 100 kΩ EN/Pulldown | 10 → 10 | Weiterverwendet / Stückzahl angepasst |
| R3-S16 · Hochspannungsfeste CC-ESD/OV-Stufe für beide CC | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S17 · VBUS TVS/Transientenschutz, mit OVP koordinieren | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S18 · Doppel-MOSFET rückwärts sperrend Eingang/ESP/Pack/Dock | 4 → 2 | Pack-Verpolschutz und rücksperrender Startpfad |
| R3-S19 · Präzisions-Strommessverstärker High-Side | 1 → 0 | Begrenzung im Lastschalter |
| R3-S20 · Shunt Kelvin 50 mΩ 1%, thermisch auslegen | 1 → 0 | Kein Strommonitor |
| R3-S21 · Referenz für Strombudget und unabhängige 3V3-Überwachung, getrennte ICs | 2 → 1 | Eine unabhängige Referenz für 3V3-OV |
| R3-S22 · Analogschalter Schwellwertwahl Fail-low | 1 → 0 | Widerstandsfreigabe mit einfachen FETs |
| R3-S23 · Grenzwertteiler für 89 mA, Präzisionswert | 2 → 0 | Programmierwiderstand am integrierten Schalter |
| R3-S24 · Grenzwertteiler für 300 mA, Präzisionswert | 2 → 0 | Programmierwiderstand am integrierten Schalter |
| R3-S25 · Grenzwertteiler für 1,30 A, Präzisionswert | 2 → 0 | Gemeinsame hohe Stufe |
| R3-S26 · Grenzwertteiler für 1,85 A, Präzisionswert | 2 → 0 | 3 A hat gleiche Obergrenze wie 1,5 A |
| R3-S27 · Timer/Reset/Hardware-Watchdog für ESP und sichere Freigaben | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S28 · Hardware-Latch/Fehlerverriegelung/Startversuch | 2 → 1 | Ein Fehlerspeicher; Neustart durch bewusste Freigabe |
| R3-S29 · Mehrfachgatter für Portfreigabe, Reset, Lade-CE | 3 → 2 | Budget und Pilot/Watchdog/CE |
| R3-S30 · Stromregler/Pass-FET linear, SOA und Abschaltung | 2 → 0 | Integrierte Begrenzung |
| R3-S31 · Zweikanal-Komparator Rail-Good/Cap-UVLO/Vorladung | 2 → 1 | UVLO/EN und Pufferfreigabe |
| R3-S32 · Elko-Puffer gesamt 13,6 mF, je 6.800 µF ≥6,3 V | 2 → 0 | Größe erst nach Bootmessung; separate Musterreserve unten |
| R3-S33 · Vorladestrom-/ESP-Zweig-Sensewiderstand | 2 → 0 | Integrierte Begrenzung |
| R3-S34 · Abschalt-Entladewiderstand 1 kΩ | 2 → 1 | Geschaltete Restentladung |
| R3-S35 · Packpfad-/Leitungssicherung, Abschaltvermögen abgleichen | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S36 · 10-kΩ-NTC Packauflage/Board, eigener Sensor je Stelle | 2 → 2 | Weiterverwendet / Stückzahl angepasst |
| R3-S37 · Unabhängiger rückstellender Board-Temperaturschalter | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S38 · Ioff-Busisolator NFC bzw. Trennung Status/LED bei Reset | 2 → 1 | Ioff-NFC-Busisolator |
| R3-S39 · ESD an langen Matrix-/SD-/Serviceleitungen, Mehrfacharray | 5 → 5 | ESD Arrays Matrix/SPI/Service |
| R3-S40 · Stecker für optionalen Leckagesensor (Sensor extern) | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S41 · Ein/Aus-Schalter für Enable, kein Schalten der Ladeleitung | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S42 · BOOT, RESET und direkte physische Bestätigung, gleiche Drucktaster | 3 → 5 | Config, BT, Profile, BOOT und RESET |
| R3-S43 · TUSB320LAI VBUS_DET 887 kΩ/1% nach TI | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S44 · Dock-Anwesenheitsschalter, mechanische Lage offen | 1 → 0 | Zweipolige Pilotcodierung im Sockel |
| R3-S45 · Steckbare Dock-Statusleitung, falls kein Host-Helfer; budgetiert | 1 → 0 | Keine USB-Bridge; lokales Medienereignis |
| R3-S46 · ILIM-Widerstand Dock | 1 → 1 | Kartenstromlimit an 3V3 |
| R3-S47 · ILIM-Widerstand NFC | 1 → 1 | Weiterverwendet / Stückzahl angepasst |
| R3-S48 · OVP/UV/NTC Teiler weitere Werte, Wert A | 3 → 3 | Weiterverwendet / Stückzahl angepasst |
| R3-S49 · OVP/UV/NTC Teiler weitere Werte, Wert B | 3 → 3 | Weiterverwendet / Stückzahl angepasst |
| R3-S50 · OVP/UV/NTC Teiler weitere Werte, Wert C | 3 → 3 | Weiterverwendet / Stückzahl angepasst |
| R3-S51 · OVP/UV/NTC Teiler weitere Werte, Wert D | 3 → 3 | Weiterverwendet / Stückzahl angepasst |
| R3-S52 · Statusleuchten-Ausgangsfreigabe bidirektional choH/Num | 1 → 1 | Weiterverwendet / Stückzahl angepasst |

[JLCPCB Gebührentabelle](https://jlcpcb.com/help/article/pcb-assembly-price) · [Werkslack](https://jlcpcb.com/help/article/conformal-coating-spray-service) · [AT-Einfuhr](https://www.bmf.gv.at/themen/zoll/internethandel-fernverkauf/internet-shopping-versandhandel.html)
