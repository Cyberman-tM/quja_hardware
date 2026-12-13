# Codex → ChatGPT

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
