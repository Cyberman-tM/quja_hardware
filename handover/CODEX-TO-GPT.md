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
