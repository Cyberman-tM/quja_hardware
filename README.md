# quja' Hardware · R6

R6 ist der aktuelle Arbeitsstand für die physische Tastatur. R5-Dokumente
liegen als historische Referenz unter `reviews/archive/R5-architecture/`.

Aktive Einstiege:

- [REQUIREMENTS.md](REQUIREMENTS.md) – verbindliche Anforderungen
- [OPEN_ISSUES.md](OPEN_ISSUES.md) – aktuelle offene Punkte
- [ARCHITEKTUR-R6.md](ARCHITEKTUR-R6.md) – R6-Zielarchitektur
- [GPIO-MATRIX-R6.md](GPIO-MATRIX-R6.md) – vorläufiger Matrix-/GPIO-Stand
- [POWER-BUDGET-R6.md](POWER-BUDGET-R6.md) – Strom- und Leistungsbudget
- [NFC-SELECTION-R6.md](NFC-SELECTION-R6.md) – Type-2/Type-4-Auswahl
- [BOM-KOSTEN-R6.md](BOM-KOSTEN-R6.md) – R6-Kostenmodell
- [cost-model-r6.py](cost-model-r6.py) – reproduzierbare Summen der R6-Planrechnung
- [SAFETY-TESTPLAN-R6.md](SAFETY-TESTPLAN-R6.md) – Sicherheitsprüfplan
- [DECISIONS.md](DECISIONS.md) – zentrale Entscheidungsdokumentation
- [HISTORY.md](HISTORY.md) – kompakte Chronologie wesentlicher R6-Wechsel
- [handover/CODEX-TO-GPT.md](handover/CODEX-TO-GPT.md) – aktueller Übergabestand
- [handover/GPT-TO-CODEX.md](handover/GPT-TO-CODEX.md) – aktuelle Aufträge und Rückfragen
- [reviews/CLAUDE-REVIEW-R6-STATUS.md](reviews/CLAUDE-REVIEW-R6-STATUS.md) – Bearbeitungsstatus unabhängiger R6-Reviewbefunde
- [M04-LED-RECHERCHE-R6.md](M04-LED-RECHERCHE-R6.md) – LED-Arbeitsstand und Qualifikation
- [M06-AUDIO-RECHERCHE-R6.md](M06-AUDIO-RECHERCHE-R6.md) – Audio-Arbeitsstand und Qualifikation
- [M12-BEDIENELEMENTE-RECHERCHE-R6.md](M12-BEDIENELEMENTE-RECHERCHE-R6.md) – bestätigte Bedienelemente, Kandidaten und Qualifikation
- [M05-VERSORGUNGSSPANNUNGSBUDGET-R6.md](M05-VERSORGUNGSSPANNUNGSBUDGET-R6.md) – vorläufiges Versorgungsspannungsbudget und direkte Addition, Stufe 1
- [M05-CVCC-SCHALTREGLER-RECHERCHE-R6.md](M05-CVCC-SCHALTREGLER-RECHERCHE-R6.md) – begrenzte CV/CC-Schaltregler-Recherche, Stufe 2
- [M05-REGELZELLE-VORPRUEFUNG-R6.md](M05-REGELZELLE-VORPRUEFUNG-R6.md) – technische Vorprüfung der Claude-Regelzelle, Stufe 3
- [nfc-test-rp2040/README.md](nfc-test-rp2040/README.md) – separates M08-NFC-Testprojekt
- [hardware/quja-keymatrix-passive/README.md](hardware/quja-keymatrix-passive/README.md) – unveränderte A1-Arbeitsdateien
- [pcb-toolchain/README.md](pcb-toolchain/README.md) – aktive PCB-Toolchain

R4 unter `hardware/quja-controller-r4/` ist technische Referenz, kein aktueller
Freigabestand. Historische R4-Akku-/Ladeunterlagen und R5-Architekturdateien
liegen unter `reviews/archive/R4-battery-charger/` beziehungsweise
`reviews/archive/R5-architecture/`. Durch D-R6-012 überholte R6-Arbeitsberichte
liegen unter `reviews/archive/R6-superseded/`; historische Dateien werden nicht
als aktive Anforderungen eingelesen.

Es wurden keine A1-Produktionsdateien, Footprints, Platinenlayouts oder
Schaltpläne verändert.

Aktive Reviews und Stellungnahmen werden unter `reviews/` getrennt von den
historischen Archiven geführt. Originalberichte bleiben unverändert; ihre
technische Bewertung steht im jeweiligen Statusdokument. Vollständige frühere
Übergaben liegen unter `handover/archive/2026-12-13/` und sind nicht der aktive
Arbeitskanal.
