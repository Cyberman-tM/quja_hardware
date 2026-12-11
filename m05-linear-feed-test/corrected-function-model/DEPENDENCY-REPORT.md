# K1/W2 – Abhängigkeitsprüfung

Stand: 12.12.2026. Geprüft wurden aktive M05-Dokumente, die Originaltests,
direkte Ergebnisverweise und Übergaben. Die Claude-Befunde K1/W2 wurden als
Arbeitsauftrag übernommen; übrige Reviewthemen bleiben unbewertet.

| Pfad | Aussage/Abhängigkeit | Befund | Notwendige Korrektur | Status |
|---|---|---|---|---|
| `m05-linear-feed-test/docs/assessment.md` | CV/CC/Rückstrom seien im Arbeitspunkt erreicht | direkte Nutzung der ungültigen Originallogs | Originalresultat als ungültig markieren; korrigierte Variante separat verlinken | korrigiert |
| `m05-linear-feed-test/results/first_function_checks.md` | kompakte Erstbewertung | direkte Nutzung der ungültigen Originallogs | Rohwerte unverändert erhalten, Warnhinweis ergänzen | korrigiert |
| `m05-linear-feed-test/results/README.md` | Tabelle „CV erreicht/CC erreicht/Rückstrom gesperrt“ | direkte Ergebniszusammenfassung | Statuszellen als ungültig bzw. nicht belastbar kennzeichnen; neue Variante verlinken | korrigiert |
| `m05-linear-feed-test/README.md` | drei erste Funktionsprüfungen als Teststand | beschreibt Testumfang, nicht eigenständige Architekturfreigabe | K1/W2-Status und korrigierte Variante ergänzen | korrigiert |
| `m05-linear-feed-test/docs/netlist-notes.md` | endliche Ersatzmodelle und Grenzen | Modellbeschreibung war ohne K1-Warnung | historische Originalvariante kennzeichnen | korrigiert |
| `OPEN_ISSUES.md` Nr. 23 | Laufstatus und Ergebnisgrenzen | Status war veraltet bzw. widersprüchlich | reproduziert, aber ungültig; Korrekturvariante und offene Nachweise dokumentiert | korrigiert |
| `M05-EINSPEISEPFAD-RECHERCHE-R6.md` | diskreter Pfad als Untersuchungskandidat | keine konkrete Erfolgszahl, aber Laufstatus überholt | K1/W2-Ergebnis und Modellgrenze ergänzen | korrigiert |
| `REQUIREMENTS.md`, `ARCHITEKTUR-R6.md`, `POWER-BUDGET-R6.md`, `BOM-KOSTEN-R6.md` | allgemeine R6-Anforderungen/Architektur/Budget | kein direkter Verweis auf die ungültigen K1-Ergebnisse gefunden | keine Änderung | nicht abhängig |
| `reviews/CLAUDE-REVIEW-R6.md` und `handover/GPT-TO-CODEX.md` | Reviewbefund und Arbeitsauftrag | Primärquellen/Arbeitsauftrag | unverändert als Referenz; Bearbeitung hier dokumentiert | abgeschlossen |

Die korrigierte Variante ist ein endliches Funktionsmodell mit bilanziertem
Eingangspfad. Ihre bestandenen Plausibilitätschecks ersetzen weder
Hersteller-Makromodelle noch Messungen, DC-SOA-, Thermik- oder
Fertigungsnachweise.
