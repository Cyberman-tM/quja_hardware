# Codex → ChatGPT

## M05 Fertigmodul – USB-Integration Machbarkeit – 15.12.2026

Der neueste Auftrag wurde auf `origin/main` Stand `448e617` bearbeitet.
Ergebnisbericht: `M05-FERTIGMODUL-MACHBARKEIT-R6.md`.

- Charger 6 Click / BQ25601 ist der bevorzugte neue Li-Ion-
  Machbarkeitskandidat. Herstellerdaten belegen 1S-Li-Ion/Li-Polymer,
  I²C, 3-A-Ladung, NVDC-PowerPath, Supplement, Instant-on, TS, CE, QON,
  IINDPM und Schutzfunktionen. Der Click-Schaltplan zeigt USB-C-Rd,
  PSEL 500 mA/2,4 A, CE/QON/INT/I²C/TS und VBUS/VBAT/VSYS.
- Der BQ25601 ist nicht als vollständige USB-C-Integration nachgewiesen:
  MikroE beschreibt generische USB-Autoerkennung, TI weist für die exakte
  BQ25601-Variante D+/D−-Erkennung mit „No“ aus; Default/Suspend, 100-mA-Ziel,
  sichere Zustände ohne Firmware, Inrush, Rückstrom und Back-Power bleiben
  offene Systemnachweise. 3,3 V/2 A, Packschutz, Recovery, OFF-Entladung
  und M07 liegen außerhalb des Click-Moduls.
- Charger 30 Click / MP2731 ist nur Rückfall-/Vergleichskandidat. MPS nennt
  1S, 4,5 A, NVDC, I²C/Standalone, D+/D−-Erkennung, NTC/Sicherheit und
  Li-Ion/LiFePO₄/Li-Polymer; keine parallele Entwicklung.
- `REQUIREMENTS.md` enthält die bestätigte Fertigmodul-
  Machbarkeitsrichtung ohne Auswahl-/Chemie-/Architekturfreigabe.
  `DECISIONS.md` führt D-R6-026, `OPEN_ISSUES.md` Punkt 67.
- Keine Schaltung, Firmware, A1, Toolchain oder bestehende A/B-Variante
  geändert; keine Bestellung, Simulation oder Lithium-Fehltests.

Verbleibend: gemeinsame Bewertung des Kandidaten, USB-C-/NTC-/Pack-/Thermik-
Nachweise, 3,3-V-Wandlerauslegung, Recovery/OFF und belastbare Zehnerkosten.

## Dokumentationsabgleich R6 und Cyberdeck-Erkenntnisse – 14.12.2026

`origin/main` wurde vor Beginn per Fast-forward auf `488514f` abgeglichen.
Die aktiven R6-Übersichten wurden gezielt konsolidiert, ohne
`REQUIREMENTS.md`, `DECISIONS.md`, Schaltungsentwürfe, Firmware, A1 oder
`pcb-toolchain` zu ändern:

- Drei microSD-Steckplätze mit `CS3` und neun Docknetzen sind jetzt in
  Architektur, GPIO, Leistungsbudget, BOM und Prüfplan einheitlich; ältere
  Zwei-/Vier-Karten-Aussagen sind als überholt/historisch abgegrenzt.
- Gemeinsamer USB-C-Anschluss, interner Service-Akku, USB-zwingende Recovery
  ohne Pflicht zur Akku-Isolation, Akku-WLAN/NFC und Pyramidenbetrieb als
  Untersuchungsziel sind in den aktiven Übersichten synchronisiert.
- Recovery-, WLAN- und Akku-only-Prüfziele sowie die 15-dBm-Grenze sind im
  Prüfplan und Leistungsbudget aktualisiert; 3,3 V/2 A und Sicherheitsziele
  bleiben unverändert.
- Die alte NFC-Magnetreferenz wurde auf das magnetlose Dock korrigiert.
- `handover/GPT-TO-CODEX.md` führt den Dokumentationsabgleich jetzt als
  aktiven Auftrag; abgeschlossene M05-Entwürfe sind dort nur historischer
  Kontext. Cyberdeck-Erkenntnisse bleiben gemäß OPEN_ISSUES 66 spätere
  Arbeitspakete, Displays und ESP-NOW außerhalb des aktuellen Scopes.

Offen bleiben insbesondere Akku-/PowerPath-Nachweise, Pyramidenbetrieb am
Akku, reale Drei-Karten-Lastprofile, Recovery-/USB-Tests und die Ein-/Zwei-
Akku-Topologie. Keine technische Weiterentwicklung oder Freigabe wurde
vorgenommen.

## Aktueller Stand

- Gemeinsamer Branch: `main`; Arbeitsbaum nach Abschlussprüfung sauber.
- `REQUIREMENTS.md` und bestätigte Inhalte von `DECISIONS.md` wurden nicht
  inhaltlich geändert.
- Vollständige frühere Übergaben liegen unverändert unter
  `handover/archive/2026-12-13/`.

## Repository-Konsolidierung – Ergebnis 13.12.2026

- `HISTORY.md` ergänzt die kompakte Chronologie wesentlicher R6-Wechsel;
  `DECISIONS.md` bleibt maßgeblich.
- `README.md` verweist jetzt auf aktive Einstiege, Chronik und Übergaben.
- Die beiden Übergaben wurden auf laufende Aufträge reduziert; die vollständigen
  historischen Texte sind unter `handover/archive/2026-12-13/` gesichert.
- Die durch D-R6-012 überholten Berichte
  `M05-LEISTUNGSADDITION-SIMULATION-R6.md` und
  `M05-M07-ENERGIE-RECHERCHE-R6.md` liegen unverändert unter
  `reviews/archive/R6-superseded/`. Aktive Dokumentverweise wurden angepasst.
- `AGENTS.md` enthält nun dauerhafte Regeln für konservative Archivierung,
  aktive Indizes/Übergaben und Entscheidungspflege.
- Der vorherige Wiederherstellungspunkt ist Commit
  `6f1e66b5dfe70406c70fc85bb8fdd9526874a156`.

## Prüfung und verbleibende Punkte

- `REQUIREMENTS.md` wurde nicht geändert; die Änderungen an `DECISIONS.md` sind
  ausschließlich Pfadkorrekturen.
- Aktive M05-AP2a-Unterlagen, Schaltplan-/Netzlisten, Rohdaten, Skripte,
  Reviews und A1-/PCB-Toolchain-Pfade blieben erhalten.
- `git fetch` war in der Sandbox wegen fehlender Schreibrechte für
  `.git/FETCH_HEAD` nicht möglich; `origin/main` und `HEAD` waren dennoch vor
  Beginn identisch (`6f1e66b...`). Commit und Push erfolgen nach der Prüfung
  mit Repository-Berechtigung.
- Offene technische Fragen bleiben unverändert in `OPEN_ISSUES.md`, besonders
  die blockierte AP2a-Auswahl und die Voraussetzungen für einen EV-Kit-Test.

## M05 AP3 – MAX77787-Umstellung und Akkupfad/Ladesicherheit, 13.12.2026

- `MAX77787HEWX+` ist als vorläufige Arbeitsbasis dokumentiert; `D-R6-013`
  hält ausdrücklich fest, dass dies keine Bauteil-, Chemie-, Sicherheits- oder
  Fertigungsfreigabe ist. Die H-/3,60-V-Variante bleibt LiFePO₄-spezifisch.
- `M05-MAX77787-AP3-LADESICHERHEIT-R6.md` ergänzt Ballgruppen, VSET/IFAST/
  INLIM, zwei-NTC-Konzept, back-to-back-FET-Schutz als TBD-Arbeitskonzept,
  CHGENB-Fail-safe-Grundzustand, Zustandsmatrix, Prüfplan und Kostenlücken.
- `m05-akku-powerpath-entwurf/NETLIST.md` und das KiCad-Arbeitssymbol führen
  MAX77787 sowie sichtbare `CHGENB`, `STBY`, `INLIM` und `VSET`-Schnittstellen.
  Der WLP-Fan-out ist ein gruppiertes Review-Symbol, kein Footprint- oder
  Produktionsnachweis. Netzliste, PDF und ERC wurden neu erzeugt.
- ERC: 0 Fehler; 39 nicht unterdrückte Verstöße (35 Ein-Pin-Labelwarnungen,
  3 bestehende Symbolabweichungen, 1 neue MAX77787-Symbolprüfung). Die neue
  Symbolprüfung bleibt als offener technischer Befund dokumentiert.
- `OPEN_ISSUES.md` Punkt 46 und der übergeordnete Entwurfsbericht wurden
  aktualisiert. REQUIREMENTS und A1-/PCB-Toolchain bleiben unverändert.
- Verbleibend: EVK-/Referenznachweis, Symbol-/WLP-Prüfung, CHGENB-/THM-
  Fenster/Latch, Pack-/PCM-/Kabelgrenzen, Verpolungs-/Rückstromschutz,
  IFAST/VSET/INLIM-Toleranzen, STBY/OFF/RECOVERY, USB-Default/Suspend und
  reale Messungen. Keine Bestellung, Lithium-Fehlbestückung, Simulation,
  PCB- oder Fertigungsfreigabe.

## M05 AP4 – Systemversorgung, UVLO und ON–OFF–RECOVERY – 14.12.2026

- `M05-SYSTEMVERSORGUNG-RECOVERY-R6.md` ergänzt eine dimensionierte,
  ausdrücklich blockierte Arbeitsvariante für SYS-UVLO, TPS63802-EN,
  Hardware-Latch und DPDT ON–OFF–ON/RECOVERY.
- Arbeitskandidaten: `TPS3840DL26DBVR` als SYS-UVLO und
  `SN74LVC1G74DCUR` als asynchroner Set/Clear-Latch; U4 bleibt
  `TPS63802DLAR` mit 511 kOhm/91 kOhm, 0,47-µH-Induktivität und konkreten
  Murata-Kondensator-Kandidaten.
- AP3-Q2-Back-to-back-FET, MAX77787-SYS-/Supplement-Grenzen, M01-CHIP_PU/
  Straps, OFF-Laden sowie M07-/SD-Signale bleiben offene Gegenstellen.
- `OPEN_ISSUES.md` Punkt 47 ergänzt; REQUIREMENTS.md und DECISIONS.md wurden
  nicht inhaltlich geändert. Kein PCB, keine Simulation, keine Firmware,
  keine Lithium-Fehltests und keine Freigabe.

## M05 AP5 – Integration, Vervollständigung und Kosten – 14.12.2026

- Neuer konsolidierter Bericht: `M05-INTEGRATION-KOSTEN-R6.md`.
- Tatsächlicher KiCad-Arbeitsstand ergänzt U9 `TPS3840DL26DBVR`, U10
  `SN74LVC1G74DCUR`, SW1 `SK-23D07`, R8/R9/C13 und U11 `INA219BIDR`.
- KiCad 10.0.8 erzeugte neue PDF/Netzliste/ERC-Artefakte: 45 Bauteile,
  82 Netze, 330 Pins, 86 nicht unterdrückte ERC-Verstöße. Die offenen
  Verstöße sind kategorisiert und nicht durch `no_connect` beruhigt.
- Vier getrennte Messstellen sind als USB, SYS, 3V3-Last und Batteriepfad
  dokumentiert; U11 ist kein Sicherheitsabschalter. AP3-Restschaltungen,
  Packisolation, MPN-/Herstellerprüfung und physische Messungen bleiben offen.
- `BOM-KOSTEN-R6.md` führt eine nicht vollständige AP5-Teiluntergrenze von
  ca. $2,46 aus vier belegten Preisindikatoren; fehlende Kosten bleiben offen.
- Status bleibt BLOCKIERT; keine REQUIREMENTS-/DECISIONS-Änderung, kein PCB,
  keine Bestellung, keine Simulation, Firmware oder Lithium-Fehltests.

## M05 – Claude-Blöcke B1–B8 – 14.12.2026

- Validierungsbericht: `M05-CLAUDE-B1-B8-VALIDIERUNG-R6.md`; der Claude-
  Originalbericht bleibt unverändert.
- B2/B7/B8 und belegbare B5/B6-Teile umgesetzt: MAX77787-Arbeitsdefaults,
  L2-6,6-A-Kandidat, U9/U10/SW1 sowie U5 USB/BAT/SYS und U11 INA219BIDR für
  3V3-Last. L1 XFL4015-471ME mit 5,4-A-Isat unterschreitet das bisherige
  6-A-Kriterium und bleibt ausdrücklich offen.
- B1, B3, B4 und Pack-Domäne B5 nicht unzulässig vereinfacht; U1/U3/U6/U7/U8
  und der Q2-/NTC-/Packschutz bleiben bis Gleichwertigkeitsnachweis sichtbar.
- Prüfplan um M1–M15 ergänzt; ERC nach KiCad 10.0.8: 45 Bauteile, 82 Netze,
  330 Pins, 86 nicht unterdrückte Verstöße. Keine Messung/Freigabe behauptet.
- `OPEN_ISSUES.md` Punkt 49 ergänzt; REQUIREMENTS.md und DECISIONS.md
  unverändert. Keine Bestellung, Simulation, Firmware, Lithium-Fehltests,
  PCB- oder Fertigungsfreigabe.

## M05 Variante B – separater vereinfachter Schaltungsentwurf – 14.12.2026

- Eigenständiger KiCad-Gegenentwurf unter `m05-vereinfachter-entwurf/` mit
  lokaler Bibliothek, `NETLIST.md`, `BOM.md`, XML/CSV, PDF, SVG und ERC-JSON.
- MAX77787-CC/PowerPath und direkter DP/DN-Pfad sind als B-Hypothese
  gezeichnet; U1/U3/U7/U8 sind im B-Schema als DNP-Integrationsmarker
  gekennzeichnet. Packschutz, NTC/THM, UVLO/Latch, Recovery, TPS63802 und
  vier Messstellen bleiben erhalten.
- Vergleich: `M05-VARIANTENVERGLEICH-R6.md`. B ist ein auswertbarer
  Gegenentwurf, nicht freigegeben; 86 ERC-Verstöße und M1–M15 bleiben offen.
- `OPEN_ISSUES.md` Punkt 50 ergänzt; `handover/GPT-TO-CODEX.md` aktualisiert.
  REQUIREMENTS.md und DECISIONS.md unverändert. A1/pcb-toolchain und
  Variante A unverändert; keine Bestellung, Simulation, Firmware, reale
  Lithium-Fehltests, Layout- oder Fertigungsfreigabe.
