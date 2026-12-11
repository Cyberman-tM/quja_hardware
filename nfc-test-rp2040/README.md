# M08 – RP2040/RC522-Testprojekt

Separates PlatformIO-Projekt für die vorhandenen RP2040-Pico-kompatiblen
Binghe-Boards und die generischen RC522-Module. Es ist kein Teil der späteren
Tastatur-Firmware und verändert keine produktiven KiCad- oder Firmwaredateien.

## Hardware

- Raspberry Pi Pico-kompatibles RP2040-Board
- RC522-Modul mit 3,3-V-Logik
- USB-Kabel, Steckbrett und Jumperkabel
- Für Schreibtests ausschließlich ein entbehrlicher NTAG216; keine produktiven
  oder geschützten Tags verwenden

Vor dem Einschalten die Pinbeschriftung des konkreten Binghe-Boards prüfen.

| RC522 | RP2040 | Pico-Pin |
|---|---:|---:|
| SDA/SS | GP17 | 22 |
| SCK | GP18 | 24 |
| MOSI | GP19 | 25 |
| MISO | GP16 | 21 |
| RST | GP20 | 26 |
| IRQ optional | GP21 | 27 |
| GND | GND | 23 |
| 3.3V | 3V3 OUT | 36 |

Es wird SPI0 mit den Standardpins des PlatformIO-Pico-Boards und 3,3-V-Pegeln
verwendet. Keine 5-V-Versorgung und keine
zusätzlichen Pegelwandler verwenden.

## Build und Upload

PlatformIO Core muss installiert sein. Im Projektordner:

```text
pio run
pio run --target upload
pio device monitor -b 115200
```

Lokaler Build am 09.12.2026 erfolgreich:

- PlatformIO Raspberry Pi RP2040 1.20.0
- Arduino-Framework 4.6.0 (`MbedSPI`)
- `MFRC522` 1.4.12
- ELF, BIN und UF2 wurden erzeugt
- RAM: 40.928 von 270.336 Byte (15,1 %)
- Flash: 4.142 von 2.097.152 Byte (0,2 %)

Das bestätigt nur die Kompilierung. Ein Upload und reale Hardwaretests wurden
noch nicht durchgeführt.

## Befehle

Nach dem Upload öffnet sich bei 115200 Baud ein Textmenü:

| Taste | Funktion |
|---|---|
| `i` | RC522 initialisieren und VersionReg interpretieren |
| `s` | digitalen MFRC522-Selbsttest ausführen |
| `d` | NFC-A-Karte erkennen, UID und SAK ausgeben |
| `r` | begrenztes 16-Byte-Blockfenster als Hexdump lesen |
| `n` | begrenzten NDEF/TLV-Leseversuch ausgeben |
| `a` | ISO-DEP/APDU ausdrücklich als nicht implementiert melden |
| `w` | nach Bestätigung einen kleinen NTAG216-NDEF-Test schreiben |
| `f` / `o` | HF-Feld an-/abschalten |
| `h` | Hilfe anzeigen |

Kein Befehl formatiert Tags, setzt Lock-Bits oder verändert Passwörter. Der
Schreibbefehl verlangt die exakte Bestätigung `WRITE NTAG216`, ist nur für einen
entbehrlichen Testtag vorgesehen und muss anschließend mit `n` verifiziert
werden. Der NDEF-Parser ist bewusst ein bounded diagnostic path und kein
Type-2-/Type-4-Produktionsstack.

## Empfohlene Testreihenfolge

1. Verdrahtung und 3,3-V-Versorgung ohne Tag prüfen.
2. `i`, VersionReg dokumentieren, danach `s` ausführen.
3. Mit einem bekannten NFC-A-/NTAG-Tag `d` und `r` testen.
4. `n` ausführen und die serielle Ausgabe speichern.
5. Nur mit einem entbehrlichen NTAG216 `w` bestätigen, danach `n` und `r` zur
   Readback-Prüfung ausführen.
6. `f`/`o` sowie Wiederanlauf und Fehlerfälle testen.
7. Type-4A/Type-4B, ISO-DEP, ATS, Chaining und APDU erst mit einem Reader,
   der diese Funktionen nachweislich unterstützt, qualifizieren. Dieses
   RC522-Projekt liefert dafür ausdrücklich keinen positiven Nachweis.

## Bekannte Einschränkungen

Der MFRC522 unterstützt laut Datenblatt ISO/IEC 14443-A/MIFARE/NTAG, nicht
ISO/IEC 14443-B. Das verwendete Arduino-MFRC522-Paket bietet Basis- und
Ultralight-Funktionen; ein separates Community-Experiment ergänzt RATS/Type-4-
Leselogik, aber nicht automatisch Type-4-Schreiben, vollständige APDU-
Chaining-/Timing-Validierung oder Authentifizierungsabdeckung. Die derzeitige
Anwendung aktiviert diese unvollständigen Pfade nicht.

ATQA, ATS, Type-4A/4B und Speicherkapazität werden nicht als vorhanden
behauptet, wenn die verwendete Bibliothek sie nicht sicher liefert. Ausgaben
werden mit Zeitstempeln durch den Monitor ergänzt; APDU-Bytes werden erst in
einem späteren, separat validierten ISO-DEP-Modul verarbeitet.

## Lizenzhinweis

Die PlatformIO-Abhängigkeit `miguelbalboa/MFRC522` bringt ihre eigene Lizenz
mit. Vor einer Produktintegration ist die konkrete Bibliotheksversion und deren
Lizenz separat zu prüfen. Dieses Testprojekt ist nur ein Entwicklungswerkzeug.
