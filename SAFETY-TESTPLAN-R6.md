# quja' · Sicherheits- und Prüfplan R6

Stand: 11.12.2026. Noch kein Erfüllungsnachweis. Jeder Test braucht Strombegrenzung, Messpunkte,
definierte Abbruchkriterien und eine dokumentierte Hardware-/Firmwaretrennung.

## M05 – aktueller Akku-/PowerPath-Prüfumfang

Die folgenden Punkte ergänzen beziehungsweise ersetzen für M05 die
historischen Dreiquellen-/AA-Testzeilen weiter unten. Sie sind Prüfziele, kein
Erfüllungsnachweis:

| Prüfbereich | Testfälle | Bestehensbedingung |
|---|---|---|
| Akku-only-Lastbudget | BLE, WLAN/Web, Matrix, Status, Audio und NFC; Pyramidenbetrieb als Untersuchungsziel; Grundlast und Spitzen | zulässige Pack-/PCM-/Kabelströme, 3,3-V-Regelung, 15-dBm-WLAN, NFC, Laufzeit und Transientenreserve; keine unkontrollierte Abschaltung |
| USB-only und Supplement | USB vor Akku; zulässige Vor-Enumeration-/Konfigurations-/Suspend-Fälle; Lastsprung und USB-Verlust | tatsächliche USB-Aufnahme innerhalb der Freigabe; PowerPath ergänzt nur innerhalb nachgewiesener Pack- und SYS-Grenzen |
| Pack-/Steckergrenzen | 2-A-JST-PH-Kandidat mit Kabel, Pack-PCM und NTC; Spannungsabfall und Temperatur | 2-A-Eignung nicht voraussetzen; Dauer-/Spitzenstrom, Kontakt- und Kabelerwärmung nachweisen |
| Ladepfad | Pack einsetzen, Laden mit Last, Ladeende, Timer, NTC normal/offen/kurz, USB-Abzug | sichere Hardware-Ladesperre, kein Laden bei Sensorfehler/inkompatiblem Pack, kein gefährliches Wiederanlaufen |
| Chemie-/Kompatibilitätsschutz | bevorzugter LiFePO₄-Pack, Rückfall-Li-Ion getrennt; falscher Pack/Verpolung/Fehlstecker | keine manuelle Chemiewahl; falscher oder unklarer Pack bleibt hardwareseitig gesperrt |
| Messkonsistenz | USB-Eingang, SYS, 3,3-V-Last und Akku bidirektional | Lade-/Entladerichtung und Wandlungsverluste unterscheidbar; Messwerte mit Zeitbezug |

## M05 AP4 – UVLO und ON–OFF–RECOVERY

Diese Ergänzungen prüfen die neue Arbeitsvariante; sie sind keine Freigabe:

| Prüfbereich | Testfälle | Bestehensbedingung |
|---|---|---|
| SYS-UVLO/Latch | SYS langsam absenken/anheben, Lastsprung, USB-only, Pack-only, leerer/inkompatibler Pack | definierte Abschaltung oberhalb der nachgewiesenen PCM-Grenze; nach Brownout kein periodischer Neustart; Wiederfreigabe nur durch USB-validen Zustand oder OFF→ON/RECOVERY |
| ON–OFF–RECOVERY | schnelle ON↔OFF↔RECOVERY-Bewegung mit geladenen C, USB-Verlust, Pack vorhanden/fehlend | OFF hält `PWR_CLR_N=0`; RECOVERY startet nur mit gültigem USB, endet bei USB-Verlust und funktioniert ohne funktionsfähigen Pack; Akku-Isolation allein ist nicht erforderlich |
| Reset/PG | U4-PG, 3V3-Brownout, CHIP_PU/Straps, fehlende MCU | kein direkter ungeprüfter PG-Reset; Resetzeit, Strap-Setup/Hold und Restladung gemessen |
| Quellenverlust | USB und Pack einzeln/gemeinsam entfernen, M07-Puffer aktivieren, SD-Schreibvorgang | `M07_SUPPLY_FAIL_N` nur bei echter Gesamtversorgungslücke; SD-Schreibschutz vor Unterspannung; Zeit-/Energiebilanz dokumentiert |
| NTC/Latch-Fehler | NTC offen/kurz, Lade-Latch ohne MCU, Rückkehr der SYS-Spannung | Ladepfad bleibt sicher gesperrt; UVLO-Erholung setzt 3V3 nicht selbsttätig wieder frei |

## M05 AP5 – Integrations- und Messstellenprüfung

| Prüfbereich | Testfälle | Bestehensbedingung |
|---|---|---|
| Vier getrennte Strommessstellen | USB vor Aufteilung, SYS vor U4, 3V3-Last, Batterie bidirektional; gleiche Zeitbasis | keine Messstelle durch Schätzung ersetzt; Shuntpolung, Gleichtakt, Offset und I²C-Adresse dokumentiert |
| U11-Messmonitor | INA219-Versorgung bei ON/OFF/Suspend, kleine Grundlast, Lastsprung, ALERT/Busfehler | kein Back-Power; Messbereich und Shuntverlust innerhalb der Grenzwerte; Messung ist nicht alleinige Sicherheitsfunktion |
| Integrations-ERC | jede neue U9/U10/SW1/U11-Gegenstelle und alle 87 aktuellen Kategorien | Warnungen werden ursächlich behoben oder mit konkretem Grund offen geführt; keine pauschale Unterdrückung |
| Kostenabgleich | MPN, Menge, 10er-Preis, Versand/Steuer/Bestückung, Pack und Träger | Teiluntergrenze und fehlende Positionen getrennt; kein fehlender Preis als 0 EUR |

## M05-Nachweise M1–M15 aus der B1–B8-Validierung

| ID | Nachweis | Abhängiger Block |
|---|---|---|
| M1 | Q_BAT bei CHGENB=1 mit/ohne CHGIN; Supplement bei CHGENB=0 | B1 |
| M2 | THM unter V_CHGR_EN: DC/DC-/Supplement-Verhalten | B1/B4 |
| M3 | CC Default/1,5 A/3 A bei offenen DP/DN, A-zu-C, DCP, Powerbank | B1 |
| M4 | CHGIN-Aufnahme vor Konfiguration, konfiguriert und Suspend | B1 |
| M5 | Einschaltstrom beim Einstecken mit realem BYP/C_SYS | B1/B2 |
| M6 | AICL bei 4,4 V VBUS und Kabelabfall | B1 |
| M7 | Lastsprung 0,25→2 A und USB-Abzug bei mehreren USB-Stufen | B1/B7 |
| M8 | TPS63802-Thermik bei 2 A, VIN 2,8/3,6 V | B7 |
| M9 | Q2-Verpolung, Packwechsel unter USB, PCM-Einschaltstrom, Abschaltzeit | B3 |
| M10 | UV-Latch-Schwelle unter Last, kein Wiederanlauf, OFF→ON, VBUS-Freigabe | B5 |
| M11 | NTC-A/B normal/offen/kurz und Komparatorschwelle | B4 |
| M12 | ON→OFF→RECOVERY, CHIP_PU-LOW-Zeit, GPIO0-Strap | B6 |
| M13 | Packpfadabfall und Erwärmung bei 2,5/3,15 A | B3/B7 |
| M14 | Ladesicherheitstimer an 500-mA-Quelle und großer Packkapazität | B1/B2 |
| M15 | Ruhestrom ON, OFF und nach UV-Abschaltung | B3/B5/B6 |

Alle M1–M15 sind offene Prüfaufgaben; keine reale Lithium-Fehlbestückung und
keine Messung wurde in diesem Arbeitspaket behauptet.

## Ergänzende Prüfziele und historische Referenzen

Die folgende ältere Übersicht bleibt als Prüfziel-/Referenzsammlung erhalten.
Ihre Dreiquellen-/AA-Fälle und die frühere Quellenkombination sind historisch;
der aktuelle M05-Prüfumfang steht ausschließlich in den Tabellen oben und in
`OPEN_ISSUES.md`.

| Prüfbereich | Testfälle | Bestehensbedingung |
|---|---|---|
| Scan-MCU | Reset, Boot, alle 14 Spalten/5 Reihen, mehrere Tasten, Busverlust | keine Gegentreiber/Fehlscans; veraltete Zustände verworfen, all keys released |
| LED-Treiber | 7 logische Kanäle, fünf gemeinsam geschaltete Pyramiden-LEDs, OE/Reset, Bicolor-Polarität, blaue/weiße LEDs bei 3,3 V | Treiber erst nach sicherer Initialisierung aktiv; Kanal-/Gesamtstrom eingehalten; gemeinsame Helligkeitsregelung und Pyramidenleitung bei Abwesenheit hardwareseitig gesperrt |
| USB/PowerPath | jede Quelle einzeln, alle sieben Kombinationen, Quelle entfernen, Hub/Suspend, 5-V-Kabelabfall | keine Rückspeisung, begrenzter Inrush, Stromteilung und definierter Quellenwechsel |
| M05 dynamische Addition | CC 0,25/0,75/1,5/0,75/0,25 A; CP 1/3/6/3/1 W; vier begrenzte Parameterkombinationen | Bus-Min/Max je Übergang, alle drei Ströme, ±1-%-Einschwingen, Unterversorgung/Schwingen und Nullstromtoleranz dokumentiert |
| M05 Quellenverlust/Wiederkehr | 0,75 A; Daten-USB aus und wieder ein; 100 µs/470 µF | 0,5/0,25/0 A → 0/0,5/0,25 A → 0,5/0,25/0 A; Batterie wird nach Wiederkehr entlastet |
| AA-Sicherheit | sechs Alkaline, NiMH, ungleich geladen, gemischte Chemie, offene/umgepolte Zelle, 6,0–9,6 V nur als Arbeitsbereich | keine gefährliche Erwärmung, OV/UV/NTC und Latch hardwareseitig sicher; bevorzugte Einzelzellmessung nicht stillschweigend als umgesetzt voraussetzen |
| Lithium-Fehlbestückung | einzelne/mehrere 14500, sechs 4,2-V-Zellen bis mindestens 25,2 V; 24 V allein ist nicht ausreichend | kein Brand, keine zerstörerische SOA, sichere Abschaltung; Schutz- und Messpfad bis 25,2 V qualifiziert |
| Powerbank | geringe Last, Abschaltung, Wake-up, Kabelabzug | Tastaturzustand klar; kein periodisches gefährliches Einschalten |
| SD-Pyramide/Dock | vier Orientierungen, Eigengewicht, neun Netze, drei liegende Karten, schräges Ein-/Aussetzen | keine Signalrückspeisung; Hardwarefreigabe unabhängig von Firmware und Kartenfunktion |
| NFC | Type 2/4, NDEF read/write/verify, UID/CC/APDU, Dock-Metall | alle verbindlichen NFC-Funktionen mit Zielmodul |
| Audio/Warnung | Quelle komplett/teilweise verlieren, Lastspitze, Verstärker aus, bewusster OFF, schneller Quellenwechsel | M07-Warnung nur bei echter Gesamtversorgungslücke, 0,5–1 s hörbar, kein ESP32/MAX98357A nötig, Puffer lädt kontrolliert nach |
| Reset/Recovery | Brownout, WDT, Flash-/SD-Schreibvorgang, Bootstraps | kein Datenverlust durch unkontrollierte Freigabe, Recovery erhalten |
| M12 Bedienelemente | ON–OFF–RECOVERY, DPDT/DP3T-Mittelkontakt, WLAN im Batteriebetrieb bis 15 dBm, BT kurz/3 s/10 s, exklusive Zeitfenster, Steckerverwechslung einschließlich M06 | hardwareseitige Abschaltung und USB-zwingende Recovery; keine WLAN-/BT-Aktivität in Recovery; Bedienzeiten eindeutig; keine Verwechslung oder Kontaktunterbrechung |
| Dockfreigabe/Haube | Anwesenheitsschalter, Prellen, Schalt-/Rückschaltpunkt, Hardware-Latch, Haubenöffnung, Kartenabstand | Abschaltung trotz abgestürzter Firmware; keine erneute Freigabe durch Prellen; Karten und Haube zugänglich |
| Dockkontakte | Federkraft, Kontaktwiderstand, Oxidation, Verschmutzung, Alterung, Leitkleber, vier Orientierungen | Kontaktierung und SPI bei Zielgewicht und Toleranzen nachgewiesen |
| NFC/Mechanik | Kontaktkörper, Grundplatine, SD-Sockel, Gewichte, vollständig montierte Pyramide | Type 2/4A/4B, NDEF read/write/verify und APDU ohne unzulässige RF-Dämpfung |
| SD-Schnittstelle | alle drei Karten, unterschiedliche Kartentypen, 10/20/40 MHz, überraschende Entnahme während Lesen/Schreiben | definierter Fehlerzustand; keine unkoordinierten Dateisystemzugriffe oder automatische Formatierung |
| Spitzen-LED | Haubenmontage, zwei Federkontakte, Leitungen, Schraubverbindung | sichere Kontaktierung ohne Kurzschluss oder mechanische Beschädigung |
