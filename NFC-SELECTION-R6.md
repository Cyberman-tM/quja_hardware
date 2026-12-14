# quja' · NFC-Auswahl R6

Stand: 09.12.2026. M08 bleibt offen; dieses Dokument beschreibt Kandidaten und
Qualifikation, keine Auswahlentscheidung.

## Ergebnis / Status nach der Modularentscheidung

Das Modul bleibt offen. Günstige NFC-Frontend-ICs und vorhandene Module werden
gegen die teureren Rückfalloptionen qualifiziert. Type 4A darf dabei nicht als
Nachweis für vollständige Type-4B-Unterstützung gelten.

| Kandidat | Type 2 | Type 4 | NDEF/UID | Modul-/Bibliothekslage | R6-Status |
|---|---|---|---|---|---|
| RC522-kompatibles Modul / MFRC522 | Type 2 plausibel | Type 4A/B nicht nachgewiesen; MFRC522 hardwareseitig Type-A-only | vorhandene Testbasis; RATS-Experiment nur als Lese-Machbarkeit | sehr billig, reale Chipbestückung teils unbekannt | nur Entwicklungs-/Vergleichsmuster |
| WS1850S-/FM17550-/FM17580-IC | A/B laut Herstellerunterlagen | ISO-DEP/APDU/Type 4 sowie NDEF-Workflow nicht aus den geprüften Unterlagen/Implementierungen nachgewiesen | WS1850S wird von M5Stack über M5Unit-RFID mit Type-4-Tabellen beworben; DFRobot-FM17550-Code implementiert sichtbar MIFARE-Classic-Befehle | ICs bei LCSC gelistet; Bestückbarkeit des vollständigen NFC-Designs noch offen | Untersuchungskandidaten, kein Freigabestatus |
| M5Stack RFID2 | abhängig vom eingesetzten Frontend | Type 4A/4B und Hostworkflow am realen Gerät nachweisen | fertiges Untersuchungsmodul; Chipidentität und Bibliothek prüfen | Preis/Verfügbarkeit offen | Untersuchungskandidat |
| ST25R3916/3916B-Modul | Hersteller nennt alle fünf NFC-Forum-Tagtypen im Readerbetrieb | ausdrücklich unterstützt; ISO-DEP/APDU in RFAL-Stack zu qualifizieren | RFAL-Demos enthalten Reader/Writer und NDEF; UID/Capability über Protokoll auslesen | höherer Integrationsaufwand, fertiges Modulangebot nicht pauschal angenommen | Untersuchungskandidat |
| PN7160-Modul | Hersteller-/NXP-Stack nachweisen | Type-4-/NDEF-Workflow und Hostschnittstelle nachweisen | fertiges Modul und Bibliothek prüfen | Verfügbarkeit, Lizenz-/Stackabhängigkeit offen | Untersuchungskandidat |

ST bestätigt beim ST25R3916/3917 die Unterstützung von NFC Type 1–5 im
Readerbetrieb; die RFAL-Softwarebeispiele enthalten Reader/Writer und NDEF.
Das ist ein deutlich besserer Type-4-Nachweis als beim bisherigen PN532-
Arbeitsstand, ersetzt aber noch keinen Test mit dem tatsächlich beschafften
Modul und einer Type-4A-Karte.

## Verbindlicher Qualifikationstest

Je Modul: Type-2-NTAG216 sowie echte Type-4A- und Type-4B-Karten; UID,
Capability Container, NDEF lesen, NDEF schreiben, Readback/CRC prüfen,
Roh-APDU und unterstützte Authentifizierung protokollieren, Modulstrom und
Feldabschaltung messen. Die
Antenne wird im magnetlosen Datenstein-Dock mit Federkontakten, Masseflächen und
Metallteilen in allen vier Orientierungen geprüft. Card Emulation, P2P und
Wireless Charging werden nicht implementiert.

Kein Kandidat ist damit ausgewählt. Quellen: [PN532-Datenblatt](https://www.nxp.jp/docs/en/nxp/data-sheets/PN532_C1.pdf),
[ST25R3916-Datenblatt](https://www.st.com/resource/en/datasheet/st25r3916.pdf),
[ST-RFAL/NDEF-Demonstration](https://www.st.com/resource/en/data_brief/stsw-st25r011.pdf),
[MFRC522-Datenblatt](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf),
[WS1850S-Datenblatt](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/M5Dial/WS1850S.PDF),
[M5Unit-RFID-Quellprojekt](https://github.com/m5stack/M5Unit-RFID),
[DFRobot-FM17550-Quellcode](https://github.com/DFRobot/DFRobot_FM17550),
[MFRC522v2Extended-Quellcode](https://github.com/mhaberler/Arduino_MFRC522v2Extended).

## M08-Softwareprüfung und Testprojekt

Die Quellcodeprüfung vom 09.12.2026 ergibt:

- `MFRC522v2_t4tag`/`Arduino_MFRC522v2Extended` ergänzt die NFC-A-Auswahl um
  RATS/ISO-14443-4-Lesegrundlagen. Ein vollständiger, validierter Type-4A-/B-
  NDEF-Schreibpfad mit Chaining, Timing, Response-Längenprüfung und
  Authentifizierung ist daraus nicht freigegeben.
- `M5Unit-NFC`/`M5Unit-RFID` enthalten einen deutlich weitergehenden
  ISO-DEP-/FileSystem-/NDEF-Stack. Die Beispiele und Tabellen sind ein
  Softwarehinweis, ersetzen aber keinen Nachweis mit dem realen WS1850S-Modul,
  Type-4A und Type-4B.
- `DFRobot_FM17550` implementiert in der geprüften Arduino-Datei
  Registerzugriffe, Request/Anticollision, MIFARE-Classic-Auth sowie
  Blocklesen/-schreiben. Type-4, ISO-DEP, APDU, Chaining und NDEF sind dort
  nicht als fertiger Workflow sichtbar.

Die Hardware-/Softwaregrenze ist damit ausdrücklich: A/B-Fähigkeit im
Controllerdatenblatt beweist nicht automatisch Type 4; fehlende Bibliotheks-
funktionen sind nicht dasselbe wie ein Hardwareausschluss. Für das vorhandene
RC522-Material wurde ein separates Projekt unter
[`nfc-test-rp2040/`](nfc-test-rp2040/) angelegt. Es enthält Initialisierung,
VersionReg, Selbsttest, NFC-A-Erkennung, UID/SAK, begrenzten Rohdump,
NDEF/TLV-Leseversuch, HF-Feldsteuerung und einen ausdrücklich bestätigten
NTAG216-Schreib-/Readback-Test. ISO-DEP/APDU und Type B werden dort klar als
nicht nachgewiesen gemeldet. Der lokale PlatformIO-Build wurde am 09.12.2026
mit RP2040-Pico-Boarddefinition, Arduino-Framework 4.6.0 und MFRC522 1.4.12
erfolgreich ausgeführt; ein Upload und Hardwaretestergebnis liegen noch nicht
vor.

## Umsetzungsvarianten und vorläufige Kosten

Für jede Variante sind IC, 27,12-MHz-Quarz, Matching-Passive, Antenne,
Platine/Bestückung, Stecker, eventuelle Ferritfolie, Versand und Steuer für
zehn Stück separat zu kalkulieren. Vorläufige qualitative Einordnung:

| Variante | Vorteil | Hauptunsicherheit | Kostenstatus |
|---|---|---|---|
| Fertigmodul | schnellster Test, Antenne bereits abgestimmt | reale IC-Revision, Type-4-Stack, Versand | RC522 vorhanden; Ziel 2–6 EUR nicht belegt |
| Externe eigene NFC-Platine | Antenne und Schnittstelle kontrollierbar | RF-Tuning, Bestückbarkeit, Kleinserie | noch keine belastbare Summe |
| Direkte Integration auf M14 | geringste Stecker-/Modulkosten möglich | Layout-/RF-Risiko, Fertigungsfreigabe erst später | nicht kalkulationsreif |

LCSC-Listung allein wird nicht als JLCPCB-Bestückbarkeitsnachweis gewertet.
Für FM17580 ist eine JLCPCB-Teileseite mit Symbol/Footprint auffindbar; für
die vollständige Baugruppe und die konkret genannten LCSC-Nummern fehlen noch
Bestückbarkeits-, Preis-, Fracht- und USt.-Nachweise. Das Ziel von 2–6 EUR je
Tastatur bleibt daher ein Entwicklungsziel, keine Kostenzusage.

## D-R6-025 – Reichweitenziel und HF-Leistung (14.12.2026)

Ziel ist zuverlässiger Betrieb aufgelegter Datensteine und Pyramiden,
keine zusätzliche Fernreichweite. Reale Geometrie, Metallkontakte,
SD-Karten, Gewichte und vier Orientierungen prüfen; frühere Magnetangabe
im Qualifikationstest ist für das magnetlose Dock überholt. Lesen,
Schreiben und Verifizieren mit Type 2 sowie Type 4A/B bleiben erforderlich.
Softwareseitige HF-Leistungsregelung bevorzugt, keine Pflicht: ST25R3916/B
bietet DPO (https://www.st.com/en/nfc/st25r3916.html und
https://www.st.com/en/nfc/st25r3916b.html), PN7160 DPC
(https://docs.nxp.com/bundle/PN7160_PN7161_SDS/page/topics/general_description.html).
Konkrete Einstellbarkeit im Modul/Stack, günstige Kandidaten, minimal
zuverlässige Leistung mit Reserve, Stromprofil und Feldabschaltung prüfen.
Keine Einsparung oder Auswahl bestätigt.
