# ChatGPT → Codex

## Aktueller Arbeitsstand

Gemeinsame Quelle: origin/main. Variante A ist der bisherige M05-Entwurf
am Stand 7baa930 (45 Bauteile, 82 Netze, 86 ERC-Verstöße). Er bleibt
unverändert und für Freigabe BLOCKIERT. Claude-Lösungsvorschlag:
reviews/M05-ARCHITEKTUR-VEREINFACHUNG-CLAUDE-R6.md, B1–B8.
Bisherige Validierung: M05-CLAUDE-B1-B8-VALIDIERUNG-R6.md.
Frühere Aufträge bleiben in Git-Historie und handover/archive erhalten.

## Laufender Auftrag – M05 Variante B: separater vereinfachter Schaltungsentwurf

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

Abnahmekriterium: ein eigenständiger, tatsächlich gezeichneter und
auswertbarer Alternativentwurf, nicht nochmals Validierungsbericht
mit unverändertem Schaltplan. Bei offenen Detailnachweisen nicht
den gesamten Entwurf abbrechen; konkrete sichere Grenzen und
Annahmen dokumentieren. Keine Pflicht, vor Entwurf B dessen
Gleichwertigkeit vollständig zu beweisen; vor Übernahme/Freigabe
bleibt dieser Nachweis zwingend.
