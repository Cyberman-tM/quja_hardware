# M05 – Fertigmodul-Machbarkeit USB-Integration R6

Stand: 15.12.2026. Dieser Bericht ist eine begrenzte Dokumentenprüfung und
kein Schaltplan, kein EV-Kit-Test, kein Messnachweis und keine Bauteilfreigabe.
Die gemeinsame Planungsrichtung bleibt ein geschützter interner 1S-Service-Pack,
ein gemeinsamer USB-C-/PowerPath-Pfad und getrennt steuerbare Verbraucherpfade.
LiFePO₄ ist bevorzugt; Li-Ion ist eine zulässige Alternative. Die Zwei-Akku-
Variante bleibt zurückgestellt.

## Quellen und Prüfgrenze

- [MikroE Charger 6 Click](https://www.mikroe.com/charger-6-click) und der
  [Original-Schaltplan v1.00](https://download.mikroe.com/documents/add-on-boards/click/charger_6_click/charger-6-click-schematic-v100.pdf)
- [TI BQ25601 Produktseite](https://www.ti.com/product/BQ25601) und
  [Datenblatt SLUSCK5A Rev. A, März 2023](https://www.ti.com/lit/ds/symlink/bq25601.pdf)
- [MikroE Charger 30 Click](https://www.mikroe.com/charger-30-click)
- [MPS MP2731 Produktseite](https://www.monolithicpower.com/en/mp2731.html) und
  [MP2731-Datenblatt](https://www.monolithicpower.com/en/documentview/productdocument/index/version/2/document_type/Datasheet/lang/en/sku/MP2731GQC/document_id/6814/)

Herstellerangaben, Modulschaltplan, Projektanforderungen und Annahmen werden
getrennt behandelt. Die Preisindikatoren 11,90 USD für Charger 6 Click und
19,55 USD für Charger 30 Click bei zehn Stück stammen aus der Vorrecherche;
auf den geprüften Herstellerseiten wurde kein belastbares Zehnerangebot
verifiziert. Sie werden daher nicht als bestätigte Kosten angesetzt.

## 1. Charger 6 Click / BQ25601 – Arbeitskandidat

Der BQ25601 ist laut TI ein 1-Zellen-Li-Ion/Li-Polymer-Lade- und PowerPath-IC
mit I²C, 3-A-Ladestrom, 3,9–13,5 V Betriebseingang, programmierbarer
IINDPM-Begrenzung von 100 mA bis 3,2 A, NVDC-PowerPath, ideal-diode-
Supplement Mode und Instant-on ohne beziehungsweise mit tiefentladenem Akku.
TS/NTC, CE, QON/Reset, Sicherheits-Timer, Eingangs-UVLO/OVP sowie Überstrom-
und Thermikfunktionen sind als IC-Funktionen dokumentiert.

Der Charger-6-Schaltplan ergänzt den IC um USB-C mit 5,1-kΩ-Rd an CC1/CC2,
PSEL, CE, QON, INT, I²C, TS und getrennte VBUS/VBAT/VSYS-Anschlüsse. Das Modul
ist mit 3,3-V-Logik vorgesehen. PSEL stellt im Modulzustand 500 mA oder 2,4 A
Eingangsstrom ein; das ist kein Nachweis für eine sichere dynamische USB-
Stromzustandslogik vor Enumeration, nach Enumeration oder in Suspend.

Wichtig ist die Abgrenzung beim USB-Protokoll: Die MikroE-Produktseite
verwendet eine generische Beschreibung zur automatischen Erkennung von USB-
Quellen, während die TI-Vergleichstabelle für die exakte BQ25601-Variante
`D+/D− USB detection: No` ausweist. Dieser Herstellerwiderspruch ist vor
einer Auswahl am exakten Datenblatt-/Modulstand aufzulösen. Die automatische
Eingangsstrom-/Spannungsbegrenzung und die auf dem Click vorhandene CC-
Terminierung ersetzen daher jedenfalls weder eine vollständige USB-C-Sink-
Zustandslogik noch den geforderten 100-mA-USB-only-Kaltstartnachweis.

LiFePO₄ ist mit dem BQ25601 nicht als Projektchemie belegt; TI beschreibt den
IC für Li-Ion/Li-Polymer und eine programmierbare Ladespannung bis 4,624 V.
Der Kandidat darf deshalb nur als Li-Ion-Arbeitskandidat untersucht werden.

## 2. Anschluss- und Zustandskandidat

Der folgende Anschluss ist ein Prüfaufbau für das Fertigmodul, keine
freigegebene M05-Topologie:

| Bereich | Arbeitsannahme | Nachweis vor Übernahme |
|---|---|---|
| USB-C | gemeinsamer Daten-/Energieanschluss; CC-Rd und VBUS vor dem Modul; D+/D− separat zum ESP32-S3 | Sink-Verhalten, Defaultstrom, Enumeration, Suspend, Powerbank/DCP, Inrush, Rückstrom und Back-Power |
| BQ25601 VBUS/SYS/BAT | VBUS an Eingang, SYS an nachgeschalteten 3,3-V-Buck-Boost, BAT an geschützten 1S-Service-Pack | Spannungsfenster, Supplement-Übergänge, USB-Verlust, Pack fehlt/PCM aus, SYS-Stabilität |
| TS/NTC | Pack-NTC beziehungsweise extern qualifizierter NTC an TS; keine Firmware-only-Freigabe | offen/kurz, Temperaturfenster, Reset-Grundzustand, sichere Ladesperre |
| CE/PSEL/QON/INT/I²C | CE hardwareseitig sicherer Grundzustand; PSEL nicht als USB-Aushandlung; QON für Wake/Reset; INT und I²C nur Diagnose/Steuerung | Reset ohne Firmware, Watchdog/Busfehler, CE-Fail-safe, QON-Timing und unbeabsichtigte Ladefreigabe |
| 3,3-V-System | separater Buck-Boost hinter SYS; 3,3 V/2 A Dauer plus Transientenreserve bleibt bestehen | Worst-Case bei Pack-Minimalspannung, USB-only, Supplement, Audio/WLAN/NFC/SD und Thermik |
| Recovery/OFF/M07 | außerhalb des Click-Moduls; Recovery nur mit gültigem USB, Funk aus; hardwaregesteuerte OFF-Entladung und M07 erhalten | USB-Verlust, leerer/fehlender Pack, Restenergie, Reset/Boot, begrenzte SD-Schreibbeendigung |

Die einfachste sichere Arbeitsvariante ist daher nicht „Click direkt an den
ESP32“, sondern Click als Lade-/PowerPath-Testgerät mit externer USB-C-
Zustandsbegrenzung, externem 3,3-V-Wandler, Pack-/NTC-Schutz, Recovery- und
OFF-Logik. Ob diese Zusatzblöcke gegenüber MAX77787 A/B tatsächlich weniger
Komplexität und Kosten ergeben, ist offen.

## 3. Charger 30 Click / MP2731 – Rückfallvergleich

MPS beschreibt den MP2731 als aktiven 1-Zellen-Charger mit NVDC-PowerPath,
I²C oder Standalone, 3,7–16 V Betriebseingang, 4,5 A Ladestrom, 3,25 A
maximalem Eingangsstrom, D+/D−-USB-Erkennung, NTC-/Temperaturüberwachung,
Sicherheits-Timer, BATFET-/Reset-Funktion und Supplement Mode. Die MPS-
Produktseite listet Li-Ion, Li-FePO₄ und Li-Polymer als Batterietypen; die
exakte Modulbeschaltung und die Chemie-/Ladespannungsvariante müssen dennoch
am Originaldatenblatt und am Click-Schaltplan geprüft werden.

Charger 30 Click bietet damit technisch einen breiteren Vergleich, bringt aber
höhere Strom- und Integrationskomplexität mit. Die Click-Unterlagen nennen
USB/OTG, I²C, CE, BATTERY-Trennschalter, NTC-Anschluss und Schutzfunktionen;
dies ist kein Nachweis für die projektweite USB-C-Sinklogik, die M05-
Sicherheitskette oder 3,3 V/2 A. Der Kandidat wird nicht parallel entwickelt.

## 4. Vergleich zur bestehenden MAX77787-Arbeitsbasis

| Kriterium | Charger 6 / BQ25601 | Charger 30 / MP2731 | MAX77787 A/B |
|---|---|---|---|
| Rolle | Li-Ion-Machbarkeitskandidat | Rückfall-/Vergleichskandidat | bestehende, blockierte Arbeitsbasis |
| PowerPath/Supplement | dokumentiert | dokumentiert | dokumentiert als Arbeitsannahme |
| USB-C/D+/D− | CC-Rd auf Click; D+/D−-Funktion der exakten BQ25601-Variante widersprüchlich dokumentiert | D+/D−-Erkennung am IC dokumentiert; Click-/Systemnachweis offen | Systemintegration und Defaults offen |
| Chemie | Li-Ion/Li-Polymer; nicht als LiFePO₄ belegt | MPS listet Li-Ion/LiFePO₄/Li-Polymer; Variante qualifizieren | LiFePO₄-Arbeitsbasis, keine Freigabe |
| 3,3 V/2 A | zusätzlicher Buck-Boost erforderlich | zusätzlicher Buck-Boost erforderlich | zusätzlicher Buck-Boost erforderlich |
| Recovery/M07/OFF | externe Systemblöcke erforderlich | externe Systemblöcke erforderlich | offene Gegenstellen, A/B blockiert |
| Status | begrenzter Machbarkeitstest sinnvoll | nur Rückfallvergleich | unverändert erhalten, keine Übernahme |

## 5. Offene Nachweise und Kosten

Vor einer Auswahl sind mindestens USB-C-Default/Suspend, zulässige
Eingangsstromstufen, CE-/NTC-Fail-safe, Pack- und Kabelgrenzen, Supplement-
Übergänge, USB-Verlust, fehlender/PCM-abgeschalteter Pack, 3,3-V-Wandler-
Worst-Case, Thermik, Rückstrom, Inrush, Recovery und OFF-Entladung zu prüfen.
Ein Click-Board-Nachweis ersetzt keine Prüfung des geschützten Service-Packs
und keine Fertigungs-/Bestückbarkeitsprüfung.

Keine bestätigte Zehnerkalkulation liegt vor. Zu erfassen wären mindestens
Click/IC, Pack und codierter Stecker, NTC, USB-C- und Schutzkomponenten,
3,3-V-Wandler, Messung, Bestückung, Versand und Steuer. Fehlende Positionen
bleiben offen und werden nicht als null angesetzt.

## Ergebnis

Charger 6 Click/BQ25601 ist für einen begrenzten Li-Ion-Machbarkeitstest der
bevorzugte neue Arbeitskandidat. Das Modul ist kein Drop-in-Ersatz für A/B und
keine Freigabe. Charger 30 Click/MP2731 bleibt ein dokumentierter Rückfall-
und Vergleichskandidat. Nach diesem Paket ist die Regler-/Modulauswahl zur
gemeinsamen Bewertung zurückzustellen. Keine Bestellung, kein Lithium-
Fehlertest, kein neuer vollständiger Schaltplan und keine Firmwareänderung.
