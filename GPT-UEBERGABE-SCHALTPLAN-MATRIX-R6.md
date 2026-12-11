# Übergabe an GPT – quja' Hardware R6

Stand: 10.12.2026  
Zweck: Projektquelle für die physische klingonische Tastatur, Schaltplanarbeit und Tastaturmatrix.

## 1. Arbeitsauftrag für GPT

Arbeite ausschließlich am Hardwareprojekt der physischen Tastatur. Android- und Web-Tastatur sind andere Projekte.

Für Schaltplan- und Matrixentscheidungen gilt diese Reihenfolge:

1. `REQUIREMENTS.md` – verbindliche R6-Anforderungen
2. `OPEN_ISSUES.md` – aktuelle offene Punkte
3. `ARCHITEKTUR-R6.md`, `GPIO-MATRIX-R6.md` und die nachfolgend genannten A1-Quellen

R4/R5 sind nur technische/historische Referenzen. A1, vorhandene Footprints, PCB-Toolchain und Softwareprojekte dürfen nicht ungefragt verändert werden. Es gibt keinen Produktionslayout- oder Fertigungsfreigabeauftrag.

## 2. Aktueller technischer Stand

### Modulstatus und Arbeitsreihenfolge

Die Statusbegriffe sind: Grundkonzept offen; Grundkonzept festgelegt;
Komponenten ausgewählt bzw. bevorzugte Kandidaten vorhanden; Technisch
ausgearbeitet; Praktisch validiert. Offene Schaltpläne oder Tests ändern den
Grundkonzeptstatus nicht automatisch. Aktuell: M01/M03 Kandidaten vorhanden;
M02, M04–M12 konzeptionell festgelegt; M13 und M14 offen. M08 hat ein
kompiliertes RP2040-Testprojekt, aber noch keinen Hardwaretest.
Arbeitsreihenfolge: **M12 → M05/M07 → M13 → M14**. M03-Detailausarbeitung,
M04-Qualifikation und M08-Hardwaretests bleiben getrennte offene Arbeitspakete.

### R6-Controller und Matrix

- Zielmatrix: 5 Reihen × 14 aktive Spalten.
- Die Matrix besteht aus drei passiven A1-Platinen mit vorhandenen Dioden und Hot-Swap-Sockeln.
- Ein separater Scan-MCU soll die 5 Reihen und 14 Spalten direkt scannen.
- Bevorzugter, aber noch nicht endgültig freigegebener Scan-MCU: `STM32G030K8T6`; `CH32V203C8T6` bleibt Alternative.
- Scan-MCU ↔ ESP32-S3: I²C plus Interruptleitung; Protokoll, Wake-up, Event-FIFO, Reset und Recovery sind offen.
- Der Scan-MCU muss bei Reset oder Kommunikationsfehlern alle Matrixleitungen sicher hochohmig beziehungsweise nachgewiesen sicher halten.
- Die vorhandene A1-Diodenpolarität bleibt erhalten: `ROW → SW → Diode (Anode) → Diode (Kathode) → COL`.
- Konkrete ESP32-GPIOs, Carrier-Schaltplan, Bootstraps, USB-/PSRAM-/Flash-Belegung und Antennenfreiraum sind noch nicht festgelegt.

### Physische A1-Matrix

Das vorhandene A1-Projekt ist eine passive 5×5-Platine aus einem 5×4-Hauptbereich und einem abtrennbaren 5×1-Streifen. Drei solcher Module ergeben im R6-Zielzustand 5 Reihen und 14 aktive Spalten.

Controller-Schnittstelle der A1-Vollplatine:

| Anschluss | Pinbelegung |
|---|---|
| J1, 10-polig | 1–5 = `ROW0..ROW4`; 6–10 = `COL0..COL4` |
| J2, 6-polig | `ROW0..ROW4`, `COL4` für den 5×4-Hauptbereich |
| J3, 6-polig | `X_COL4`, `X_ROW4`, `X_ROW3`, `X_ROW2`, `X_ROW1`, `X_ROW0` für den 5×1-Streifen |

Für drei voll bestückte Ports wären 15 Spalten möglich; im R6-Betrieb mit zwei 5×5-Modulen und einem 5×4-Modul sind 14 Spalten aktiv. Ein unbestücktes `COL4` kann in der Modulkonfiguration ausgeblendet werden.

Scan-Ausgangswerte aus der bestehenden Dokumentation:

- Reihen mit je 10 kΩ an 3,3 V ziehen.
- Jeweils eine Spalte aktiv auf Low setzen; übrige Spalten hochohmig lassen.
- Reihen nach dem Einschwingen lesen.
- Planungswert: 1 ms pro kompletter Abfrage, 5 ms Entprellung.
- Bei 10 kΩ fließen je gedrückter Taste weniger als 0,33 mA; bei fünf Tasten in der aktiven Spalte weniger als 1,65 mA.
- Diese Werte sind zu verifizieren, insbesondere Low-Pegel, Diodenflussspannung, ESD-Schutz und FFC-Kabellänge.

### M04 Anzeigen

Der aktuelle Arbeitsstand umfasst sieben logische Kanäle: 3× Rot für
USB/BLE/WLAN, 2× choH Amber/Blau, 1× Num Amber und 1× gemeinsame
Pyramidenbeleuchtung. Bevorzugte günstige Erstlösung ist SN74LVC595A mit
Vorwiderständen und OE-PWM; TLC59282 bleibt Alternative. Gemeinsame
Helligkeitsregelung bei niedriger Standardhelligkeit, Qualifikation blauer/
weißer LEDs bei 3,3 V und niedrigen Strömen sowie hardwareseitige Sperre der
Pyramidenbeleuchtung bleiben erforderlich. Die verbindliche Umstellung von
acht auf sieben Kanäle ist noch zu bestätigen. Siehe
[M04-LED-RECHERCHE-R6.md](M04-LED-RECHERCHE-R6.md).

### M06 Audio

Das Grundkonzept ist festgelegt: `MAX98357AETE+T` (LCSC C910544) bevorzugt,
3,3 V, I²S `BCLK/LRCLK/DIN` ohne MCLK, mono, Abschaltung über `SD_MODE`,
8-Ω-Lautsprecher mit etwa 1 W, austauschbar und bevorzugt gekapselt, separate
verschraubte Halterung und JST-PH. Sprache soll in etwa 1 m verständlich sein;
Musik ist kein Ziel. Signaltöne und Sprachmeldungen bleiben getrennt
konfigurierbar; Sprachpakete und eigene Aufnahmen sind austauschbar. MP3 im
internen Flash wird zunächst mit 24 kHz und 32–64 kbit/s geprüft. Audio bleibt
bei Batteriebetrieb verfügbar. Vorläufiger Kostenplanwert: 4 EUR, keine
bestätigte Einkaufssumme; die austauschbare Lautsprechervariante kann teurer
sein. Lautsprecherwahl, Stecker, Beschaltung, Bestückbarkeit und Praxistests
bleiben offen. Siehe [M06-AUDIO-RECHERCHE-R6.md](M06-AUDIO-RECHERCHE-R6.md).

## 3. Kanonische Projektquellen

### Minimal notwendige Dateien für ein neues GPT-Projekt

Diese Dateien sollten als Projektquelle übernommen werden:

```text
REQUIREMENTS.md
OPEN_ISSUES.md
ARCHITEKTUR-R6.md
GPIO-MATRIX-R6.md
hardware/quja-keymatrix-passive/README.md
hardware/quja-keymatrix-passive/MONTAGE.md
hardware/quja-keymatrix-passive/CONTROLLER.md
hardware/quja-keymatrix-passive/VERIFICATION.md
hardware/quja-keymatrix-passive/quja-keymatrix-passive.kicad_pro
hardware/quja-keymatrix-passive/quja-keymatrix-passive.kicad_sch
hardware/quja-keymatrix-passive/quja-keymatrix-passive.kicad_pcb
hardware/quja-keymatrix-passive/fp-lib-table
hardware/quja-keymatrix-passive/sym-lib-table
hardware/quja-keymatrix-passive/libraries/marbastlib-local.kicad_sym
hardware/quja-keymatrix-passive/libraries/marbastlib-mx.pretty/SW_MX_HS_CPG151101S11_1u.kicad_mod
hardware/quja-keymatrix-passive/libraries/quja-passive.pretty/XUNPU_FPC-05F-10PH20_1x10_P0.50mm.kicad_mod
hardware/quja-keymatrix-passive/libraries/quja-passive.pretty/XUNPU_FPC-05F-6PH20_1x06_P0.50mm.kicad_mod
```

### Optional, aber für Prüfung und Fertigungsverständnis sinnvoll

```text
POWER-BUDGET-R6.md
SAFETY-TESTPLAN-R6.md
hardware/quja-keymatrix-passive/COSTS.md
hardware/quja-keymatrix-passive/fabrication/README.md
hardware/quja-keymatrix-passive/fabrication/BOM-JLCPCB.csv
hardware/quja-keymatrix-passive/fabrication/CPL-JLCPCB.csv
hardware/quja-keymatrix-passive/fabrication/positions-bottom-kicad.csv
hardware/quja-keymatrix-passive/fabrication/gerber/*
hardware/quja-keymatrix-passive/fabrication/drill/*
hardware/quja-keymatrix-passive/reports/*
```

### Nicht als primäre Projektquelle übernehmen

- `hardware/quja-keymatrix-passive/work/` – generierte Zwischenstände und lokaler Arbeitsraum.
- `hardware/quja-keymatrix-passive/verification/` – abgeleitete Prüfkopien für 5×4 und 5×1; nur bei gezielter Prüfung nötig.
- `pcb-toolchain/` – nur erforderlich, wenn die A1-Dateien reproduzierbar neu erzeugt oder auditiert werden sollen.
- `reviews/archive/` und `hardware/quja-controller-r4/` – historische/technische Referenz, nicht aktueller R6-Freigabestand.

## 4. Verifizierter Stand der A1-Quelle

Das A1-Projekt enthält jeweils `.kicad_pro`, `.kicad_sch` und `.kicad_pcb`. Der dokumentierte Prüfstand meldet:

- Vollplatine 5×5: ERC 0/0, DRC 0/1, 25 Tasten geprüft.
- Abgetrennter 5×4-Bereich: ERC 0/0, DRC 0/0, 20 Tasten geprüft.
- Abgetrennter 5×1-Streifen: ERC 0/0, DRC 0/0, 5 Tasten geprüft.
- Die eine DRC-Warnung der Vollplatine betrifft ausschließlich den perforierten, unbestückten Board-only-Bereich `H1`.
- Die Matrix-Netze und 25 Schalter-Dioden-Routen sind laut `VERIFICATION.md` mit dem Schaltplan abgeglichen.

Das ist ein dokumentierter Prüfstand, keine neue Fertigungsfreigabe.

## 5. Offene Punkte, die GPT nicht als entschieden behandeln darf

- vollständige Scan-MCU-Pinbelegung und konkrete GPIO-Nummern
- I²C-Adresse, IRQ-/Reset-Verhalten und Scan-Protokoll
- Wake-up aus beliebiger Taste, Sleep-Strom und verlustfreie Erfassung kurzer Tastendrücke
- Event-FIFO sowie Update-/Recovery-Verfahren des Scan-MCU
- ESP32-S3-Carrier-Schaltplan und Boot-/USB-/PSRAM-/Flash-Auslegung
- LED-Treiber und der siebenkanalige M04-Arbeitsstand; verbindliche Bestätigung
  der Kanalzahl steht noch aus
- Power-Path, Quellenumschaltung, Batterie-/NTC-Schutz und Recovery-Schalter

Wenn eine dieser Fragen bearbeitet wird, zuerst die betroffenen R6-Dokumente und `OPEN_ISSUES.md` gezielt aktualisieren. Keine Entscheidung aus R4 stillschweigend in R6 übernehmen.

## 6. Erwartete nächste Arbeit am Schaltplan

1. Ausgehend von der A1-Schnittstelle den 5×14-Scan-Block mit drei FFC-Ports zeichnen.
2. Einen separaten Scan-MCU-Block mit sicheren Reset-Zuständen, SWD und I²C/IRQ vorsehen.
3. Die Matrixsignale eindeutig als `ROW0..ROW4` und `COL0..COL13` beziehungsweise mit dokumentierter Modulabbildung benennen.
4. Die Diodenrichtung aus der A1-Quelle übernehmen und nicht neu interpretieren.
5. Vorläufige Pins als vorläufig markieren; keine Fertigungsfreigabe oder Produktions-PCB ableiten.
6. ERC/DRC und eine Pin-/Netzliste erst nach Festlegung der offenen MCU-/Carrier-Entscheidungen als belastbare Ergebnisse behandeln.

Der M09-SPI-Bus umfasst fünf Signale: `CLK`, `MOSI`, `MISO`, `CS1` und
`CS2`. Das Dock umfasst acht logische Netze einschließlich der gemeinsamen
LED-Steuerleitung, nicht acht plus LED.

## 7. Kurzfassung für einen neuen GPT-Projektprompt

> Dies ist das Hardwareprojekt der physischen quja'-Tastatur, R6. Lies zuerst `REQUIREMENTS.md` und `OPEN_ISSUES.md`. Die kanonische Matrixquelle ist `hardware/quja-keymatrix-passive/` mit den drei KiCad-Dateien gleichen Basisnamens und den lokalen Bibliotheken. Die A1-Platine ist passiv, 5×5 aus 5×4-Hauptbereich plus 5×1-Streifen; drei Module ergeben im R6-Ziel 5×14. A1 und PCB-Toolchain nicht verändern. Es gibt noch keinen freigegebenen R6-Controller-/Carrier-Schaltplan. STM32G030K8T6 ist nur bevorzugter Scan-MCU-Kandidat. Konkrete GPIOs, I²C-/IRQ-Protokoll, Wake-up, Recovery und Carrier-Auslegung sind offen. Keine historische R4/R5-Datei als aktuelle Anforderung behandeln.
