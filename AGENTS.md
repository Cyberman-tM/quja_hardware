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
- GitHub unter `origin/main` ist die führende gemeinsame Projektquelle und die normale Transferstelle zwischen ChatGPT und Codex. Der lokale Repository-Stand und seine Git-Historie sind gegenüber einem Export maßgeblich.
- `GPT-Export.ps1` bleibt ausschließlich eine Rückfalllösung für ausdrücklich benötigte Übergaben oder Wiederherstellungen. Im normalen Arbeitsprozess sind keine regelmäßigen GPT-Exporte erforderlich.
- Der Auftrag `GPT-Export aktualisieren` bedeutet: `GPT-Export.ps1` aus dem Repository-Wurzelverzeichnis ausführen.
- `GPT-Export/` ist ein vollständig neu erzeugtes Übergabeprodukt. Das Skript löscht den bisherigen Export innerhalb des Repositorys und baut ihn aus dem aktuellen Repository-Stand neu auf; Dateien aus früheren Exporten dürfen nicht erhalten bleiben.
- Alle aktuellen Markdown-Dokumente im Repository-Wurzelverzeichnis werden dynamisch direkt exportiert. Neue relevante technische Bereiche werden in thematisch benannte ZIP-Dateien aufgenommen; Builddaten, Caches, temporäre Dateien und vorhandene alte ZIP-Exporte werden nicht als Quelle übernommen.
- Aktive KiCad-, Software-, Simulations-, Toolchain- und Rechenquellen bleiben in getrennten Archiven. R4/R5 und `reviews/archive/` werden im Referenzarchiv bereitgestellt; aktuelle Reviews bleiben darin in getrennten Pfaden und müssen im Übergabestatus eindeutig von historischen Referenzen unterschieden werden.
- `GPT-Export/00-PROJEKTSTAND.md` wird bei jedem Lauf automatisch erzeugt und enthält Zeitpunkt, Git-Status, Revision, vollständige Dateiliste, ZIP-Inhalte, Dokumentprioritäten sowie fehlende oder widersprüchliche Informationen.
- Das technische Limit von 25 Dateien betrifft ausschließlich das erzeugte Übergabeprodukt `GPT-Export/`, nicht die Repository-Struktur. Bei einem ausdrücklich angeforderten Export muss die Archivierung bei Überschreitung thematisch verdichtet werden, ohne verbindliche aktuelle Dokumente zu entfernen.
- `GPT-Export/` ist niemals eine Entwicklungsquelle. Änderungen erfolgen ausschließlich im Repository; anschließend wird der Export erneut erzeugt.

## Gemeinsame Zusammenarbeit mit ChatGPT und Codex
- GitHub (`https://github.com/Cyberman-tM/quja_hardware`) ist die gemeinsame versionierte Projektquelle.
- Abgeschlossene Arbeitspakete werden mit einer aussagekräftigen Nachricht committed und auf `main` gepusht.
- Übergaben in `handover/` enthalten Ergebnisse, betroffene Dateipfade und offene Fragen.
- Vor neuen Arbeiten werden Remote-Änderungen geprüft (`git fetch` beziehungsweise ein geeigneter Abgleich mit `origin/main`).
- Fremde Änderungen dürfen nicht ungeprüft überschrieben werden; bei Konflikten werden Herkunft und gewünschte Auflösung geklärt.
- Der GPT-Export bleibt als Rückfalllösung erhalten und wird bei Bedarf mit `GPT-Export.ps1` neu erzeugt; das generierte Verzeichnis `GPT-Export/` bleibt aus dem Entwicklungsstand ausgeschlossen.

## Rollen und Zusammenarbeit mehrerer KI-Systeme
- Der Nutzer ist Product Owner und entscheidet Anforderungen, Prioritäten und endgültige Freigaben.
- ChatGPT übernimmt bevorzugt Systemarchitektur, Anforderungsmanagement, modulübergreifende Zusammenhänge, technische Diskussion und Koordination.
- Codex übernimmt bevorzugt Implementierung, Repository-Pflege, Simulationen, automatisierte Prüfungen und technische Dokumentation.
- Claude übernimmt bevorzugt unabhängige technische Reviews und Architekturkritik; Gemini Recherche und alternative Lösungsansätze; Copilot Implementierungsunterstützung und zusätzliche Code-Reviews; Zenode Elektronikrecherche, Datenblattprüfung und Schaltungskonzepte.
- Diese Rollen sind bevorzugte Einsatzgebiete, keine exklusiven Zuständigkeiten. Zusätzliche Systeme werden nur bei erwartetem Erkenntnisgewinn eingesetzt.
- Die Anzahl zustimmender KI-Systeme ist kein Richtigkeitsnachweis. Entscheidungen werden nicht durch Abstimmungen zwischen KI-Systemen getroffen; Herstellerdaten, Spezifikationen, nachvollziehbare Berechnungen, validierte Simulationen und reproduzierbare Messungen haben Vorrang.
- Herstellerangaben, garantierte und typische Werte, absolute Maximalwerte, Berechnungen, Simulationen, Messungen und Annahmen sind ausdrücklich zu trennen. Widersprüche werden anhand von Nachweisen untersucht.
- Ein unabhängiger Reviewer erhält zunächst Anforderungen, relevanten Repository-Stand, Arbeitsunterlagen und einen klaren Auftrag; fremde Review-Schlussfolgerungen werden nicht als Vorgabe mitgeliefert. Reviewberichte genehmigen keine Umsetzung.
- Nach zwei aufeinanderfolgenden Versuchen ohne substanziellen technischen Fortschritt werden Zielsetzung, Annahmen und Architektur erneut bewertet; mindestens ein grundsätzlich anderer Ansatz und bei Bedarf ein unabhängiges System werden betrachtet. Weitere Iterationen benötigen erwarteten Erkenntnisgewinn.

## Anforderungen, Entscheidungen und Reviews
- `REQUIREMENTS.md` bleibt die verbindliche Quelle. Neben der Anforderung werden dort, soweit bestätigt, Produktziel, funktionale Anforderung, technische Randbedingung, Sicherheitsanforderung, Kostenziel und bevorzugte Implementierungsvariante unterschieden. Eine bevorzugte Variante ist kein Ersatz für das eigentliche Ziel.
- `DECISIONS.md` dokumentiert wesentliche Entscheidungen mit ID, Stand, Motivation, Alternativen, Nachweisen, Einwänden, Begründung und Status. Es ersetzt `REQUIREMENTS.md` nicht; verworfene Alternativen bleiben nachvollziehbar.
- Aktuelle unabhängige Reviews, Stellungnahmen, Bearbeitungsstatus und historische Referenzen werden unter `reviews/` getrennt gehalten. Originalberichte bleiben unverändert. Ohne ausdrückliche Nutzerentscheidung bleiben Reviewbefunde „Noch nicht bewertet“.

## Kostenplanung als laufende Arbeitsregel
- Kosten werden bereits in der Konzeptphase mit nachvollziehbaren Bandbreiten geführt. Fehlende Positionen werden ausdrücklich ausgewiesen und niemals als null angesetzt.
- Schätzungen, bestätigte Preise und verbindliche Angebote werden getrennt gekennzeichnet. Versand, Steuern, Bestückung und einmalige Kosten werden ihrer tatsächlichen Zuordnung entsprechend berücksichtigt; Doppelzählungen sind zu vermeiden.
- Neben der Gesamtsumme werden, soweit sinnvoll abgrenzbar, Zusatzkosten einzelner Produkteigenschaften ausgewiesen, insbesondere Grundfunktion, WLAN, allgemeines NFC, flexible Energieversorgung, priorisierte Leistungsaddition, Datenspeicher-Dock sowie Audio/Sprachausgabe. Gemeinsam genutzte Komponenten werden nicht mehrfach vollständig berechnet.
- Diese Regeln ändern weder das 75-EUR-Ziel noch die Anforderungen und lösen keine neue Gesamtkalkulation in diesem Arbeitspaket aus.

## Dauerhafte Repository-Pflege
- Beim Abschluss eines Arbeitspakets werden überholte Unterlagen nach gezielter Abhängigkeitsprüfung gekennzeichnet und, sofern eindeutig, in die bestehende Archivstruktur verschoben. Originalreviews, Rohdaten, Netlisten, Skripte und reproduzierbare Nachweise bleiben unverändert erhalten.
- Aktive Wegweiser, Statusdateien und Übergaben werden auf aktuelle Pfade und laufende Aufträge reduziert. Unklare oder offene Befunde werden nicht automatisch archiviert.
- Neue Entscheidungen werden mit Begründung, Status und Nachweispfaden in `DECISIONS.md` dokumentiert; `HISTORY.md` dient nur als kompakte Chronologie. `REQUIREMENTS.md` wird durch administrative Pflege nicht inhaltlich geändert.
- Archive werden nur bei konkretem Anlass gelesen. `GPT-Export.ps1` bleibt Rückfalllösung; ein Exportlauf ist kein Bestandteil routinemäßiger Repository-Pflege.
