# ChatGPT → Codex

## Aktueller Arbeitsstand

Gemeinsame Quelle: `origin/main`. Historische Übergaben bis 13.12.2026
liegen unverändert unter `handover/archive/2026-12-13/`. Die administrative
Repository-Konsolidierung ist abgeschlossen. Neue Pflegevorgaben in AGENTS.md
beachten.

## Laufender Auftrag – M05: MAX77787-Umstellung und AP3 Akkupfad/Ladesicherheit

Product Owner hat die Fortsetzung nach der Konsolidierung bestätigt.
Auf Grundlage des AP2a-Vergleichs (6f1e66b,
M05-USB-INTEGRATIONSVERGLEICH-R6.md) wird MAX77787HEWX+ als bevorzugte
Entwicklungsbasis untersucht und im bestehenden M05-Entwurf verwendet;
MAX77757HEFG360+ bleibt Rückfalloption. Dies ist keine finale Bauteil-,
Chemie-, Sicherheits- oder Fertigungsfreigabe. Anforderungen unverändert.
Keine weitere allgemeine Ladecontroller-/Akku-Marktrecherche.

Vor Arbeitsbeginn origin/main tatsächlich abgleichen (bei Sandboxproblemen
Berechtigungen anfordern; bei fehlendem Abgleich STOP). REQUIREMENTS.md,
OPEN_ISSUES.md, AGENTS.md und nur relevante aktive M05-Unterlagen lesen.

### 1. Umstellung des bestehenden Entwurfs

- MAX77787HEWX+ anhand exakter Bestellvariante und Herstellerreferenz
  (Pin-/Ballmapping, H-Variante, VSET-Konfiguration 3,60 V samt Toleranzen,
  Referenzpassive, Betriebsgrenzen, Ladetimer) verifizieren. Kein einfaches
  Umbenennen des MAX77757-Symbols. Bestehenden M05-KiCad-Entwurf, textuelle
  Netzliste, Teil-BOM und Entwurfsbericht konsistent umarbeiten; alte
  MAX77757-Unterlagen als nachvollziehbare Referenz erhalten.
- Integrierte CC-Erkennung als alleiniger Rd-Eigentümer, STBY und CHGENB
  nutzen. INLIM nur gemäß dokumentiertem Geltungsbereich/Startverhalten.
  USB-Datenpfad, DP/DN, BC1.2, AICL, UVLO, VBUS_DET, Inrush, Rückspeisung,
  Suspend/Resume, Default/Enumeration und Power-only-Kompatibilität aus
  AP2/AP2a weiterführen. Externe Strombegrenzung und MUX nur soweit nötig;
  bei fehlendem Nachweis als explizite TBD-Schnittstelle erhalten, nicht
  ungeprüft streichen oder umgehen. 100-mA-USB-only-Kaltstart Wunschziel,
  tatsächliche USB-Konformität zwingend. Insbesondere sicherer Reset ohne
  MCU und CHGIN-STBY-Eigenstrom berücksichtigen. Keine neue AP2-Iterationsserie.
- TPS63802DLAR und INA3221 als bisherige Arbeitskandidaten beibehalten;
  zentrale 3,3 V/2 A plus Transientenreserve unverändert. AP4/AP5 nicht
  vorziehen; Schnittstellen für echte Akkuisolation in Recovery sowie
  UVLO/Wiederanlaufsperre und Hardwarewarnung erhalten.

### 2. AP3 – Akkupfad und Ladesicherheit

Relevante Claude-Befunde K1–K3, F5/F6/F9, A3/A6–A8, N2, V4 auf den
neuen Controller beziehen; Originalreview bleibt unverändert. Kein
automatisches Übertragen MAX77757-spezifischer Schwellen/Timer.
- EREMIT 32700 6000 mAh geschützter 1S-LiFePO4-Referenzpack bleibt
  Untersuchungskandidat. Tatsächliche Pack-Ladespannung, Temperatur-,
  Lade-/Entladestrom- und PCM-Grenzen, Kabel/Stecker prüfen. 2-A-JST-PH
  nicht pauschal als geeignet/ungeeignet erklären. Widersprüche aus
  bisherigen Herstellerangaben transparent halten; bei fehlenden Angaben
  parametrische Grenzen und konkrete Herstellerfragen statt Erfindungen.
  Lastbudget aus POWER-BUDGET-R6 verwenden: Akku-only-Grundbetrieb,
  Audio/RF-Transienten, Supplement bei zulässigen USB-Stufen und USB-Verlust
  getrennt; zentrale 2 A nicht automatisch als dauernde Akku-only-Last
  unterstellen. Hardwareseitige Begrenzung/Abschaltung für Pack und Stecker,
  Verlustleistung/Spannungsabfall und Fehlerenergie einschließlich PCM
  berücksichtigen.
- Konkreter bidirektionaler Verpol-/Fehlsteckschutz und Absicherung
  (auch bei aktivem Ladecontroller, falscher Polarität und fehlendem Pack),
  sichere Zustände beider Stromrichtungen, Bauteilwerte und Grenzrechnung.
  Ein einzelner klassischer P-FET oder eine 5-A-Sicherung aus dem Review
  ist keine ungeprüfte Lösung. Mechanisch kodierter Steckverbinder/
  akkuspezifischer austauschbarer Träger und elektrische Kompatibilität.
- Hardware-Ladefreigabe über CHGENB/THM gemäß Datenblatt; CHGENB-Default
  und interne Pulls explizit berücksichtigen. Laden nur bei gültigen
  Hardwarebedingungen, MCU darf zusätzlich sperren, kein Firmware-only-
  Sicherheitsmechanismus. Verriegelnde Fehlerabschaltung nicht ohne
  nachgewiesene Gleichwertigkeit streichen. NTC(s) im austauschbaren Träger
  mit zuverlässigem thermischem Kontakt, Sensor offen/kurz, schlechte
  Montage/Kontaktverlust, Kalt/Heiß, Reset, Versorgungsverlust und
  Wiederfreigabebedingungen behandeln. Zwei bedrahtete 10-kOhm-NTCs
  als bestehendes offenes Konzept berücksichtigen; externe Komparatoren
  nur soweit erforderlich. Schwellen mit Toleranzen und tatsächlichem
  Packfenster berechnen; mechanisch/thermisch zu qualifizierende Bedingungen
  ausdrücklich als Messaufgabe. Kein erfundener Nachweis für thermischen Sitz.
- IFAST/entsprechende MAX77787-Ladestromeinstellung, Precharge, CV,
  Terminierung, Ladezeit/Sicherheitstimer und zulässiger Wiederanlauf
  dokumentieren. Teilladung an schwacher USB-Quelle als Option ausweisen,
  keine absichtliche Timerumgehung. Kein endgültig freigegebener Packstrom
  ohne Packdaten. OFF-Laden/Recovery-Schnittstellen dokumentieren,
  vollständige ON-OFF-RECOVERY-Schaltung bleibt AP4.
- Konkrete reviewfähige Beschaltung der belegbaren Teile in KiCad und
  NETLIST.md, echte Symbole/Netze, unbekannte Blöcke klar als TBD und
  BLOCKIERT markieren. ERC, XML-Netzlistenexport, Pin-Netz-Abgleich und
  PDF aktualisieren; keine Warnungsunterdrückung. KiCad 10.0.8 via
  absolutem Pfad C:\Program Files\KiCad\10.0\bin\kicad-cli.exe;
  Berechtigungen bei Bedarf wie zuvor. A1/pcb-toolchain nicht verändern.

### 3. Nachweise, Kosten und Abschluss

- Ein gemeinsamer kompakter M05-Prüfplan für verbleibende physische
  Nachweise, besonders USB-Default/Suspend/AICL/UVLO, Quellenwechsel,
  NTC-/Ladesperre, Packschutz und WLCSP-Bestückbarkeit. Dokumentarisch
  lösbare Punkte jetzt bearbeiten; physische Messungen nicht vortäuschen
  oder als Voraussetzung für jeden weiteren Entwurf verlangen. Bei
  konkret nachgewiesenem grundlegenden Ausschlussgrund STOP mit
  Entscheidungsfrage statt blind weiterzubauen.
- Teil-BOM mit vollständigen bekannten Komponenten, Preisquellen und
  Bandbreiten bei 10 Stück (MAX77787HEWX+ Verfügbarkeit/Bestückbarkeit
  besonders prüfen, bei fehlendem Preis als offen führen), Passiven,
  Schutz, Steckern, PCB-/Bestückungsanteilen, Steuern/Versand soweit
  zuordenbar. 50% Packpreis mit Sternchen für 75-EUR-Ziel, Vollpreis in
  tatsächlichen Kosten getrennt. Keine fehlenden Positionen als null,
  keine Neukalkulation anderer Module.
- Reviewstatus, OPEN_ISSUES, betroffene aktive M05-Dokumente und
  CODEX-TO-GPT gezielt aktualisieren. Bevorzugte Entwicklungsbasis mit
  Begründung und vorläufigem Status in DECISIONS.md dokumentieren,
  REQUIREMENTS unverändert; keine Reviewbefunde als endgültig genehmigt
  markieren. Alte Unterlagen nur nach Abhängigkeitsprüfung gemäß AGENTS
  kennzeichnen/archivieren, aktive Übergaben kompakt halten.
- Status BLOCKIERT für Freigabe. Keine Bestellung/EV-Kit-Beschaffung,
  reale Lithium-Fehlertests, Simulation, Firmware, PCB-Layout oder
  Fertigungsfreigabe. AP4/AP5 nicht bearbeiten. Commit/Push und STOP
  zur gemeinsamen Prüfung.
