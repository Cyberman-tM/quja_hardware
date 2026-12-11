# quja' · Architektur R5

Stand: 07.12.2026. R5 ist der aktuelle Arbeitsstand. R4 unter
`hardware/quja-controller-r4/` bleibt technische Referenz; A1-Platinen,
Footprints und PCB-Toolchain werden nicht verändert.

## Zielbild

Die Tastatur besitzt keinen eigenen Akku und keine Ladeelektronik. Zwei
unabhängige 5-V-Quellen versorgen die Controller-Platine:

```text
USB 1 außen: Daten + 5 V ─┐
                          ├─ ESD / Rückspeiseschutz / Quellenwahl / Stromlimit
USB 2 im Fach: 5 V ──────┘                         │
                                                   └─ 5-V-Systemversorgung
                                                      ├─ 3,3-V-Regler
                                                      ├─ ESP32-S3
                                                      ├─ Matrix / LEDs / NFC
                                                      └─ passive Datenpyramide
```

Die Powerbank, ihre Ladung, Anzeige und automatische Abschaltung bleiben
externes Zubehör. USB 2 ist ausschließlich eine Stromquelle; Daten werden nur
über USB 1 geführt. Beide Quellen dürfen gleichzeitig angeschlossen sein.

## Controllervarianten

| Variante | Matrix | Vorteile | Nachteile | Bewertung |
|---|---|---|---|---|
| A · ESP32 direkt | 15 Spalten + 5 Reihen direkt | kein Matrix-IC, niedrigste IC-Anzahl | zusammen mit USB, SPI, NFC, LEDs, Gerätetasten und Recovery sehr knapper GPIO-/Reset-Spielraum | nur als GPIO-Prototyp prüfen |
| B · ESP32 + wenige Expander | TCA9535 für 15 Spalten, fünf Reihen direkt; ein AW9523B für Anzeige/Status | sichere Matrixausgänge, geringe Latenz, zwei R4-Matrix-ICs und ein AW9523B entfallen | I²C-Resetzustände und Scanlatenz müssen geprüft werden | **Arbeitsvariante, keine Entscheidung** |
| C · ESP32 + Tastatur-MCU | dedizierter MCU scannt Matrix und Gerätetasten, Ereignis-/Zustandsprotokoll zum ESP32 | deterministischer Scan und klare GPIO-Trennung | zusätzlicher MCU, Boot-/Programmierpfad, Firmware-/Recovery- und Kommunikationsfehler | nur bei nachgewiesenem GPIO- oder Latenzproblem |
| D · fertiges Controller-Board | handelsübliches ESP32-S3-DevKitC-1 o. ä. auf vereinfachter Trägerplatine | schnellste Prototypen, geringes eigenes ESP32-Risiko | höhere Stück-/Handmontagekosten, Bauraum, Board-SKU und Verfügbarkeit | Prototypenoption, nicht bevorzugte Serienbasis |

### Vorläufige R5-Ausgangsbasis: Variante B

- ESP32-S3 bleibt für USB-HID/MSC, WLAN, Bluetooth, NFC, Profile, Makros,
  Recovery und Datenpyramide zuständig.
- Fünf Reihen werden als Eingänge mit definiertem Resetverhalten direkt am
  ESP32 geführt.
- 15 Spalten werden mit einem TCA9535 geschaltet. Die vorhandene A1-Richtung
  bleibt erhalten: eine ausgewählte Spalte senkt den Strom; uninitialisierte
  Ausgänge bleiben hochohmig beziehungsweise in einem nachgewiesenen sicheren
  Zustand. Keine gleichzeitige Gegentreiberfreigabe.
- Ein AW9523B übernimmt die drei roten Emblemsegmente, die choH-/Num-Anzeigen
  und die unveränderte Pyramiden-Statusanzeige. Die drei Gerätetaster werden
  direkt am ESP32 oder als Eingänge am AW9523B angeschlossen; eigene LED- und
  MX-Sockel entfallen.
- A1 bleibt vollständig passiv und unverändert.

Der GPIO-Bedarf ist damit nicht mehr die frühere grobe Zahl von 32 direkten
ESP-GPIOs. Vorläufig benötigt der ESP32 fünf Matrixreihen, USB D+/D−, SPI mit
bis zu vier Karten-CS, einen I²C-Bus für TCA/AW und einen getrennten oder
gezielt geteilten NFC-Bus sowie USB-/Quellen-/Recovery-Signale. Der exakte
Pinplan wird erst nach der Pyramidenkontakt- und Quellenwahl festgelegt.

## Stromversorgung

Die aktive R5-Lade-/Akkuelektronik entfällt vollständig. Der Eingangspfad muss
stattdessen folgende Funktionen hardwareseitig enthalten:

- Rückspeiseschutz zwischen USB 1 und USB 2;
- Strombegrenzung und Überlastabschaltung je Quelle beziehungsweise im
  gemeinsamen Pfad;
- kontrollierter Inrush für die Controller- und Kartenpuffer;
- definierter Vorrang beziehungsweise lastfreier Quellenwechsel;
- 5-V-OV/ESD-Schutz vor dem 3,3-V-Regler;
- sicherer Zustand bei Reset, abgezogenem Kabel und fehlerhaftem Quellenstatus.

Für die erste R5-Kalkulation wird ein konservativer 5-V-zu-3,3-V-Regler aus
dem vorhandenen R4-Leistungspfad angesetzt. Ein einfacherer reiner Buck-Regler
ist ein späteres Einsparpotential, aber noch keine Bauteilentscheidung.

## Beleuchtung

Die drei roten Emblemsegmente sind unabhängig steuerbar und zeigen USB-Daten,
Bluetooth und WLAN. Die Gerätetaster erhalten keine LEDs. choH/Num und die
Pyramiden-Statusanzeige bleiben funktional erhalten. Die Profilanzeige erhält
keine zusätzliche Hardware, solange keine spätere Nutzerentscheidung vorliegt.

## R5-Kosten- und Fertigungsziel

R4 weist 70 unterschiedliche Typen, 218 Bestückungspositionen und 847
Lötstellen für den Controller aus. Für R5 wird vorläufig folgende Zielspanne
angesetzt; sie ist eine Planungsgröße, keine Fertigungsfreigabe:

| Bereich | R4-Basis | R5-Ziel/Spanne | Begründung |
|---|---:|---:|---|
| Controller-Typen | 70 | ca. 49–58 | Akku-/Ladepfad, zweite AW9523B, alte Matrixtreiber und Gerätetasten-Hardware entfallen; zwei Eingangs-/Quellenbauteile kommen hinzu |
| Bestückungspositionen | 218 | ca. 165–205 | die breite Spanne enthält explizite USB-, Pyramiden- und Test-/Sicherheitspositionen |
| Lötstellen | 847 | ca. 620–790 | abhängig von Quellenwahl, Regler und endgültiger Pyramiden-Schnittstelle |
| Controller-PCBA netto bei 10 Stück | 44,62–81,66 USD R4 je Board | vorläufig ca. 42–72 EUR je Board für Variante B | gemeinsames R5-Modell; Versand/USt. separat |

Das Ziel von 75 EUR für zugekaufte Komponenten, externe Fertigungsleistungen
und Beschaffungsnebenkosten je vollständiger Tastatur ohne Powerbank und
Datenpyramide bleibt ein Entwicklungsziel. Selbst gedruckte Teile und
Eigenarbeit zählen mit 0 EUR. Sicherheit, A1-Funktion, Flüssigkeitsschutz und
Recovery werden nicht zur Kostensenkung gestrichen.

## Verbleibende Risiken

1. Rückspeisesicherer Quellenwechsel bei zwei gleichzeitig aktiven 5-V-Quellen.
2. Powerbanks mit automatischer Abschaltung und fehlender Last nach dem Boot.
3. ESP32-Kaltstart, USB-Inrush und Kartenstromspitzen ohne Akku-Puffer.
4. TCA9535-Reset-/I²C-Zustände beim Matrixscan und A1-Diodenrichtung.
5. USB- und WLAN-Betrieb mit vier Karten bei realer 5-V-Leistungsreserve.
6. EMV und Ground-Plane der neuen 5-V-Quellenwahl beziehungsweise des Reglers.

## Abgrenzung

Noch nicht erstellt werden ein R5-Schaltplan, ein Produktionslayout, eine
Fertigungsfreigabe oder eine endgültige MPN-Auswahl. Die A1-Produktionsdaten,
Footprints und `pcb-toolchain` bleiben unverändert.
