# quja' – Hardware: aktueller Stand R5
Stand 07.12.2026. R5 ist der aktuelle Anforderungsstand; R4 bleibt technische
Referenz und ist nicht freigegeben. Bei Widersprüchen gilt diese Datei; offene
Umsetzungsdetails siehe OPEN_ISSUES.md.

## Produkt und Mechanik
- Physische klingonische Tastatur mit eigener Belegung, einhändig nutzbarem Hauptfeld, austauschbarem Haupt- und Nummernblock (links/rechts durch Schrauben umsetzbar, kein Hot-Swap im Betrieb). Gemeinsames Gehäuse, austauschbare Rahmen/Baugruppen, Schrauben und gesteckte Kabel. Kein Handballenauflager. Größe und Controller-Platinenform separat planen.
- Hauptfeld 5×9 Positionen, 41 Tasten (37×1u, 4×2u), Nummernblock 5×5, 22 Tasten, insgesamt 63. Drei zusätzliche kleine Gerätetaster Config/BT/Profile, keine MX-Sockel dafür. Raised center a/tlh/t/gh. Keycap-Legende oben primär, vorne sekundär. 2u-Mechanik noch testen.
- Layout (Klammern markieren größere Tasten; keine neuen Layoutentscheidungen):
```
Esc  q  u  j  a   '  [Backspace 2u] choH
Tab  Q  m  I  tlh o  e  H           Copy
Alt  D  v  l  t   b  S  p           Paste
Ctrl ch y  w  gh  r  n  ng          Enter (2u vertikal)
Win [Space 2u] . , ? [Space 2u]     [Enter-Fortsetzung]

Num / * - M1
7 8 9 + M2
4 5 6 [+-Fortsetzung] M3
1 2 3 Enter M4
[0 2u] , [Enter-Fortsetzung] M5
```
- choH und Num: einmal one-shot/blinkend, doppelt eingerastet/leuchtend, erneut aus. ESC bricht Modus ab, sonst normales ESC. Num Navigation (7 Home,8 Up,9 PgUp,4 Left,6 Right,1 End,2 Down,3 PgDn,0 Ins,Komma Del); choH→Num F1–F12 (1–9,0,Komma,Minus). choH→Space dritte Ebene noch offen. choH-Zuordnung: .→: ,→; ?→! '→" Backspace→Delete Tab→Shift+Tab Enter→Shift+Enter; Numpad -→_ /→\\ *→# +→=; q→@; o/e→(), b/S→[], r/n→{}, u/j→<>; m→€, p→%, a→&, D→°, I→|, t→~, v→^. Weitere Belegung/Makros offen. Host-Layout beeinflusst HID-Ausgabe; keine falsche Garantie sprachunabhängiger Texteingabe.
- Das klingonische Emblem besitzt drei unabhängig steuerbare, ausschließlich rote Leuchtsegmente für USB-Daten, Bluetooth und WLAN. Config, Bluetooth und Profil erhalten keine eigenen LEDs. Die zweifarbigen choH-/Num-Anzeigen und die Statusanzeige der Datenpyramide bleiben erhalten. Keine dekorative Zusatzbeleuchtung.

## A1-Tastenplatinen
- Drei gleiche passive 5×5-Platinen, eine auf 5×4 reduziert. Hauptfeld aus 5×5 und 5×4; Numpad 5×5. 95,25×98,95 mm, 1,6 mm FR4, 2 Lagen, 1 oz, Bestückung unten. 25 Hot-Swap-Sockel, 25 Dioden, 3 FFC-Stecker. Keine LEDs, aktiven Bauteile oder Versorgungsebenen auf A1.
- 5×1-Streifen mechanisch abtrennbar (3 kupferfreie Mousebites), elektrisch getrennt, 6-poliges FFC (5 ROW/1 COL); 10-poliges Haupt-FFC je A1. 3 Hauptkabel und 2 Streifenkabel. A1-Design digital geprüft, nicht physisch validiert.
- Zwei Ø3 mm NPTH-Ablauflöcher bei KiCad (39/39), (39/77) mm geplant; noch nicht als umgesetzt betrachten. Keine dritte Bohrung an kritischer Stelle. Sockel CPG151101S11-16 (C41430893) vorgesehen; CPL-Offset und Orientierung von Sockeln, Dioden und FFC vor Bestellung verifizieren. SW-ONLY-PREVIEW ist keine Produktionsdatei.

## Controller und USB
- ESP32-S3-WROOM-1-N16R8 (16 MB Flash, 8 MB PSRAM) beibehalten; direktes USB Full Speed 12 Mbit/s. Zwei 5-V-USB-Anschlüsse: USB 1 außen mit Daten und Strom, USB 2 im Powerbank-Fach ausschließlich Strom. Kein USB-Hub, kein PD, keine Datenumschaltung und kein externer VBUS-Ausgang. Beide Quellen dürfen gleichzeitig angeschlossen sein; Hardware muss Rückspeisung, Überstrom und Überlast verhindern und einen möglichst unterbrechungsfreien Wechsel ermöglichen.
- USB Composite HID Keyboard/Consumer Control + Mass Storage; QUJA-Konfiguration, DATASTONE NFC-Medium und bis zu vier Karten-LUNs. Tatsächliches gesamtes LUN-Budget/Kompatibilität prüfen (nicht nur vier Karten). Feste Kartenplätze, unabhängige Karten, keine JBOD-Zusammenfassung und kein beschreibbares virtuelles FAT über alle Karten. USB Full Speed akzeptiert. Keine zwingende Host-Hilfssoftware.
- R5 prüft drei Controllervarianten: ESP32-S3 direkt, ESP32-S3 mit wenigen GPIO-Expandern sowie ESP32-S3 mit zusätzlichem dediziertem Tastaturcontroller. Vorrangig ist die Ein-Chip-Lösung mit TCA9535 für 15 Matrixspalten, fünf ESP-GPIO-Reihen und höchstens einem AW9523B für LEDs/Gerätetasten/Status. Sichere Reset-Pegel und die bestehende A1-Diodenpolarität bleiben verbindlich. Keine interne microSD, keine separate RTC/Stützbatterie.

## Passive Datenpyramide (verbindlich vierseitig)
- Quadratische Grundfläche, bisher ca. 40×40×20 mm (nicht validiert). 0–4 beliebige bestückte microSD-Slots, auch ohne Karte NFC nutzbar. Vier schräge passive Tochterplatinen, Bodenplatine, passive Beschaltung, keine aktiven Controller/Hubs/Regler. Karten einzeln entnehmbar, normale Dateisysteme. Gemeinsamer SPI-Bus, individuelle CS. Klappbare Sockel und abnehmbare Kappe als mechanische Zielidee.
- Vier gültige Orientierungen in 90°-Schritten. Bevorzugt vier elektrisch identische, gedrehte Kontaktgruppen; Federkontakte in Dock, endgültige Signalzahl/Geometrie später. 12 Signale nur Vorschlag. Kontaktflächen verschleißfest; ausreichend Masse und Versorgungsquerschnitt.
- NEU nach R4: Vier Eckfüße, die Unterseite/Kontakte auf dem Tisch 1–2 mm abheben. Passende Vertiefungen im Dock. Mittiger versenkter mechanischer Taster, durch Pyramide (ggf. kurzen Betätigungsvorsprung) betätigt, nicht durch flachen Datenstein. Magnetische Haltekraft/Gehäuseführung statt Mindestgewicht. Zusatzgewicht optional, nur bei Platz und NFC-Verträglichkeit, mechanisch gesichert. Jeweils nur Datenstein ODER Pyramide einsetzbar.
- Taster hardwareseitig notwendige Freigabe für geschützten Lastschalter und sichere SPI-Freigabe, zusätzlich ESP-GPIO-Interrupt. Nicht gesamter Laststrom durch Taster. Standardmäßig aus; Einschalten erst bei stabiler Erkennung und ausreichendem Strombudget. Entnahme möglichst vor Kontakttrennung erkennen, auch bei schrägem Abheben; sofortige sichere Abschaltung, Einschaltentprellung, kein verzögertes Abschalten durch Entprellung. Taster ersetzt nicht Kurzschlussschutz, Rückstromschutz oder sicheren Auswurf. R4-Pilot/COUNT-Konzept gegen neue Mechanik prüfen; nicht ungeprüft entfernen, insbesondere tatsächliche physische Kartenzahl bei Recovery und stummen Karten.
- Lokale Abblockkondensatoren an Sockeln; großen Kartenpuffer bevorzugt in Tastatur, nach Möglichkeit gemeinsamen Energiespeicher mit Kaltstart nutzen. Gemeinsame 3,3-V-Versorgung bevorzugt, Einzelversorgung falls nötig. Karten nacheinander initialisieren, interne Busy-Zeiten beachten, Stromspitzen und Ladebudget testen.
- RGB am Rand auch bei eingesetztem Objekt sichtbar: bereit, Initialisierung, betriebsbereit, Fehler/zu wenig Leistung, aus; reale Aktivität optional; sicherer Auswurf nur nach zuverlässiger Freigabe aller betroffenen Medien, niemals aus Inaktivität ableiten. Farbcodes offen.
- Passiver NTAG216, unabhängig von USB/SD/Versorgung, Smartphone lesbar. NFC-Modul austauschbar, I²C/3,3 V bevorzugt, PN532-Kandidaten aus R4 qualifizieren. Ferrit/Metall/Magnete/Antennenlage praktisch testen. Keine automatische URL-/Befehlsausführung.

## Speicher, Konfiguration, Firmware und Funk
- USB und WLAN-Dateizugriff verbindlich. Weboberfläche mit allen Karten, Datei-/Verzeichnisverwaltung, Upload/Download, ggf. Kopieren/Verschieben zwischen Karten. Exklusiver Besitz pro Karte (USB oder lokaler Mount/Web), sichere Übergabe einschließlich Host-Cache, Abbrüche/Entnahme/Mediengeneration. Kein gleichzeitiges unabhängiges Schreiben. FAT32 und möglichst exFAT für lokale Verwaltung; USB blockweise. Kein erzwungener Mount unbekannter Formate. Betrieb per Akku/geeignetem Netzteil bei ausreichender Leistung.
- QUJA virtuelles Konfigurationsmedium, DATASTONE NFC-Snapshot; Arbeitskopien, Validierung und expliziter Commit, Rückrollmöglichkeit, keine automatische Makroausführung oder unbestätigten NFC-Schreibvorgänge; UID und Readback prüfen. Konfigurationsdateien/Offline-HTML, Profile/Makros/Factory/Previous/Backup, sichere Grenzen und HID-Release bei Abbruch. Details der R4-Speicherarchitektur als Referenz.
- WLAN/BLE ab Werk einzeln gesperrt, auch kein Radio-Init. Freigabe ausschließlich kabelgebundene USB-Konfiguration + physische Bestätigung, persistent im internen Flash; ungültig/reset = gesperrt; Recovery/Import darf Funk nicht freigeben. Lokaler AP auf Anforderung, WPA3-SAE bevorzugt, WPA2-AES optional, eindeutige Zugangsdaten, Authentifizierung, Timeout, kein Internet/Cloud/Telemetrie. BLE Secure Connections, physische Kopplungsfreigabe, keine Eingabe an mehrere Hosts, Bindungen löschbar. Keine Keylogs/remote Makroausführung. Web-Dateizugriff gegen Pfadmanipulation, unautorisierte Zugriffe und fehlerhafte Medien absichern.
- Firmware signiert, A/B OTA + Rollback, unabhängige Notfall-App, ROM-Servicepfad USB/UART; keine irreversiblen eFuses vor Test. Werkseinstellungen aus internem Flash ohne Pyramide. Recovery über Pyramide mit GENAU einer physisch eingelegten Karte beliebigen Slots, Start-Tastenkombination, Prüfung, physische Bestätigung, sichere Wiederherstellung; keine automatische Recovery bei mehreren Karten/unklarer Erkennung. Bootloader kann nicht direkt von SD booten. Konfiguration aus Recovery darf Funk nicht freigeben.
- Uhrzeit softwareseitig per Browserzeit oder explizit über USB-Konfiguration; optional NTP nur falls erreichbar. Keine erfundene Uhrzeit, bei Verlust ungültig; relative Diagnosezeit möglich. Keine RTC.

## Stromversorgung und Powerbank-Fach
- Die Tastatur besitzt keinen eigenen Akku, keine Ladeelektronik und keine eigene Akkuanzeige. Handelsübliche, vom Benutzer austauschbare USB-Powerbanks sind externes Zubehör und werden nicht qualifiziert oder mitgeladen.
- USB 1 und USB 2 liefern ausschließlich 5 V. USB 1 führt Daten und Strom; USB 2 liegt im Powerbank-Fach und führt nur Strom, kann aber auch mit einem gewöhnlichen USB-Netzteil verbunden werden. Eine hardwareseitig sichere Quellenwahl mit Rückspeiseschutz, Strombegrenzung, Überlastschutz und möglichst unterbrechungsfreiem Quellenwechsel ist verbindlich.
- USB-Stromaufnahme, Inrush, Reset, Suspend/Resume und Verhalten vor/nach Enumeration müssen für beide Quellen geprüft werden. Keine USB-PD-Aushandlung und keine Timeout-Freigabe. Tastaturbetrieb hat Priorität; Pyramie, NFC und LEDs werden bei unzureichendem Budget hardware-/firmwareseitig reduziert oder gesperrt.
- Das Powerbank-Fach erhält modellspezifische austauschbare Halterungen, Sichtfenster für die originale Anzeige, Zugang zu Einschaltknopf und Ladeanschluss, Belüftung und eine externe Kabeldurchführung. Automatische Abschaltung der Powerbank und mechanische Wake-up-Lösungen bleiben offene Punkte.

## Sicherheit und Fertigung
- Schutz unabhängig von korrekter Firmware: Eingangs-OV/ESD/Überstrom/Rückstrom, kontrollierter Inrush/Puffer, Unterspannung/Hysterese/Fehlstartverriegelung, unabhängige Zell- und Temperaturüberwachung, 3,3-V-OV-Schutz, Dock-Kurzschluss/Signalpfad, sichere Einschaltzustände. Externer Watchdog nur bei notwendiger unabhängiger Safe-State-Funktion; integrierte WDT/Brownout allein nicht als Ersatz behaupten. FMEA einschließlich hängender Firmware, stuck MOSFET, hochohmiger Kontakt, Sensorfehler, Flüssigkeit, falscher Montage. Tests zuerst mit begrenzter Energie/Ersatzlast.
- Separate trockene Controllerkammer, Abfluss über A1/Montageplatte/Gehäuse, optional Leckagesensoranschluss, selektive Schutzlackierung Controller (Kontakte/Antennen usw. maskieren), keine IP-/Brandschutzversprechen. Das Powerbank-Fach wird belüftet und mechanisch vom Controllerbereich getrennt.
- JLCPCB Standard Assembly bevorzugt falls wirtschaftlich (Lackierung), einseitig wenn möglich, 2 Lagen bevorzugt falls nachweislich geeignet, sonst 4. Größe separat, keine unnötige Miniaturisierung. Wenige unterschiedliche Bauteile/Feeder, konkrete MPN, gleichwertige Basic Parts, keine Sicherheitseinsparungen. Kosten bei 6/10/20 Stück, getrennte Versand/Steuer/externes Zubehör. Kein Produktionsauftrag bisher.
