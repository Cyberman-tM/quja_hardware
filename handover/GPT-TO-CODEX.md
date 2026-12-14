# ChatGPT → Codex

## Aktueller Arbeitsstand

Gemeinsame Quelle: origin/main. AP5 be05c7b ist ein unvollständiger
Arbeitsentwurf (87 ERC-Verstöße), keine Freigabe. Der unabhängige
Lösungsvorschlag von Claude steht in
reviews/M05-ARCHITEKTUR-VEREINFACHUNG-CLAUDE-R6.md (Originalbericht).
MAX77787HEWX+ bleibt vorläufige Arbeitsbasis D-R6-013, MAX77757 Rückfall.
Die Zustimmung zur Fortsetzung ist keine Genehmigung der Vereinfachungen
oder der Nutzerentscheidungen E1–E8. Insbesondere E2 OFF-Laden und E7
Suspend ohne Pack wurden noch nicht beantwortet.

## Laufender Auftrag – M05: gezielte Validierung und Umsetzung der Claude-Blöcke B1–B8

Vor Beginn origin/main tatsächlich abgleichen, AGENTS.md, REQUIREMENTS.md,
OPEN_ISSUES.md und relevante aktive M05-Unterlagen lesen. Grundlage ist
der konkrete neue Claude-Bericht, nicht eine weitere allgemeine
Architekturrecherche oder Wiederholung der AP2–AP5-Aufträge. Originalbericht
unverändert erhalten. Ziel: die belegbaren, anforderungsgerechten Teile
der vorgeschlagenen Vereinfachung als konkrete Schaltung realisieren;
kritische oder noch nicht entscheidbare Änderungen getrennt halten.

### 1. Kurze technische Validierung vor Umsetzung

- MAX77787 Rev 1 und EVK: CHGENB=HIGH / Q_BAT aus bei CHGIN,
  Kombination CHGENB=1/STBY=1 invalid, STBY-Strom (typisch vs garantiert),
  THM unter V_CHGR_EN, INLIM/VSET/IFAST, interne Schutzfunktionen und
  exakte H-Variante verifizieren. CHGENB als dauerhafte Ladesperre kann
  Supplement verhindern; keine Übernahme ohne Zustandsprüfung. M1/M2
  als prioritäre physische Nachweise erhalten, M3 für CC mit offenen DP/DN.
- Keine Entfernung U1/U3/U6/U7/U8 ohne dokumentierten
  Gleichwertigkeitsnachweis für ihre tatsächlich erforderlichen
  Schutz-/Funktionsziele. Integrierte 500-mA-Grenze beweist nicht
  zulässigen USB-Strom vor Enumeration; 100-mA-Kaltstart Wunschziel,
  tatsächliche USB-Konformität zwingend. Einschaltstrom, Reset/Brownout,
  VBUS_DET/CC-ADC bei abgeschalteter MCU, Rückspeisung, Suspend mit/ohne
  Pack, CHGENB/STBY-Reihenfolge und tatsächlich erlaubten Strom prüfen.
  Keine Freigabe älterer DCP/A-Netzteile nur durch Zeitablauf oder
  fehlende SOF/Enumeration. BC1.2/andere belastbare Erkennung oder
  sichere Alternative; bei Funktionsverlust konkrete Nutzerfrage.
- B3–B5: Back-to-back-P-FET-Ansatz und Gate-Kette auf tatsächliche
  Packpolarität, Packwechsel unter USB, fehlende/negative Versorgung,
  Body-Dioden, Rückspeisung, SOA, VGS, Gate-Abschaltzeit und Fehlerfälle
  prüfen. VBUS-Bypass Q5 darf weder OFF/RECOVERY noch UV-Schutz
  unkontrolliert überbrücken; Wiederladung eines UV-abgeschalteten Packs
  vom Entladen/Supplement trennen. 5-A-Sicherung ist kein Nachweis
  für Schutz des 2-A-JST-PH-Pfades. Pack-/PCM-/Kabel-/Steckergrenzen
  anhand Lastbudget, IFAST-Fehlerfall und Quellenverlust festlegen,
  fehlende Packdaten als konkrete Grenzen/Herstellerfragen ausweisen.
  Keine Auswahl des Steckers oder Ladeendstroms ohne Nachweis.
- B4: zweiter NTC und TLV7032, THM-Kill, Bias 9,09 kOhm und Fenster
  mit garantierten Toleranzen inkl. Offset, Ausgangs-/Versorgungszustand
  und NTC-Daten prüfen. Offener NTC-B, fehlender Träger, Kurzschluss,
  thermischer Kontaktverlust und Versorgungsausfall dürfen nicht
  zur Ladefreigabe führen. Mechanischer Sitz nicht allein durch
  Widerstand bewiesen. Bestehende verriegelnde Hardware-Ladesperre
  nicht ohne Gleichwertigkeitsnachweis entfernen. MCU darf zusätzlich
  sperren, keine alleinige Sicherheitsfunktion.
- B5: Claude nennt ~160 µA NTC-B-Teilerstrom in PACK_SW, aber 1–5 µA
  nach UVLO trotz Schalter ON. Vollständigen Ruhestrom nach UVLO/OFF
  berechnen; falls nötig Teiler/Komparator abschalten, ohne Latch-
  Zustand oder sichere Wiederfreigabe zu verlieren. TPS3840/74LVC1G74
  tatsächliche Bestellnummern/Pinouts, PRE/CLR gleichzeitig low,
  Power-up, RC-Toleranzen, Packverpolung und Restladung prüfen.
- B6: reale DPDT-Kontaktmatrix mit kontaktlosem OFF, getrennte ON/
  RECOVERY-Zustände, Akkuisolation, PG-Sinkfähigkeit, CHIP_PU-
  Mindestreset, GPIO0-Strap und schnelles OFF→RECOVERY, Versorgung
  bei RECOVERY ohne Pack. PG/RC nicht ungeprüft als Resetnachweis.
- B7/B8: TPS63802 2 A plus Reserve unverändert; tatsächlichen
  SYS-Bereich, Induktor/effektive C/Thermik und bisheriges >=6-A-
  Arbeitskriterium prüfen. Vier Messstellen gemäß REQUIREMENTS,
  Claude-Kanalzuordnung (INA3221 USB/BAT/SYS, INA219 3V3) als
  Arbeitsvorschlag. Shuntwerte, Kelvin, I2C-Adressen, Gleichtakt,
  kleine Ströme, OFF-/Suspend-/Back-Power und Pinouts verifizieren.
  INA219 hat keinen ALERT-Ausgang; keine erfundenen Signale.
- E1 wirtschaftliche Prüfung: konkrete Beschaffbarkeit/Preis des
  MAX77787HEWX+ (nicht J-Variante), WLP-Fan-out/Fertigungsregeln
  und Zusatzkosten bei zehn Stück anhand verfügbarer Anbieterangaben.
  Claudes zwingende 4-Lagen-/Via-in-Pad-/Röntgen-Aussage nicht
  ungeprüft übernehmen. MAX77757-QFN als Kostenvergleich, aber
  funktionale Unterschiede (STBY/CHGENB/THM) berücksichtigen.
  Kein Angebot vortäuschen, keine Bestellung/Anfrage absenden.
  Bei konkretem Ausschlussgrund STOP mit Entscheidungsvorlage.

### 2. Konkrete Umsetzung in kleinen Schritten

Zuerst B2/B7/B8 und belegbare B6-Teile (Pin-/Symbolkorrekturen,
Referenzpassive, Messung, Schalter/Reset), danach die validierten
Teile B1/B3/B4/B5. Keine unsicheren Schutzpfade überbrücken.
Bei offenen Sicherheitsfragen die jeweilige bisherige Schutzfunktion
als klar gekennzeichnete TBD-Grenze behalten; nur nachvollziehbar
gleichwertige Integrationen realisieren. Keine neue Gesamtarchitektur.

E2 OFF-Laden und E7 Suspend ohne Pack als offene Produktoptionen
beibehalten; keine der Optionen stillschweigend festlegen. E3/E4/E8
durch Packdaten/technische Grenzwerte eingrenzen, E5 Trägererkennung
weiter untersuchen, E6 keine unsichere Heuristik. Keine Entscheidung
über Anforderungsreduktion. Bei notwendiger Nutzerentscheidung
betroffene Teilfunktion separat blockieren, unabhängige Teile
weiter bearbeiten, sofern sicher möglich.

Bestehende KiCad-Datei/NETLIST.md tatsächlich konsistent ändern.
KiCad 10.0.8 via C:\Program Files\KiCad\10.0\bin\kicad-cli.exe,
bei Bedarf Berechtigungen wie AP5. Die 87 ERC-Verstöße insbesondere
unconnected_wire_endpoint, endpoint_off_grid, Symbolabweichungen
und nicht versorgte Pins ursächlich prüfen/korrigieren. Keine
Unterdrückung oder pauschale No-Connect-Marker. XML/PDF/ERC neu
erzeugen, Pin-Netz-Abgleich und Zahlen mit tatsächlichen Artefakten.
A1/pcb-toolchain unverändert. Keine Layoutentwicklung.

### 3. Ergebnis und Abschluss

- Kurzer Status je B1–B8: belegte Schaltung und Umsetzung,
  abweichender Lösungsweg mit Begründung oder konkret blockiert
  (fehlende Herstellerdaten, Nutzerentscheidung, physischer Test).
  Keine reine Wiederholung des Claude-Berichts; Original unverändert.
- M1–M15 in vorhandenen Prüfplan integrieren, insbesondere M1/M2/M3
  vor Freigabe der abhängigen Vereinfachungen. Keine Messung behaupten.
- Eine aktualisierte M05-BOM mit vollständigen bekannten Komponenten,
  Preisquellen/Schätzungen getrennt. Claudes 17–44 EUR ohne Pack ist
  Schätzung, kein Angebot; Vollpreis und 50%* Packziel getrennt.
  AP5-Teilpreis aus Mengen/Einzelpreisen korrigieren (ca. $2,46).
- OPEN_ISSUES, Reviewstatus, aktive Entwurfsdokumente, CODEX-TO-GPT
  aktualisieren. REQUIREMENTS/DECISIONS unverändert. Keine Freigabe,
  Bestellung, EVK-Beschaffung, Firmware, Simulation oder reale
  Lithium-Fehlertests. Status BLOCKIERT. Commit/Push und STOP.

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
