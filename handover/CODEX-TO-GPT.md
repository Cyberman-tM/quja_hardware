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
