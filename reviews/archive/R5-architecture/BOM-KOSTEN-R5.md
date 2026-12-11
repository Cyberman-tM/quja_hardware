# R5 · Controller-BOM und Kostenrahmen

Stand: 07.12.2026. Diese Rechnung ist reproduzierbar über
[`cost-model-r5.py`](C:\Users\chris\Documents\ChatGPT\quja%27%20Hardware\cost-model-r5.py),
aber weder Angebot noch Fertigungsfreigabe. Alle Controllerwerte sind EUR
netto je Board für ein Los von zehn Stück. Versand und USt. stehen separat.

## Gemeinsame Kalkulationsgrundlage

- Gleiche 5-V-Quellenwahl, 3,3-V-Regelung, USB-Datenstrecke, NFC- und
  Pyramiden-Schnittstelle für A–C; keine doppelte Schutz- oder Messfunktion.
- Einheitliche JLCPCB-Standard-Assembly-Annahme für A–C. D enthält ein
  handelsübliches ESP32-S3-Board, Trägerplatine und Handmontageanteil.
- ESP32-S3-WROOM-1-N16R8, TCA9535PWR, AW9523BTQR und STM32G031K8T6 bleiben
  vorläufige Beispiel-MPNs; Preise sind Planwerte aus der vorhandenen R4-Basis.
- Das Modell zählt Bestückungspositionen, nicht Netze oder Lötstellen.

## Variantenvergleich bei zehn Stück

| Variante | Material netto | Fertigung netto | PCBA netto | vorläufige Typen | vorläufige Positionen |
|---|---:|---:|---:|---:|---:|
| A · ESP32 direkte Matrix | 14–22 EUR | 11–18 EUR | **25–40 EUR** | 39–45 | 108–122 |
| B · TCA9535 + AW9523B | 22–34 EUR | 20–38 EUR | **42–72 EUR** | 46–52 | 137–151 |
| C · separater Scan-MCU | 17–26 EUR | 15–25 EUR | **32–51 EUR** | 43–49 | 124–139 |
| D · fertiges ESP32-Board + Träger | 18–28 EUR | 12–21 EUR | **30–49 EUR** | 31–37 + Board-SKU | 78–96 |

Die Zahlen sind jetzt konsistent: C ist in dieser Stückkostenrechnung 10–21 EUR
je Board günstiger als B, weil der günstige Scan-MCU die beiden Expander und
deren Bestückung ersetzt. C ist damit nicht „teurer“; der Nachteil liegt in
Firmware, Bootpfad, Kommunikation und Recovery. A bleibt am billigsten. B wird
nicht wegen des Preises bevorzugt, sondern wegen des geringeren Integrationsrisikos.
D ist für Prototypen attraktiv, verschiebt Kosten aber in Board-Einkauf,
Stecker, Bauraum und Handmontage. Eine endgültige Variantenentscheidung ist
nicht getroffen.

## Korrigierte vorläufige Einzelstückliste für Variante B

Die frühere Aufteilung mit 52/38/27/24 Positionen enthielt Doppelzählungen und
überholte R4-Annahmen. Die folgende Liste ist die vorläufige Arbeits-BOM; sie
ersetzt keine Schaltplan-BOM.

| Funktionsgruppe | Einzelpositionen / vorläufige MPN | Anzahl Positionen | Typen |
|---|---|---:|---:|
| USB1/USB2-Quellenwahl | 2 USB-C-Buchsen; 2 Rückstromsperren/eFuses; 1 Quellen-OR/Idealdiode; 2 TVS/ESD; 2 Strom-/OV-Widerstände; 4 Gate-/EN-Widerstände; 4 Eingangs-/Ausgangskondensatoren; 2 Testpunkte | **19** | 9 |
| 5-V/3,3-V-Regler | 1 Regler; 1 Induktivität; 5 Eingangs-/Ausgangs-/Pufferkondensatoren; 3 EN/PG-/Messwiderstände; 2 Testpunkte | **12** | 6 |
| ESP32, USB, Reset, Boot, Watchdog | 1 ESP32-S3-Modul; 1 USB-CC-Controller; 1 USB-D+-/D−-ESD; 2 CC-Widerstände; 2 USB-Serienwiderstände; 4 Modulabblockungen; 2 EN/BOOT-Pull-ups; 3 Taster; 1 Reset-/Supervisor-IC; 4 Supervisor-/EN-Passive; 2 UART/Service-Testpunkte; 4 notwendige Safe-State-/Reset-Passive | **27** | 9 |
| Matrix | 1 TCA9535PWR; 3 A1-FFC-Stecker; 5 Reihenwiderstände; 15 Spaltenwiderstände; 2 I²C-Pull-ups; 1 Abblockkondensator | **27** | 6 |
| LEDs und Status | 1 AW9523BTQR; 3 rote Emblem-LEDs; 2 choH/Num-Anzeigen; 1 Pyramidenstatus-Anzeige; 7 Strombegrenzungswiderstände; 4 Abblock-/Versorgungspositionen | **18** | 7 |
| NFC | 1 NFC-Stecker; 1 geschalteter Versorgungsschalter; 2 I²C-/Versorgungs-Passive; 3 Testpunkte | **7** | 3 |
| Pyramide | 4 passive Kontaktgruppen; 1 Interlock-/Pilot-Auswertung; 1 Kartenversorgungsschalter; 2 ESD-/Rückspeiseschutzpositionen; 4 Signal-/Pull-/Testpositionen | **12** | 5 |
| Restliche Anschlüsse | 3 Gerätetaster; 3 Service-/Programmieranschlüsse; 3 Montage-/Gehäuse-Testpunkte; 6 unvermeidliche Signal-/Abblockpositionen | **15** | 6 |
| **Summe** |  | **137** | **ca. 46–52** |

### Aufklärung der alten Gruppenwerte

- **52 ESP32/USB/Reset/Boot/Watchdog:** nicht nachvollziehbar als
  eigenständige Gruppe. Die korrigierte Liste benötigt dafür 27 Positionen;
  NFC, Pyramide, Matrix-FFC und allgemeine Quellenpassive werden nicht mehr
  hineingerechnet.
- **38 Matrix:** enthielt vermutlich alte 74HC595-/SN74LVC07A-Stufen und/oder
  bereits separat gezählte FFC-/Signalpassive. Mit TCA9535 bleiben 27 Positionen.
- **27 USB-Quellenwahl:** enthielt doppelte Mess-/Schutzstufen. Zwei getrennte
  Eingänge, Rückstromsperre, Überlast-/Inrush-Schutz und sichere Quellenwahl
  bleiben erhalten, aber mit 19 Positionen.
- **24 Pyramidenanbindung:** enthielt wiederholte Karten-/ESD-/Interlockpfade.
  Die vier passiven Kontaktgruppen und die unabhängigen Freigabe-/Schutzfunktionen
  bleiben erhalten; korrigiert sind 12 Positionen.

Die Sicherheitsfunktionen werden dabei nicht entfernt: Rückspeiseschutz,
Überstrom/Überlast, kontrollierter Inrush, definierte Reset-/Safe-State-Pegel,
USB-ESD, Pyramiden-Interlock und unabhängige 3,3-V-Überwachung bleiben als
Funktionen bestehen. Nur alte R4-Akku-, Lade- und Zellüberwachungsbauteile sowie
nachweisbare Doppelungen entfallen.

## A1-Kosten: konkretes JLCPCB-Angebot

Verwendete Angebotswerte für 20 bestückte A1-Platinen:

| Angebotsbestandteil | Betrag |
|---|---:|
| Bestückte A1-Platinen | 82,63 EUR |
| Versand | 41,62 EUR |
| Rabatt | −9,22 EUR |
| **Gesamt** | **115,03 EUR** |
| **Anteil für drei A1 je Tastatur** | **17,25 EUR** |

Basis: Economic Assembly, einseitig, zwei Designs, 1,6 mm FR4, 1 oz, grün,
Lead-Free HASL. Enthalten sind Hot-Swap-Sockel, Dioden und FFC-Steckverbinder.
Mechanische Tastenschalter und FFC-Kabel sind nicht enthalten. Die 17,25 EUR
sind ein anteiliger Angebotswert; noch nicht enthaltene Steuern werden separat
ergänzt.

## Korrigierte Kosten je Tastatur

Das 75-EUR-Ziel umfasst ausschließlich zugekaufte Komponenten, externe
Fertigungsleistungen sowie deren Beschaffungsnebenkosten. Filament, Druckstrom,
Druckerverschleiß, selbst gedruckte Tastenkappen/Gehäuse/Träger/Halterungen,
eigene Arbeitszeit und Entwicklungskosten werden verbindlich mit 0 EUR geführt.
Zugekaufte mechanische Komponenten bleiben enthalten.

| Kostenblock, zehn Stück | Netto Material | Netto Fertigung | Versand/Abgaben | Status |
|---|---:|---:|---:|---|
| Controller-PCBA B | 22–34 EUR | 20–38 EUR | separat, noch nicht angeboten | 42–72 EUR netto vor Versand/Steuer |
| Drei A1-Platinen laut Angebot | im Angebot enthalten | im Angebot enthalten | im Angebot enthalten | **17,25 EUR anteilig**, Steuer separat |
| Mechanische Tastenschalter | 9–19 EUR | 0 EUR | 1–3 EUR | enthalten |
| Zugekaufte Mechanik, Schrauben, Magnete, Inserts, Kabel | 6–18 EUR | 0 EUR | 1–3 EUR | enthalten |
| NFC-Modul und Kabel | 7–12 EUR | 0–2 EUR | 1–3 EUR | separat ausweisen |
| Selbst gefertigte Komponenten | **0 EUR** | **0 EUR** | 0 EUR | nicht im Ziel enthalten |
| **Zugekaufte/externe Summe ohne Powerbank/Pyramide** | **61,25–100,25 EUR** | **20–40 EUR** | **2–9 EUR + Controllerfracht/USt.** | vorläufig; 75 EUR ist bei zehn Stück mit B nicht belegt |

Die Summe enthält den A1-Angebotsanteil, aber keine Powerbank und keine
Datenpyramide. Das NFC-Modul ist ausdrücklich enthalten, jedoch separat
ausgewiesen. Bruttowerte werden erst nach Klärung der USt.-Behandlung des
JLCPCB-Angebots und der Controllerfracht gebildet; keine Steuer wird als
scheinpräziser Betrag erfunden.

## Kostentreiber und Status

Die Widersprüche zwischen Varianten- und Textangaben sind beseitigt. Die
größten verbleibenden Kostentreiber sind Controller-PCBA und dessen
Beschaffungsnebenkosten, nicht die selbst gefertigten Teile. A ist rechnerisch
am günstigsten, C liegt in diesem Modell unter B, D ist vor allem für Muster
interessant. Die Zahlen sind eine gemeinsame Planungsrechnung; eine endgültige
Entscheidung zugunsten einer Variante ist ausdrücklich nicht getroffen.

Keine Schaltpläne, Layouts, A1-Dateien oder PCB-Toolchain wurden geändert.
