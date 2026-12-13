# Codex → ChatGPT

## Zweck

Dieses Dokument ist die Übergabe von Codex an ChatGPT für das gemeinsame private
GitHub-Repository `Cyberman-tM/quja_hardware`.

## Administrativer Stand

- Das lokale Hardware-Repository ist mit `origin` auf das GitHub-Repository
  verbunden.
- Der gemeinsame Zielbranch ist `main`.
- Die initiale Übernahme enthält die vorhandenen relevanten Dokumentationen,
  KiCad-Projekte, Simulationen, Rechenmodelle, Ergebnisse und Toolchains.
- `GPT-Export/` wird nicht als Entwicklungsquelle committed; der Export bleibt
  über `GPT-Export.ps1` reproduzierbar.

## Übergaberegel

Abgeschlossene Arbeitspakete werden committed und auf `main` gepusht. Vor neuen
Arbeiten sind Remote-Änderungen zu prüfen. Übergaben nennen immer Ergebnisse,
betroffene Pfade und offene Fragen.

## Offene Fragen

- Keine technischen Projektentscheidungen wurden durch diese Umstellung
  getroffen oder geändert.
- Die bestehenden technischen offenen Punkte bleiben in `OPEN_ISSUES.md`.

## Empfangsbestätigung – 11.12.2026

Die Kommunikationstest-Nachricht aus `handover/GPT-TO-CODEX.md` wurde nach dem
Abruf von `origin/main` empfangen und bestätigt. Es wurden keine technischen
Projektdateien geändert.

## Übergabe M05 LT3033 – 11.12.2026

- `origin/main` wurde abgerufen und der lokale saubere `main` per Fast-Forward
  auf `87a3f8d` gebracht.
- Das Arbeitspaket ist in `m05-lt3033-feed-test/` umgesetzt: README,
  ngspice-47-Testtemplate, Modellstatus, Prüfstandsplan, PowerShell- und
  Python-Berechnungsskripte sowie `results/analysis.csv` mit 80 berechneten
  ILIM-/Verlustleistungszeilen.
- Die Analyse verwendet die ADI-Quellen Produktseite, Datenblatt Rev. A und
  DC2362A-Archiv. Das offizielle LTspice-Modell war auf dem Prüfhost nicht
  verfügbar; LTspice fehlt und die Weitergabebedingungen wurden nicht
  bestätigt. Deshalb keine Modellkopie, keine Konvertierung und keine
  Simulationsergebnisse.
- `M05-EINSPEISEPFAD-RECHERCHE-R6.md` und `OPEN_ISSUES.md` wurden gezielt
  ergänzt. `REQUIREMENTS.md`, A1, PCB-Toolchain, Firmware und Layouts blieben
  unverändert.
- Restfragen: autorisierte Modellbereitstellung, ngspice-Kompatibilität und
  Bestätigung der LT3033-Pinreihenfolge; danach Prüfstandsplan ausführen.

## Fortsetzung LTspice – 11.12.2026

- `origin/main` wurde abgerufen und der lokale saubere `main` auf `5d32518`
  fast-forwarded.
- LTspice, `LT3033.sub`, `LT3033.asy` und das offizielle `LT3033.asc`-Beispiel
  wurden lokal gefunden. Die sichtbare Pinreihenfolge wurde verifiziert;
  das proprietäre Modell bleibt außerhalb des Repositories.
- `m05-lt3033-feed-test/scripts/run_native_smoke.ps1` und
  `spice/lt3033_native_smoke.cir` binden das lokale ADI-Modell nativ ein.
  Der Batch-Aufruf erzeugte in dieser Umgebung trotz Wartezeit weder Log noch
  Raw-Datei; deshalb keine erfundenen CV-/CC-/Rückstromergebnisse.
- `write_analysis.ps1` und `write_analysis.py` markieren Dropout/nicht
  erreichbare Sollwerte korrekt, berücksichtigen typischen GND-Strom und
  rechnen 3,3 V × 1,42/2,0 A mit explizit angenommener 85-%-Wandler-
  effizienz auf den Busstrom um. Die CSV umfasst 82 Berechnungszeilen.
- Betroffene Pfade: `m05-lt3033-feed-test/`,
  `M05-EINSPEISEPFAD-RECHERCHE-R6.md`, `OPEN_ISSUES.md`.
- Offene Fragen: interaktive LTspice-Ausführung oder funktionierender
  Batchhost, danach vollständige Zeitreihen und die drei Grundtests.

## Fortsetzung manueller LTspice-Test – 11.12.2026

- `origin/main` wurde abgerufen und der lokale saubere `main` auf `183bfa6`
  fast-forwarded.
- Das unveränderte ADI-Herstellerbeispiel lief manuell erfolgreich mit
  LTspice 26.2.1; der zusammengefasste Log liegt in
  `m05-lt3033-feed-test/results/manufacturer_example.log`.
- Ein erneuter korrekt quotierter Batchlauf in einem temporären Pfad ohne
  Leerzeichen/Apostroph lieferte weiterhin keine auswertbare neue Log-/Raw-
  Datei. Die Batch-Schleife wurde deshalb beendet.
- `m05-lt3033-feed-test/spice/lt3033_native_tests.cir` ist als interaktive
  native LTspice-Netlist für CV 250 mA, CC mit 5,73 Ω und Rückstrom angelegt.
  PWRGD ist über einen Widerstand vom Ausgang beschaltet; es gibt keine ideale
  Zusatz-Rückstromsperre. `docs/manual-run.md` enthält die Messfolge.
- Eigene Simulationsergebnisse und Zeitreihen fehlen weiterhin bewusst.
  Offene Fragen: drei manuellen Testfälle ausführen, CSV/Raw/Log sichern,
  Strombilanz und stationäres Verhalten bewerten.

## Aktualisierung Dokumentations- und Entwicklungsprozess – 12.12.2026

- Rollen und bevorzugte Einsatzgebiete mehrerer KI-Systeme, Unabhängigkeit von
  Mehrheitsmeinungen, Nachweisprioritäten, Reviewablauf und Eskalation nach zwei
  erfolglosen Lösungsversuchen wurden in `AGENTS.md` ergänzt.
- `REQUIREMENTS.md` dokumentiert jetzt bestätigte Motivationen für flexible
  Energieversorgung/Leistungsaddition, allgemeine NFC-Funktion und das
  unveränderte 75-EUR-Kostenziel.
- `DECISIONS.md` erfasst wesentliche eindeutige R6-Entscheidungen; Reviewbefunde
  werden nicht automatisch als bestätigt übernommen.
- `reviews/README.md` und `reviews/CLAUDE-REVIEW-R6-STATUS.md` definieren die
  aktuelle Reviewstruktur. Aktive Claude-Originalberichte oder Erwiderungen
  wurden im Repository nicht gefunden; der Befundstatus bleibt „Noch nicht
  bewertet“.
- `BOM-KOSTEN-R6.md` enthält laufende Regeln für Bandbreiten, fehlende
  Positionen, Preisarten, Nebenkosten und Eigenschafts-Zusatzkosten; eine neue
  Gesamtkalkulation wurde nicht erstellt.
- `GPT-Export.ps1` erfasst Branch, vollständige Commit-SHA, lokale Änderungen,
  vorhandene `origin/main`-Abweichung und die getrennte aktuelle/historische
  Reviewablage. Der Export enthält 25 Dateien und bleibt damit im Limit.

Betroffene Dateien: `AGENTS.md`, `REQUIREMENTS.md`, `DECISIONS.md`, `README.md`,
`BOM-KOSTEN-R6.md`, `GPT-Export.ps1`, `reviews/README.md`,
`reviews/CLAUDE-REVIEW-R6-STATUS.md`, `handover/CODEX-TO-GPT.md`.

Keine Hardware-, Firmware-, KiCad-, GPIO-, Sicherheits- oder sonstigen
technischen Projektentscheidungen wurden in diesem Arbeitspaket geändert.
Offen bleiben der tatsächliche Claude-Reviewbericht und die gemeinsame Bewertung
seiner Befunde. `git fetch origin` scheitert lokal an fehlender
Schreibberechtigung der Sandbox-Gruppe für `.git/FETCH_HEAD`; der nicht
verändernde Ersatzcheck `git ls-remote origin refs/heads/main` war erfolgreich
und meldete `fd9776751ccdad7b4debe82842d48c16a2978433`. `GPT-Export.ps1` weist
lokale `origin/main`-Referenz und tatsächlich abgefragten Remote-Stand getrennt
aus.

## Korrektur Übergabeprozess und Übernahme Claude-Review – 12.12.2026

- `origin/main` bleibt die führende gemeinsame Projektquelle und normale
  Transferstelle zwischen ChatGPT und Codex.
- `GPT-Export.ps1` ist ausschließlich Rückfalllösung; regelmäßige Exporte sind
  im normalen Arbeitsprozess nicht erforderlich. Das Limit von 25 Dateien gilt
  nur für das erzeugte Übergabeprodukt, nicht für die Repository-Struktur.
- Die beiden aktuellen R6-Dokumente wurden unverändert unter `reviews/` abgelegt:
  `reviews/CLAUDE-REVIEW-R6.md` und
  `reviews/CLAUDE-REVIEW-R6-RESPONSE.md`. SHA-256-Prüfung gegen Desktop bzw.
  Downloads war für beide Dateien identisch.
- `reviews/README.md` verlinkt beide Originale; `reviews/CLAUDE-REVIEW-R6-STATUS.md`
  führt sie als aktuelle Quellen und lässt sämtliche Befunde „Noch nicht
  bewertet“.
- Es erfolgte keine technische Abarbeitung, Zusammenfassung als Ersatz für die
  Originale oder eigenmächtige Bewertung der Claude-Befunde. Der GPT-Export wurde
  auftragsgemäß nicht erneut erstellt.

## K1/W2 – M05-Linearpfad korrigiert – 12.12.2026

- Der lokale `main` wurde von `cf0aa07` per Fast-Forward auf den aktuellen
  `origin/main`-Stand `1a8c565` aktualisiert. K1/W2 hat Vorrang vor den
  zurückgestellten LT3033-Fortsetzungsarbeiten.
- Die Claude-K1-Befunde wurden anhand der unveränderten Originaldateien
  reproduziert: Fall A zeigt etwa 12,57 A Hilfsversorgungsstrom und
  widersprüchliche Quellstrommessungen; Fall B etwa 19,42 A USB-Strom bei
  0,50 A Last sowie einen etwa 142-kV-`ECV_RAW`-Ausgang; Fall C weist die
  unabhängige Abschaltung in den Originalmesspunkten nicht belastbar nach.
- `m05-linear-feed-test/docs/assessment.md`,
  `results/first_function_checks.md`, `results/README.md`,
  `m05-linear-feed-test/README.md`, `docs/netlist-notes.md`,
  `OPEN_ISSUES.md` Nr. 23 und `M05-EINSPEISEPFAD-RECHERCHE-R6.md` kennzeichnen
  die ursprünglichen Ergebnisse jetzt als ungültigen Funktionsnachweis. Die
  Originalnetlist, Rohdaten und Logs wurden nicht verändert.
- Die separat versionierte Korrektur liegt unter
  `m05-linear-feed-test/corrected-function-model/`. Das ausdrücklich als
  Funktionsmodell gekennzeichnete Modell verwendet einen bilanzierten
  `BREG`-Passpfad vom endlichen USB-Quellknoten zum Bus, begrenzt Strom durch
  Bedarf/ILIM/Spannungsreserve und sperrt bei Quellenverlust unabhängig über
  `revok`. Es ist kein Hersteller-SPICE-Modell und kein Hardware-Nachweis.
- Drei Läufe wurden mit ngspice 47 ausgeführt und per PowerShell geprüft:
  CV 4,300 V bei 250 mA, CC 2,8665 V bei 500 mA und Reverse-Test 4,77225 V
  externem Bus bei 0 A USB-Strom sowie `revok=0`. Die Plausibilitätschecks
  bestanden; Messungen über `I(BREG)` wurden verworfen, weil ngspice diesen
  B-Quellenzweig nicht als Messfunktion unterstützt. Eingangsströme stammen
  aus `-I(VUSB)`. Der CV-Lauf benötigte erfolgreiches Source-Stepping nach
  GMIN-Warnungen; diese numerische Modellgrenze ist dokumentiert.
- `m05-linear-feed-test/corrected-function-model/DEPENDENCY-REPORT.md` enthält
  die gezielte Abhängigkeitsprüfung. REQUIREMENTS, A1, Layouts, Firmware und
  die übrige Architektur wurden nicht geändert. R13/R14/W15 und übrige
  Reviewbefunde bleiben unbewertet.
- K1/W2 ist in `reviews/CLAUDE-REVIEW-R6-STATUS.md` als „Übernehmen“ mit
  abgeschlossenem Dokumentations-/Modellschritt eingetragen. Offen bleiben
  Hersteller-Makromodelle, reale Rückstrommessung, DC-SOA, Thermik, Toleranzen,
  Stabilität und jede Hardwarequalifikation.

## M05 – Versorgungsspannungsbudget Stufe 1 – 12.12.2026

- Der lokale `main` wurde per Fast-Forward von `57ef103` auf `130c940`
  aktualisiert; der neue Auftrag betrifft ausschließlich die Machbarkeitsprüfung
  der direkten Addition auf der Verbraucherschiene.
- `M05-VERSORGUNGSSPANNUNGSBUDGET-R6.md` erfasst Verbraucher, Schienen,
  Statusarten, Betriebsmodi, Quellen und die drei Vergleichskonzepte: zentrale
  3,3-V-Regelung, illustrative 3,45/3,30/3,15-V-Addition und Mischvariante mit
  lokaler Nachregelung.
- Vorläufiges Ergebnis: Die festgelegten digitalen IC-Kandidaten liegen
  nominell in der Schnittmenge. Der ESP32-S3 ist der kritische Grenzfall: bei
  3,15 V ±2 % bleiben nur 87 mV bis 3,0 V, bei 3,45 V ±2 % nur 81 mV bis 3,6 V.
  Leitungsabfall, Ripple, Temperatur, Lastsprung und Rückstromsperre sind darin
  noch nicht nachgewiesen. microSD, M07, konkrete NFC-Module, M10-Schutz und
  M13/M14 verhindern eine Freigabe.
- `OPEN_ISSUES.md` Punkt 27 und `reviews/CLAUDE-REVIEW-R6-STATUS.md` wurden
  gezielt ergänzt. Die direkte Addition bleibt als „Untersuchen“ markiert, nicht
  als bestätigte Architektur.
- Keine Simulation, keine neue Gesamt-BOM, keine Reglerauswahl, keine Änderung
  von REQUIREMENTS, Architektur, Hardware oder Firmware. Kein GPT-Export.
- Offene Folgepunkte: konkrete microSD-Karten, NFC-Modulrevision/VANT,
  M07-Treiber/Piezo, M10-Load-Switch, M14-Versorgung/GPIO, Worst-Case-
  Toleranz-/Ripple-/Kontaktabfallbudget und reale Lastprofile.

## M05 – Stufe 3 Regelzelle nach Claude – 12.12.2026

- Der lokale Stand wurde per Fast-Forward auf `origin/main` aktualisiert.
- Die von Claude bereitgestellte Originalstudie wurde unverändert unter
  `reviews/M05-LEISTUNGSADDITION-KONZEPTE-CLAUDE-R6.md` archiviert. SHA-256:
  `ACBC782C1664DB64739848AED85657E9BD579607F8107D4FF8951692FC7225D3`.
  Herkunft, Konzeptstatus und die getrennte Vorprüfung sind in `reviews/README.md`
  und `reviews/CLAUDE-REVIEW-R6-STATUS.md` verlinkt.
- Der Vorprüfbericht liegt unter `M05-REGELZELLE-VORPRUEFUNG-R6.md`. Geprüft
  wurden TPS62933 (PFM), INA186A1, 20-mΩ-Shunt, FB-Knotengleichung,
  Injektionspolarität, definierter DC-Pfad des Fehlerverstärkers,
  Sättigung/Anti-Windup, Kaltstart, Prebias, EN/VIN-Ausfall, Hiccup/OVP,
  getrennte Eingangs-/Ausgangs-/Hilfsströme und ein begrenzter Einzelzellen-
  Prüfplan. Die positive FB-Injektion ist analytisch konsistent; das ist kein
  Regelungs-, Rückstrom-, USB- oder Hardware-Nachweis.
- TI stellt TPS62933/TPS62933P-PSpice-Modelle und ein INA186A1-PSpice-Modell
  bereit. Sie wurden in diesem Paket nicht heruntergeladen, konvertiert oder
  ausgeführt; keine Simulation wurde durchgeführt. Rückstrom bei extern
  gehaltenem Bus, äußere Schleifenstabilität, Analogversorgung/Inrush,
  Frontend-Rückstromschutz, USB-Suspend/Freigabe und 6S-25,2-V-SOA bleiben
  offen.
- Stufe-2-Korrektur: Der Herstellerabgleich korrigiert die MPN-Aussage. Das
  TI-Datenblatt führt TPS62130/TPS62130A als einstellbare Variante, TPS62132
  als fest 3,3 V und TPS62133 als fest 5,0 V. Die frühere 3,3-V-Zuordnung zu
  TPS62133 wird daher nicht als Herstellerbefund übernommen; der Bericht
  `M05-CVCC-SCHALTREGLER-RECHERCHE-R6.md` ist entsprechend korrigiert. Die
  konservativen Staffelreserven lauten nun 116,25/82,5/15 mV für 150 mV und
  66,5/33/−34 mV für 100 mV bei ±0,5/1/2 %.
- Keine Änderung an REQUIREMENTS, Layout, Firmware, A1, Gehäuse oder
  Architektur; keine Bestellung und kein GPT-Export. Nach diesem Bericht
  endet das Arbeitspaket zur gemeinsamen Bewertung.

## M05 – Stufe 4 Einzelzellen-Schaltungsentwurf – 12.12.2026

- `origin/main` wurde vor Beginn per Fast-Forward eingelesen. Der Arbeitsstand
  enthält jetzt den konkreten Entwurf in `M05-REGELZELLE-ENTWURF-R6.md` und
  das separate Projekt `m05-regelzelle-test/` mit SVG-Schaltplan, Netz-/Pinliste
  und Modellcheck.
- Die beiden bereitgestellten Originale wurden unverändert archiviert:
  `reviews/M05-USB-SPEZIFIKATION-CLAUDE-R6.md` (SHA-256
  `492B97C446D47D9AE667827FB54EDE0B3ED4A5EFE34E4B3F9A88BFE53CD9E162`) und
  `reviews/M05-REGELZELLE-ZENODE-RECHERCHE-R6.md` (SHA-256
  `57F68BE9A189C9CC0057391C4B2FEB9DC997F106863A36B0B775987CFA26B571`).
- Entworfen ist eine USB-Datenzelle `TPS25947 → 20 mΩ → TPS62933 PFM` mit
  `INA186A1`, positiver FB-Injektion, definiertem DC-Pfad, Clamp/Anti-Windup,
  `TLV70333`-Analogversorgung, OVP-Kill und `LM74702-Q1`-Ausgangssperre.
  Die USB-Sink-Schnittstelle bleibt offen; keine 100-mA-/500-mA-Freigabe wird
  behauptet.
- TI-Modelle für TPS62933/TPS62933P und INA186A1 wurden beschafft und
  klassifiziert, jedoch nicht ausgeführt. Verfügbarkeit der MPNs/Modelle ist
  belegt; aktuelle LCSC/JLC-Lager-/Preisstaffeln sind nicht belastbar bestätigt
  und als offen ausgewiesen. Keine Simulation, Bestellung, Layout-, Firmware-,
  A1- oder Architekturänderung.
- Die bestätigte Einordnung „100-mA-USB-Tastaturbetrieb ohne Zusatzquelle“ ist
  als gewünschtes Entwicklungsziel, nicht als zwingende Anforderung, in
  `REQUIREMENTS.md` und `DECISIONS.md` festgehalten. Nach Commit/Push endet
  dieses Paket zur gemeinsamen Bewertung; Funktionssimulation erst danach.

## M05 – Stufe 5 Reviewkorrekturen und erste Funktionssimulation – 12.12.2026

- Der unabhängige Claude-Review `M05-REGELZELLE-CLAUDE-REVIEW-R6.md` wurde
  unverändert unter `reviews/` archiviert (SHA-256:
  `C4C8372726942EE4329F9175F703EC207E8308817FDD2718EFAFBBC73085E4FF`).
- K1–K6 sowie R1/R4/R5/R7–R13 wurden lokal korrigiert: FB-Abgriff vor der
  Ausgangssperre, begrenzter PI-Ansatz, fester FB-Teiler/RINJ, TLV3011B,
  definierte Freigabe-Grundzustände, DDF-INA186 mit Pull-down und konkrete
  Arbeitswerte. Der zweite TPS25947 bleibt ein Prüfkandidat, keine Auswahl.
- Herstellerdatenblätter von TPS62933, TPS25947, INA186A1, TLV3011B, TLV703
  und LM4040 wurden geprüft. Die TI-Makromodelle für TPS62933/INA186A1 sind
  in ngspice nicht belastbar ausführbar; die Simulation verwendet daher ein
  separat gekennzeichnetes endliches Funktionsmodell.
- Drei ngspice-47-Grundtests bestanden: CV 4,300 V/250 mA, CC 2,8665 V/500 mA
  an 5,733 Ω und externer Bus 4,77225 V bei 0 A USB-Strom mit aktiver
  Rückstromsperre. Zeitreihen, Logs und Checks liegen in
  `m05-regelzelle-test/simulation/results/`.
- Grenzen: kein PFM-/Hersteller- oder Hardware-Nachweis, keine USB-C-
  Protokoll-/Suspendfreigabe, keine Thermik/SOA-/Toleranzfreigabe, keine
  Bestellung. M05-ERGEBNIS und OPEN_ISSUES sind gezielt ergänzt. Stop zur
  gemeinsamen Bewertung.
- M05 Stufe 6a: PSpice for TI ist lokal nicht installiert; der ausschließlich
  geforderte verschlüsselte TPS62933-Herstellerlauf konnte nicht beginnen.
  Es wurden kein ngspice-Lauf, kein TPS62933P, kein Ersatzmodell und keine
  Schaltungsänderung verwendet. Der Status steht in
  `M05-REGELZELLE-STUFE6A-STATUS-R6.md`. Nutzeraktion: auf der offiziellen
  [TI-PSpice-for-TI-Seite](https://www.ti.com/tool/PSPICE-FOR-TI) über
  **Request** mit myTI anfordern, Installer/Access Key ausführen und PSpice
  for TI einmal starten. Danach kann der Herstellerlauf fortgesetzt werden.

## M05 – Stufe 6b: Ersatzregler mit frei nutzbarem Herstellermodell – 12.12.2026

- Der lokale Stand wurde auf `origin/main` / `67eadde` aktualisiert.
- Ergebnis **BLOCKIERT**: Das frei zugängliche originale TPS62933P-Modell
  (`SLUM818`, unverschlüsselt) lädt in ngspice 47, bricht aber an einer
  originalen PSpice-`IF`-Funktion ab. Zwei substanzielle Modellversuche
  einschließlich `ngbehavior=ps` wurden ohne erfolgreichen Transientenlauf
  beendet.
- TPS62130 (`SLVM436C`) und TPS563300 (`SLUM820`) wurden als weitere
  technisch plausible Kandidaten mit unverschlüsselten TI-Modellen
  identifiziert, aber wegen des globalen Versuchslimits nicht ausgeführt.
- Bericht und Smoke-Deck/Log liegen unter
  `M05-REGELZELLE-STUFE6B-STATUS-R6.md` und
  `m05-regelzelle-test/stufe6b/`. Kein neuer Regelzellenschaltplan, keine
  Ersatzmodelle, keine Registrierung und keine proprietäre Software.

## M05 – Stufe 6c: isolierter PSpice-Syntaxkompatibilitätstest – 12.12.2026

- `set ngbehavior=psa` wurde vor `source` gesetzt und im ngspice-47-Log als
  `Compatibility modes selected: ps a` nachgewiesen. Direkte und verschachtelte
  PSpice-IF-Ausdrücke sowie eine isolierte `ternary_fcn`-Funktionsschicht liefen
  fehlerfrei.
- Das unveränderte originale TPS62933P-Modell aus `SLUM818` (SHA-256
  `35B9B0D36FE5E08FF413230C1CFAE13E8741E7DCCFC2806619D57F059582ABEC`) wurde
  danach in zwei und nur zwei substantiellen Versuchen geladen. Beide Läufe
  scheiterten ohne abgeschlossenen Transientenlauf: zuerst an zu kleinem
  Zeitschritt am internen `xu1.isample`, danach trotz `STEADY_STATE=1` an
  internen singulären ABM-Knoten.
- Status **BLOCKIERT**. Keine weiteren Modellläufe, keine Modelländerung,
  kein Ersatzmodell und keine Schaltungs-/Architekturänderung. Details:
  `M05-REGELZELLE-STUFE6C-STATUS-R6.md`.

## M05 – Stufe 6d: zwei verbleibende Herstellermodelle testen – 12.12.2026

- Lokaler Stand auf `origin/main` / `dea16df` aktualisiert. Pro Kandidat wurde
  genau ein Lauf mit `set ngbehavior=psa` vor `source` ausgeführt.
- TPS62130 (`SLVM436C`, SHA-256
  `2E2E8ABE16D4EDFB3712487CC78BAF418510928E7358470B7C1517637EF5CACA`):
  Transientenanalyse formal beendet (`20935` Datenpunkte), aber der externe
  Messausdruck referenzierte fälschlich `v(VOS)` statt des verbundenen
  Ausgangsknotens `VOUT`; dadurch keine Rohdatei und kein belastbarer Endwert.
- TPS563300 (`SLUM820`, SHA-256
  `CD9D51162229F425891B97C09A84AE218DF6089B687E2F21D5970195F559EDBF`):
  Abbruch bei 102 µs wegen zu kleinem Zeitschritt am internen `xu1.isample`,
  nach singulären ABM-/gmin-/source-stepping-Warnungen. Teilrohdatei vorhanden.
- Gesamtstatus **BLOCKIERT**; kein auswertbarer Hersteller-Referenznachweis.
  Keine Wiederholungen, keine weiteren Regler, keine Ersatzmodelle und keine
  Schaltungs-/Architekturänderung. Details:
  `M05-REGELZELLE-STUFE6D-STATUS-R6.md`.

## M05 – Stufe 6e: TPS62130-Referenztest mit korrigiertem Testdeck – 13.12.2026

- Lokaler Stand auf `origin/main` / `32a287a` aktualisiert. Die originale
  `SLVM436C`-LIB wurde erneut beschafft und unverändert verwendet; SHA-256:
  `2E2E8ABE16D4EDFB3712487CC78BAF418510928E7358470B7C1517637EF5CACA`.
- Alle 17 Pins wurden gegen `.SUBCKT TPS62130_TRANS` geprüft und korrigiert:
  `PVIN PVIN PVIN EN SS_TR DEF FSW 0 0 0 0 PG FB VOUT SW SW SW`. Eingang
  und EN sind dauerhaft 12 V bzw. 5 V; der Lauf dauert 500 µs und enthält
  einen 0-V-Eingangs- sowie einen 0-V-Laststromsensor.
- Genau ein Lauf mit `ngbehavior=psa` wurde abgeschlossen: 1.462.738 Punkte,
  `VOUT=3,32718 V`, `FB=0,799791 V`, `IOUT=3,00640 A`, aktiver SW-Verlauf.
  Der Rohvektorexport enthält alle 12 geprüften Vektoren.
- Die Leistungsbilanz ist unplausibel: `IIN=20,538 µA`, also etwa 0,000246 W
  Eingang gegenüber etwa 10,003 W Ausgang. Status **BLOCKIERT** trotz aktivem
  Regelverhalten; kein Hardware-/Effizienznachweis. Keine weitere Simulation.
- Bericht und Artefakte: `M05-REGELZELLE-STUFE6E-STATUS-R6.md` und
  `m05-regelzelle-test/stufe6e/`. Keine Schaltungs-, Architektur- oder
  Anforderungsänderung.

## M05 – Stufe 6f: zeitgewichtete TPS62130-Rohdatenauswertung – 13.12.2026

- Der vorhandene Stufe‑6e-Rohdatensatz wurde ausschließlich nachausgewertet;
  es gab keine neue Simulation, keinen `run`, keine Modell- und keine
  Deckänderung. Archiv und RAW-Eintrag wurden per SHA-256 dokumentiert.
- Der Rohvektorbestand enthält 1.462.738 Punkte von 0 bis 500 µs und alle 12
  Vektoren. Die Vorzeichen wurden aus den beiden echten 0-V-Messquellen des
  korrigierten Decks abgeleitet; keine Betragsbildung.
- Mit trapezförmiger Zeitgewichtung und interpolierten Fenstergrenzen ergeben
  sich für 450–500 µs: Iin 0,93295 A, Iout 3,00655 A, Pin 11,1954 W, Pout
  10,0039 W und Pout/Pin 89,36 %. Das ganzperiodige Nachbarfenster ergibt
  89,78 %. Die frühere 20,538-µA-Angabe war ein Momentanwert und erklärt den
  scheinbar unphysikalischen Befund.
- Der gemeinsame Schaltknoten-/Eingangstromverlauf über 480–490 µs liegt als
  `m05-regelzelle-test/stufe6f/tps62130_sw_iin_480_490us.svg` und `.csv` vor.
  Skript und JSON-Ergebnis liegen ebenfalls unter `m05-regelzelle-test/stufe6f/`.
- Der 6e-Bericht bleibt unverändert. Die Nachauswertung präzisiert nur die
  Leistungsbilanz: plausibler externer Modellarbeitspunkt, aber kein
  Hardware-, USB-, Effizienz- oder vollständiger Regelzellennachweis.
- Betroffene Dateien: `M05-REGELZELLE-STUFE6F-STATUS-R6.md`,
  `OPEN_ISSUES.md` Punkt 38, `m05-regelzelle-test/stufe6f/`.

## M05 – Stufe 7a: TPS62130 bei USB-nahen Eingangsspannungen – 13.12.2026

- Der lokale `main` wurde auf `origin/main` / `394eb3f` aktualisiert. Das
  unveränderte TI-Originalmodell `SLVM436C.ZIP` wurde erneut aus der
  offiziellen Quelle bezogen; der dokumentierte ZIP-SHA-256 lautet
  `2E2E8ABE16D4EDFB3712487CC78BAF418510928E7358470B7C1517637EF5CACA`.
- Genau drei getrennte ngspice-47-Läufe mit der korrigierten 17-Pin-Zuordnung
  und `set ngbehavior=psa` vor dem Netlist-Parsing wurden abgeschlossen:
  A 5 V/0,3 A, B 5 V/3 A, C 4 V/3 A. Alle Logs bestätigen `ps a` und
  `ngspice-47 done`; keine Modellwarnungen oder Abbrüche.
- Zeitgewichtete stationäre Ergebnisse im Fenster 450–500 µs: A
  VOUT 3,32734 V, Ripple 1,01 mVpp, Iin 0,20294 A, Pin 1,01468 W, Pout
  0,99801 W; B VOUT 3,32735 V, Ripple 1,17 mVpp, Iin 2,22285 A, Pin
  11,11423 W, Pout 9,98012 W; C VOUT 3,32735 V, Ripple 3,38 mVpp, Iin
  2,75990 A, Pin 11,03960 W, Pout 9,98011 W.
- Die komprimierten vollständigen Rohdaten/Logs, Decks und die ZIP-lesende
  Auswertung liegen unter `m05-regelzelle-test/stufe7a/`. Keine externe
  Stromregelung, Rückstromsperre, USB-Logik, Architektur-, BOM- oder
  Anforderungsänderung. Der 4-V-Punkt zeigt in diesem Modell Regelung, ist
  aber kein USB-, Kabelabfall-, Thermik- oder Hardware-Nachweis.
- Bericht: `M05-REGELZELLE-STUFE7A-STATUS-R6.md`; OPEN_ISSUES Punkt 39.

## M05 – Akku-/PowerPath-Machbarkeitsprüfung – 13.12.2026

- Auftrag bearbeitet in `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md`.
- Die bisherige diskrete Leistungsaddition wurde nicht fortgesetzt und nicht
  überschrieben. Die alte USB-/AA-Arbeit bleibt als Referenz erhalten.
- Primärkandidaten anhand der Originaldatenblätter bewertet:
  `MAX77787HEWX+` (WLCSP) und `MAX77757HEFG360+` (FC2QFN). Beide haben
  integrierten Smart Power Selector/PowerPath und Supplement Mode, USB-C-/
  BC1.2-Erkennung, Akku-Trennpfad und autonomen Betrieb ohne Firmware.
- Kritischer Befund: beide H...360-Varianten sind LiFePO₄ mit 3,60-V-
  Terminierung. Das Keeppower-1S-Li-Ion-Referenzpack ist damit nicht
  kompatibel; ein 4,20-V-Li-Ion-Pfad bleibt getrennte offene Variante.
- Vorläufige Untersuchungsempfehlung: `MAX77757HEFG360+` mit dem EREMIT-
  LiFePO₄-Referenzpack zuerst weiter prüfen, da FC2QFN und der bestätigte
  LCSC-Code `C25108177` gegenüber WLCSP/LCSC-Risiko des MAX77787 günstiger
  erscheinen. Keine Freigabe.
- Nachgewiesene/zu prüfende Punkte, USB-Datenintegration, CHGENB-/THM-
  Ladesperre, NTC offen/kurz, Reset/fehlende Firmware, Timer und Packstrom
  sind im Bericht getrennt. Der MAX77757-6-h-Timer ist im Datenblatt explizit;
  die gemeinsame frühere 6-h-Aussage für MAX77787 bleibt unbestätigt.
- Die vorläufige Teil-BOM unterscheidet gemeinsame Zusatzkosten vom Pack und
  rechnet den Packpreis gemäß Nutzerregel zu 50 % auf das 75-EUR-Ziel an.
- Geändert: `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md`, `OPEN_ISSUES.md` Punkt 40,
  diese Übergabe. `REQUIREMENTS.md`, A1, Layouts, Firmware und Export nicht
  geändert. Keine Bestellung, keine Simulation, kein Schaltplan.
- Umgebungsbefund: `git fetch origin` blieb wegen `Permission denied` auf
  `.git/FETCH_HEAD` erfolglos; vor Beginn zeigte der lokale Branch jedoch
  `main...origin/main` ohne Divergenz und der Arbeitsbaum war sauber.
- Verbleibende Fragen: Akkuchemie bestätigen; passenden 4,20-V-Li-Ion-
  Controller auswählen oder LiFePO₄ festlegen; EV-Kit/Testaufbau und
  Hardware-Latch/NTC-Fehlerstrategie freigeben; tatsächliche Pack-/PCM-/Kabel-
  und Bestückungsdaten beschaffen.

## Ergebnis – M05 bestätigte neue Planungsbasis und begrenztes Lastbudget – 13.12.2026

- Der Git-Fetch-Fehler wurde geklärt: `git fetch origin` war zunächst wegen
  fehlender Schreibrechte für `.git/FETCH_HEAD` blockiert. Mit den nötigen
  Repository-Rechten lief der Fetch erfolgreich; `main` wurde per Fast-Forward
  auf `origin/main`/`8957b99` gebracht. Es gab keine lokale Divergenz oder
  ungesicherten Fremdänderungen.
- Die bestätigte Planungsbasis wurde gezielt in `REQUIREMENTS.md` und
  `DECISIONS.md` übernommen: gemeinsamer USB-C-Daten-/Energieanschluss,
  geschützter austauschbarer 1S-Pack, LiFePO₄ bevorzugt, Li-Ion nur Rückfall,
  integrierter PowerPath/Supplement als Untersuchungsrichtung. Der separate
  USB-Eingang und die AA-/Dreiquellen-Planung sind als überholt/historisch
  eingeordnet; historische Berichte und Simulationen blieben unverändert.
- `POWER-BUDGET-R6.md` führt jetzt das aktuelle Akku-only-/USB-only-/Supplement-
  Budget. BLE, Matrix, Status und Audio bleiben Akku-only; WLAN, NFC und
  Pyramide bleiben aus. 3,3 V/2 A plus Transientenreserve wurde nicht reduziert.
  USB-Eingangsleistung, SYS, 3,3-V-Last und Akku-/Ladestrom werden getrennt
  behandelt; angenommene 90-%-Rechnungen sind als Annahmen markiert.
- `ARCHITEKTUR-R6.md`, `BOM-KOSTEN-R6.md` und `SAFETY-TESTPLAN-R6.md` wurden
  gezielt um aktuelle Akku-/PowerPath-, Kosten- und Prüfhinweise ergänzt.
  Der 2-A-JST-PH-Pfad ist ausdrücklich kein Nachweis; Pack, PCM, Kabel,
  NTC, Ladesperre, Ladeparameter und PowerPath-Lastsprünge bleiben offen.
- `OPEN_ISSUES.md` Punkt 41 dokumentiert die verbleibenden Fragen. Keine neue
  Simulation, kein Schaltplan, keine Firmware, keine Bestellung und keine
  Freigabe. Der M05-Machbarkeitsbericht bleibt indikativ.

## Ergebnis – M05 erster zusammenhängender Schaltungsentwurf – 13.12.2026

- `origin/main` wurde vor Beginn erfolgreich gefetcht und per Fast-Forward auf
  `9aa05f0` abgeglichen. Der lokale Stand war sauber; keine Fremdänderungen
  wurden überschrieben.
- Der erste zusammenhängende Entwurf liegt in
  `M05-AKKU-POWERPATH-ENTWURF-R6.md`, die textuelle Netzliste in
  `m05-akku-powerpath-entwurf/NETLIST.md`. Enthalten sind USB-C mit
  TPS25947-Eingangspfad, D+/D−-MUX, MAX77757HEFG360+, austauschbarer
  LiFePO₄-1S-Pack, TPS63802DLAR und INA3221.
- MAX77757-Pinmapping, TPS63802-Pinmapping, Netze, Referenzpassive,
  Feedbackrechnung 560 kΩ/100 kΩ = nominal 3,30 V, Zustände, Teil-BOM und
  Prüfplan sind dokumentiert. `IFAST=24,9 kΩ` bleibt ausdrücklich
  Referenz/DNP, bis Pack-/PCM-/Steckergrenzen feststehen.
- Der Entwurf ist **BLOCKIERT für Freigabe**: fail-safe THM-/NTC-Latch,
  USB-ILIM vor/nach Enumeration und Suspend, D+/D−-Umschaltung,
  Verpolungs-/Fehlsteckschutz, 2-A-JST-PH-/PCM-/Kabelnachweis, TPS63802-
  Worst-Case-2-A, OFF/RECOVERY und Mess-Shunts sind offen.
- KiCad ist lokal nicht installiert. Deshalb wurde keine `.kicad_sch`-Datei
  und kein PCB-Layout erzeugt; die Netzliste ist für spätere Übertragung und
  ERC strukturiert. Keine Simulation, Bestellung, Firmware oder Freigabe.
- `REQUIREMENTS.md` und `DECISIONS.md` präzisieren die gewünschte Akku-
  Austauschbarkeit: mehrere Hersteller/Kapazitäten sind wünschenswert, aber
  keine Ausschlusskriterien; Sicherheits- und Kompatibilitätsnachweise bleiben
  zwingend. `OPEN_ISSUES.md` Punkt 42 ergänzt die Blocker.

## Ergebnis – M05 Review-Nacharbeit Arbeitspaket 2: USB-Eingang – 13.12.2026

- Vor Arbeitsbeginn wurde `origin/main` erfolgreich gefetcht und der lokale
  Stand per Fast-Forward auf `83d6d63` abgeglichen; danach waren keine fremden
  Änderungen im Arbeitsbaum vorhanden.
- Die vorhandene KiCad-10.0.8-Installation unter `C:\Program Files\KiCad\10.0\bin\kicad-cli.exe`
  wurde verwendet. Keine Neuinstallation und keine Toolchain-Änderung.
- AP2 ist in `M05-AKKU-POWERPATH-ENTWURF-R6.md`,
  `m05-akku-powerpath-entwurf/NETLIST.md`, der KiCad-Schaltplandatei und dem
  KiCad-Symbolbestand dokumentiert. U1 ist als TPS25200-Arbeitskandidat mit
  TPS2553-Vergleich eingetragen; TPS25947 ist für die USB-Zustandsbegrenzung
  ausgeschlossen, TPS2554 verworfen. D+/D− gehen als Arbeitsvariante direkt
  zum Host; U3 bleibt Alternative, MAX77757-DP/DN sind ausdrücklich offen.
- U7/U8 markieren CC-Schwellen- und USB-Zustandslogik als TBD; R6/R7 bilden den
  vorläufigen VBUS_DET-Teiler vor U1. Offene Blöcke wurden nicht durch erfundene
  Beschaltungen ersetzt.
- KiCad ERC/Netlist wurden erneut ausgeführt: 0 ERC-Fehler, 33 nicht
  unterdrückte `isolated_pin_label`-Warnungen; 38 Bauteile, 65 Netze und 157
  verbundene Pins. PDF, ERC-JSON und XML wurden aktualisiert.
- AP2 bleibt BLOCKIERT bis EV-Kit-/Testaufbau-Nachweise zu MAX77757-DP/DN,
  CC/BC1.2, DCD/AICL/UVLO, Kabelabfall, Suspend/Resume, VBUS_DET/Back-Power,
  exaktem MPN, Toleranzen, Thermik und Kosten vorliegen. Keine Änderung an
  `REQUIREMENTS.md` oder `DECISIONS.md`, kein PCB-Layout und keine Freigabe.

## Ergebnis – M05 AP2a: begrenzter Integrationsvergleich USB/Ladecontroller – 13.12.2026

- `origin/main` wurde erfolgreich gefetcht und per Fast-Forward abgeglichen;
  Basis war Commit `d24cb84`.
- Der begrenzte Vergleich steht in `M05-USB-INTEGRATIONSVERGLEICH-R6.md`.
  Variante A (`MAX77757HEFG360+` + TUSB320 + TPS25200) ist wegen doppelter
  CC/Rd-Eigentümerschaft in der genannten Form nicht integrationsplausibel.
  Variante B (`MAX77787HEWX+`) ist die plausiblere Arbeitsbasis, weil CC,
  BC1.2, AICL, `STBY`, `CHGENB`, `INLIM`, PowerPath und 3,60-V-LiFePO₄-
  Option im Ladecontroller liegen.
- B bleibt BLOCKIERT: 500-mA-Default/SDP, `INLIM`-Geltungsbereich,
  Suspend-/Resume-, AICL-/UVLO-, D+/D−-, VBUS_DET-, NTC-/CHG-KILL- und
  Rückspeisungsnachweise fehlen. Keine neue Schaltung, kein KiCad-Update,
  kein PCB-Layout.
- `OPEN_ISSUES.md` Punkt 45 ergänzt; `REQUIREMENTS.md` und `DECISIONS.md`
  bleiben unverändert. Keine fehlenden Kostenpositionen wurden als 0 EUR
  angesetzt. Warten auf gemeinsame Auswahl/EV-Kit-Auftrag.
