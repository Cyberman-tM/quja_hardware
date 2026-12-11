# Arbeitsregeln – quja' Hardware

Dieses Repository ist ausschließlich für die physische klingonische Tastatur, ihre Firmware und Zubehör vorgesehen. Android- und Web-Tastatur sind separate Projekte. R6 ist der aktuelle Arbeitsstand; R4/R5 bleiben technische Referenzen.

## Kontext und Guthaben
- Zu Beginn nur REQUIREMENTS.md und OPEN_ISSUES.md lesen, danach ausschließlich aufgabenrelevante Dateien. Kein vollständiger Repository- oder Archivscan ohne konkreten Anlass.
- R4 ist technische Referenz, kein freigegebener Schaltplan. Neuere Entscheidungen in REQUIREMENTS.md haben Vorrang. R1–R3 sind historische Referenzen, keine Anforderungen.
- Vorhandene Datenblätter, Rechenwerte, Skripte und Ergebnisse wiederverwenden. Recherche nur bei konkreter Lücke, Widerspruch oder relevanter Preisänderung.
- Kleine, abgegrenzte Arbeitspakete; keine erneuten Gesamtberichte, FMEAs oder Komplettkalkulationen bei lokalen Änderungen. Betroffene Abschnitte und BOM-Zeilen gezielt aktualisieren.
- Entscheidungen nicht eigenmächtig rückgängig machen. Annahmen, Alternativen und offene Fragen explizit markieren. Herstellerdaten, Berechnung, Simulation und Messung unterscheiden.
- Nach einer Aufgabe kurze Zusammenfassung der Änderungen, betroffenen Dateien und verbleibenden Fragen. REQUIREMENTS.md nur bei bestätigter Nutzerentscheidung ändern; OPEN_ISSUES.md bei relevanten neuen Erkenntnissen aktualisieren.
- Kein Produktionslayout, keine Fertigungsfreigabe, Bestellung, destruktive Tests an realen Lithiumzellen oder irreversible eFuse-Programmierung ohne ausdrücklichen Auftrag.
- Sicherheitsfunktionen nicht zur Kostenreduktion entfernen. Vorhandene Schutzfunktionen dürfen bei nachgewiesener Gleichwertigkeit integriert werden.
- Keine ungefragte Umstrukturierung oder Änderung der Softwareprojekte. Bestehende KiCad-Projektpfade/Bibliotheken erhalten. Die unveränderten A1-Projekte und `pcb-toolchain` dürfen bei R6-Revisionen nicht verändert werden.
- Historische R4-Akku-/Ladeunterlagen liegen unter `reviews/archive/R4-battery-charger/`, R5-Dokumente unter `reviews/archive/R5-architecture/`; beide sind nicht standardmäßig zu lesen. Aktive R6-Einstiege sind `README.md`, `REQUIREMENTS.md`, `OPEN_ISSUES.md`, `ARCHITEKTUR-R6.md`, `GPIO-MATRIX-R6.md`, `POWER-BUDGET-R6.md`, `NFC-SELECTION-R6.md`, `BOM-KOSTEN-R6.md` und `SAFETY-TESTPLAN-R6.md`.

## Referenzen
R4 unter `hardware/quja-controller-r4/` (oder tatsächlicher vorhandener Pfad): ARCHITEKTUR-R4.md, GPIO-MATRIX.md, SPEICHER-UND-RECOVERY.md, PRUEFPLAN.md, BOM-KOSTEN.md, QUELLEN.md, RECHENWERTE.md, energie.py, kosten.py, kalkulationsbasis.json. Alte Revisionen unter `reviews/archive/`. Pfade sind Vorschläge, nicht Voraussetzung.

## GPT-Export
- Der Auftrag `GPT-Export aktualisieren` bedeutet: `GPT-Export.ps1` aus dem Repository-Wurzelverzeichnis ausführen.
- `GPT-Export/` ist ein vollständig neu erzeugtes Übergabeprodukt. Das Skript löscht den bisherigen Export innerhalb des Repositorys und baut ihn aus dem aktuellen Repository-Stand neu auf; Dateien aus früheren Exporten dürfen nicht erhalten bleiben.
- Alle aktuellen Markdown-Dokumente im Repository-Wurzelverzeichnis werden dynamisch direkt exportiert. Neue relevante technische Bereiche werden in thematisch benannte ZIP-Dateien aufgenommen; Builddaten, Caches, temporäre Dateien und vorhandene alte ZIP-Exporte werden nicht als Quelle übernommen.
- Aktive KiCad-, Software-, Simulations-, Toolchain- und Rechenquellen bleiben in getrennten Archiven. R4/R5 und `reviews/archive/` werden ausschließlich in `05-Historische-Referenzen.zip` bereitgestellt und müssen im Übergabestatus als historische Referenzen erkennbar bleiben.
- `GPT-Export/00-PROJEKTSTAND.md` wird bei jedem Lauf automatisch erzeugt und enthält Zeitpunkt, Git-Status, Revision, vollständige Dateiliste, ZIP-Inhalte, Dokumentprioritäten sowie fehlende oder widersprüchliche Informationen.
- Das technische Limit beträgt 25 Exportdateien; angestrebt werden höchstens 20. Bei Überschreitung muss die Archivierung thematisch verdichtet werden, ohne verbindliche aktuelle Dokumente zu entfernen.
- `GPT-Export/` ist niemals eine Entwicklungsquelle. Änderungen erfolgen ausschließlich im Repository; anschließend wird der Export erneut erzeugt.

## Gemeinsame Zusammenarbeit mit ChatGPT und Codex
- GitHub (`https://github.com/Cyberman-tM/quja_hardware`) ist die gemeinsame versionierte Projektquelle.
- Abgeschlossene Arbeitspakete werden mit einer aussagekräftigen Nachricht committed und auf `main` gepusht.
- Übergaben in `handover/` enthalten Ergebnisse, betroffene Dateipfade und offene Fragen.
- Vor neuen Arbeiten werden Remote-Änderungen geprüft (`git fetch` beziehungsweise ein geeigneter Abgleich mit `origin/main`).
- Fremde Änderungen dürfen nicht ungeprüft überschrieben werden; bei Konflikten werden Herkunft und gewünschte Auflösung geklärt.
- Der GPT-Export bleibt als Rückfalllösung erhalten und wird bei Bedarf mit `GPT-Export.ps1` neu erzeugt; das generierte Verzeichnis `GPT-Export/` bleibt aus dem Entwicklungsstand ausgeschlossen.
