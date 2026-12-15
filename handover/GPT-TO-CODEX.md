# ChatGPT → Codex

## Aktiver Auftrag – Dokumentationsabgleich R6 und Cyberdeck-Erkenntnisse

Stand: 14.12.2026. `origin/main` wurde vor Beginn auf `488514f` abgeglichen.
`REQUIREMENTS.md`, `DECISIONS.md` und `OPEN_ISSUES.md` sind maßgeblich; die
bestätigten Entscheidungen D-R6-017 bis D-R6-025 sowie OPEN_ISSUES 66 dürfen
nicht eigenmächtig erweitert oder geändert werden.

Ziel ist ausschließlich die Konsolidierung der aktiven Dokumentation. Zu
prüfen und gezielt zu korrigieren sind `ARCHITEKTUR-R6.md`,
`GPIO-MATRIX-R6.md`, `POWER-BUDGET-R6.md`, `BOM-KOSTEN-R6.md`,
`SAFETY-TESTPLAN-R6.md`, `NFC-SELECTION-R6.md` und die Übergaben:

- Drei microSD-Steckplätze, `CS3` und neun Docknetze sind der aktuelle Stand;
  ältere Zwei-/Vier-Karten-Aussagen sind historisch zu kennzeichnen.
- Es gilt ein gemeinsamer USB-C-Daten-/Energieanschluss plus intern service-
  weise austauschbarer geschützter Pack. Alte Dreiquellen-/AA- und Zwei-USB-
  Aussagen bleiben nur als historische Referenz.
- Recovery benötigt USB als bewusste Voraussetzung, darf ohne funktionsfähigen
  Pack starten, endet bei USB-Verlust und erfordert keine vollständige
  Akku-Isolation allein für Recovery. BLE/WLAN bleiben in Recovery aus.
- Im Akku sind WLAN/Web und NFC zugelassen; Pyramidenbetrieb ist ein
  Untersuchungsziel. 15 dBm, 80 dB, gemeinsame Komponentenverwaltung,
  automatische Energieverwaltung, Diagnose und sichere Dateidienste sind
  dokumentarische Randbedingungen bzw. spätere Arbeitspakete, keine Bauaufträge.
- Die Ein-/Zwei-Akku-Topologie bleibt offen; Ladepriorität ist nur ein
  bedingtes Auswahlkriterium. 3,3 V/2 A, M07 und Sicherheitsziele bleiben.

Historische Reviews, Rohdaten, blockierte M05-Varianten A/B, A1 und
`pcb-toolchain` unverändert lassen. Keine Schaltungs-, Firmware-,
Anforderungs- oder Dimensionierungsänderung. Bei einem echten Widerspruch
ohne eindeutige Entscheidung nur dokumentieren und offen lassen.

## Historischer Kontext – abgeschlossene M05-Aufträge

Gemeinsame Quelle: origin/main. Variante A ist der bisherige M05-Entwurf
am Stand 7baa930 (45 Bauteile, 82 Netze, 86 ERC-Verstöße). Er bleibt
unverändert und für Freigabe BLOCKIERT. Claude-Lösungsvorschlag:
reviews/M05-ARCHITEKTUR-VEREINFACHUNG-CLAUDE-R6.md, B1–B8.
Bisherige Validierung: M05-CLAUDE-B1-B8-VALIDIERUNG-R6.md.
Frühere Aufträge bleiben in Git-Historie und handover/archive erhalten.

## Abgeschlossener Kontext – M05 Variante B: separater vereinfachter Schaltungsentwurf

Product Owner hat einen separaten Alternativentwurf bestätigt, nicht die
Übernahme einer Architektur oder die Freigabe einzelner Vereinfachungen.
Ziel ist ein konkreter, zusammenhängender, überprüfbarer KiCad-Entwurf
nach Claude B1–B8 als Gegenentwurf zu A. **Entwurfsfähigkeit und
Freigabefähigkeit sind getrennt.** Begründete, klar gekennzeichnete
Arbeitsannahmen und unbestätigte Bauteilkandidaten sind im Gegenentwurf
zulässig. Messnachweise sind keine Voraussetzung für das Zeichnen
einer hypothetischen Schaltung. Kein Ersatz der aktiven Schutzfunktionen
in A, keine Abschwächung der Anforderungen, keine Fertigungsfreigabe.

### 0. Start und Artefakte

origin/main tatsächlich abgleichen; AGENTS.md, REQUIREMENTS.md,
OPEN_ISSUES.md, relevante M05-Unterlagen, Claude B1–B8 und die bisherige
Validierung lesen. Kein vollständiger Archivscan, keine allgemeine
Bauteil-/Architekturrecherche. Bestehende Variante A, ihre Symbole,
NETLIST.md, ERC/XML/PDF und Originalreviews nicht verändern.
Separates Verzeichnis z.B. m05-vereinfachter-entwurf/ mit eigenem
KiCad-Schema, lokalen Symbolen/Bibliotheken, NETLIST.md, BOM,
ERC-JSON, XML und PDF. Bestehende Bauteile dürfen kopiert werden,
keine globalen Bibliotheksänderungen; A1/pcb-toolchain unverändert.
KiCad 10.0.8 via C:\Program Files\KiCad\10.0\bin\kicad-cli.exe;
bei Berechtigungsproblem eskalieren. Bei nicht behebbarer Umgebung
konkreten Blocker melden statt Markdown als Ersatz abzuliefern.

### 1. Entwurf B konkret zeichnen

Claude-Beschaltungen B1–B8 als Ausgangspunkt verwenden; keine erneute
abstrakte Validierungsrunde. MAX77787HEWX+ (H/3,60 V) als Arbeitskandidat,
MAX77757 bleibt Rückfalloption, keine zweite vollständige Alternative
in diesem Auftrag. Für jeden Block reale Bauteile, Pins, Netze,
Arbeitswerte und Grundzustände im Schaltplan. Vorhandene Datenblätter
und Berechnungen nutzen, gezielt fehlende Pin-/Grenzdaten prüfen.
Annahmen im Schaltplan und einer kompakten Annahmenliste eindeutig
kennzeichnen. Dokumentarisch erkennbare Fehler korrigieren, nicht
blind kopieren. Für nicht auflösbare Sicherheitsprobleme einen konkret
gezeichneten Lösungskandidaten bzw. klar isolierten offenen Teil mit
fehlendem Nachweis darstellen; keine gefährliche Überbrückung und keine
scheinbar funktionsfähige Schaltung als verifiziert ausgeben.

- B1 USB: vereinfachte Topologie mit integrierter CC/PowerPath,
  CHGENB/STBY, DP/DN und direktem ESP32-Datenpfad als Entwurfshypothese.
  500 mA intern sind kein 100-mA-Pre-Enumeration-Nachweis. USB-Konformität
  zwingend, 100-mA-USB-only-Kaltstart Wunschziel. Keine Firmware-Heuristik
  aus fehlender USB-Kommunikation zur Freigabe höherer/unkonfigurierter
  Aufnahme. DCP/Powerbank, Suspend, Inrush/OVP/Rückstrom/Back-Power,
  Reset/fehlende Firmware, CHGENB=1/STBY=1 invalid berücksichtigen.
  Wo U1/U3/U7/U8 in B entfallen, funktionalen Ersatz und offene
  Gleichwertigkeit einzeln kennzeichnen; falls konkreter Ersatz nötig,
  in B beschalten. M1–M6 bleiben Freigabebedingungen.
- B2: exaktes MAX77787-H-Ballmapping und Referenzpassive, ENBST low,
  VSET/INLIM/IFAST mit Fehlerfall offen und Packgrenzen prüfen.
  Keine J-/Li-Ion-Konfiguration. CHGENB kann Q_BAT trennen; THM-Kill
  und Supplement sind abhängige Hypothesen M1/M2, nicht bewiesen.
- B3: Claudes back-to-back-P-FET-/Gate-Kette konkret dimensionieren,
  MPNs/SOA/VGS/RDS(on), Verpolung auch bei aktivem USB, fehlender
  Pack, Hotplug und Trägerwechsel, Gate-Abschaltzeit und Recovery-
  Isolation. Strombegrenzung/Absicherung für tatsächliche Pack-,
  PCM-, Kabel- und Steckverbindergrenzen auch bei USB-Verlust.
  5-A-Sicherung allein schützt keinen 2-A-JST-PH. Keine Packfreigabe;
  konservative Arbeitsgrenzen parametrisch markieren.
- B4: zwei NTC-Pfade, TLV7032-Arbeitslösung, THM-Kill und tatsächliche
  fail-safe Hardware-Ladesperre mit Verriegelungsfunktion. Wenn
  Claudes Weg ohne Latch diese Anforderung nicht erfüllt, ergänzende
  konkrete Latch-Lösung zeichnen. NTC offen/kurz, fehlende Versorgung,
  Träger-/Kontaktfehler, Schwellen/Toleranzen/Packtemperatur beachten.
  Keine Firmware-only-Sicherheit und keine behauptete thermische
  Kontaktprüfung allein durch elektrische Präsenz.
- B5: packseitige UVLO/Wiederanlaufsperre und Ruhestromproblem
  konkret lösen. PACK_SW bleibt bei ON nach UVLO aktiv; NTC-Teiler
  darf nicht unbemerkt weiter ~160 µA ziehen, falls 1–5 µA behauptet
  werden. Vollständige Strombilanz und sichere Wiederfreigabe.
  Q5/VBUS-Bypass darf Entladung/Recovery/Unterspannungsschutz nicht
  unkontrolliert umgehen; Laden eines UV-abgeschalteten Packs
  getrennt von Supplement beurteilen. PRE/CLR gleichzeitig low,
  Power-up, RC- und Pegeltoleranzen prüfen.
- B6: echter kontaktloser DPDT-OFF, getrennte ON/RECOVERY-Signale,
  Akku physisch getrennt in Recovery, Reset/PG/CHIP_PU/GPIO0 auch
  bei schnellem Umschalten und Restladung. M01-/M07-/SD-Schnittstellen
  konkret, keine Entwicklung anderer Module.
- B7: TPS63802, zentrale 3,3 V/2 A Dauer plus Transientenreserve
  unverändert. SYS-/Packgrenzen, geeignete Induktivität (bisheriges
  >=6-A-Kriterium beachten oder begründet neu bewerten), effektive
  Kondensatorwerte, Strom-/Thermikrechnung und Lastbudget.
- B8: vier reale Messstellen USB/BAT/SYS/3V3, INA3221 + INA219,
  konkrete Shunts, Adressen, Pinout, Kelvin, Versorgung/Back-Power,
  Auflösung/Verluste. INA219 ohne ALERT. Kein Messmonitor als
  alleinige Sicherheitsfunktion.

E2 OFF-Laden und E7 Suspend ohne Pack bleiben offene Nutzerentscheidungen.
Für die Zeichnung dürfen Claudes O1 und ein explizit unfreigegebener
Suspend-Arbeitsfall als Variantenannahmen dienen; alternative
Schnittstellen/Konsequenzen dokumentieren. Nicht als neue Anforderungen
oder als USB-konforme Abschaltung behaupten. E3/E4/E8 Packdaten/
technische Grenzen offen, E5 Trägererkennung bevorzugter Kandidat,
E6 keine unsichere Heuristik. Keine endgültigen Nutzerentscheidungen
vorwegnehmen.

### 2. Vergleich und Abschluss

- Neuer tatsächlicher B-Schaltplan und lokale Bibliothek, NETLIST,
  XML, ERC, PDF; eindeutiger Pin-Netz-Abgleich. Keine künstliche
  ERC-Bereinigung durch Unterdrückung oder pauschale No-Connects.
  Offene technische Schnittstellen von Zeichen-/Symbolfehlern
  unterscheiden und letztere korrigieren. A bleibt unverändert.
- Kompakte B-Annahmen-/Nachweisliste je B1–B8: konkrete Beschaltung,
  Annahmen, Abweichungen von Claude, offene Anforderungen,
  dokumentarische Restarbeit, Nutzer-/Herstellerfragen und physische
  M1–M15. Keine Messungen behaupten.
- Vergleich A/B auf demselben Kosten- und Funktionsumfang: tatsächliche
  Bauteilanzahl, Schutzfunktionen, fehlende Entwicklung, Kosten
  (10 Stück, konkrete MPN/Preisquellen/Schätzungen, WLP-Bestückung/
  Beschaffung und 4-Lagen/Via-in-Pad als zu prüfende Kostenannahme).
  Vollpreis und 50%* des Packs getrennt; fehlende Preise nicht null.
  Keine verbindlichen Angebote vortäuschen. MAX77757-QFN als
  wirtschaftliche Rückfalloption erwähnen, nicht parallel entwickeln.
- Ergebnisbericht z.B. M05-VARIANTENVERGLEICH-R6.md, OPEN_ISSUES und
  CODEX-TO-GPT aktualisieren; REQUIREMENTS/DECISIONS unverändert.
  Keine neue Simulationsserie, Firmware, Bestellung, EVK-Beschaffung,
  PCB-Layout, reale Lithium-Fehlertests oder Fertigungsfreigabe.
  Beide Varianten BLOCKIERT für Freigabe. Commit/Push und STOP
  zur gemeinsamen Entscheidung über weitere Entwicklung.

## Bearbeitungsstand B1–B8 – 14.12.2026

Die gezielte Validierung ist in `M05-CLAUDE-B1-B8-VALIDIERUNG-R6.md`
dokumentiert. B2, B7, B8 sowie belegbare Teile von B5/B6 wurden im aktiven
KiCad-/NETLIST-Stand nachgezogen. U5 misst USB/BAT/SYS, U11 INA219BIDR die
3V3-Last; der L1-Kandidat XFL4015-471ME mit 5,4 A Isat liegt ausdrücklich
unter dem bisherigen 6-A-Arbeitskriterium. B1, B3, B4 sowie die Pack-Domäne
von B5 bleiben wegen fehlender Zustands-, SOA-, NTC- und Packnachweise offen.

KiCad 10.0.8 wurde erneut ausgeführt: 45 Bauteile, 82 Netze, 330 Pins,
86 nicht unterdrückte ERC-Verstöße. `SAFETY-TESTPLAN-R6.md` führt M1–M15
als offene Nachweise. `OPEN_ISSUES.md` Punkt 49, `NETLIST.md`,
`M05-INTEGRATION-KOSTEN-R6.md` und `CODEX-TO-GPT.md` sind aktualisiert.
REQUIREMENTS.md und DECISIONS.md wurden nicht inhaltlich geändert. Status
bleibt BLOCKIERT; keine Vereinfachung wurde ohne Gleichwertigkeitsnachweis
freigegeben.

## Bearbeitungsstatus Variante B – 14.12.2026

Der Auftrag „M05 Variante B: separater vereinfachter Schaltungsentwurf“ ist
als eigenständiger Arbeitsentwurf umgesetzt. Artefakte liegen unter
`m05-vereinfachter-entwurf/`: `M05-VARIANTE-B.kicad_sch`, lokale
`M05-B.kicad_sym`, `NETLIST.md`, `BOM.md`, XML/CSV, PDF, SVG und ERC-JSON.
Die Variante A unter `m05-akku-powerpath-entwurf/` wurde nicht verändert.

B1/B2 zeichnet MAX77787-CC/PowerPath und den direkten DP/DN-Pfad als
Arbeitsannahme; B3/B4 behalten Packschutz und NTC-/THM-Block; B5/B6 behalten
UVLO, Latch und DPDT; B7 bleibt TPS63802; B8 bleibt INA3221 USB/BAT/SYS plus
INA219 3V3. Die entfallenden A-Arbeitsblöcke U1/U3/U7/U8 sind im B-Schema
als DNP-Integrationsmarker sichtbar. Das ist keine Gleichwertigkeits- oder
USB-Konformitätsaussage.

KiCad 10.0.8 erzeugte die B-Exporte; der Arbeitsstand meldet 86 nicht
unterdrückte ERC-Verstöße. M1–M15, E2/E7, WLP-/MPN-/Pack-/SOA-/NTC- und
Kostenfragen bleiben offen. `M05-VARIANTENVERGLEICH-R6.md` und Punkt 50 in
`OPEN_ISSUES.md` dokumentieren den Status. REQUIREMENTS.md und DECISIONS.md
bleiben unverändert. Beide Varianten sind BLOCKIERT; keine Bestellung,
EVK-Beschaffung, Simulation, Firmware, Lithium-Fehltests, Layout oder
Fertigungsfreigabe.

Abnahmekriterium: ein eigenständiger, tatsächlich gezeichneter und
auswertbarer Alternativentwurf, nicht nochmals Validierungsbericht
mit unverändertem Schaltplan. Bei offenen Detailnachweisen nicht
den gesamten Entwurf abbrechen; konkrete sichere Grenzen und
Annahmen dokumentieren. Keine Pflicht, vor Entwurf B dessen
Gleichwertigkeit vollständig zu beweisen; vor Übernahme/Freigabe
bleibt dieser Nachweis zwingend.

## Neuer Arbeitsstand – Standardlösungen M05 – 14.12.2026

Nutzer hat die Recherche nach vorhandenen Standardlösungen und das
Vormerken eines optionalen Polaritätstesters bestätigt. Vor weiteren
B3-Detailiterationen STOP: A/B unverändert erhalten. Zenode recherchiert
integrierte ICs und Herstellerreferenzschaltungen; Gemini recherchiert
konkret erhältliche Fertigmodule. ChatGPT konsolidiert, Claude kann
anschließend gezielt reviewen. Codex erhält erst nach gemeinsamer
Auswahl einen neuen Integrationsauftrag. Keine Bestellung oder Freigabe.
Anforderungen einschließlich Supplement, hardwareseitiger Ladesicherheit
und 3,3 V/2 A bleiben bestehen; MAX77787 ist nur Arbeitskandidat.
Optionale isolierte LED-Testbuchse für Akkupolarität siehe OPEN_ISSUES 52;
kein Ersatz für automatischen Schutz und kein aktueller Bauauftrag.

## Ergänzung Verbrauchsoptimierung – 14.12.2026

Bestätigt: M06 maximal 80 dB (Messbedingungen offen), WLAN maximal 15 dBm
konfigurierte HF-Sendeleistung; drei microSD-Karten bleiben. Siehe
REQUIREMENTS, D-R6-014/015 und OPEN_ISSUES 53–55. CPU-Takt 80/160 MHz und
reduzierte Strombudgets sind nur Untersuchungskandidaten. Kein neuer
Implementierungsauftrag; B3-Pause und bisherige 2-A-Auslegung bleiben.

Ergänzung M01: WROOM-1U-N16R8 mit innenliegender 2,4-GHz-Folienantenne
ist neue bevorzugte Planungsbasis (D-R6-016, OPEN_ISSUES 56). WROOM-1
bleibt Rückfalloption. Antennen-/Modulpreis und technische Qualifikation
noch offen; keine unmittelbare Schaltplanänderung oder Beschaffung.

## Neue M05-Planungsbasis – Service-Akku (D-R6-017)

Nutzer bestätigt intern gesteckten, zerstörungsfrei nach Öffnen des
verschraubten Gehäuses austauschbaren Pack statt Schnellwechsel. Proprietärer
codierter Stecker und definierter Ersatztyp zulässig. Standardmodule unter
neuen Randbedingungen bewerten; B3 nur nach Sicherheitsnachweis vereinfachen,
Recovery gemäß nachfolgender Präzisierung D-R6-018. Polaritätstester zurückgestellt.
REQUIREMENTS und OPEN_ISSUES 57 maßgeblich; A/B unverändert, kein neuer
Implementierungsauftrag. Supplement und 3,3 V/2 A bleiben.

## Präzisierung Recovery – D-R6-018 (14.12.2026)

Nutzer bestätigt USB als zwingende Voraussetzung für stabile Recovery-
Versorgung, keine vollständige Akku-Isolation erforderlich. Recovery muss
auch ohne funktionsfähigen Pack starten und bei USB-Verlust enden; Laden
und Supplement eines angeschlossenen Packs sind innerhalb der zulässigen
Grenzen erlaubt. Hardwareseitige USB-Freigabe/Boot/Reset und BLE/WLAN aus
bleiben. Frühere Forderungen nach physischer BAT-Trennung allein für
Recovery sind überholt. Andere Schutzfunktionen nur nach Nachweis ändern.
A/B bleiben unverändert, kein neuer Implementierungsauftrag. 2 A unverändert.

## D-R6-019 – drei microSD-Steckplätze und verteilte Puffer

Nutzer bestätigt drei statt zwei Steckplätze, passive Pyramide, CS3 und
neun Docknetze als neue Planungsbasis. Verteilte kleinere Kondensatoren
in der Tastatur bevorzugt, Dimensionierung offen. REQUIREMENTS,
POWER-BUDGET und OPEN_ISSUES 59 maßgeblich; ältere Zwei-Karten-Entwürfe
sind in diesem Punkt überholt. Kein neuer Implementierungsauftrag,
2-A-Ziel und M07 unverändert.

## D-R6-020 – aktive Entladung bei OFF

Nutzer bestätigt hardwaregesteuerte Widerstandsentladung statt Nutzung
von Restenergie für Abschalteffekte. Definierter Reset, sichere Sequenz
Quellentrennung/Entladung, alle relevanten Pufferdomänen und Service-
Restspannung prüfen; M07-Ausfallwarnung erhalten. OFF ersetzt nicht
USB-/Akku-Abzug. Geordnete SD-Schreibbeendigung mit begrenzter Frist
untersuchen. REQUIREMENTS und OPEN_ISSUES 60 maßgeblich; kein neuer
Implementierungsauftrag oder Schaltplanänderung.

## D-R6-021 – WLAN auch im Akkubetrieb

Nutzer bestätigt WLAN/Web neben BLE auch ohne USB; NFC ist ebenfalls zugelassen,
der Pyramidenbetrieb bleibt ein Untersuchungsziel (D-R6-022).
15 dBm und Recovery unverändert. Akku-only-Lastbudget neu qualifizieren;
250 mA bisher nur Grundbetrieb ohne WLAN. Keine neue Stromdimensionierung,
kein Implementierungsauftrag, A/B unverändert. REQUIREMENTS und OPEN_ISSUES 61 maßgeblich.

## D-R6-022 – erweiterter Akkubetrieb

NFC am Akku zugelassen; Pyramidenbetrieb am Akku als Untersuchungsziel,
noch nicht endgültig festgelegt. Recovery weiterhin zwingend USB auch als
bewusste physische Handlung. Gesamtlast und Topologien neu bewerten;
frühere USB-only-Zusatzversorgung nicht als verbindlich ansehen.
REQUIREMENTS und OPEN_ISSUES 62 maßgeblich; 2 A unverändert, kein neuer
Implementierungsauftrag oder Schaltplanänderung.

## M05 Diskussionsalternativen und Ladepriorität – D-R6-023

Ein Akku/zwei Regler sowie zwei Packs/zwei PowerPaths/zwei Regler als
Alternativen zur Standardmodulsuche dokumentiert. Bei Zwei-Akku-Lösung
softwareseitig wählbare Ladepriorität als bestätigtes bedingtes
Auswahlkriterium; Tastatur-Entladepriorität unabhängig. OPEN_ISSUES 63.
Web-Komponentenverwaltung Audio/NFC und Bedienkonflikte als Vorschlag
in OPEN_ISSUES 64; Dock-Sicherheit und M07 unverändert. Keine neue
Architekturentscheidung, kein Implementierungsauftrag, A/B und 2 A unverändert.

## D-R6-024 – gemeinsame Komponentenverwaltung

Nutzer bestätigt unabhängige softwareseitige Deaktivierung optionaler
Verbraucher und beide Konfigurationszugänge (Webinterface und USB-Laufwerk)
mit gemeinsamer Firmware-Logik, einschließlich bedingter Ladepriorität.
Audio/NFC, physische Bedienelemente, Dock-Sicherheit und M07 beachten.
REQUIREMENTS und OPEN_ISSUES 64 maßgeblich; frühere Vorschlagskennzeichnung
überholt. Konfigurationsformat und Übernahmelogik offen. Kein neuer
Implementierungsauftrag, keine Schaltplanänderung.

## D-R6-025 – NFC-Nahbereich

Nutzer bestätigt Reichweitenziel für aufgelegte Datensteine/Pyramiden;
keine zusätzliche Fernreichweite. Softwareseitige HF-Leistungsregelung
bevorzugt, feste ausreichend niedrige Leistung zulässig. Type 2/4,
Schreiben/Readback, reale Geometrie, Metall und vier Orientierungen
qualifizieren. REQUIREMENTS, NFC-SELECTION und OPEN_ISSUES 65 maßgeblich.
Kein neuer Implementierungsauftrag, keine Bauteilfreigabe.

## Dokumentationsabgleich R6 und Cyberdeck-Erkenntnisse – 14.12.2026

Nutzer bestätigt Aufnahme der Erkenntnisse in OPEN_ISSUES 66; Displays
außerhalb des aktuellen Scopes, ESP-NOW nur spätere Zubehöroption.
Erweiterungsstecker für verbleibende geeignete GPIOs beibehalten.
Komponentenverwaltung, automatisches Energiemanagement, Systemdiagnose
und sichere Dateidienste als spätere Arbeitspakete; kein Bauauftrag.

### Auftrag Codex: gezielte Dokumentationskonsolidierung

- Vor Beginn origin/main abgleichen; AGENTS.md und REQUIREMENTS.md beachten.
- Aktive ARCHITEKTUR-R6.md, GPIO-MATRIX-R6.md, POWER-BUDGET-R6.md,
  BOM-KOSTEN-R6.md, SAFETY-TESTPLAN-R6.md, OPEN_ISSUES.md und Übergaben
  gezielt auf Widersprüche zu bestätigten Entscheidungen prüfen.
- Alte Dreiquellen-/AA-Planung, zwei USB-Eingänge, zwei SD-Karten,
  Akku-Isolation allein für Recovery sowie überholte Akku-only-Ausschlüsse
  in aktiven Aussagen korrigieren oder eindeutig historisch kennzeichnen.
  Insbesondere D-R6-017 bis 025 und REQUIREMENTS berücksichtigen.
- Drei SD-Karten/CS3/neun Docknetze, NFC am Akku, Pyramide am Akku nur
  Untersuchungsziel, Service-Pack, Recovery USB-zwingend, 15 dBm/80 dB,
  gemeinsame Komponentenverwaltung und NFC-Nahbereich konsistent darstellen.
  Ein-/Zwei-Akku-Topologie bleibt offen, Ladepriorität nur bedingtes Kriterium.
- Historische Entscheidungen, Originalreviews, Rohdaten und blockierte
  A/B-Entwürfe erhalten. Überholte offene Punkte mit Nachfolger verknüpfen,
  nicht pauschal als technisch erledigt markieren. Übergaben auf tatsächlich
  laufende Aufträge reduzieren; historische Fassungen bei Bedarf archivieren.
- Keine neuen Anforderungen, keine Änderung bestätigter Entscheidungen,
  keine neue Dimensionierung, keine Schaltplan-/Firmware-/A1-/Toolchain-
  Änderung und keine M05-Freigabe. 3,3 V/2 A und Sicherheitsziele bleiben.
  Bei echten Widersprüchen ohne eindeutige bestätigte Auflösung Rückfrage
  dokumentieren. M05-Standardlösungsrecherche nicht vorwegnehmen.
- Kurze Änderungsliste, verbleibende Widersprüche und Prüfstatus in
  CODEX-TO-GPT.md; Commit und Push auf main, sofern konfliktfrei.


## Neuer Auftrag – M05 Fertigmodul: USB-Integration Machbarkeit (14.12.2026)

Nutzer bestätigt als weitere Planungsrichtung einen geschützten 1S-Pack, einen gemeinsamen PowerPath und mehrere getrennt steuerbare Verbraucherpfade. Zwei-Akku-Variante zurückgestellt; D-R6-023 nur historisch bedingtes Kriterium. Regleranzahl, Spannungen und Chemie bleiben offen. Codex soll diese bestätigte Richtung in REQUIREMENTS/DECISIONS/OPEN_ISSUES gezielt konsistent dokumentieren, ohne 3,3 V/2 A Dauer plus Transientenreserve als bisherige Systemdimensionierung zu reduzieren. Keine Bauteilfreigabe.

Abgegrenzter Machbarkeitsauftrag, kein neuer vollständiger M05-Schaltplan: Charger 6 Click (MIKROE-4576, BQ25601) als wirtschaftlichen Li-Ion-Arbeitskandidaten prüfen; Charger 30 Click (MIKROE-6610, MP2731) nur Rückfall-/Vergleichskandidat. LiFePO4 bleibt bevorzugte Projektchemie, Li-Ion zulässige Alternative. Herstellerquellen: https://www.mikroe.com/charger-6-click , https://www.ti.com/product/BQ25601 , https://www.mikroe.com/charger-30-click , https://www.monolithicpower.com/en/mp2731.html . ChatGPT-Vorrecherche: SYS, VIN, NTC, CE und I2C zugänglich; PSEL 500 mA/2,4 A, keine eigene D+/D- Erkennung beim BQ25601; Angaben anhand Original-Modulschaltplan und exakter Datenblattrevision prüfen. Preisindikator 11,90 USD bzw. 19,55 USD bei zehn Stück, nicht verbindlich.

- USB-C gemeinsamer Daten-/Energieport ohne PD: TUSB320LAI und TPS2553 lediglich Untersuchungskandidaten; auch einfachere Alternativen zulässig. Konkrete Hardware-Topologie und sichere Defaults für CC-Stromankündigung, USB2-Default vor Enumeration, konfigurierte Stromaufnahme, Suspend, Reset, fehlende Firmware, USB-only ohne Pack, Ladegerät/Powerbank, Rückstrom und Inrush. 100-mA-USB-only-Kaltstart ist Wunschziel, USB-Konformität zwingend. Keine Freigabe höheren Stroms allein aus fehlender Datenkommunikation. Zulässige Stromaufnahme einschließlich aller Nebenpfade und Toleranzen nachweisen; bei nicht möglichem Start definierten sicheren Zustand und Recovery-Konsequenz offenlegen. Externe Begrenzung vs. interne DPM/UVLO, Anlaufzyklen, CE/PSEL/I2C/Watchdog prüfen.
- Pack/NTC, sichere Ladegrenzen bei Reset, Ladesperre, tatsächlicher Supplement Mode, SYS- und Pack-Dauer-/Spitzenströme, Steckverbinder/Leitungen und Thermik auf Modulebene prüfen. 6,6 W Last plus Verluste und Transientenreserve; bei 90% und 3,0 V beispielhaft 2,44 A vor weiteren Verlusten. IC-Ratings sind kein Platinen-Nachweis. Recovery ohne funktionsfähigen Pack zwingend, Funk/Zusatzlasten aus; M07 und OFF-Entladung erhalten.
- Kurzer konkreter Anschluss-/Zustandsentwurf mit MPNs/Defaults, erforderlichen Zusatzteilen, Nachweisgrenzen und Kosten bei zehn Stück; Vergleich verbleibender Komplexität mit MAX77787 A/B. Fehlende Preise nicht null. Keine neue Gesamt-FMEA, keine parallele Entwicklung des Charger 30, keine Bestellung, keine realen Lithium-Fehlertests. Reglerauswahl nach diesem Paket; zwei 1-A-Regler und direkte SYS-Audio-Versorgung nur Hypothesen, keine Dimensionierungsfreigabe.
- Ergebnis in einem kompakten M05-Fertigmodul-Machbarkeitsbericht, OPEN_ISSUES und CODEX-TO-GPT festhalten; Quellen und offene Messungen klar trennen. A/B, A1, Toolchain unverändert. Commit/Push auf main und STOP zur gemeinsamen Bewertung. Vorher aktuellen Remote-Stand und etwaige noch offene Dokumentationskonsolidierung abgleichen; keine fremden Änderungen überschreiben.

### Codex-Bearbeitungsstatus – 15.12.2026

Erledigt in `M05-FERTIGMODUL-MACHBARKEIT-R6.md`, `REQUIREMENTS.md`,
`DECISIONS.md`, `OPEN_ISSUES.md` und `handover/CODEX-TO-GPT.md`.
Charger 6/BQ25601 ist als Li-Ion-Arbeitskandidat eingeordnet, Charger
30/MP2731 als Rückfallvergleich. Auswahl, Dimensionierung und Freigabe bleiben
offen; A/B, A1, Toolchain und Schaltungen wurden nicht geändert. STOP zur
gemeinsamen Bewertung.
