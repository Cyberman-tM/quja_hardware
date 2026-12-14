# ChatGPT → Codex

## Aktueller Arbeitsstand

Gemeinsame Quelle: origin/main. AP3-Auftrag und Ergebnis sind im Git-Stand
8c74443 bzw. dessen Historie und M05-MAX77787-AP3-LADESICHERHEIT-R6.md
erhalten. Historische Übergaben bis 13.12.2026 unter
handover/archive/2026-12-13/. AP2/AP3 sind Entwurfsstände, keine Freigaben.
MAX77787HEWX+ bleibt bevorzugte Arbeitsbasis (D-R6-013), MAX77757
Rückfalloption. Offene Sicherheits- und USB-Nachweise bleiben bestehen.

## Laufender Auftrag – M05 AP4: Systemversorgung, UVLO und ON–OFF–RECOVERY

Product Owner hat die Fortsetzung mit AP4 bestätigt. Vor Beginn origin/main
tatsächlich abgleichen (bei Berechtigungsproblem eskalieren, bei fehlendem
Abgleich STOP). AGENTS.md, REQUIREMENTS.md, OPEN_ISSUES.md und nur relevante
M05-/M01-/M14-Unterlagen lesen. Grundlage: AP3 8c74443, bestehender
M05-KiCad-Entwurf, NETLIST.md, POWER-BUDGET-R6.md, SAFETY-TESTPLAN-R6.md
und Claude-Review K4, F4/F7, A2/A5, V3/V5, N1/N3. MAX77757-spezifische
Schwellen nicht ungeprüft auf MAX77787 übertragen.

### Ziel und Abnahmekriterien

Eine tatsächlich beschaltete, dimensionierte AP4-Arbeitsvariante im
vorhandenen KiCad-Schaltplan, nicht ein weiterer reiner Konzeptbericht.
Für jeden AP4-Funktionsblock konkrete MPNs, Pin-/Netzzuordnung, Bauteilwerte,
Grenzwertrechnung und definierte Grundzustände liefern, soweit belegbar.
Unbekannte Eingangsparameter mit konservativen Arbeitsannahmen/parametrischen
Grenzen kennzeichnen; Annahmen sind keine Freigaben. Nicht lösbare Teile
als einzelne BLOCKIERT/TBD-Gegenstellen mit konkretem Grund, fehlendem
Nachweis und nächstem Test ausweisen. Keine erfundene Beschaltung. Physische
Messungen sind spätere Freigabebedingungen, nicht Voraussetzung jeder
dokumentarisch möglichen Ausarbeitung.

### 1. Betriebliche Unterspannung, Anlauf, Wiederanlaufsperre

- Tatsächlichen SYS-Spannungsbereich und Power-up-/Supplement-/Akku-only-
  Zustände des MAX77787 aus Originaldatenblatt ableiten. Packspannung unter
  Last, PCM/Stecker/Schutz-/Shunt-Spannungsabfall und Temperatur berücksichtigen.
  Betriebsschwelle oberhalb der Pack-PCM-Abschaltung, keine periodischen
  Neustarts durch Spannungserholung. Start-/Abschaltgrenzen, Hysterese,
  Filterzeit und Toleranzen inklusive Leckströmen berechnen.
- Präzisen EN-Eingang des TPS63802 als bevorzugte UVLO-/Startoption prüfen
  (Claude V5). SYS allein ist nicht automatisch ein geeigneter Indikator
  für Pack-Unterspannung unter USB/Supplement; bei Bedarf packseitige
  Überwachung ergänzen. Konkrete Hardware-Latch-/Resetlogik mit
  Wiederfreigabebedingungen bei USB-Wiederkehr und OFF→ON, auch bei weiterhin
  erschöpftem oder inkompatiblem Pack. Kein FW-only-Schutz.
- Anlauf bei USB-only, Akku-only, leerem Pack mit USB, Hot-Plug, Reset,
  Lastsprung und schwacher Quelle. Verklemmung/Startpendeln verhindern.
  UVLO-Filter darf keine unzulässige Tiefentladung/Überlast verschleiern.

### 2. 3,3-V-Regler

- TPS63802DLAR als Arbeitsbasis beibehalten; ISL91127 nur bei konkret
  belegtem Ausschlussgrund vertiefen. Zentrale 3,3 V / 2 A Dauer plus
  Transientenreserve bleiben verbindlich, nicht pauschal Akku-only-Last.
  Lastprofil/Reserve aus POWER-BUDGET-R6 ableiten; fehlende Dauer/Amplitude
  parametrisch behandeln. Quellengrenzen und Lastabwurf nicht mit
  Reglerfähigkeit verwechseln.
- Konkrete Induktivität (MPN, Toleranz, L unter Bias, Isat, DCR, Erwärmung),
  Ein-/Ausgangskondensatoren (MPN, DC-Bias, wirksames C, ESR, Toleranz),
  FB-Teiler und MODE/PG/EN beschalten. 511/91 kOhm als bestehende
  Arbeitswerte überprüfen. Stromgrenze, Ausgangsleistung, thermische
  Verluste und Transienten bei minimalem/maximalem SYS rechnerisch
  eingrenzen; typische Werte nicht als garantiert bezeichnen.
- Nachweis der Startfähigkeit, Versorgungstoleranzen an M01/Last und
  Verhalten im Shutdown inklusive Rückstrom, Restladung und Ruhestrom.
  Falls 2 A plus Reserve nur in begrenztem SYS-Bereich möglich sind,
  konkrete Grenzen und Schutz-/Lastmanagement-Schnittstelle ausweisen,
  keine eigenmächtige Reduktion der Anforderung.

### 3. ON–OFF–RECOVERY und Reset

- Bevorzugten DPDT ON–OFF–ON (bzw. zulässige DP3T-Lösung) verwenden;
  Schalter führt ausschließlich Steuerströme. Konkrete Schalterpole,
  Pulls, Pegel, Entprellung und Hardware-Enable-/Resetpfade darstellen.
- ON: zulässige Quellen und Supplement; OFF: System sicher abgeschaltet,
  geringer Reststrom; RECOVERY: ausschließlich USB-Energie, kein
  Akku-Supplement, Bluetooth/WLAN aus. Bloße VBUS-Erkennung beweist
  keine Akkuisolation. AP3-Back-to-back-Packpfad als Schnittstelle nutzen
  und tatsächlichen bidirektionalen Sperr-/Trennpfad für Recovery
  ausarbeiten, einschließlich Body-Dioden, Rückspeisung und Schaltreihenfolge.
  STBY/CHGENB allein nicht als Akku-Trennung behaupten. Wechsel ON↔RECOVERY
  auch bei USB-Verlust, vollem/leeren/fehlendem Pack und geladenen C prüfen.
- Definierter ESP32-S3-Reset und Recovery-Strapping anhand Originaldatenblatt
  und M01-Anschlüssen. PG/CHIP_PU, Mindestresetzeit, Boot-Strap-Setup/Hold,
  Restladung und schnelle Schalterbewegung rechnerisch prüfen; ggf.
  definierte Entladung oder Reset-Supervisor mit konkreten Werten.
  Kein ungeprüfter direkter PG-Anschluss. Kein Firmwareentwurf.
- OFF-Laden ist offene Produktfrage, nicht eigenmächtig entscheiden:
  Hardwarearchitektur so darstellen, dass die Konsequenzen beider Varianten
  klar sind. Widerspruch aus AP3 präzisieren: fehlender MCU allein ist
  nicht gleich Hardwarefehler; sicherer initialer Lade-Sperrzustand und
  autonome Freigabe ausschließlich bei gültigen Hardwarebedingungen
  unterscheiden. MCU darf zusätzlich sperren. AP3-Latch nicht entfernen
  oder umgehen; falls konkrete Ladefreigabelogik noch fehlt, als AP3-Restaufgabe
  markieren und Schnittstellen definieren.

### 4. Quellenverlust und Nachweise

- Zustands-/Übergangstabelle mit realen Steuersignalen für USB/Pack
  vorhanden/fehlend, schwache Quelle, Ladebetrieb, Supplement, UVLO,
  OFF/RECOVERY, schneller Wechsel, Brownout, NTC-/Latchfehler.
  USB-Konformität, Lade- und Packgrenzen aus AP2/AP3 bleiben einzuhalten.
- Schnittstellen zu unabhängiger akustischer Versorgungsausfallwarnung
  (keine Warnung wenn Restquelle reicht), Lastabwurf und SD-Schreibschutz
  konkretisieren: Signal, Polarität, Pegel, Default und verfügbare Zeit/
  Energie als Rechnung oder offene Messaufgabe. Keine Neuentwicklung
  der Audio-/Speichermodule.
- Vorhandenen gemeinsamen Prüfplan gezielt um AP4-Grenzfälle ergänzen;
  keine neue Simulationsserie und keine realen Lithium-Fehlertests.

### 5. Ergebnisse und Abschluss

- Bestehenden M05-KiCad-Schaltplan und NETLIST.md tatsächlich mit den
  AP4-Komponenten verdrahten; MPNs/Werte/Schnittstellen konsistent.
  Neue ERC-/XML-Netzlisten-/PDF-Artefakte, Pin-Netz-Abgleich, Anzahl
  Bauteile/Netze/verbundene Pins und kategorisierte nicht unterdrückte
  Warnungen. AP3 hatte 39 Hinweise inkl. vier Symbolprüfungen:
  soweit AP4-betroffen prüfen, übrige als explizite offene Punkte erhalten.
  Kein künstliches Null-ERC durch no_connect oder Unterdrückung.
  Vorhandenes KiCad 10.0.8 via absolutem CLI-Pfad; A1/pcb-toolchain unverändert.
- Kompakter AP4-Bericht (z.B. M05-SYSTEMVERSORGUNG-RECOVERY-R6.md),
  aktualisierte AP4-Teil-BOM mit konkreten MPNs und Preisquellen/
  Bandbreiten bei 10 Stück; fehlende Kosten ausdrücklich offen, nicht null.
  Keine vollständige Neukalkulation anderer Module; AP5 bleibt gesondert.
- Reviewstatus, OPEN_ISSUES, betroffene aktive Entwurfsdokumente und
  CODEX-TO-GPT aktualisieren. Dokumentarische Restaufgaben klar von
  physisch zu messenden Nachweisen trennen. REQUIREMENTS/DECISIONS nicht
  inhaltlich ändern. Keine Reviewbefunde als nutzerseitig akzeptiert markieren.
- Keine allgemeine Bauteil-/Architekturrecherche, keine erneute AP2/AP3-
  Iterationsserie, kein PCB-Layout, keine Bestellung/EVK-Beschaffung,
  Simulation, Firmware oder Fertigungs-/Sicherheitsfreigabe. Status bleibt
  BLOCKIERT für Freigabe. AP5 nicht vorziehen. Bei grundlegendem
  Ausschlussgrund konkrete Entscheidungsfrage statt blind weiterbauen.
  Commit/Push und STOP zur gemeinsamen Prüfung.

## M05 AP4 Bearbeitungsstand – 14.12.2026

Der Auftrag „M05 AP4: Systemversorgung, UVLO und ON–OFF–RECOVERY“ wurde auf
dem abgeglichenen `origin/main`-Stand bearbeitet. Ergebnis und offene
Gegenstellen stehen in `M05-SYSTEMVERSORGUNG-RECOVERY-R6.md`; Punkt 47 in
`OPEN_ISSUES.md` hält den Status BLOCKIERT fest. Die Arbeitsvariante umfasst
TPS63802-EN-Grenzwertrechnung, TPS3840DL26DBVR-SYS-UVLO, einen
SN74LVC1G74DCKR-Hardware-Latch und DPDT-Steuersignale. Die AP3-Akkuisolation,
MAX77787-SYS-Grenzen, M01-Reset/Straps, OFF-Laden sowie M07-/SD-Schnittstellen
sind ausdrücklich nicht als gelöst oder freigegeben dokumentiert.
