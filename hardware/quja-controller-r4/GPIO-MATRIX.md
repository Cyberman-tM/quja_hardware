# R4 · GPIO, Tasten und Anzeigen

## Pinbelegung des ESP32-S3-WROOM-1-N16R8

Zuordnung für die Machbarkeitsplanung. Die USB-Pins gehören zur nativen OTG-PHY. UART0 bleibt davon unabhängig. Die beiden I²C-Controller werden separat verwendet, damit ein steckendes NFC-Modul die Tastaturabfrage nicht blockiert.

| GPIO | Funktion | Richtung / Zustand bei Reset |
|---|---|---|
| 0 / EN | BOOT / RESET | Servicetaster, definierte Straps und EN-Supervisor. GPIO0 bleibt ausschließlich für Boot/Service. |
| 1 / 2 | Packspannung / Board-NTC | ADC1 mit kalibriertem Teiler bzw. NTC. Thermische Abschaltung separat. |
| 3, 45, 46 | Straps | Frei halten bzw. Modulvorgaben einhalten. Kein Taster oder Stecker darf den Startmodus ungewollt ändern. |
| 4–8 | ROW0–ROW4 | Eingänge mit 10 kΩ Pull-up, Wakeup je nach Schlafzustand und Freigabe. |
| 9 | COUNT der passiven Sockelschalter | ADC1_CH8, nur mit gültiger Pilotkennung auswerten. |
| 10 / 47 | SDA / SCL des steckbaren NFC | Separater I²C-Bus, schaltbarer Ioff-Puffer, Pull-ups für beide Domänen; Polling mit Timeout. |
| 11 / 12 | CS2 / CS3 | Getrennt, passiver Pull-up zur geschalteten Kartenspannung. |
| 13 / 14 | SDA / SCL für Matrix und Licht | 400 kHz als Ziel, feste Adressen, priorisierte Scantransaktionen. |
| 15 / 16 / 17 / 18 | SCLK / MOSI / MISO / CS0 | Allgemeiner SPI-Host SPI2 oder SPI3. Pins per GPIO-Matrix, kurze Leitungen, DMA-Puffer im geeigneten RAM. |
| 19 / 20 | USB D− / D+ | Native PHY, keine 5-V-Pegel an GPIOs. |
| 21 | Config | Kleiner Taster direkt nach GND mit externem Pull-up. Früher Bootzugriff ohne I²C, kein Strapping-Pin. |
| 38 | CS1 | Vierter Kartenselect zusammen mit GPIO18/11/12. |
| 39 / 40 | Dockleistung anfordern / Pilotverlust-IRQ lesen | Request mit Pulldown, unabhängige Hardware schaltet sofort bei Bruch ab. |
| 41 | VBUS gültig | Vom batterieunabhängigen Spannungsdetektor mit 3V3-kompatiblem Ausgang, auch beim Abziehen gültig. |
| 42 | USB konfiguriert und aktiv | Reset/Detach/Suspend zieht Budgetfreigabe zurück. Kein unmittelbarer Anschluss an Port-EN. |
| 43 / 44 | UART0 TX / RX | Geschützte Servicepads, kein Strom über UART bei ausgeschaltetem Gerät. |
| 48 | Externes Watchdog-Lebenszeichen | Flanken nur aus überwachten Tasks, Puffer-/Portfehler dominant. |
| 22–25 / 26–34 / 35–37 | Nicht verfügbar | 22–25 existieren beim S3 nicht; Modul-/Speicheranschlüsse 26–34 nicht als freie I/O einplanen. 35–37 beim N16R8 für Octal-PSRAM reserviert. |

[Espressif Modul und Varianten](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) · [USB-Device-PHY](https://docs.espressif.com/projects/esp-idf/en/v6.0/esp32s3/api-reference/peripherals/usb_device.html)

## Wie die Matrix gelesen wird

Drei 10-polige A1-Anschlüsse. Pins 1–5 ROW0–4 gemeinsam; Pins 6–10 fünf **eigene** Spalten je Modul. 15 Spalten adressierbar, 14 in der Bestückung mit zwei 5×5 und einem 5×4 aktiv. Die bestehende Richtung ROW → Switch → Anode → Kathode → COL verlangt, dass eine ausgewählte Spalte Strom **senkt**. An den drei neuen kleinen Gerätetastern gibt es keine MX-Sockel oder Matrixdioden. Config liegt direkt an GPIO21, BT und Profile am zweiten AW.

TCA9535PWR (0x20) hat nach POR Eingänge. Beide Ausgangslatches initial auf Null für alle 15 Spalten setzen, **bevor** Richtungen geändert werden. Ein ausgewähltes Bit wird Ausgang Low, alle übrigen Spalten bleiben Eingang/hochohmig. P0.0–7 = Modul A COL0–4, Modul B COL0–2; P1.0–6 = Modul B COL3–4, Modul C COL0–4. P1.7 ist ein eigener Ausgang AUX_READY mit externem Pulldown. Dieses Bit in Daten- und Richtungs-Schattenregistern vom Scan maskieren. Erst nach sicherer AW- und TCA-Initialisierung einschalten. Nach Brownout neu initialisieren. Bei hängendem Bus externes Watchdog-Signal entzieht den gefährdeten Verbrauchern die Freigabe. [TI TCA9535](https://www.ti.com/lit/ds/symlink/tca9535.pdf)

Bei einem Bankwechsel zuerst die alte Spalte freigeben, dann die neue aktivieren oder beide Register in definierter Reihenfolge schreiben und **erst nach vollständiger Umschaltung** die Reihen lesen. Eine kurzzeitig doppelt aktive Spalte würde das Sample verfälschen. Bei 400 kHz kosten Adresse, Register und zwei Datenbytes rund 90 µs; 15 Schritte benötigen mindestens 1,35 ms, realistisch etwa 2–4 ms mit Settling und Treiberlatenz. Entprellung über reale Zeit, zunächst 5–10 ms, HID-Ereignisse separat puffern. Alle Spalten Low als optionaler Wake-Zustand, danach normalen Scan neu starten. Externe Serienwiderstände 47 Ω je Reihe und Spalte begrenzen kleine Störungen. Fünf gleichzeitig gedrückte Tasten ergeben mit fünf 10-kΩ-Pull-ups höchstens 1,65 mA, ca. 78 mV am gemeinsamen 47-Ω-Spaltenwiderstand. Diode, Spaltensättigung und Leitung müssen zusammen die Low-Schwelle auch bei Kälte einhalten. 47 Ω allein wäre kein sicherer Schutz gegen Fremdversorgung/harte 3V3-Brücke; die A1-FFC führen nur matrixeigene, passiv hochgezogene Leitungen. Kurzschluss gegen Masse, Nachbarpins und ESD am konfektionierten Kabel testen.

| Variante | Bedarf, Kostenansatz bei 10 | Entscheidung |
|---|---|---|
| Alle Spalten an nativen OD-GPIO | 15 Ausgänge + 5 Reihen, kein Treiber | Mit USB, SPI/4 CS, ADC, Service und direktem Config ist die vollständige Belegung nicht möglich. Straps/PSRAM sind keine Reserve. |
| Teilweise direkt | Z. B. 7 MCU-Spalten und ein 8-Bit-Expander, oder 74HC4067 als einzelner 16:1-Schalter mit gemeinsamem GND, 4 Adressbits + Inhibit | Spart gegenüber 5 Logik-ICs; 7 freie Pins fehlen. Beim Analogmux sind Reset-Inhibit, Durchlasswiderstand/Low-Marge und vier zusätzliche Steuersignale zu bewerten; Adressierung über AW würde ebenfalls I²C belegen. |
| TCA9535 als 16-Bit-Expander | Eine TSSOP-24-Position, nutzt bestehenden lokalen I²C, 0,90–1,60 USD Budget. Händlerstaffel 10 Stück rund 1,13 USD | Vorzugsvariante. POR hochohmig, ein freier Ausgang, gut prüfbare Pegel. Drittes AW9523B wäre im R3-Snapshot mit ca. 0,33 USD noch günstiger, braucht aber Nachweis seiner adressabhängigen Reset-Ausgangszustände und sicheren Isolation vor Initialisierung. |
| Zwei OD-Schieberegister | 2 × NPIC6C596A, 4 MCU-Leitungen inkl. /OE. Preisreferenz der A-Version ab ca. 1,15 USD je IC mit unbestätigter Verfügbarkeit. Echte OD-Ausgänge, hohe Scanrate. | Elektrisch interessante Reserve. Nur die A-Version ist ab 2,3 V spezifiziert. Standard-NPIC6C596 und TPIC6C595 sind für 4,5 V und darüber vorgesehen. |
| R3-Referenz | 2 × SN74HC595 + 3 × SN74LVC07A, 5 Positionen, 2 Typen, ca. 1,09 USD nach R3-Staffeln | Bewährter schneller Fallback. Mit TCA ist das IC-Material ähnlich teuer, 4 Platzierungen, 1 Feeder und MCU-Leitungen entfallen. |

[TI-Katalogpreis](https://www.lcsc.com/product-image/C130204.html) · [Nexperia Variantenvergleich](https://efficiencywins.nexperia.com/efficient-products/use-nexperia-shift-registers-in-led-designs-to-reduce-size-and-bom) · [Preisreferenz NPIC6C596A](https://www.lcsc.com/product-image/C17211126.html)

## Übrige Ein- und Ausgänge

| Bauteil / Adresse 7 Bit | Belegung |
|---|---|
| AW-A 0x58 | P0.0–7 und P1.0 = Trefoil dreimal RGB. P1.1/2 und P1.3/4 = choH/Num antiparallel, je zwei begrenzte Push-Pull-Ausgänge. P1.5–7 = sichtbare Dock-RGB. |
| AW-B 0x59 | P0.0–7 und P1.0 = kleine Gerätetaster dreimal RGB. P1.1/2 = BT/Profile, P1.3/4 = BQ STAT1/2, P1.5 = hardwaredekodiertes starkes Rp, P1.6 = APP_CHG_OK (Laden zulassen), P1.7 = NFC_REQ. Die beiden rohen CC-Klassenbits gehen zur Hardware und auf Testpads. Hohe Klassen nutzen dasselbe Produktbudget. |
| TCA 0x20 | 15 Spalten plus AUX_READY. Es qualifiziert die Lichtversorgung und erlaubt NFC_REQ erst nach Initialisierung. Im Kaltstart-/Suspendbudget beide sperren. |
| NFC typ. 0x24, separater Bus | Modulrevision, 7-Bit-Adresse, Clock Stretching und Pull-ups am vorkonfektionierten Kabel nachweisen. |
| Autonome Signale | Übertemperatur, 3V3-OV/UV, Dock-OC, Leckage und Watchdog wirken direkt auf die jeweilige Hardware. Für Diagnose Sammelfehler z. B. an das qualifizierte Port-OK zurückführen und Einzelursachen über Messpads abgrenzen. Zwei nicht gleichzeitig interpretierbare Statuswerte nicht auf einen Pin als unabhängige Flags zählen. |

AUX_READY allein darf die LED-Anoden und choH/Num erst nach definierten Portzuständen freigeben. LED-Serienwerte und die tatsächliche Senkenreserve für Blau/Grün an 3,3 V verifizieren. Die zweipoligen Anzeigen mit je zwei Widerständen gegen Überstrom schützen. Reset-Pegel der AW-Ausgänge sind adressabhängig; Eingangssignale über geeignete Serienimpedanz entkoppeln. [AW9523B Datenblatt](https://doc.awinic.com/doc/202403/deffbf3b-7e7b-4ff6-8e91-fd85e2d845d5.pdf)
