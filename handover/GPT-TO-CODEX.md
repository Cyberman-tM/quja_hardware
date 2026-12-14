# ChatGPT → Codex

## Aktueller Arbeitsstand

Gemeinsame Quelle: origin/main. AP4 d64b267 ist nur als Bericht und
textuelle Netzdefinition umgesetzt, nicht im KiCad-Schema. AP2/AP3/AP4
sind keine Freigaben. MAX77787HEWX+ bleibt bevorzugte Arbeitsbasis
(D-R6-013), MAX77757 Rückfalloption. Frühere Aufträge bleiben in der
Git-Historie, ältere Übergaben unter handover/archive/2026-12-13/.

## Laufender Auftrag – M05 AP5: Integration, Vervollständigung und Kosten

Product Owner hat die Fortsetzung bestätigt. Ziel ist ein konsistenter
tatsächlich beschalteter M05-Gesamtentwurf zur anschließenden unabhängigen
Review, nicht ein neuer Konzept-/Statusbericht. Keine neue Architektur-
oder allgemeine Marktrecherche. Keine Anforderungsreduktion.

### 0. Umgebung und Arbeitsweise

Vor Beginn origin/main tatsächlich abgleichen, AGENTS.md, REQUIREMENTS.md,
OPEN_ISSUES.md und nur relevante aktive M05/M01/M14-Unterlagen lesen.
Bei fehlenden Berechtigungen eskalieren. KiCad 10.0.8 wurde nachweislich
mehrfach via C:\Program Files\KiCad\10.0\bin\kicad-cli.exe verwendet
(AP1–AP3); PATH war nicht gesetzt, Registry-Zugriff erforderte erhöhte
Berechtigungen. Betriebssystem/Umgebung, absoluten Pfad und Version zuerst
prüfen; ggf. vorhandene Installation mit Berechtigung nutzen. Keine
Neuinstallation ohne Auftrag, A1/pcb-toolchain unverändert. Falls CLI
tatsächlich nicht verfügbar: konkrete Diagnose melden, nicht erneut nur
einen Bericht als Ersatz für die KiCad-Umsetzung liefern. Bei nicht
behebbarem Umgebungsblocker STOP mit konkreter Nutzeraktion.

In nachstehenden Teilabschnitten arbeiten, vorhandene Ergebnisse
wiederverwenden. Bei konkretem grundlegendem Ausschlussgrund oder
erforderlicher Produktentscheidung STOP mit Alternativen; nicht endlos
iterieren. Dokumentarisch lösbare Punkte konkret umsetzen; fehlende
Packdaten und physische Messungen als qualifizierte offene Grenzen
führen, nicht erfinden oder als Ausrede für fehlende Beschaltung nutzen.
Keine nicht nachgewiesene Schutzfunktion streichen.

### 1. AP4 korrigieren und tatsächlich in KiCad umsetzen

- DPDT ON–OFF–ON ist in Mittelstellung offen, nicht nach GND geschlossen.
  Echte Schalterkontaktmatrix des konkreten MPN; getrennte ON- und
  RECOVERY-Signale mit definiertem OFF über Pulls, auch bei Kabelbruch,
  Entprellung und Kontaktwechsel. Falls DPDT nicht ausreichend, zulässige
  DP3T-Lösung prüfen. Schalter nur Steuerstrom. Keine identischen
  ON-/RECOVERY-Signale ohne zusätzliche eindeutige Dekodierung.
- TPS3840DL26DBVR/SN74LVC1G74DCUR-Arbeitskandidaten anhand Originaldaten
  prüfen (Bestellvariante, Pinout, Pegel, Versorgung, Resetverzögerung,
  Hysterese, asynchrone Eingänge, gleichzeitiges PRE/CLR, Power-up
  undefined). Setzanforderung darf nicht vor Freigabe durch UVLO verloren
  gehen; Start nach Einstecken USB bei bereits auf ON/RECOVERY stehendem
  Schalter, Versorgungserholung nach UVLO und manueller Neustart
  unterscheiden. Keine Startpendelung, keine unzulässigen Zwischenzustände.
  Konkrete Beschaltung inkl. Reset, Entprellung, RC-Toleranzen und
  Wiederfreigabebedingungen. SYS-UVLO und Pack-UVLO getrennt bewerten.
- Tatsächliche Akkuisolation in Recovery über AP3-Packschutzpfad, nicht
  bloß VBUS_DET/STBY/CHGENB. Sichere Schaltreihenfolge, Body-Dioden,
  Rückspeisung, Gate-Grundzustand. CHIP_PU/Boot-Straps und Resetzeit
  bei schnellem OFF→RECOVERY, geladenen Kondensatoren und Quellenverlust
  anhand M01/ESP32-Daten dokumentieren und verdrahten; M01-Schnittstellen
  nicht ungeprüft GPIOs zuweisen. M07-Warnung/SD-Schreibschutz
  Schnittstellen konkretisieren, nicht andere Module neu entwerfen.
- TPS63802: AP4-Induktor XFL4015-471ME mit genanntem Isat 5,4 A weicht
  vom bisherigen ≥6-A-Arbeitskriterium ab. Originaldaten, Definition Isat,
  garantierte/typische Werte und Worst-Case-Strom überprüfen; begründet
  geeigneten MPN wählen, Kriterium nicht stillschweigend ändern.
  Effektive C unter DC-Bias, ESR, Toleranz, FB, EN, PG, MODE,
  Verlustleistung/Thermik und 2 A plus Transientenreserve berechnen.
  MAX77787 SYS-Bereich, Packspannungsabfall und Lastbudget beachten.
  Keine pauschale Gleichsetzung 2 A zentral mit 2 A Akku-only.
- U9/U10/SW1 und übrige AP4-Bauteile real im bestehenden KiCad-Schema
  beschalten, nicht bloß NETLIST.md-Overlay.

### 2. AP2/AP3-Restschaltungen vervollständigen

- USB: MAX77787 alleiniger CC/Rd-Eigentümer; alte U7/U8- und MAX77757-
  Referenzen in aktiver Netzliste auf Widersprüche prüfen (u.a. CC-Pin
  4/5 statt F1/E1, direkter Datenpfad vs. MUX). INLIM-Geltungsbereich,
  STBY, CHGENB, DP/DN, BC1.2, AICL/UVLO, VBUS_DET, Back-Power,
  Inrush, OVP und Kurzschluss/Rückstrom berücksichtigen. Konkrete
  Hardware-Grundzustände und Strompolitik für Default, Enumeration,
  Suspend, Rp, Legacy/Power-only und fehlende Firmware. Tatsächlicher
  Verbrauch vs. Schutzgrenze getrennt. 100-mA-USB-only-Kaltstart
  Wunschziel, USB-Konformität zwingend. Externe Limitierung/MUX
  nur soweit erforderlich; keine ungeprüfte Entfernung. Fehlende
  EVK-Nachweise als konkrete Prüfungen behalten.
- Akku: konkrete bidirektionale FET-/Gate-/Sicherungsbeschaltung mit
  MPNs, Strom-/Spannungs-/SOA- und Verlustgrenzen, Verpolung, Fehlstecken,
  Pack fehlt, USB aktiv, Recovery; Pack-/PCM-/Kabel-/JST-PH-Grenzen
  einschließlich Supplement/USB-Verlust. EREMIT nur Referenzkandidat,
  unbekannte Packdaten parametrisch eingrenzen und Herstellerfragen
  nennen. Betriebs-UVLO vor PCM-Cutoff. Keine endgültige Packfreigabe.
- CHGENB/THM: konkrete unabhängige Hardware-Fenster-/Latch-Schaltung
  inkl. Versorgung vor MCU-Start, Pull-up trotz interner Pulldowns,
  sichere Zustände bei Brownout, NTC offen/kurz und Trägerfehler,
  Hardwarefreigabe nur bei validen Bedingungen, MCU darf zusätzlich
  sperren. Fehlender MCU nicht automatisch Hardwarefehler; sicherer
  initialer Zustand und autonome Freigabe unterscheiden. Zwei
  10-kOhm-NTC-Pfade und vorhandenes Latch-Sicherheitsziel erhalten,
  Schwellen/Toleranzen nach MAX77787 und Packdaten. Mechanisch-thermischen
  Kontakt nicht als elektrisch bewiesen ausgeben. VSET/IFAST/INLIM und
  Timer anhand exakter H-Variante verifizieren, keine Timerumgehung.
  OFF-Laden bleibt offene Produktfrage, beide Konsequenzen aufzeigen,
  nicht eigenmächtig entscheiden.
- Herstellerreferenz/MAX77787 Ballgruppen einschließlich VSET/BYP/CC
  und Symbolabweichungen vollständig abgleichen. WLP-Fan-out/
  Bestückbarkeit mit konkreten Herstellungsregeln/Anbieterbelegen
  vorab bewerten, kein PCB-Layout. Bei belegter Unbestückbarkeit bzw.
  fehlender Beschaffungsmöglichkeit STOP mit Entscheidungsfrage.

### 3. AP5 Energiemessung und Schnittstellen

- REQUIREMENTS verlangt USB-Eingangsleistung, SYS, 3,3-V-Last und
  Batteriestrom getrennt. Drei INA3221-Kanäle reichen nicht für vier
  unabhängige Strommessstellen. Konkrete Ergänzung (z.B. zusätzlicher
  Einkanalmonitor) oder geeignete andere Vierkanallösung anhand Kosten,
  Ruhestrom, Genauigkeit und Bestückbarkeit wählen; keine Messstelle
  streichen oder reine Schätzung als Messung ausgeben.
- USB-Messung vor Aufteilung inkl. parallel versorgter Verbraucher,
  SYS vor Regler, 3V3 tatsächliche Last, BAT bidirektional.
  Messgrenzen, Shunt-MPN/Werte/Toleranz/TCR/Verlustleistung, Kelvin,
  Gleichtaktbereich, Vorzeichen, Offset bei kleinen Strömen, I2C-Adressen,
  Versorgung bei OFF/Suspend, ALERT/Busfehler/Back-Power und
  Regler-FB-Rückwirkung dimensionieren und im Schema beschalten.
  Messfunktionen sind keine alleinigen Sicherheitsschaltungen.
  M01-/Statusschnittstellen dokumentieren, keine Firmwareimplementierung.

### 4. Integrierte BOM, Prüfung und Liefergegenstände

- Eine einzige aktive M05-Arbeits-BOM aus tatsächlichem Schaltplan:
  genaue MPN, Menge, Preisquelle/Datum/10er-Staffel, LCSC/JLC bzw.
  alternative Beschaffung, Passiven/Schutz/Stecker, PCB/Bestückungsanteil,
  Versand/Steuer soweit zuordenbar. MAX77787-Preis und WLP-Kosten/
  Verfügbarkeit gezielt ermitteln; fehlende Preise einzeln markieren,
  belegte Teilsumme plus begründete Bandbreite, nie fehlend=0.
  Packvollpreis in Istkosten und 50%* für 75-EUR-Ziel getrennt.
  Betroffene Zeilen in BOM-KOSTEN-R6 aktualisieren, keine Neukalkulation
  anderer Module oder Doppelzählung von Bestückung/PCB.
- Tatsächlich aktualisierte .kicad_sch, Symbole, NETLIST.md, ERC-JSON,
  XML-Netzliste und PDF, Pin-Netz-Abgleich gegen Originaldatenblätter.
  Alle AP3-39-Hinweise (35 Ein-Pin-Labels, vier Symbolprüfungen/
  Abweichungen) klassifizieren und soweit möglich ursächlich korrigieren.
  Keine Unterdrückung oder pauschale no_connect-Marker zur Beruhigung.
  Bauteil-/Netz-/Pinzahlen, reproduzierbare CLI-Befehle, verbleibende
  Warnungen. Dokumente müssen zu tatsächlichem Schema/Export passen,
  nicht zu einem geplanten Overlay.
- Kompakte konsolidierte Zustands-/Fehlermatrix und vorhandenen
  SAFETY-TESTPLAN gezielt ergänzen, inkl. physisch noch erforderlicher
  EVK-/Testaufbau-Nachweise. Restliste strikt trennen:
  (a) noch fehlende Schaltungsentwicklung, (b) fehlende Herstellerdaten/
  Produktentscheidungen, (c) erst physisch messbare Nachweise.
  Je offenem Punkt konkreter Blocker, betroffene Anforderung, nächster
  Schritt. Keine Freigabe aufgrund ERC oder bloßem Konzeptbericht.
- Reviewstatus, OPEN_ISSUES, aktive Entwurfsdokumente, CODEX-TO-GPT
  aktualisieren. Originalreview und historische Nachweise unverändert
  erhalten; AGENTS-Archivpflege beachten. REQUIREMENTS/DECISIONS nicht
  inhaltlich ändern. Keine Reviewbefunde als Nutzerfreigabe markieren.
  Keine Bestellung, EVK-Beschaffung, PCB-Layout, Firmware, neue
  Simulationsserie, reale Lithium-Fehlertests oder Fertigungsfreigabe.
  Commit/Push und STOP zur unabhängigen Review bzw. konkreten
  Entscheidung bei verbleibendem Entwicklungsblocker.

Abnahmekriterium dieses Arbeitspakets: nachweisbarer Fortschritt im
wirklichen KiCad-Gesamtentwurf und dimensionierte Schaltungsblöcke,
nicht nur erneute Auflistung bekannter TBDs. Status bleibt BLOCKIERT
für Fertigung bis notwendige Nachweise erbracht und Freigaben erteilt.

## M05 AP5 Bearbeitungsstand – 14.12.2026

Der Auftrag „M05 AP5: Integration, Vervollständigung und Kosten“ wurde auf
dem abgeglichenen `origin/main`-Stand bearbeitet. Der tatsächliche KiCad-
Schaltplan enthält nun U9/U10/SW1/R8/R9/C13 für AP4 sowie U11 INA219BIDR als
vierte getrennte Strommessstelle. KiCad 10.0.8 erzeugte PDF, Netzliste und
ERC; der Export zählt 45 Bauteile, 82 Netze und 330 Pins. Der ERC meldet 87
nicht unterdrückte Verstöße und bleibt Reviewmaterial, kein Nachweis einer
Freigabe.

Die konsolidierte AP5-Dokumentation steht in
`M05-INTEGRATION-KOSTEN-R6.md`; `BOM-KOSTEN-R6.md`, `NETLIST.md`,
`OPEN_ISSUES.md` Punkt 48 und `CODEX-TO-GPT.md` sind aktualisiert. Die
rechnerische Kostenuntergrenze von ca. $2,42 ist ausdrücklich nur eine
Teiluntergrenze aus belegten Preisindikatoren. AP3-USB-/Packschutz-/NTC-
Details, U9-Orderbarkeit, M01-Reset, Schalterqualifikation und physische
Nachweise bleiben offen. REQUIREMENTS.md und DECISIONS.md wurden nicht
inhaltlich geändert.
