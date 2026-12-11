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
