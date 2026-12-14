# quja' · GPIO- und Matrix-Arbeitsstand R6

Vorläufiger Schnittstellenplan, kein Pinplan. M01 ist als ESP32-S3-WROOM-1U-
N16R8 bevorzugt; WROOM-1 bleibt Rückfalloption. Konkrete GPIO-Nummern bleiben
bis zur M03-/Carrier-Ausarbeitung offen.

## Festgelegte Aufteilung

| Funktion | Ziel | Status |
|---|---|---|
| Matrix | 5×14, vorhandene A1-Dioden, drei unabhängige Karten später im Dock | festgelegt |
| Scan-MCU-Matrix | 5 Reihen + 14 Spalten direkt | festgelegt; MCU offen |
| Scan-MCU↔ESP32 | I²C und IRQ; Heartbeat/Reset/Service noch auszuarbeiten | vorläufig |
| LED/Status | sieben logische Kanäle, davon eine gemeinsame Pyramidenleitung | verbindlich festgelegt; SN74LVC595A + OE-PWM bevorzugt, ein Ausgang frei, Qualifikation offen |
| microSD | gemeinsamer SPI-Bus, drei CS, gemeinsame 3,3-V-Versorgung | festgelegt |
| NFC | I²C oder SPI, IRQ optional | Modul-/Buswahl offen |
| Audio | I²S BCLK/LRCLK/DATA und Verstärkerfreigabe | festgelegt, GPIO offen |
| Quellen/Spannungen/NTC | Hardwarestatus, ADC/Komparator nach Schutzkonzept | offen |
| Bedienelemente | Hauptschalter Recovery, BT-Taster, WLAN-Schalter | festgelegt, Beschaltung offen |

## Sicherheitszustände

Der Scan-MCU darf beim Reset keine Matrixleitung aktiv gegeneinander treiben.
Der ESP32 verwirft nach Kommunikationsverlust veraltete Zustände und setzt
„all keys released“. Der Bus braucht definierte Pulls, Timeout und einen
Wiederanlauf ohne phantomgedrückte Tasten. Strapping-, Flash-/PSRAM- und USB-
Pins des ESP32 werden erst nach Carrier-/M03-Ausarbeitung verbindlich belegt.

Der verbindliche M04-Arbeitsstand besteht aus sieben logischen Kanälen: drei roten
Statuskanälen, zwei choH-Kanälen (Amber/Blau), einem Num-Amber-Kanal und einer
gemeinsamen Pyramidenleitung. SN74LVC595A mit Vorwiderständen und OE-PWM ist
die bevorzugte günstige Erstlösung; ein Ausgang bleibt frei, TLC59282 bleibt Alternative. Gemeinsame
Helligkeitsregelung, niedrige Standardhelligkeit, Reset-Zustand, Ausgangsstrom
und die hardwareseitige Sperre der Pyramidenleitung bei fehlender Pyramide
müssen qualifiziert werden. Die verbindliche Umstellung gegenüber der
Kanalzahl ist verbindlich sieben. Die fünf Pyramiden-LEDs werden
gemeinsam angesteuert.

Der M09-SPI-Bus umfasst sechs Signale: `CLK`, `MOSI`, `MISO`, `CS1`, `CS2` und `CS3`.

## Speicherplanung

Der R4-Partitionierungsrahmen bleibt erhalten: Recovery, OTA0/OTA1,
Webressourcen, Konfiguration, geschützte Defaults und Diagnose. Die aktive
Speicherfunktion besteht aus drei unabhängigen microSD-Karten direkt am
ESP32-S3 mit gemeinsamem CLK/MOSI/MISO und drei CS. Es gibt keinen
Pyramiden-MCU, zusätzlichen SD-Controller, USB-Kartenleser, USB-Stick oder
eMMC. JBOD/RAID1 bleiben spätere Optionen. Eine optionale passive NFC-
Konfiguration beschreibt Pyramiden-ID, Speichermodus und erwartete Karten;
eine unlesbare Konfiguration darf keinen Modus erraten. Sprachpakete dürfen nur verbleibenden Flash nutzen;
keine Sicherheits- oder Recoverypartition wird ohne Entscheidung verkleinert.
