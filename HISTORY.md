# Projektchronik – wesentliche R6-Wechsel

`DECISIONS.md` bleibt die maßgebliche Entscheidungshistorie; `REQUIREMENTS.md`
bleibt die verbindliche Anforderungsquelle. Diese Datei ist nur ein kompakter
Wegweiser durch größere Richtungswechsel. Vollständige Nachweise bleiben unter
den genannten Pfaden und in der Git-Historie erhalten.

| Datum | Wechsel und Einordnung | Entscheidungs-ID | Nachweis / vollständige Commit-SHA |
|---|---|---|---|
| 2026-12-11 | R6-Anforderungen wurden als vorrangige Quelle festgelegt; A1-Hardware bleibt unverändert. | D-R6-001, D-R6-002 | `REQUIREMENTS.md`, `DECISIONS.md`; `82e7eb3cd3f99c1e5e3f3709e32ab7f0186c9c12` |
| 2026-12-11 | Sieben logische LED-Kanäle, allgemeines NFC Type 2/4 und passive Zwei-Karten-Pyramide wurden bestätigt. | D-R6-004, D-R6-006, D-R6-007 | `REQUIREMENTS.md`, `DECISIONS.md`; `82e7eb3cd3f99c1e5e3f3709e32ab7f0186c9c12` |
| 2026-12-12 | Sechs AA in Reihe waren eine vorläufige elektrische Planungsbasis. Der Ansatz ist durch die spätere 1S-Akkuentscheidung überholt, nicht technisch umgeschrieben. | D-R6-009 | `reviews/archive/R6-superseded/`; `55cf4659f37ba155e74179cd5386b0187385db3d` |
| 2026-12-13 | Ein geschütztes, austauschbares 1S-Pack mit gemeinsamem USB-C und PowerPath/Supplement wurde als aktuelle Planungsbasis bestätigt. LiFePO₄ ist bevorzugt; Li-Ion bleibt Rückfalloption. | D-R6-012 | `REQUIREMENTS.md`, `POWER-BUDGET-R6.md`, `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md`; `3be2e2aa3d0a889f368843dd22f0f672ab25aa47` |
| 2026-12-13 | Der erste M05-PowerPath-Schaltplan und danach die USB-Arbeitsvariante wurden erstellt. Beide bleiben technische Entwürfe und sind blockiert für Freigabe. | – | `m05-akku-powerpath-entwurf/`, `M05-AKKU-POWERPATH-ENTWURF-R6.md`; `ebe1231dd5ab76e1269a5198cd69fc57d60134db`, `d24cb84a16a81d23aca14c9fd7d94010a07ad814` |
| 2026-12-13 | AP2a verglich genau zwei USB-/Ladecontroller-Varianten. Variante B ist nur plausiblere Arbeitsbasis; es gibt keine Bauteil- oder Architekturfreigabe. | – | `M05-USB-INTEGRATIONSVERGLEICH-R6.md`; `6f1e66b5dfe70406c70fc85bb8fdd9526874a156` |

## Überholte Arbeitsunterlagen

Die frühere Dreiquellen-Leistungsaddition und die AA-/M07-Arbeitsbasis sind
durch D-R6-012 überholt. Die Originaltexte wurden am 2026-12-13 unverändert
nach `reviews/archive/R6-superseded/` verschoben. Rohdaten, Testprojekte,
Skripte und reproduzierbare Nachweise bleiben an ihren bisherigen Pfaden.
Die Archivierung ist keine technische Bewertung und ändert keine Anforderung.

## Einordnung der Chronik

- **Überholt:** Der frühere AA-/Dreiquellenansatz wurde durch D-R6-012 ersetzt;
  historische Nachweise bleiben unverändert auffindbar.
- **Fehlender Nachweis / blockiert:** Ein Modell- oder Testlauf, der eine
  Funktion nicht belastbar nachweist, wird nicht als Freigabe geführt. Das gilt
  beispielsweise für die M05-Reglerpfade und den weiterhin offenen AP2a-
  Integrationsvergleich.
- **Zurückgestellt:** Die diskrete CV/CC-Entwicklung und LT3033-Arbeiten sind
  nicht gelöscht, aber gegenüber der aktuellen Akku-/USB-Planung zurückgestellt.
- **Technisch ungeeignet oder zu komplex/teuer:** In der vorliegenden Chronik
  wird diese Einordnung nur verwendet, wenn sie in `DECISIONS.md` oder einem
  Nachweis ausdrücklich begründet ist; unbekannte Gründe werden nicht ergänzt.
