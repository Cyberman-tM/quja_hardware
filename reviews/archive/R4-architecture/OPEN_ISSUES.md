# Offene Punkte – nach R4

R4 liegt als Referenz vor. Keine neue Gesamtvalidierung erforderlich. Die folgenden Aufgaben einzeln und nur auf Auftrag bearbeiten. R4-Werte sind nicht als Messwerte zu behandeln.

## Priorität 1 – gezielte Versuche und Hardwareentscheidungen
1. Akkufreier USB-Direktstart: isoliertes ESP32-N16R8-Testmodul, Kabelstrom/VBUS/3V3/EN und tatsächliche USB-Konfiguration messen. R4 PRUEFPLAN.md verwenden. USB-Default vor Enumeration inklusive Nebenpfaden und Inrush, Suspend/Resume, verweigerte Konfiguration; Grenzwerttoleranzen des Limiters prüfen. Erst dann Puffer dimensionieren.
2. Kartenversorgung: R4 rechnet 65 mA aktiv/200 mA Spitze pro Karte, nicht gemessen. 0–4 Karten, gemischte Typen, Ramp/Initialisierung, Schreib-Busy, wiederholte Spitzen, ESR/Spannungsabfall. Gemeinsamer Puffer für Start und Kartenbetrieb möglich? Lokale Sockel-Abblockung plus zentraler Puffer bevorzugt. Gemeinsame 3V3-Versorgung gegen Einzelversorgung vergleichen. Wenn einzeln schalten, zusätzliche Kontakte/GPIO und parasitäre Versorgung berücksichtigen. Keine dauerhafte Überlast durch Kondensator kaschieren.
3. Dock-Interlock nach R4 ändern: Eckfüße/Vertiefungen, versenkter mittiger Mikroschalter und hardwareseitige Freigabe von Lastschalter und SPI, GPIO-Interrupt. Taster kann von Hand gedrückt werden oder hängen; daher Kurzschluss-/Überstromschutz unabhängig erhalten. Pilot/COUNT aus R4 prüfen: mechanischer Taster erkennt Pyramide, nicht physische SD-Anzahl oder alle korrekt sitzenden Kontakte. Falls zusätzliche Erkennung nötig, Aufwand begründen. Reihenfolge bei schrägem Einsetzen/Entnehmen, Entladung der Dockseite, Prellen, Fehlversatz, Signal-ESD/Rückspeisung. Kontaktgeometrie erst später.
4. Größere Akkupacks: BQ25185-Timer, zulässige Ladeströme/Temperaturen/NTC und Power-Path für mehrere qualifizierte Kapazitäten prüfen. Keine Timerdeaktivierung allein zur Kapazitätserweiterung. Mechanische Reserve erst nach Packauswahl und Gehäuseplanung; keine fixe Maximalgröße behaupten.

## Priorität 2 – Firmware-Machbarkeit
5. Minimaler TinyUSB-Prototyp: R4 nennt zwei LUNs im Espressif-Komforttreiber, direkte TinyUSB-Callbacks als Weg für vier Karten. QUJA und DATASTONE zusätzlich berücksichtigen; tatsächliche Max-LUN/Deskriptoren/SCSI/OS-Kompatibilität prüfen. Leere Slots, Medienwechsel, HID-Latenz und Durchsatz messen. Kein virtuelles zusammengefasstes Dateisystem entwickeln.
6. Exklusiver Kartenbesitz, USB-Auswurf/Cache, WLAN-Freigabe, sichere Entnahme aller Medien, Fehlerfälle und Recovery mit genau einer physisch vorhandenen Karte (auch stumme zweite Karte erkennen oder fail closed). Signaturen/Power-loss/Rollback/ROM-Servicepfad testen. Details in R4 SPEICHER-UND-RECOVERY.md.
7. Matrixexpander R4 gegen A1-Diodenrichtung, 5 Reihen/15 Spalten, Scanlatenz und sichere Startzustände verifizieren. GPIO-Plan erst aktualisieren, wenn Dock-/Kartenversorgung feststeht. Zwei AW9523B, 3 kleine Gerätetaster, direkte Recovery-Eingabe beachten.

## Priorität 3 – Mechanik, Herstellung und Kosten
8. A1-CPL-Offset/Rotationen und Bohrungen prüfen, Prototyp vor Serie. A1-Fertigung noch nicht freigegeben. Historische Kalkulationen nur als Referenz; aktuelle Angebote erst bei Bedarf.
9. Dock 40×40×20 mm Pyramide und gemeinsame NFC-Datensteinaufnahme nicht validiert. Kontakte, Eckfüße, Haltekraft, Schalterweg, Kappe, Magnete, NFC-Tag/Ferrit, Lichtleiter und eventuelle Gewichte geometrisch auslegen. Keine mechanische Dimensionierung der gesamten Tastatur im Stromversorgungsauftrag.
10. NFC-Modul qualifizieren, echter RF-Test mit vollständiger Pyramide/Datenstein; keine vorschnelle Modulbestellung.
11. Controller-Platinengröße, 2/4 Lagen, Kühlung, Flüssigkeitsablauf/Akkufach und Lackmasken separat. R4-BOM erst nach gezielten Änderungen aktualisieren; keine erneute Vollrecherche. Vergleich gleiche Fertigungsmenge und Kostenbasis.

## Erster Auftrag im neuen Projekt
Nur Migration/Bestandsaufnahme: aktuelle Dateien und Pfade identifizieren, R4-Dateien auffindbar machen, fehlende Arbeitsdateien nennen. Keine neue R5-Analyse, kein Schaltplan und keine Recherche. Danach separat Aufgabe 3 (Dock-Interlock und Auswirkung auf R4-Pilot/COUNT) bzw. Aufgabe 1 oder 2 nach verfügbarem Messaufbau bearbeiten.
