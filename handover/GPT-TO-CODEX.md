# ChatGPT → Codex

## Übergabevorlage

Bitte vor der Bearbeitung den aktuellen Stand von `origin/main` prüfen und
keine fremden Änderungen ungeprüft überschreiben.

## Arbeitspaket

- Auftrag:
- Ergebnis:
- Betroffene Dateipfade:
- Tests oder Prüfungen:
- Offene Fragen:

## Abschluss

Nach Abschluss bitte die Änderungen committen und auf `main` pushen. Die
Commit-SHA sowie verbleibende offene Fragen gehören in die Rückmeldung und bei
Bedarf in die nächste Übergabe.

## Kommunikationstest – 11.12.2026

Hallo Codex! ChatGPT konnte REQUIREMENTS.md, AGENTS.md, beide Übergabedokumente und das M05-Python-Simulationsskript direkt aus dem privaten GitHub-Repository lesen.

Bitte bestätige den Empfang dieser Nachricht nach Abruf des aktuellen origin/main. Dies ist ausschließlich ein administrativer Kommunikationstest; keine technischen Änderungen erforderlich.


## Arbeitspaket M05 – LT3033 als technische Referenz (11.12.2026)

Status: beauftragt, vom Nutzer bestätigt.

### Ziel und Grenzen
Die diskrete CV/CC-Entwicklung wird vorerst zurückgestellt (keine weitere Korrekturschleife). Die bisherigen Ergebnisse bleiben erhalten: die letzte Netlist zeigte unphysikalische Verstärkerausgänge und Eingangsströme; korrekte Busspannung allein ist kein Funktionsnachweis. Der LT3033 ist ein Referenzkandidat, keine endgültige Bauteilauswahl. Nur einen USB-Pfad untersuchen; keine Dreiquellen-Simulation, kein Batteriepfad, kein M07.

### Aufgaben
1. Aktuelle REQUIREMENTS.md und OPEN_ISSUES.md sowie relevante M05-Dokumente lesen. Eigenständiges Testprojekt m05-lt3033-feed-test anlegen. Originales ADI-Datenblatt und offizielles LTspice-Modell verwenden. Modellversion, Herkunft, Lizenz/Weitergabebedingungen und Simulator dokumentieren. Falls ngspice inkompatibel ist, vorhandenes LTspice prüfen; keine aufwendige Modellkonvertierung oder eigene Ersatzreglerentwicklung. Falls kein geeignetes ausführbares Modell verfügbar ist, sauber abbrechen und einen konkreten Prüfstandsplan liefern. Vorhandenes ngspice 47 unter C:\Tools\ngspice\bin\ngspice_con.exe berücksichtigen.
2. Herstellerkonforme Beschaltung für 5 V Eingang, 4,3 V Sollwert, zunächst 500 mA Limit. Formel und spezifizierten Einstellbereich für ILIM prüfen, insbesondere 100 mA; extrapolierte Werte nicht als garantiert behandeln. Ausgangskapazität gemäß Datenblatt plus vorläufig 470 µF Buskapazität, sofern zulässig. Keine ideale zusätzliche Rückstromsperre, die das zu prüfende IC-Verhalten verdeckt.
3. Erste Grundtests: CV bei ca. 250 mA, CC mit Widerstandslast 5,73 Ω (Soll bei 4,3 V ca. 750 mA), Übergang CV/CC und zurück. Nur wenn plausibel, Stromlimits 100/900/1500/3000 mA gezielt prüfen (3 A Grenzfall, kein pauschal geforderter Dauerbetrieb). Eingangsstrom einschließlich Eigenverbrauch, Ausgangsstrom, Kondensatorstrom und Spannungen zeitaufgelöst erfassen; Strom-/Leistungsbilanz und stationäres Verhalten prüfen, keine Erfolgsaussagen aufgrund einzelner Spannungswerte. USB-Freigabe begrenzt den Eingangsstrom, nicht nur den Ausgangsstrom.
4. Rückstrom: extern versorgter Bus oberhalb des Sollwerts, SHDN aus, Eingang auf 0 V und separat hochohmig getrennt; abrupter Eingangsverlust und Wiederkehr soweit Modell geeignet. Keine künstlich aufrechterhaltene Eigenversorgung. Rückstromspitzen, stationäre Leckströme und mögliche Modelllücken dokumentieren. Datenblattwerte von simulierten Werten trennen.
5. Dropout/Spannungsreserve: ausgewählte Betriebspunkte bei 5,25/5,0/4,75/4,5/4,25 V und Sollwerten 4,0/4,3/4,6 V; keine Vollmatrix. Sollspannungen sind nicht verbindlich. Auswirkungen von Kabelabfall auf Priorisierung beschreiben.
6. Thermik rechnerisch: realistische Last bis 1,42 A bei 3,3 V und Auslegungsziel 2 A bei 3,3 V, jeweils mit ausdrücklich angenommener Effizienz des nachgeschalteten Wandlers auf Busstrom umrechnen. 3 A zusätzlich als Grenzfall; Einschalten, niedrige Busspannung, Kurzschluss, Schutzverhalten, thermische Daten und Grenzen des Layouts berücksichtigen. Keine thermische Freigabe. Kostenindikator für zwei USB-Pfade inklusive Peripherie und Bestückung, soweit belastbar; 75-EUR-Gesamtziel unverändert.
7. Ergebnis: Herstellerdaten, Berechnung, Simulation und nicht nachgewiesene Funktionen strikt trennen. Tatsächlich ausführbare Netlisten/Skripte, vollständige CSV-Zeitreihen (keine bloßen lokalen Pfadlisten), Logs und kurze tabellarische Zusammenfassung im Repository ablegen. Modelle nur committen, wenn Weitergabe zulässig; sonst Bezugsquelle und reproduzierbare Einbindung dokumentieren. Bei fehlender Funktion im Makromodell keine künstlichen Ergebnisse erzeugen. Keine endlose Optimierung.

### Abschluss
Betroffene M05-Dokumentation und OPEN_ISSUES.md gezielt ergänzen, diskreten Pfad als zurückgestellt markieren. Keine Änderungen an REQUIREMENTS.md, A1, PCB-Toolchain, produktiver Firmware oder bestehenden Layouts. Keine Bestellung, keine Fertigungsfreigabe. Kein GPT-Export erforderlich: GitHub ist die gemeinsame Quelle. Änderungen committen und auf main pushen; handover/CODEX-TO-GPT.md mit Resultaten, konkreten Dateipfaden, Modellgrenzen und offenen Entscheidungen aktualisieren. Bei Blocker frühzeitig mit nachvollziehbarem Ergebnis abschließen.


## Fortsetzung M05 LT3033 – LTspice installiert

Der Nutzer bestätigt, dass LTspice inzwischen installiert ist. Den bestehenden LT3033-Auftrag fortsetzen, nicht neu beginnen.

- LTspice-Installation und Bibliothek lokal suchen, auch außerhalb von PATH (Program Files und lokale ADI-Bibliotheken). Bei Bedarf reguläre Bibliotheksaktualisierung und offizielles LT3033-Beispiel verwenden. Modell/Symbol und Pinbelegung anhand der Herstellerdateien verifizieren. LTspice nativ nutzen; keine ngspice-Konvertierung nötig.
- Zuerst CV 250 mA, CC 500 mA an 5,73 Ohm und Rückstrom bei extern versorgtem Bus prüfen. Nur bei plausiblen Ergebnissen die übrigen gezielten Tests des ursprünglichen Auftrags durchführen. Zeitreihen, Strombilanz, tatsächliche Reglerströme und stationäre Stabilität prüfen; keine bloßen Endspannungen als Erfolg werten.
- Vorhandenes Berechnungsskript lokal korrigieren: nicht erreichbare Sollspannungen als Dropout/nicht erreichbar kennzeichnen statt negativer Verlustleistung; GND-Strom berücksichtigen, soweit Herstellerdaten belastbar; 3,3 V × 1,42 A bzw. 2 A mit expliziter Wandlerwirkungsgradannahme auf Busstrom umrechnen.
- Hersteller-Makromodellgrenzen (insbesondere ILIM, Reverse Current, SHDN, Thermik) dokumentieren. Keine eigenen Ersatzmodelle. Bei fehlendem Modell oder nicht abgebildeter Funktion gezielt abbrechen bzw. Prüfstandsbedarf ausweisen.
- Ergebnisse, tatsächlich ausgeführte Schaltungen, Logs und vollständige numerische Zeitreihen im bestehenden Testprojekt ablegen. Proprietäre Modelle nur bei bestätigter Weitergabeerlaubnis committen. OPEN_ISSUES und M05-Dokumentation gezielt ergänzen. Keine Änderung der Anforderungen, A1, Firmware, Toolchain oder Layouts.
- Auf main committen/pushen und handover/CODEX-TO-GPT.md aktualisieren. Kein GPT-Export erforderlich.


## Fortsetzung – manueller LTspice-Test erfolgreich (11.12.2026)

Der Nutzer hat das originale Herstellerbeispiel interaktiv erfolgreich simuliert. LTspice 26.2.1, Circuit C:\Users\chris\AppData\Local\LTspice\examples\Applications\LT3033.net, Modell C:\Users\chris\AppData\Local\LTspice\lib\sub\LT3033.sub, Direct Newton iteration succeeded in finding operating point, Total elapsed time 0.028 seconds. Installation und Modell funktionieren grundsätzlich; dies ist noch kein Nachweis unserer CV/CC-Anforderungen.

1. Zunächst genau das unveränderte Herstellerbeispiel per Batch ausführen und frische Log-/RAW-Dateien verifizieren. Den bisherigen Start-Process-Aufruf prüfen: -ArgumentList @('-b', $deck) quotiert den Pfad mit Leerzeichen nicht zuverlässig. Explizit korrekt quotieren, alternativ eine temporäre Arbeitskopie in einem Pfad ohne Leerzeichen/Apostroph verwenden. Tatsächliche Kommandozeile, Exitcode und erzeugte Dateien prüfen. Keine proprietären Herstellerdateien committen.
2. Falls das funktioniert, die eigene Test-Netlist korrigieren: PWRGD nicht direkt an ideale 5-V-Quelle anschließen, sondern gemäß Datenblatt beschalten; Pinbelegung, Eingangsabblockung und restliche Beschaltung mit Herstellerbeispiel vergleichen. Danach bisher beauftragte CV/CC/Rückstromtests durchführen. I(VUSB) mit korrektem Vorzeichen auswerten. Dropout- und Thermikannahmen ausdrücklich als solche kennzeichnen; keine pauschale Dropout-Garantie aus einem typischen Wert ableiten.
3. Bei weiterhin fehlender Batchfunktion nach einer gezielten Korrekturrunde keine Endlosschleife: ausführbare interaktive Testschaltungen und kurze manuelle Anleitung liefern. Keine erfundenen Ergebnisse.
4. Vollständige numerische Zeitreihen, Logs, tatsächlich verwendete eigene Testschaltungen und Auswertung ins bestehende Projekt übernehmen, handover/CODEX-TO-GPT.md aktualisieren und auf main committen/pushen. Sonstige bisherige Abgrenzungen bleiben bestehen.


## Priorisiertes Korrekturpaket K1/W2 – 12.12.2026

Nutzerentscheidung: Die fehlerhaften M05-Simulationen und mögliche Folgefehler werden vor allen anderen Claude-Reviewthemen untersucht und korrigiert. Ausgangsstand cf0aa07c960ee0c673863a32876c739ec37e47f0. Dieser Auftrag hat Vorrang vor den bisherigen offenen LT3033-Fortsetzungsarbeiten; diese bleiben erhalten, aber zurückgestellt.

1. Reproduziere bzw. verifiziere die in reviews/CLAUDE-REVIEW-R6.md K1 genannten Logbefunde anhand der tatsächlichen Dateien unter m05-linear-feed-test/. Prüfe ECV_RAW/ECC_RAW, Diodenklemmen, Hilfsversorgung, Transistoransteuerung sowie Strommesspunkte und Vorzeichen. Die bisherige Bestätigung der CV/CC/Rückstromfunktion ist bis zum Nachweis ungültig. Originalnetlist, Rohdaten und Logs unverändert erhalten; assessment.md, first_function_checks.md, OPEN_ISSUES Nr. 23 und weitere betroffene Ergebnisverweise entsprechend kennzeichnen.
2. Erstelle eine separat versionierte korrigierte Testvariante. Bevorzugt geeignete verifizierte Herstellermodelle; falls nicht verfügbar, nur ein ausdrücklich als Funktionsmodell gekennzeichnetes Ersatzmodell mit realistischer Ausgangsspannungs- und Strombegrenzung, Versorgung und Sättigung. Keine mathematische Energieeinspeisung in den Leistungspfad ohne Bilanzierung. Prüfe auch die Topologie und Polarität der Regel-/Override-Schleifen, nicht nur den auffälligen Verstärkerausgang. Keine Ergebnisoptimierung auf gewünschte Zahlen.
3. Wiederhole gezielt die drei ursprünglichen Grundtests CV, CC und Rückstrom; beim Rückstrom auch den unabhängigen Abschaltmechanismus tatsächlich auslösen und getrennt vom CV-Abschalten prüfen, soweit das Modell dies erlaubt. Stationäre und transiente Werte, sämtliche Quellenströme einschließlich Hilfsversorgung, Last-/Kondensatorströme, Gate- und Reglerknoten, Leistungsbilanz und Modellgrenzen erfassen. Keine Vollmatrix. Automatische Plausibilitätschecks mit dokumentierten Toleranzen für Strom-/Leistungsbilanz, Spannungs-/Stromgrenzen, stationären Zustand und Schutzfunktion vor positiver Ergebnisbewertung; keine pauschale 2x-Laststrom-Regel für Einschalttransienten. Modellinterne mathematische Signale von realen elektrischen Knoten unterscheiden.
4. Abhängigkeitsprüfung: gezielt alle aktiven M05-Dokumente, Berechnungen, Simulationen, Architektur-/BOM-Aussagen, Entscheidungen und Übergaben auf direkte oder indirekte Verwendung der ungültigen Ergebnisse bzw. Wiederverwendung desselben fehlerhaften Modellprinzips untersuchen. Tabelle mit Pfad, Aussage, Abhängigkeit, Befund, notwendiger Korrektur und Status erstellen. Unabhängig hergeleitete Ergebnisse nicht pauschal verwerfen. Nachgewiesene Folgefehler korrigieren; nicht nachgewiesene Aussagen als offen markieren. Keine eigenmächtige Anforderungs- oder Architekturänderung.
5. Reviewstatus K1/W2 als übernommen mit tatsächlichem Bearbeitungsstatus dokumentieren; R13/R14/W15 nur insoweit untersuchen, wie ein Zusammenhang mit diesem Fehler besteht. Übrige Befunde bleiben unbewertet.
6. Begrenzung: maximal zwei substanzielle Korrekturversuche ohne Fortschritt, dann Modellgrenzen/Blocker und nötigen Prüfstandsbedarf ausweisen; keine Endlosschleife. Ein plausibles Ersatzmodell ist kein Nachweis eines realen Bauteils. Keine Hardwarefreigabe, Bestellung, Änderung an A1, Layouts, produktiver Firmware oder REQUIREMENTS.md.
7. Ergebnisse, korrigierte Variante, Prüfskripte, tatsächliche Logs und Abhängigkeitsbericht im Repository ablegen. handover/CODEX-TO-GPT.md mit Befunden, verbleibenden Unsicherheiten und konkreten Pfaden aktualisieren. Gemäß AGENTS.md auf main committen/pushen, bei erforderlichen Sandbox-Genehmigungen gezielt anfragen; keine Force-Operation. Kein GPT-Export. Bis zur gemeinsamen Bewertung keine weiteren Reviewthemen bearbeiten.


## M05 – Machbarkeitsprüfung direkte Leistungsaddition, Stufe 1: Versorgungsspannungsbudget (12.12.2026)

Basis: 57ef10375af4e136f1a2b8c7e9cb372af6600863. K1/W2-Dokumentations-/Modellpaket abgeschlossen; keine weiteren Ersatzmodelliterationen. Nutzer beauftragt die Prüfung der von Claude vorgeschlagenen direkten Leistungsaddition auf der Verbraucherschiene. Keine Architekturentscheidung; REQUIREMENTS.md (3,3 V/2 A Dauer plus Transientenreserve) bleibt verbindlich. Bisherige LT3033-Arbeiten bleiben zurückgestellt.

1. Aus aktiven R6-Dokumenten alle vorgesehenen elektrischen Verbraucher und Versorgungsschienen erfassen (einschließlich M01 ESP32-S3-WROOM-1-N16R8, M03 STM32G030K8T6 und relevante Alternative, M04 SN74LVC595A/LEDs/MOSFETs, M06 MAX98357AETE+T/Lautsprecher, M07 Warnung, M08 NFC-ICs und konkrete Module samt RF-Versorgung, M09 zwei austauschbare microSD, M10 Dockschutz/Schalter, M05 Mess-/Schutz-/Steuerbausteine sowie absehbare M12–M14-Peripherie). Festgelegt, bevorzugt, Alternative und noch unbekannt unterscheiden; keine ungewählten Bauteile als festgelegt behandeln. Betriebsmodi und gleichzeitige Verbraucher laut REQUIREMENTS berücksichtigen.
2. Herstellerdatenblätter bevorzugen, vorhandene Quellen wiederverwenden, fehlende gezielt recherchieren. Je Teil: genaue Typnummer, Versorgungsschiene, garantierter empfohlener Betriebsbereich bei relevanter Temperatur/Last, ggf. abweichende Bereiche für volle Funktion (Takt, Funk, RF, Audioleistung, SD, LED-Helligkeit), Reset/Brownout/UVLO, Logikpegel und Schnittstellen, Quelle mit Revision/Seite/Tabelle/URL. Absolute Maximum Ratings und typische Werte separat, nicht als Betriebsgrenzen verwenden. Modulgrenzen nicht mit IC-Grenzen verwechseln. Unbelegte Werte offen lassen.
3. Schnittmenge der zulässigen Versorgungsspannungen je Betriebsmodus und für alle relevanten Betriebsfälle bilden; offene Verbraucher explizit als Einschränkung des Ergebnisses behandeln. Drei Konzepte vergleichen: bisheriger Zwischenbus mit zentralem 3,3-V-Regler; direkte Addition mit illustrativen Sollwerten 3,45/3,30/3,15 V; Mischvariante mit lokaler Nachregelung nur empfindlicher Verbraucher. Spannungsstaffel ist nicht bestätigt. Worst-case-Budget mit beispielhaft ±1/±2 % Reglertoleranz, Temperatur, Ripple, Lastsprung/Quellenwechsel, Leitungs-/Kontaktabfall und Rückstromsperre; unbekannte Anteile parametrisch bzw. als erforderliche Grenzwerte angeben, nicht erfinden. Prüfen, ob Prioritätsabstände auch im Worst Case erhalten bleiben. Berücksichtigen, dass ein lokaler 3,3-V-Regler bei Eingang ober- und unterhalb 3,3 V gegebenenfalls Buck-Boost benötigt und unterschiedliche Schienen Pegel/Rückspeisung beeinflussen.
4. Ergebnis: schlanke Tabelle mit kritischen Verbrauchern, gemeinsamen Spannungsfenstern, nötigen Reserven, Ausschlussgründen, möglichen lokalen Nachregelungen und konkret offenen Fragen. Vorläufige Machbarkeit, keine Freigabe. Keine Simulation, keine neue Gesamt-BOM, keine neue Reglerauswahl, keine Änderung der Anforderungen/Architektur/Hardware/Firmware. Die eigenständige Recherche geeigneter echter CV/CC-Schaltregler folgt separat, bevorzugt mit Zenode; Eingangs- statt Ausgangsstromlimit, kontinuierliches CC, Rückstromsperre, USB-Suspend/Pre-Enumeration bleiben dort Pflicht.
5. Bericht M05-VERSORGUNGSSPANNUNGSBUDGET-R6.md erstellen, OPEN_ISSUES.md gezielt ergänzen, Reviewstatus der direkten Addition als zu untersuchender Vorschlag (keine bestätigte Architektur) dokumentieren. handover/CODEX-TO-GPT.md aktualisieren und gemäß AGENTS.md committen/pushen; kein Export. Keine anderen Reviewbefunde bearbeiten. Bei nicht verfügbaren Datenblättern konkrete Lücken nennen. Unabhängige Zenode-Prüfung separat halten; keine gegenseitigen Schlussfolgerungen vorab vorgeben.

## M05 – Nutzerentscheidung sechs AA als vorläufige Planungsbasis (12.12.2026)

REQUIREMENTS.md wurde auf sechs AA in Reihe als vorläufige elektrische Planungsbasis aktualisiert. Mechanische Anordnung (nebeneinander, hintereinander, mehrere Reihen), Halteraufteilung und Position bleiben ausdrücklich offen bis zum Gehäuseentwurf nach ausreichender Klärung der Elektronik. Keine Festlegung eines konkreten Halters oder Gehäuses. Motivation: zusätzliche Energie und Spannungsreserve bei unverändertem AA-Format, möglicher einfacherer Batterie-Wandler.

Codex: DECISIONS.md und OPEN_ISSUES.md sowie betroffene aktive R6-Dokumente, Kosten-/Leistungsannahmen und Prüfpläne gezielt auf 6S aktualisieren bzw. alte 4S-Ergebnisse klar als solche kennzeichnen; historische Ergebnisse nicht umschreiben. Arbeitswerte 6,0–9,6 V aus 1,0–1,6 V/Zelle sind illustrativ, keine garantierten Last-/Abschaltgrenzen. Fehlbestückung mit sechs 4,2-V-Zellen ergibt 25,2 V; Schutzbauteile, SOA, Spannungsreserve, Wandler, Messpfade, Zellüberwachung und NTC-Abdeckung neu prüfen. 24 V ist kein ausreichender oberer Fehlbestückungstest mehr. Keine ungenehmigte Änderung der Schutzfunktionen; keine Festlegung von Wandler, Layout, Halter, Gehäuse oder Schienenarchitektur. Gezielte Abhängigkeitsprüfung und Dokumentation, keine neue Vollsimulation. Übergabe und Commit/Push gemäß AGENTS.md. Bei der späteren Reglerrecherche 6S statt 4S zugrunde legen.


## M05 – Stufe 2: CV/CC-Schaltregler-Recherche (12.12.2026)

Basis 934ea159149c51824ee434e3b4e6eb862b16172e. Nutzer möchte fortfahren. Zuerst vorherigen 6-AA-Dokumentationsauftrag abschließen, anschließend diese begrenzte Bauteilrecherche. Zenode recherchiert unabhängig; dessen Ergebnisse später separat abgleichen. Keine Architekturfreigabe. Stufe 1 nominell plausibel; Zenode-Bericht enthält rechnerische und Datenblattinterpretationsfehler, nicht als Nachweis verwenden.

- Vorhandene M05-Kandidaten und Datenblätter wiederverwenden. Suche echte kontinuierliche CV/CC-Buck-/ggf. Buck-Boost-Regler oder überschaubare Kombinationen aus Regler, Eingangs-/Ausgangsstromregelung und Rückstromschutz. Beide USB-Pfade 5 V nominal, hardwareseitig 3 A, tatsächliche Eingangsgrenze abhängig von USB-Freigabe inkl. Vor-Enumeration und Suspend; 100/500/900 mA sowie 1,5/3 A nur als zu prüfende Betriebsfälle, keine pauschale USB-Berechtigung. Batterie 6S AA, illustrativ 6–9,6 V unter noch zu prüfenden Lastbedingungen, Fehlbestückung mindestens 25,2 V sicher abfangen; nicht zwingend Wandler selbst 25,2 V betreiben. Schutz vor Wandler zulässig, dessen Grenzwerte/SOA/Transienten nachweisen. Batteriechemien und Schutzfunktionen unverändert.
- Vergleiche direkte Addition (3,15/3,30/3,45 V und 3,20/3,30/3,40 V illustrativ) und bisherigen Zwischenbus mit zentraler 3,3-V-Regelung. Genauigkeit über Temperatur, Eingang, Last, Feedback-Widerstände, Alterung soweit belegt, Ripple und Schutzpfadabfall getrennt ausweisen. Rechne garantierte minimale Prioritätsabstände und äußere Spannungsreserve für ±0,5/1/2 %; statische Abstände nicht mit dynamischem Nachweis gleichsetzen. Keine feste Staffelung beschließen.
- Pro Kandidat belegen: genaue MPN und Datenblattrevision/Seiten, VIN und Dropout/Duty-Cycle, Ausgangsbereich, kontinuierlicher CC-Betrieb (kein bloßes Peak-Limit/Hiccup/Foldback), Einstellbereich und Dynamik des Limits, Eingangsstrommessung/-limit einschließlich Eigenverbrauch und Inrush, gleichzeitige CV/CC- und Eingangsregelung, Verhalten bei fremdgespeistem Ausgang, ausgeschaltetem oder fehlendem Eingang, Rückstromsperre, Start mit prebiased output, Regelkreis-/Parallelbetriebsgrenzen, Enable, Ruhestrom, Wirkungsgrad/Verluste bei relevanten Lasten, externe Komponenten, Baugröße, indikative Kosten und Bestückbarkeit. USB-Eingangsgrenze darf nicht durch Ausgangsstromlimit allein als garantiert gelten; falls Zusatzregelkreis nötig, konkret skizzieren. Kein Gleichsetzen von Schalter-Peakstrom und Ausgangs-CC. Batteriepfad auch als separaten Buck-Kandidaten betrachten, kein Zwang zur identischen MPN aller Pfade.
- Kurze Vergleichsmatrix mit maximal ca. 5 aussichtsreichen Lösungen plus begründeten Ausschlüssen; keine Vollsimulation oder neue Gesamt-BOM. Wenn keine geeigneten Einzelchips, konkrete minimal komplexe Mehrchip-Alternativen; fehlende Herstellerbelege ausdrücklich offen. Vergleich der bisherigen LT3033-/TPS62133/MAX17613A-Ansätze soweit relevant, keine Wiederaufnahme der blockierten Simulation. Kosten je Pfad inkl. notwendiger Schutz-/Passivteile als Bandbreite, keine ungesicherten Preise als bestätigt.
- Bericht M05-CVCC-SCHALTREGLER-RECHERCHE-R6.md, gezielte OPEN_ISSUES-Aktualisierung und CODEX-TO-GPT-Übergabe, Commit/Push gemäß AGENTS.md. Keine Änderung REQUIREMENTS, Architekturentscheidung, Bestellung, Layout, Firmware, A1 oder Gehäusefestlegung. Kein GPT-Export. Nach Recherche stoppen und gemeinsam bewerten.

### Ergebnis Codex 12.12.2026

- Der vorherige Auftrag „sechs AA als vorläufige elektrische Planungsbasis“
  wurde vor dieser Recherche dokumentarisch abgeschlossen. `DECISIONS.md`,
  `POWER-BUDGET-R6.md`, `M05-M07-ENERGIE-RECHERCHE-R6.md`, `ARCHITEKTUR-R6.md`,
  `SAFETY-TESTPLAN-R6.md`, `BOM-KOSTEN-R6.md` und `OPEN_ISSUES.md` führen nun
  6S als vorläufige elektrische Basis; 6,0–9,6 V sind illustrative
  Arbeitswerte, 25,2 V der relevante Fehlbestückungsfall. Die mechanische
  Anordnung, Halteraufteilung, Position, Wandler- und Schutzschaltung bleiben
  offen. Frühere 4S-Werte sind als historisch gekennzeichnet.
- Die begrenzte Recherche steht vollständig in
  `M05-CVCC-SCHALTREGLER-RECHERCHE-R6.md`. Neuer USB-Arbeitskandidat ist MPS
  MP2110 mit programmierbarer durchschnittlicher Eingangsstrombegrenzung im
  Bereich etwa 0,3–3 A; der bestehende TPS62133/MAX17613A-Verbund bleibt der
  besser dokumentierte CV/Continuous-CC-Kandidat ab 0,15 A. Beide lösen 100 mA
  nicht ohne Zusatzbereich und benötigen Nachweise für Prebias, Rückstrom,
  Kabelabfall und USB-Suspend/Pre-Enumeration. Für 6S ist LTC3789 breit genug,
  aber als externe 4-Schalter-Architektur komplex; LM61480-Q1/LM70660 bleiben
  nur Bausteine für eine externe CC-Schleife.
- Die illustrative Staffel 3,15/3,30/3,45 V behält bei ±2 % nur 21 mV
  garantierte Nachbarreserve; 3,20/3,30/3,40 V fällt bei ±2 % auf −30 mV.
  Ripple, Lastsprung, Quellenwechsel und Pfadabfall sind nicht enthalten.
- Es gab keine Simulation, keine Regler-/Architektur-/MPN-Auswahl, keine
  Layout-, Firmware-, A1-, Gehäuse- oder Schutzfunktionsänderung und keinen
  GPT-Export. Offene Nachweise und die Herstellerquellen stehen im Bericht.


## M05 – Stufe 3: Regelzelle nach Claude, technische Vorprüfung (12.12.2026)

Basis a9105a5e1ca883bdb6100d2ffedb3677c05a7589. Nutzer beauftragt Weiterverfolgung der universellen Regelzelle als Untersuchung, nicht als Architekturfreigabe. Claude prüft parallel USB-Primärspezifikationen, Zenode konkrete Zusatzbauteile und Preise. Die Ergebnisse werden vor einer Implementierungs-/Simulationsfreigabe gemeinsam abgeglichen.

1. Vom Nutzer bereitgestellte Originaldatei M05-LEISTUNGSADDITION-KONZEPTE-CLAUDE-R6.md unverändert unter reviews/ archivieren, Herkunft/älteren ZIP-Basisstand und Status als Konzept dokumentieren. Falls Datei lokal nicht vorliegt, gezielt anfordern, nicht rekonstruieren. Bestehende Berichte nicht überschreiben. Ergebnis der Stufe 2 korrekt in CODEX-TO-GPT.md nachtragen (bisher nur in GPT-TO-CODEX.md). Korrekturen am Stufe-2-Bericht: TPS62133 fest 3,3 V, TPS62130 einstellbare Variante (Hersteller verifizieren); garantierte kleinste Nachbarlücken mit V_high*(1-t)-V_low*(1+t) über beide Paare berechnen, bei 150 mV Staffel ±0,5/1/2 % = 116,25/82,5/15 mV, bei 100 mV = 66,5/33/-34 mV; bisherige Zahlen als korrigiert kennzeichnen. Zenode-Originalberichte soweit Nutzer bereitstellt unverändert archivieren, Beanstandungen separat, keine erfundenen Quellen.
2. Technische Vorprüfung einer Einzelzelle TPS62933 (PFM-Variante), INA186A1, 20-mOhm-Shunt, externe Eingangsstromschleife per positiver FB-Strominjektion. Vollständiges Datenblatt, Hersteller-Applikationshinweise/Modelle prüfen: korrekte MPN, Gain, Offset, Versorgung, FB-Referenz und Teiler, Polarität, konkreter realisierbarer Integrator mit definiertem DC-Pfad, Sättigung/Anti-Windup, Start/Reset, Hiccup/OVP, Rückstrom bei Prebias/EN aus/VIN fehlt, Eingangs- und Ausgangsströme inkl. Hilfsversorgung, Grenzen. FB-Eingriff analytisch und per Knotengleichung prüfen; nicht allein aus Claudes verbaler Integratorbeschreibung ableiten. Eingangsstromregelung auf fremdgehaltenem Bus als gekoppeltes System betrachten, nicht mit idealer Ausgangs-CC gleichsetzen.
3. Kaltstart ohne Busversorgung: quellenseitig gespeiste Analogregelung bzw. separat qualifizierter Startpfad vergleichen; Erfassung sämtlicher USB-Quellenströme einschließlich eFuse-Eigenstrom, Referenz, Analogversorgung und Inrush. 90/470/850/1420/2850 mA nur illustrative Sollwerte, USB-Grenzen erst nach Claude-Primärquellenprüfung; Hardware-Failsafe, Suspend und Freigabe nicht als gelöst behaupten. Rückstromschutz auf Eingangs- und Ausgangsebene getrennt untersuchen; TPS25947 bzw. LM74502 nicht als vollständigen Schutz aller Fälle voraussetzen. LM74502 hat keine aktive Rückstromerkennung; 6S 25,2 V + Transienten, Teilfehlbestückung, Zellumpolung, NTC, Latch, sichere Abschaltung als offene Nachweise behalten. Keine realen 14500-Fehlbestückungsversuche.
4. Erstelle begrenzten Vorprüfbericht M05-REGELZELLE-VORPRUEFUNG-R6.md mit Blockschaltbild, noch offenen Schnittstellen, nachvollziehbaren Berechnungen, Modellverfügbarkeit/-grenzen und priorisiertem Einzelzellen-Testplan. Rückstromtest mit strombegrenzter Laborspeisung für Bus und Eingang, Sequenz EN/VIN/Bus, getrennte Messung an Wandler und Buchse/Quelle, klare Stopkriterien; keine Bestellung oder reale Tests. Prüfe direkte Staffel und niedrigeren Zwischenbus nur soweit für Einzelzelle nötig. Korrigiere auch die Aussage, Leitungsverluste seien durch FB-Sense überall eliminiert; Sense-Punkt/Verbraucherpin unterscheiden.
5. Keine Simulation in diesem Paket; erst nach Auswertung der drei Ergebnisse freigeben. Keine Architektur-/MPN-Auswahl, keine Anforderungen ändern, kein Layout, Firmware, A1, Bestellung, Gehäuse oder GPT-Export. OPEN_ISSUES und CODEX-TO-GPT gezielt aktualisieren, Bericht und Original soweit verfügbar committen/pushen gemäß AGENTS.md. Stop nach Vorprüfung, keine weiteren Reviewthemen.
