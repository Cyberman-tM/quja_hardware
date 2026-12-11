# R5 · GPIO- und Matrix-Arbeitsstand

Dies ist eine vorläufige Arbeitsaufteilung, kein freigegebener Pinplan.

## Matrix

| Funktion | R5-Basis | Sicherheitsbedingung |
|---|---|---|
| 5 Reihen | ESP32-S3 GPIO-Eingänge | definierte Pulls, keine Ausgangsfreigabe während Reset |
| 15 Spalten | TCA9535, 16-Bit-I/O-Expander | aktive Spalte als Senke; übrige Spalten hochohmig/High nach verifiziertem POR |
| A1 | drei unveränderte passive 10-polige FFCs | Diodenpolarität und FFC-Orientierung aus A1 beibehalten |
| Gerätetaster | ESP32-GPIOs oder AW9523-Eingänge | unabhängige Entprellung, sichere Pegel bei I²C-/ESP-Reset |

Der TCA9535 ist die bevorzugte R5-Variante, weil er die zwei HC595 und drei
SN74LVC07A der R4-Basis ersetzen kann. Vor einer Schaltplanänderung sind
Resetpegel, I²C-Latenz, Scanrate, Ghosting-/Diodenverhalten und der Zustand
aller Spalten beim ESP32-Reset mit dem vorhandenen A1-Testaufbau nachzuweisen.

## Anzeige

Ein AW9523B übernimmt vorläufig:

- drei rote Emblemsegmente;
- vier Kanäle der zweifarbigen choH-/Num-Anzeigen;
- die vorhandenen Kanäle der Pyramiden-Statusanzeige;
- optional Gerätetaster-Eingänge.

Die bisherige R4-Annahme von zwei AW9523B und sieben RGB-LEDs ist für R5
überholt. Die endgültige Kanalzahl der Pyramidenanzeige bleibt zu prüfen.

## Kommunikationsoption für Variante C

Ein separater Tastaturcontroller darf nur nach einem belegten Vorteil eingesetzt
werden. Er müsste vollständige Matrixzustände und gepufferte Press-/Release-
Ereignisse über ein robustes Protokoll mit Sequenznummer, Heartbeat,
Resynchronisation und „all keys released“-Fallback liefern. UART ist für einen
kurzen lokalen Punkt-zu-Punkt-Link der einfachste Kandidat; I²C ist nur mit
klarer Master-/Reset-Strategie zu verwenden. Beide Controller benötigen einen
separaten Programmier- und Recoverypfad.
