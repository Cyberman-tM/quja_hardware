# CLAUDE-REVIEW-R6 – Unabhängiges technisches Gesamtreview quja' Hardware R6

| | |
|---|---|
| Gutachter | Claude (Anthropic), unabhängiger Reviewer – weder Implementierer noch Mitentwickler |
| Datum | 11.12.2026 |
| Prüfgegenstand | Repository-Snapshot `quja_hardware-main.zip` (Download 11.12.2026, 23:33). Kein `.git`, daher **keine Commit-SHA** prüfbar. |
| Methode | Dokumenten- und Quellenanalyse, Nachrechnung, Auswertung der vorhandenen Simulationslogs. **Keine eigene Simulation, keine Messung, keine Live-Preis- oder Datenblattabfrage** (Werkzeuge auf dem Prüfrechner nicht vorhanden, siehe Kapitel 10). |
| Änderungen | Außer dieser Datei wurde nichts verändert. |

**Klassifikation der Befunde**

| Kürzel | Bedeutung |
|---|---|
| **[F]** | nachgewiesener Fehler: aus Repo-Inhalten belegbar |
| **[R]** | begründetes technisches Risiko: aus Rechnung oder Bauteilphysik abgeleitet, nicht gemessen |
| **[A]** | unbestätigte Annahme im Projekt |
| **[B+]** | bereits bekannter offener Punkt, **mit neuer Erkenntnis** |
| **[V]** | Verbesserungsvorschlag |
| *(GW)* | Gutachterwissen, nicht im Repo belegt: vor Verwendung am Datenblatt bzw. an der Spezifikation verifizieren |

---

## 1. Zusammenfassende Gesamtbeurteilung

Das Projekt ist **sauber dokumentiert und methodisch diszipliniert**: Herstellerdaten, Rechnung, Simulation und Messung werden getrennt, Ergebnisse werden nicht erfunden, und Sicherheitsfunktionen werden nicht der Kostenoptimierung geopfert. Das ist für ein KI-gestütztes Projekt ungewöhnlich gut.

Die **Gesamtarchitektur ist in dieser Form aber nicht stimmig**. Vier Punkte gefährden sie grundlegend:

1. **Kostenziel.** Das Ziel von 75 EUR je Tastatur ist mit der aktuellen Architektur nach Gutachterschätzung **um etwa 20–110 EUR überschritten** (Kapitel 6). Das Projekt vermeidet bewusst eine „Scheinsumme“. Dadurch fällt aber nicht auf, dass schon die sicher anfallenden Positionen das Ziel übersteigen: A1, 63 Tastenschalter, M05 mit 2× LT3033 und die Carrier-Bestückung.
2. **M05 – Leistungsaddition.** M05 ist der mit Abstand komplexeste und teuerste Block. Er löst ein Problem, dessen Existenz nie quantifiziert wurde: Das eigene Leistungsbudget kommt auf etwa 0,25 A (BLE) bis etwa 1,0–1,4 A (Spitze) bei 3,3 V. Die Anforderung von 2 A Dauerstrom und die Dreiquellen-Addition treiben Kosten, Thermik und Simulationsaufwand. Einen gemessenen Lastbedarf dafür gibt es nicht.
3. **Dock und Pyramide.** Mit Eigengewicht von 50–100 g und acht Phosphorbronze-Federstreifen ergeben sich rechnerisch **nur etwa 3–9 gf Kontaktkraft je Netz**. Damit sind weder zuverlässige SPI-Kontaktierung noch definierte Steckreihenfolge noch Datensicherheit beim Abheben erreichbar (K3, K4).
4. **Simulationsergebnisse.** Die als „bestätigt“ dokumentierten Funktionsprüfungen des diskreten M05-Linearpfads sind **physikalisch ungültig**: In den Logs fließen 19 A bis 142 A durch die Ersatzmodelle (K1). Im Handover wurde das erkannt, die Repo-Dokumente behaupten es weiterhin.

Ein Großteil der bisherigen Arbeit floss in **Konzeptverfeinerung vor Machbarkeitstests**. Die riskantesten Punkte lassen sich mit Entwicklungsboard, 3D-Druck und Labornetzteil in wenigen Tagen klären: Lastprofil, Dockkontakt, NFC durch das Dock und Funk-Koexistenz. Sie sind aber noch nicht getestet. Die Arbeitsreihenfolge M12 → M05/M07 → M13 → M14 beginnt mit dem risikoärmsten Modul (Kapitel 7).

**Gesamturteil:**
- Die **Grundidee ist machbar**: ESP32-S3 plus Scan-MCU, passive A1-Matrix, Audio, SD und NFC.
- **M05 in der geforderten Dreiquellen-Additionsform**, das **Dock mit Schwerkraftkontakt** und das **Kostenziel** sind in der aktuellen Kombination **nicht gleichzeitig erreichbar**.
- Empfohlen wird eine **Entscheidungsrunde mit dem Nutzer** (Kapitel 8, P1), bevor weitere Detailarbeit an M05 oder M14 erfolgt.

---

## 2. Kritische Befunde

### K1 [F] Die M05-Funktionsprüfungen des diskreten Linearpfads sind physikalisch ungültig, werden aber als „bestätigt“ geführt

- **Module:** M05
- **Quellen:** `m05-linear-feed-test/docs/assessment.md` („bestätigt den CV-Arbeitspunkt … bestätigt die CC-Begrenzung“), `results/first_function_checks.md`, `results/case_*.log`, `spice/m05_linear_feed.cir`, `OPEN_ISSUES.md` Nr. 23, `M05-EINSPEISEPFAD-RECHERCHE-R6.md`

**Begründung** (aus den Operating-Point-Ausgaben der Logs):

| Fall | Was das Log zeigt | Bedeutung |
|---|---|---|
| B (CC) | `vusb#branch = −19,42 A`; `src = 3,058 V` bei `in = 5 V` und `RIN = 0,1 Ω`; `ecv_raw#branch = −142,3 A`; `cvraw = 142 332 V`; Gates bei ~20 mV | Die USB-Quelle liefert **19,4 A**, die Last nur 0,50 A. Die P-MOSFETs sind voll durchgeschaltet (V_GS ≈ −5 V). Der „Strom-Limit“-Wert entsteht, weil ein Querstrom über QCC/QCV den Eingang über RIN herunterzieht. Das ist **keine CC-Regelung**. |
| A (CV) | `vcc#branch = 12,57 A`; `ecc_raw#branch = −24,97 A`; `isource_40 = −0,230 A` bei `iload_40 = +0,250 A`; `isource_80 = 0,178 A` | Die „ideale 5-V-Hilfsversorgung“ liefert 12,6 A. Der Quellstrom ist zum Messzeitpunkt **negativ** bzw. ≠ Laststrom. Die 4,30 V stammen aus dem Buskondensator während eines Einschwingvorgangs. |
| C (Rückstrom) | `cv = −48,8 V`, `cc = +56,6 V` bei 5-V-Versorgung; ±47–50 A durch die E-Quellen | Die Diodenklemmen versagen (RS = 2 Ω bei 47 A). Rückstrom „gesperrt“, weil die CV-Schleife abschaltet (Bus > Sollwert). Die **unabhängige** Rückstromabschaltung wird nicht getriggert (`src = 5 V`, `bus = 4,77 V`). |

`handover/GPT-TO-CODEX.md` stellt bereits fest: „die letzte Netlist zeigte unphysikalische Verstärkerausgänge und Eingangsströme“. **Neu** ist:
- die Quantifizierung oben;
- dass `assessment.md` und `first_function_checks.md` weiterhin „bestätigt“ behaupten;
- dass `OPEN_ISSUES.md` Nr. 23 noch „nicht ausgeführt“ schreibt.

**Auswirkung:** Wer diese Dateien liest (Menschen oder andere KI-Systeme), übernimmt ein falsches Funktionsergebnis.

**Empfehlung:**
- Die drei Ergebnisdateien und OPEN_ISSUES Nr. 23 als **„ungültig – unphysikalisches Ersatzmodell“** kennzeichnen.
- Für alle künftigen Simulationsläufe automatische Plausibilitätsprüfungen einführen:
  - Strombilanz I_in ≈ I_load + I_C (± Eigenverbrauch);
  - alle Verstärker- und Gate-Knoten innerhalb der Versorgung;
  - kein Quellstrom > 2× Laststrom.
- Ohne bestandene Prüfung gilt ein Lauf nicht als Ergebnis.

### K2 [R] Das 75-EUR-Ziel ist mit der aktuellen Architektur nicht erreichbar, und das ist schon jetzt ohne „Scheinsumme“ erkennbar

- **Module:** alle, besonders M02, M05, M08, M14
- **Quellen:** `BOM-KOSTEN-R6.md`, `cost-model-r6.py`, `hardware/quja-keymatrix-passive/COSTS.md`, `M05-EINSPEISEPFAD-RECHERCHE-R6.md`, `M06-AUDIO-RECHERCHE-R6.md` §10, `M12-BEDIENELEMENTE-RECHERCHE-R6.md` §5

**Begründung:**
- Die Gutachter-Bottom-up-Schätzung (Kapitel 6) liegt bei **≈ 100–185 EUR** je Tastatur.
- Selbst eine optimistische Minimalvariante liegt bei ≈ 85 EUR: Variante B statt A, NFC nur Type 2, günstigste Schalter.
- Allein die sicher anfallenden Positionen kommen auf ≈ 65–90 EUR:
  - A1 mit 3 Platinen brutto laut COSTS.md;
  - 63 Tastenschalter;
  - M01 und M03;
  - Carrier-PCBA-Gebühren;
  - zwei LT3033.
- Die **63 MX-Schalter fehlen in der R6-BOM vollständig**. BOM-KOSTEN, Zeile M02: „Schalter/FFC-Kabel außerhalb des Angebots“, ohne Kostenansatz. Laut REQUIREMENTS zählt zugekaufte Mechanik aber mit.

**Auswirkung:** Es fließt weiter Detailarbeit in eine Architektur, die das Kostenziel strukturell verfehlt. Wenn Kosten erst nach M14 summiert werden, ist der Umbau am teuersten.

**Empfehlung:**
- **Sofort** eine Spannenrechnung (min/max je Block) einführen, als zulässige Planungsgröße statt einer „Scheinsumme“.
- Den Nutzer entscheiden lassen, welche Anforderung nachgibt: Kostenziel, M05-Addition, Type-4-NFC oder Dockkonzept (Kapitel 8, P1).

### K3 [R] Die Dockkontaktierung per Eigengewicht reicht rechnerisch nicht für zuverlässige acht Kontakte

- **Module:** M10, M11, M09, M04 (Pyramiden-LED)
- **Quellen:** `REQUIREMENTS.md` „Dock und Pyramide“, `ARCHITEKTUR-R6.md`, `SAFETY-TESTPLAN-R6.md`

**Begründung:** Biegebalken F = 3·E·I·δ/L³ mit den dokumentierten Rechenwerten: Phosphorbronze E ≈ 110 GPa, b = 2 mm, L = 10 mm, δ = 0,5 mm.

| Streifendicke | Kraft je Streifen | 8 Streifen | + ESE16J001 (≤ 0,25 N) | Pyramidengewicht 50–100 g |
|---:|---:|---:|---:|---:|
| 0,10 mm | ≈ 0,028 N (≈ 3 gf) | 0,22 N | 0,47 N | 0,49–0,98 N |
| 0,15 mm | ≈ 0,093 N (≈ 9 gf) | 0,74 N | 0,99 N | 0,49–0,98 N |

- Mit vier Positionen je Netz und acht Streifen kontaktiert **jedes Netz über genau einen Streifen**.
- 3–9 gf liegen deutlich unter üblichen Richtwerten für zuverlässige Schwachstromkontakte *(GW)*: etwa ≥ 10–30 gf bei Gold/Gold, deutlich mehr bei Zinn/Nickel wegen Fremdschichten.
- Bei 0,15 mm und 50 g trägt das Gewicht nicht einmal die Federkräfte plus Anwesenheitsschalter. Die Pyramide „schwimmt“.
- Eine definierte Kontaktreihenfolge (GND zuerst, Anwesenheitsschalter zuletzt) ist mit gleich hohen Flachfedern in einer Ebene mechanisch nicht gesichert.

**Auswirkung:**
- Sporadische SPI-Fehler und Dateisystemschäden;
- Kontaktwackler beim Tippen, denn Tastaturvibrationen wirken direkt auf das Dock;
- undefinierte Hot-Plug-Sequenzen.

**Empfehlung:**
- Grundsätzlicher Alternativvorschlag A4 (Kapitel 5): Pogo-Pins mit gestufter GND-Länge im Dock, konzentrische vergoldete (ENIG) Ringe auf einer kleinen Pyramiden-Grundplatine.
- Rotationssymmetrie ist mit Ringen sogar kontinuierlich und nicht nur in 90°-Schritten gegeben.
- Die Gewichtskammern nutzen: Zielgewicht etwa ≥ 200–300 g bei 8 Pogo-Pins mit je etwa 20–30 gf. Kontaktkraft und Gewicht als ersten Machbarkeitstest messen (Kapitel 7).

### K4 [R] Datensicherheit beim Abheben der Pyramide ist durch Anwesenheitserkennung allein nicht erreichbar

- **Module:** M09, M10, M11
- **Quellen:** `REQUIREMENTS.md` (Sollsequenz beim Abheben), `SAFETY-TESTPLAN-R6.md` (SD-Schnittstelle, Dockfreigabe), `OPEN_ISSUES.md` Nr. 12

**Begründung:**
- Zwischen dem Öffnen des Anwesenheitsschalters und dem Kontaktverlust liegt beim Abheben ein Teil des Federwegs (≈ 0,5 mm). Bei normaler Handbewegung sind das **wenige Millisekunden**.
- Eine SD-Karte meldet nach einem Schreibblock **busy bis zu einigen 100 ms** *(GW: SD-Spezifikation, Schreib-Timeout 250 ms bzw. 500 ms je Kartentyp)*.
- Spannungsverlust während interner Programmier- oder Verwaltungsvorgänge kann nicht nur das FAT-Dateisystem beschädigen, sondern auch kartenintern Daten.
- Die „hardwareseitige Sperre“ verhindert Rückspeisung. Abgebrochene Schreibvorgänge verhindert sie nicht.

**Auswirkung:** Die Anforderung „überraschende SD-Entnahme ohne Datenverlust“ ist hardwareseitig in dieser Form nicht erfüllbar, gleich wie gut die Freigabelogik wird.

**Empfehlung:**
- Das **Datenmodell** zur Anforderung machen:
  - Pyramide überwiegend lesend;
  - Schreiben gepuffert, mit explizitem „Commit/Auswerfen“ und kurzen atomaren Schreibvorgängen (Schreiben in Temporärdatei, dann Umbenennen);
  - die vorhandene Pyramiden-LED als „Nicht abheben“-Anzeige nutzen.
- Optional untersuchen *(Idee, unverifiziert)*: einen passiven Haltekondensator in der Pyramide hinter einer Diode, damit eine laufende kartenintern bereits gestartete Programmierung abgeschlossen werden kann. Überschlag: 100 mA · 250 ms / 0,6 V ≈ 42 mF, also nur als kleiner Superkondensator. Ob Karten ohne Takt intern fertigprogrammieren, ist zu prüfen.

### K5 [R] Das ESP32-S3-GPIO- und ADC-Budget ist voraussichtlich überschritten, wird aber bis nach M05 und M14 vertagt

- **Module:** M01, M03, M04, M05, M06, M08, M09, M10, M12
- **Quellen:** `GPIO-MATRIX-R6.md` („konkrete GPIO-Nummern bleiben offen“), `ARCHITEKTUR-R6.md` „Auswirkungen“, `M05-M07-ENERGIE-RECHERCHE-R6.md` („Für jede Quelle werden Spannung, Strom und Power-good/Limit-Status erfasst“)

**Begründung** *(GW: ESP32-S3-WROOM-1-Datenblatt)*:
- Das Modul bietet 36 GPIOs.
- Davon belegt N16R8 mit **Octal-PSRAM GPIO35–37** und USB GPIO19/20.
- UART0 (GPIO43/44) sollte für Service und Download frei bleiben.
- Strapping-Pins 0/3/45/46 sind nur eingeschränkt nutzbar; GPIO45 bestimmt die Flash-Spannung.
- Es bleiben **≈ 25 freie plus 4 eingeschränkte Pins**.
- **ADC nur über ADC1 = GPIO1–10**. ADC2 ist bei aktivem WLAN nicht bzw. nur eingeschränkt nutzbar.

| Bedarf (Minimum aus den R6-Dokumenten) | Pins |
|---|---:|
| M03: SDA, SCL, IRQ, NRST, BOOT0 | 5 |
| M09: CLK, MOSI, MISO, CS1, CS2 | 5 |
| M04 595: LATCH, OE (DATA/CLK geteilt) | 2 |
| M08: IRQ, RST/VEN (I²C geteilt) | 2 |
| M06: BCLK, LRCLK, DIN, SD_MODE | 4 |
| M12: WLAN, BT, Recovery-Stellung | 3 |
| M10: Anwesenheit bzw. Freigabestatus, Dock-Enable | 2 |
| M05: 3× U, 3× I, Packspannung, 2× NTC (ADC1!) | 9 |
| M05: PG/FLT dreier Pfade, Latch-Status, Batterie-Enable | 4–5 |
| USB-C-CC-Erkennung Daten-Port (Rp-Stromangebot, ADC) | 2 |
| **Summe** | **≈ 38–39** |

**Auswirkung:**
- Gegenüber ≈ 25–29 nutzbaren Pins fehlen etwa 10.
- Die ADC1-Kanäle reichen nur knapp, ohne Reserve.
- Das zwingt spät zu Expandern oder Funktionsverlagerung und verändert M04, M05 und M14 rückwirkend.

**Empfehlung:**
- **Vor** weiterer M05-Detailarbeit eine Pin-Budget-Tabelle erstellen.
- Die Quellenmessung über einen I²C-Leistungsmonitor lösen (V5), das spart 6–9 ADC-Pins.
- Langsame Signale auf den Scan-MCU verlagern: Schalter, Status-LEDs, Pfad-Status. Der STM32G030K8T6 hat im LQFP32 nach 19 Matrix-, 3 I²C/IRQ- und 2 SWD-Leitungen noch etwa 6 Pins frei *(GW: Pinzahl am Datenblatt prüfen)*.

---

## 3. Technische Risiken

### R1 [R] USB-Suspend und Pre-Enumeration sind mit der M05-Topologie unverträglich

- **Module:** M05, M01, M03
- **Quellen:** `REQUIREMENTS.md` („Vor-/Nach-Enumeration, Suspend“), `m05-lt3033-feed-test/scripts/write_analysis.py` (GND-Strom 3,2 mA bei ≤ 0,1 A)

**Begründung:**
- USB 2.0 erlaubt im Suspend **≤ 2,5 mA** mittleren Strom aus VBUS, vor der Konfiguration ≤ 100 mA *(GW)*.
- Allein der typische LT3033-GND-Strom im Repo-Skript (3,2 mA) überschreitet das Suspend-Budget.
- Dazu kommen Elko-Leckströme (470 µF Bus, 6,8 mF M07), der 3,3-V-Wandler, der ESP32-S3 mit Remote-Wakeup sowie der Scan-MCU.

**Auswirkung:** Die Tastatur ist nicht USB-konform. Viele Hosts tolerieren das, manche Laptops und Hubs schalten den Port ab.

**Empfehlung:**
- Eine Suspend-Strategie festlegen: im Suspend den Datenpfad per SHDN trennen und aus anderen Quellen weiterlaufen.
- Gibt es keine andere Quelle: Deep-Sleep mit Wake-up über den Scan-MCU, dazu ein Messziel ≤ 2,5 mA.
- Das gehört in M05 **vor** die Reglerwahl.

### R2 [B+] Die USB-C-Stromankündigung (Rp/CC) wird ohne Schaltung und ohne Pins vorausgesetzt

- **Module:** M05, M01
- **Quellen:** `M05-M07-ENERGIE-RECHERCHE-R6.md` §„USB und Lastregelung“

**Neu:** Um 500/900 mA, 1,5 A oder 3 A ohne PD zu unterscheiden, muss die CC-Spannung je Port ausgewertet werden: ADC oder Komparatoren, für beide Ports. Das fehlt im GPIO-Budget (K5) und in der BOM.

**Empfehlung:** CC-Auswertung je Port als Schaltungsblock und Pins einplanen. Alternativ einen festen konservativen Wert nutzen und Firmware-Limits nur nach Enumeration anheben.

### R3 [R] Dem LT3033-Pfad fehlen Eingangsschutzfunktionen, die die Anforderungen je Eingang verlangen

- **Module:** M05
- **Quellen:** `M05-EINSPEISEPFAD-RECHERCHE-R6.md` Vorschlag A („USB 5 V ── Eingangskondensator ── LT3033 ── Bus“), `REQUIREMENTS.md` („Verbindlich sind je Eingang … Überspannungs- und Unterspannungsabschaltung, kontrollierter Inrush …“)

**Begründung:**
- Der Vorschlag hat keinen OVP, keinen TVS, keine Inrush- und keine UV-Abschaltung.
- Der LT3033 ist ein Niederspannungs-LDO; sein zulässiges Eingangsmaximum liegt nach Gutachterkenntnis im Bereich ≈ 10 V *(GW: Datenblatt prüfen)*.
- Defekte Netzteile oder Kabel liefern auch ohne PD zu hohe Spannungen.

**Auswirkung:** Jeder USB-Pfad braucht zusätzlich eine eFuse oder einen OVP-Schalter. Die Kosten je Pfad steigen auf ≈ 8,5–11 USD, plus Thermik in zwei Bauteilen.

**Empfehlung:** Die Pfadkosten immer als „OVP/eFuse + CV/CC-Stufe“ rechnen. Diese Kombination fließt in Kapitel 6 ein.

### R4 [F/R] Die Variante-A-Topologie „3× TPS25947 auf gemeinsamen 5-V-Bus“ erzeugt keine Priorität

- **Module:** M05
- **Quellen:** `ARCHITEKTUR-R6.md` §Energie, `POWER-BUDGET-R6.md` („Variante A nutzt drei getrennte 5-V-eFuse-/Rückstromsperrpfade“), `BOM-KOSTEN-R6.md` M05 (8–13 EUR), `M05-M07-ENERGIE-RECHERCHE-R6.md` (Variante A „echte gleichzeitige Leistungsaddition“)

**Begründung:**
- eFuses reichen die Eingangsspannung durch. Die Aufteilung bestimmt dann die **höhere Rohspannung** der Quellen.
- Powerbanks liegen typischerweise bei 5,1–5,2 V, PC-Ports nach Kabelabfall oft bei 4,7–5,0 V.
- Damit wird die geforderte Priorität „USB-Daten vor USB-Strom“ **systematisch umgekehrt**.
- `M05-EINSPEISEPFAD-RECHERCHE-R6.md` verwirft TPS25947 allein folgerichtig. Architektur, Budget und BOM sind darauf aber nicht nachgezogen.

**Auswirkung:**
- Die Kostenbandbreite von 8–13 EUR beruht auf einer Topologie, die die Anforderung nicht erfüllt.
- Folgedokumente übernehmen einen überholten Stand.

**Empfehlung:** In ARCHITEKTUR, POWER-BUDGET, BOM und M05-M07 kennzeichnen: „überholt – liefert keine Priorität“. Die Kosten neu auf Basis R3 ansetzen.

### R5 [R/V] Die Rolle des TPS63070 ist widersprüchlich, und für den Bus ist ein Buck-Boost unnötig

- **Module:** M05
- **Quellen:** `POWER-BUDGET-R6.md` („TPS63070 als 3,3-V-Buck-Boost-Kandidat“), `M05-M07-ENERGIE-RECHERCHE-R6.md` (Variante A: „Batterie über TPS63070, gemeinsamer 3,3-V-Wandler“), Simulation: Bus 3,96–4,6 V

**Begründung:**
- Liegt der Bus konstruktionsbedingt bei ≥ 4,0 V, genügt für 3,3 V ein **synchroner Buck**. Der ist billiger, effizienter und einfacher.
- Der Batteriepfad wandelt doppelt (Buck-Boost auf 4,0 V, dann auf 3,3 V). Das kostet etwa 8–12 % Laufzeit.
- 4× Li-Ion (16,8 V) liegt über dem dokumentierten TPS63070-Eingangsbereich von 2–16 V.
- Das „24-V-Zusatzziel“ liegt über dem dokumentierten TPS25947-Bereich von 2,7–23 V.

**Empfehlung:**
- Die Wandlerrollen eindeutig festlegen.
- Für 3,3 V einen Buck mit ≥ 1,5 A vorsehen.
- Die 24-V-Festigkeit nicht auf TPS25947 stützen, sondern auf einen separaten Vorschutz.

### R6 [A] Die Anforderung „3,3 V / 2 A Dauer“ ist durch kein Lastbudget gedeckt

- **Module:** M05, alle Verbraucher
- **Quellen:** `REQUIREMENTS.md` (3,3 V/2 A Dauerstrom), `POWER-BUDGET-R6.md` (BLE ≈ 0,25 A; WLAN+Karte+Audio ≈ 0,75–1,0 A; +0,4 A SD-Anlauf → „mindestens 1,5 A“), `handover/GPT-TO-CODEX.md` („realistische Last bis 1,42 A“, ohne Herleitung)

**Begründung:**
- Fünf verschiedene Lastwerte kursieren: 0,25 / 1,0 / 1,42 / 1,5 / 2 A.
- Keiner ist gemessen, und der Wert 1,42 A hat im Repo keine Herleitung.
- Die 2-A-Dauerforderung bestimmt Wandlergröße, Thermik der Linearpfade (3 W) und den Sinn der Dreiquellenaddition.

**Empfehlung:** Ein Lastprofil mit dem N16R8-Entwicklungsboard **messen**: BLE, WLAN-TX, zwei SD-Karten an einem Breakout, MAX98357A-Breakout und NFC-Modul, jeweils einzeln und gleichzeitig. Das kostet nach Gutachterschätzung unter 50 EUR und 1–2 Tage und ersetzt die gesamte Budgetspekulation.

### R7 [F/R] Die M07-Auslegung ist rechnerisch und komponentenseitig inkonsistent

- **Module:** M07, M05, M12
- **Quellen:** `M05-M07-ENERGIE-RECHERCHE-R6.md` §M07 und Bauteiltabelle, `POWER-BUDGET-R6.md`, `BOM-KOSTEN-R6.md` (zwei M07-Zeilen)

**Begründung:**

1. **[F]** Bauteil und Schaltung passen nicht zusammen. Der Kandidat GSC1230YB-3V4000 ist als **passiver** Piezo (4 kHz) eingetragen. Die Schaltung („diskreter Transistor schaltet den Signalgeber“) funktioniert nur mit einem **aktiven**, selbstschwingenden Geber. POWER-BUDGET spricht vom „aktiven 3-V-Piezo“.
2. **[R]** Die Rechnung 5 mF bzw. 6,8 mF setzt 3,3 V Startspannung an. Der Puffer liegt aber „hinter einer eigenen Sperrdiode“. Mit ≈ 0,3 V Schottky-Abfall startet er bei ≈ 3,0 V. ΔV bis 2,7 V sind 0,3 V, damit sind **≈ 10 mF ideal** nötig, nicht 5 mF.
   - Speist man den Puffer aus dem 4,0–4,6-V-Bus, genügen bei ΔV ≈ 1 V etwa 3 mF.
3. **[R]** Elko-Leckstrom: Die Datenblatt-Maximalwerte für 6,8 mF liegen in der Größenordnung von einigen 100 µA *(GW: Formel 0,01·C·U)*. Das ist relevant für Batteriebetrieb und USB-Suspend (R1); typische Werte sind deutlich kleiner, also messen.
4. **[A] Bedienung:** Ohne Batterie ist jedes normale Abziehen des USB-Kabels ein „echter Gesamtausfall“. Die Warnung ertönt dann **bei jedem Abstecken**, außer der Nutzer schaltet vorher auf OFF. Ob das gewollt ist, ist nicht dokumentiert.

**Empfehlung:**
- Aktiven Geber festlegen und den Puffer aus dem Bus speisen.
- Das Warnverhalten beim Abstecken mit dem Nutzer klären.

### R8 [F] Der Verwechslungsschutz zwischen M06 und M12 ist durch die eigene Steckerkodierung verletzt

- **Module:** M06, M12
- **Quellen:** `M12-BEDIENELEMENTE-RECHERCHE-R6.md` §4 („Bluetooth: 2-polig, Signal und GND“), `M06-AUDIO-RECHERCHE-R6.md` §6 (2-poliger JST-PH für Lautsprecher), `REQUIREMENTS.md` („der Verwechslungsschutz umfasst auch M06“)

**Begründung:** Bluetooth-Taster und Lautsprecher verwenden beide **2-poligen JST-PH**.

**Auswirkung, konkret:**
- Steckt der Lautsprecher am BT-Anschluss, zieht das 8-Ω-Kabel den Eingang dauerhaft auf GND. Das ist ein „gedrückter Taster“ für ≥ 10 s, und die Firmware **löscht alle Kopplungen**.
- Steckt der Taster am Verstärkerausgang, schließt jeder Tastendruck den BTL-Ausgang kurz.

**Empfehlung:**
- Unterschiedliche Polzahl oder Bauform: zum Beispiel Lautsprecher JST-PH 2-polig und BT-Taster 3-polig mit Codierader, oder Lautsprecher JST-GH.
- Zusätzlich in der Firmware: Langdruck-Aktionen nur, wenn die Taste seit dem Start mindestens einmal losgelassen wurde.

### R9 [R] Gemeinsamer SPI zwischen M04 (595) und Dock-SD, ESD und Fremdobjekte am offenen Dock

- **Module:** M04, M09, M10
- **Quellen:** `M04-LED-RECHERCHE-R6.md` („DATA/CLK möglichst mit ESP32-SPI-MOSI/SCLK geteilt“), `REQUIREMENTS.md` (Anwesenheitsschalter 0,25 N max.)

**Begründung:**
- Die Dock-SPI-Leitungen liegen bei abgenommener Pyramide als **offene Kontakte** an der Oberfläche. Sie sind ESD-Eintrittspunkt direkt in den Bus, der auch das LED-Register treibt.
- Der Anwesenheitsschalter löst bei ≤ 0,25 N aus, also bei ≈ 25 g. Ein Schlüsselbund auf dem Dock gibt 3,3 V auf möglicherweise kurzgeschlossene Federn frei.

**Empfehlung:**
- Das 595 auf einen eigenen SPI-Host oder über den Scan-MCU betreiben.
- Dockleitungen mit Serienwiderständen und ESD-Array absichern.
- Die Dock-Versorgung über einen **strombegrenzten** Lastschalter mit schneller Abschaltung führen, als Hardware-Anforderung in M10.

### R10 [B+] Die NFC-Dämpfung durch geschlossene Metallschleifen ist nicht als Konstruktionsregel erfasst

- **Module:** M08, M10, M11
- **Quellen:** `NFC-SELECTION-R6.md` („Dock-Metall“), `REQUIREMENTS.md` (Kontaktkörper, Gewichte)

**Neu:**
- Geschlossene leitende Ringe zwischen Reader- und Tag-Antenne wirken als **Kurzschlusswindung** und sind der ungünstigste Fall. Das betrifft rotationssymmetrische Kontaktkörper, Ringkontakte und metallische Gewichte in Ringform.
- Daraus folgt die Konstruktionsregel: Ringe und Gewichte geschlitzt (C-Form), Tag und Antenne außerhalb von Metallflächen und Massefläche.

**Empfehlung:** Die Regel in M10/M11 aufnehmen und früh mit einem 3D-Druck-Muster testen (Kapitel 7).

### R11 [A] Der NFC-Anforderungsumfang ist ein großer Kostentreiber mit unklarem Nutzungszweck

- **Module:** M08
- **Quellen:** `REQUIREMENTS.md` §NFC, `NFC-SELECTION-R6.md`

**Begründung:**
- Der Pyramiden-Tag ist ein **projekteigenes** Teil. Er kann als Type 2 (NTAG21x) gewählt werden, und das liest jedes günstige NFC-A-Frontend.
- Volle Type-4A/4B-Unterstützung mit APDU und Auth ist nur nötig, wenn **fremde** Tags oder Karten gelesen und geschrieben werden sollen. Der Anwendungsfall dafür ist nicht dokumentiert.
- Type 4A ist protokollseitig ISO 14443-4 über NFC-A und mit MFRC522-Klasse grundsätzlich machbar (Software). Type 4B erfordert ein A/B-Frontend.

**Empfehlung:** Den Zweck beim Nutzer klären. Falls nur Pyramide und eigene Tags: Type 2 verbindlich, Type 4 optional. Das ist der Unterschied zwischen ≈ 3 und ≈ 15–30 EUR (Kapitel 6).

### R12 [R] BLE, WLAN, USB-HID, MP3 und SD laufen gleichzeitig auf einem Funkteil und zwei Kernen

- **Module:** M01, M06, M09
- **Quellen:** `M06-AUDIO-RECHERCHE-R6.md` §9, `REQUIREMENTS.md` §Leistungsmanagement

**Begründung:** BLE und WLAN teilen sich beim ESP32-S3 per Koexistenz-Zeitmultiplex ein 2,4-GHz-Funkteil *(GW)*. BLE-HID-Latenz und -Stabilität verschlechtern sich bei aktivem WLAN-Verkehr, etwa bei Web-UI- oder Datei-Übertragung zur Pyramide. Im Repo gibt es dazu weder Test noch Messung.

**Empfehlung:** Einen Firmware-Spike auf dem Entwicklungsboard als frühen Machbarkeitstest durchführen (Kapitel 7, T2).

### R13 [R] Die bisherigen Leistungsadditions-Simulationen haben geringe Aussagekraft für reale Regler

- **Module:** M05
- **Quellen:** `m05-power-sharing-test/variant_0p02_continuous/netlists/dynamic_parameterized.cir`, `M05-LEISTUNGSADDITION-SIMULATION-R6.md`

**Begründung:**
- Jede Quelle ist modelliert als Stromquelle min(Limit, (U_soll − U_bus)/0,02 Ω), mit Verzögerung erster Ordnung τ.
- Mit dem Buskondensator ergibt sich ein Schwinger zweiter Ordnung mit ζ = ½·√(C/(k·τ)), k = 50 A/V. Daraus folgen:
  - τ = 100 µs / 470 µF: ζ ≈ 0,15 (deutliches Überschwingen);
  - τ = 1 ms / 100 µF: ζ ≈ 0,02 (an der Stabilitätsgrenze; mit Konstantleistungslast, also negativem Innenwiderstand, instabil);
  - τ = 10 µs / 1000 µF: ζ ≈ 0,71.
- Die gesamte Parametermatrix bestätigt damit diese **geschlossene Formel**.
- Der „Referenzfehler“ 0,75/0,25 A ist die triviale Droop-Aufteilung bei 0,6 Ω.
- Reale LDOs haben keine 20-mΩ-Droop-Kennlinie und keine einzelne Zeitkonstante. Ihre Stabilität hängt von interner Kompensation und dem ESR der Ausgangskapazität ab.
- Das korrigierte Python-Skript wurde nie ausgeführt (`M05-LEISTUNGSADDITION…`: „Python … konnte nicht gestartet werden“).

**Empfehlung:**
- Keine weiteren Parametermatrizen mit Idealmodellen rechnen.
- Den Übergang direkt auf Herstellermodell (LT3033, liegt vor) plus Prüfstand umstellen. Das Evaluierungsboard DC2362A ist im Repo bereits referenziert.

### R14 [R] Die LT3033-Testnetlist ist am Herstellerbeispiel zu verifizieren, bevor Ergebnisse bewertet werden

- **Module:** M05
- **Quellen:** `m05-lt3033-feed-test/spice/lt3033_native_tests.cir`

**Beobachtungen:**
- Drei Pins des Subcircuit-Aufrufs liegen auf `0`.
- `IMON` ist unbeschaltet.
- Der Include-Pfad ist absolut und benutzerspezifisch (`C:\Users\chris\…`).
- Der geforderte Fall „Eingang hochohmig getrennt“ (GPT-TO-CODEX, Aufgabe 4) ist nicht abgebildet; nur `VUSB = 0 V` über 0,1 Ω.

**Empfehlung:** Den Pin-für-Pin-Abgleich mit `LT3033.asc` dokumentieren, den Hochohm-Fall ergänzen und den Pfad parametrieren.

---

## 4. Widersprüche und Dokumentationsfehler

| Nr. | Widerspruch | Quellen | Bedeutung |
|---|---|---|---|
| W1 | Die **Einzelzellüberwachung ist in REQUIREMENTS selbst widersprüchlich**: §Energiequellen „Einzelzellüberwachung ist nicht bevorzugt“, §Ergänzende M05 „Einzelzellüberwachung aller vier AA-Zellen ist bevorzugt“ | `REQUIREMENTS.md` | Das verbindliche Dokument widerspricht sich. Der Nutzer muss entscheiden. |
| W2 | Ergebnisse des Linearpfads: „bestätigt“ vs. „unphysikalisch“ vs. „nicht ausgeführt“ | `assessment.md`, `GPT-TO-CODEX.md`, `OPEN_ISSUES.md` Nr. 23 | siehe K1 |
| W3 | M04-Kanalzahl: „verbindlich sieben“ vs. „Umstellung … noch zu bestätigen“ vs. „Bestätigung offen“ vs. „acht LED-Kanäle“ | `REQUIREMENTS.md`, `GPT-UEBERGABE-SCHALTPLAN-MATRIX-R6.md` §M04, `cost-model-r6.py`, `OPEN_ISSUES.md` Nr. 15 | veraltete Stellen nachziehen |
| W4 | Variante A: „3× TPS25947 auf 5-V-Bus“ vs. „TPS25947 allein verworfen“; „5-V-Bus“ vs. Bus 4,0–4,6 V | `ARCHITEKTUR-R6.md`, `POWER-BUDGET-R6.md`, `BOM-KOSTEN-R6.md`, `M05-EINSPEISEPFAD-RECHERCHE-R6.md`, Simulation | siehe R4 |
| W5 | M07-Piezo aktiv vs. passiv; zwei M07-Zeilen in der BOM | `M05-M07-ENERGIE-RECHERCHE-R6.md`, `POWER-BUDGET-R6.md`, `BOM-KOSTEN-R6.md` | siehe R7 |
| W6 | M12: Zusammenfassung „3,00 EUR, Omron B3F-4055, G-Switch SK-23D07“ vs. Hauptteil „Variante B 5–8 EUR, CUI TS11 bevorzugt, Ziel 3 EUR knapp verfehlt“; G-Switch erscheint in keiner Kandidatentabelle | `M12-BEDIENELEMENTE-RECHERCHE-R6.md` | Der Kostenwert im Projektstand ist zu niedrig. |
| W7 | NFC-Test „im Datenstein-Dock mit **Magneten**“ vs. „keine Magnete“ | `NFC-SELECTION-R6.md`, `REQUIREMENTS.md` | veraltet |
| W8 | A1-Basis 17,25 EUR (115,03/20·3, Altangebot, Steuerstatus unklar) vs. COSTS.md brutto 177,42 EUR für 20 Platinen, also 26,61 EUR je Tastatur | `BOM-KOSTEN-R6.md`, `cost-model-r6.py`, `COSTS.md` | Unterschätzung um etwa 9 EUR |
| W9 | A1-Steuerplatinendoku: choH/Num als rot/grüne WP937EGW an 4 GPIOs, „Statusset 6 €“ vs. R6-M04 mit Amber/Blau/Amber über 595 | `CONTROLLER.md`, `COSTS.md` vs. `M04-LED-RECHERCHE-R6.md` | A1 bleibt unverändert, aber R6 muss die **physische Position** der choH/Num-LEDs (an der Taste, Kabelsatz, Lichtleiter?) und deren Kosten festlegen |
| W10 | TPS62133 ist laut eigener Korrektur die feste 3,3-V-Variante, Vorschlag B nutzt ihn aber weiterhin als einstellbaren 4,0–4,8-V-Regler | `M05-EINSPEISEPFAD-RECHERCHE-R6.md` | Vorschlag B so nicht umsetzbar (TPS62130 einsetzen) |
| W11 | Lastwerte 0,25 / 1,0 / 1,42 / 1,5 / 2 A ohne gemeinsame Herleitung | siehe R6 | |
| W12 | Wechselkurse 0,89 vs. 0,92 EUR/USD | `COSTS.md`, `M06-AUDIO-RECHERCHE-R6.md` | eine Planungskonstante festlegen |
| W13 | OPEN_ISSUES-Nummerierung: 18–19 stehen unter Priorität 2 nach Punkt 7, Punkt 20 steht nach dem Schlussabsatz | `OPEN_ISSUES.md` | Lesbarkeit, Gefahr übersehener Punkte |
| W14 | Unverständlicher Satz „Die verbindliche Umstellung gegenüber der Kanalzahl ist verbindlich sieben.“ | `GPIO-MATRIX-R6.md` | redaktionell |
| W15 | Die korrigierte Python-Simulation ist als „enthalten“ dokumentiert, wurde aber nie ausgeführt | `M05-LEISTUNGSADDITION-SIMULATION-R6.md` | ungetesteter Code |

---

## 5. Grundlegende Architekturverbesserungen und Vereinfachungen

Bestätigte Anforderungen bleiben verbindlich. Die folgenden Vorschläge sind **Empfehlungen zur Nutzerentscheidung**, keine Änderungen.

### A1 [V] Den Bedarf der Dreiquellen-Addition quantitativ prüfen, bevor M05 weiterentwickelt wird

**Leitfrage:** In welchem realen Szenario reicht *eine* Quelle nicht?

- Ein USB-C-Port mit 1,5-A-Ankündigung liefert ≈ 7,5 W. Die eigene Spitzenschätzung (≈ 1,0–1,4 A bei 3,3 V) braucht ≈ 4–5,5 W.
- Kritisch ist nur ein **USB-A-2.0-Port (2,5 W)** mit gleichzeitig WLAN, zwei SD-Karten, Audio und NFC.
- Dieser Fall ist auch durch **Lastmanagement** lösbar, das ohnehin gefordert ist.

| Option | Erfüllt bestätigte Anforderung? | Aufwand/Kosten M05 *(Schätzung)* |
|---|---|---:|
| A – Dreiquellen-Addition (heutiger Stand) | ja | ≈ 22–32 EUR |
| A' – Addition nur der zwei USB-Quellen (CV/CC-Staffel), Batterie nur alternativ (ideale Diode) | nein (Batterie addiert nicht) | ≈ 14–20 EUR |
| B – zwei USB-Pfade parallel mit Strombegrenzung, Batterie alternativ, Priorität per Lastmanagement | nein | ≈ 8–12 EUR |
| C – Prioritäts-MUX + Lastmanagement | nein | ≈ 4–7 EUR |

**Empfehlung:** Erst Lastmessung (R6), dann Nutzerentscheidung. Falls Addition bleibt: nur die Teilstrecke, die messbar Nutzen bringt.

### A2 [V] Den 3,3-V-Wandler als Buck auslegen und die Batterie nicht doppelt wandeln

Siehe R5. Der Bus ist ≥ 4,0 V, also genügt ein synchroner Buck für 3,3 V. Kommt die Batterie-Addition, sollte der Batteriepfad mit **Eingangsstrombegrenzung** als „Auffüll-Quelle“ auf den niedrigsten Sollwert geregelt werden. Gleiches Prinzip, aber die Batteriebelastung wird direkt begrenzt („adaptive Reduzierung“ als Hardwaregrenze plus Firmware-Sollwert).

### A3 [V] Quellenmessung über einen I²C-3-Kanal-Leistungsmonitor

Ein Baustein der INA3221-Klasse *(GW)* misst Spannung und Strom dreier Pfade, mit Warn- und Critical-Ausgängen als Hardware-Alert. Das entlastet ADC1 (K5) und liefert genauere Werte als der ESP32-ADC über eigene Shunt-Verstärker.

### A4 [V] Dock mit Pogo-Pins und konzentrischen, geschlitzten Ringen

- Im Dock **8 Pogo-Pins** mit gestufter Höhe: GND am längsten, Anwesenheit am kürzesten.
- In der Pyramide eine kleine 2-Lagen-PCB mit **8 konzentrischen ENIG-Ringen**, geschlitzt wegen NFC (R10).
- Vorteile:
  - beliebige Drehlage statt nur 90°;
  - definierte Kontaktreihenfolge durch Pin-Höhen;
  - Goldkontakte;
  - Pogo-Pins sind JLC-bestückbar;
  - Kontaktkörper, Leitkleber und CNC-Teile entfallen.
- Das Gewicht über die vorhandenen Gewichtskammern auf die nötige Kontaktkraft abstimmen (K3).
- Die NFC-Tag-Antenne liegt im ringfreien Zentrum oder außerhalb des äußersten Rings.

### A5 [V] „Commit/Auswerfen“-Datenmodell statt Hardware-Datenschutz beim Abheben

Siehe K4. Zusätzlich erzeugt die vorhandene Pyramiden-LED-Leitung die Anzeige „schreibt – nicht abheben“, ohne Mehrkosten.

### A6 [V] Recovery über den ESP32-S3-ROM-Bootloader

- Die RECOVERY-Stellung des Hauptschalters zieht GPIO0 beim Reset auf Low. Der ESP32-S3 startet dann den **ROM-Download-Modus über USB-Serial/JTAG** *(GW)*.
- Das ist hardwareseitig unbrickable, unabhängig von einer Recovery-Partition, und schaltet Bluetooth und WLAN zwangsläufig ab. Damit erfüllt es die Anforderung „Recovery nur über USB, ohne BT/WLAN“ von Haus aus.
- Geflasht wird per esptool oder Web-Flasher.
- Die Recovery-Partition kann als Komfortstufe bleiben.
- Für den Scan-MCU entsprechend prüfen, ob der STM32G0-System-Bootloader über I²C nutzbar ist *(GW: ST AN2606 prüfen)*. Dann ist ein Update über die vorhandene I²C-Leitung plus BOOT0/NRST ohne SWD im Feld möglich.

### A7 [V] Scan-MCU als „langsamer I/O-Knoten“

Bedienelemente, Status-LEDs (oder 595-Ansteuerung) und Pfad-Statussignale an den STM32 legen. Das entlastet K5 und verkürzt die Dock-SPI-Kopplung (R9). Für Wake-up aus beliebiger Taste die fünf Reihen auf **unterschiedliche EXTI-Leitungsnummern** legen (z. B. PA0–PA4) *(GW)*.

### A8 [V] NFC zweistufig

Siehe R11: Type 2 verbindlich mit günstigem Frontend, Type 4 als optionales, austauschbares Fertigmodul am selben I²C.

---

## 6. Kostenrisiken

**Gutachterschätzung je Tastatur, zehn Stück, inklusive USt. und Versandanteil.** Das sind Spannen aus Repo-Angaben und Gutachterwissen, **keine Angebote**.

| Block | Repo-Wert | Gutachterspanne (EUR) | Basis / Anmerkung |
|---|---:|---:|---|
| M02 – A1, 3 Platinen PCBA | 17,25 | 22–27 | COSTS.md: 177,42 EUR brutto / 20 Platinen |
| M02 – FFC und Gegenbuchsen | – | 3–5 | COSTS.md 25–30 EUR je 5–6 Tastaturen |
| **63 Tastenschalter** | **nicht eingepreist** | **10–22** | 0,15–0,35 EUR/Stück *(GW)* |
| Kaufmechanik (Stabilisatoren, Schrauben, Inserts, Füße) | – | 2–5 | |
| M01 ESP32-S3 | 6 | 6–7 | |
| M03 STM32G030 | 2 | 2–2,5 | |
| M04 Treiber, LEDs, MOSFET | offen | 1–2 | ohne choH/Num-Kabelsatz (W9) |
| M05 Variante A (2× OVP + 2× LT3033, Batteriepfad, 3,3-V-Wandler, Messung, 2× USB-C, 4×AA-Halter, NTC/Latch) | 8–13 | 22–32 | LT3033 allein 7,01 USD@10 (Repo) × 2, R3 |
| M06 Audio | 4 | 4–8,5 | eigene Spanne M06 §10 |
| M07 Warnung | 1–2 | 1–3 | |
| M08 NFC | „2–6 Ziel“ | 3–30 | Type 2 vs. Type-4-fähiges Fertigmodul *(GW, ungeprüft)* |
| M10 Dock (Schalter, Kontakte, Lastschalter, ESD, Logik) | 0,50 + offen | 3–6 | |
| M12 Bedienelemente | 3 | 3,5–8 | eigene Spanne M12 §5 |
| M14 Carrier (4-Lagen-PCB, PCBA-Setup, Schablone, ≈ 20–30 Extended-Typen à ≈ 3 USD, Fracht, Abfertigung) | – | 12–20 | |
| weitere Lieferanten, Sammelversand | – | 3–8 | |
| **Summe** | – | **≈ 97–186** | **Ziel 75** |

**Größte Hebel:**
1. M05-Architektur: bis ≈ 20 EUR (A1 in Kapitel 5);
2. NFC-Umfang: bis ≈ 25 EUR (R11);
3. Schalterwahl: ≈ 10 EUR;
4. Zahl der Extended-Bauteiltypen auf M14: jeder Typ ≈ 0,3 USD je Gerät bei zehn Stück.

Selbst die günstigste Kombination (≈ 85 EUR) verfehlt das Ziel. **Empfehlung:** Mit dem Nutzer klären, ob das Kostenziel, der Umfang oder die Stückzahl nachgibt. Eine höhere Stückzahl senkt vor allem den Fixkostenanteil auf M14 und A1.

---

## 7. Beurteilung der Entwicklungsreihenfolge

Die dokumentierte Reihenfolge **M12 → M05/M07 → M13 → M14** ist konzeptgetrieben:
- M12 (Schalter) ist das risikoärmste Modul und wurde zuerst „abgeschlossen“.
- Die Module mit Projektabbruchrisiko (M05, M10/M11, Kosten, GPIO) haben noch **keinen einzigen physischen Test**.
- M05 wurde in mehreren Simulationsrunden verfeinert, bevor der Bedarf gemessen war.

**Empfohlene frühe Machbarkeitstests**, alle ohne eigenes PCB und in Tagen machbar:

| Nr. | Test | Klärt | Aufwand *(Schätzung)* |
|---|---|---|---|
| T1 | Lastprofil: N16R8-Entwicklungsboard + 2× microSD-Breakout + MAX98357A-Breakout + NFC-Modul, Strom mit USB-Messadapter oder Shunt aufzeichnen | R6, A1, Sinn der Addition, 3,3-V-Auslegung, Suspend (R1) | 1–2 Tage, < 50 EUR |
| T2 | Firmware-Spike: USB-HID + BLE-HID + WLAN-Webserver + SD-Schreiben + MP3 gleichzeitig; Tastenlatenz messen | R12, CPU/RAM, Koexistenz | 2–4 Tage |
| T3 | Dock-Mock: 3D-gedrucktes Dock + Pyramidenattrappe, Federstreifen gegen Pogo/Ring, Gewicht 50/100/200/300 g; Kontaktwiderstand und SPI-Fehlerrate bei Tippvibration | K3, A4 | 2–3 Tage |
| T4 | NFC durch Dock-Mock: vorhandenes RC522 + NTAG216, mit/ohne Ringe, geschlitzt/geschlossen | R10, R11 | 1 Tag (Projekt `nfc-test-rp2040` existiert) |
| T5 | LT3033 auf DC2362A oder Herstellermodell: CV/CC und Rückstrom real, statt weiterer Idealmodelle | R13, R14 | Board-Beschaffung |
| T6 | Spannen-Kostenrechnung (Kapitel 6) mit Live-Preisen | K2 | 0,5 Tage |
| T7 | Pin-Budget ESP32/STM32 | K5 | 0,5 Tage |

**Empfohlene Reihenfolge:** T1, T6 und T7 parallel, danach Nutzerentscheidungen (Kapitel 8, P1), dann T3/T4, dann M05-Detail (T5), dann M14. M12 ist fertig genug, hier ist bis M14 nichts zu tun.

---

## 8. Empfohlene nächste Schritte nach Priorität

**P1 – sofort, Entscheidungen des Nutzers vorbereiten:**
1. K1: Ungültige M05-Ergebnisse in `assessment.md`, `first_function_checks.md` und OPEN_ISSUES Nr. 23 kennzeichnen; Plausibilitätschecks für Simulationsläufe einführen.
2. W1: Den Widerspruch zur Einzelzellüberwachung in REQUIREMENTS vom Nutzer auflösen lassen.
3. Entscheidungsvorlage für den Nutzer mit Zahlen aus T1/T6:
   - (a) Dreiquellen-Addition beibehalten, reduzieren (A1 in Kapitel 5) oder durch Lastmanagement ersetzen;
   - (b) 2-A-Dauerforderung an den gemessenen Bedarf anpassen;
   - (c) NFC-Type-4-Umfang (R11);
   - (d) Kostenziel vs. Umfang (K2);
   - (e) M07-Warnung bei jedem Abstecken ja/nein (R7);
   - (f) Datenmodell der Pyramide (K4/A5).
4. T1, T6, T7 durchführen.

**P2 – vor jeder M05- oder M14-Detailarbeit:**
5. Pin-Budget mit Verlagerung auf den Scan-MCU und einen I²C-Leistungsmonitor (K5, A3, A7).
6. Suspend- und CC-Strategie (R1, R2).
7. M05-Dokumente bereinigen: TPS25947-Variante als überholt markieren, TPS63070-Rolle, TPS62130 statt TPS62133, Kosten je Pfad inklusive OVP (R3–R5, W4, W10).
8. Steckerkodierung M06/M12 korrigieren (R8).

**P3 – mechanische Machbarkeit:**
9. T3 Dock-Mock mit Kontaktkraft und Gewicht; T4 NFC durch das Dock; Konstruktionsregel „geschlitzte Ringe“ (K3, R10, A4).
10. M07: aktiven Geber festlegen, Puffer aus dem Bus speisen, Rechnung korrigieren (R7).

**P4 – danach:**
11. T5 LT3033 real; T2 Firmware-Spike.
12. Recovery-Konzept über ROM-Bootloader bewerten (A6).
13. Redaktionelle Bereinigung W3, W5–W9, W11–W15.

---

## 9. Ausdrücklich positiv bewertete technische Entscheidungen

- **Separater Scan-MCU** mit der Forderung nach sicherem Reset-Zustand, „all keys released“ bei Kommunikationsverlust und ohne Übersetzungslogik. Das ist eine saubere Verantwortungsgrenze, die das ESP32-Pinbudget entlastet.
- **Kein USB-PD** und die Erkenntnis, dass TPS2120/2121 keine Addition leisten (`M05-M07-ENERGIE-RECHERCHE-R6.md`). Richtige Vereinfachung und richtige Abgrenzung.
- **Hardware-Latch der Batterieabschaltung ohne Auto-Retry** und das Verbot periodischen Wiedereinschaltens. Ein sicherheitstechnisch korrektes Prinzip.
- **Keine Einzelzellmessung als stillschweigende Zusage** (im Recherche-Dokument). Die Begründung mit ungleicher Entladung durch Messteiler ist fachlich gut. Zur Auflösung des Widerspruchs siehe W1.
- **Kein automatisches Formatieren unbekannter Karten**; eine unlesbare NFC-Konfiguration darf keinen Speichermodus erraten. Ein sehr gutes Prinzip für Datensicherheit.
- **M06 MAX98357A** an 3,3 V ohne MCLK, mit `SD_MODE`-Pull-down und realistischer Leistungseinschätzung (0,4–0,6 W statt 3,2 W). Angemessen und günstig.
- **M04 595 + OE-PWM** mit Vorwiderständen je Pyramiden-LED und der Warnung vor blauen/weißen LEDs bei 3,3 V. Kostengünstig und ehrlich bewertet.
- **Strikte Trennung** von Datenblatt, Rechnung, Simulation und Messung, und das Abbrechen statt Erfinden bei fehlendem Modell (LT3033-Runden). Diese Disziplin hat K1 überhaupt erst nachvollziehbar gemacht.
- **A1-Prüfstand** (`VERIFICATION.md`): ERC/DRC, Kupfergraph-Audit, Paritäts- und Routenprüfung je Schnittstelle. Für ein Hobbyprojekt außergewöhnlich gründlich.
- **NFC-Testprojekt**: Der Schreibtest verlangt eine explizite Bestätigung („WRITE NTAG216“), schreibt keine Lock- oder Passwortseiten und meldet Type 4/B klar als nicht nachgewiesen.

---

## 10. Grenzen des Reviews und nicht überprüfte Bereiche

- **Keine Ausführung**: Auf dem Prüfrechner sind weder ngspice, LTspice, KiCad noch ein lauffähiges Python vorhanden. Alle Simulationsaussagen beruhen auf vorhandenen Logs, Netlisten und Handrechnung.
- **Keine Online-Verifikation**: Datenblattwerte und Preise sind aus den Repo-Dokumenten übernommen. Mit *(GW)* markierte Aussagen stammen aus Gutachterwissen und sind vor Verwendung zu verifizieren, insbesondere:
  - LT3033-Eingangsmaximum;
  - ESP32-S3-Pin- und ADC-Details;
  - SD-Busy-Zeiten;
  - STM32G0-Bootloader-Schnittstellen und Pinzahl LQFP32;
  - NFC-Modulpreise;
  - Kontaktkraft-Richtwerte.
- **Nicht geöffnet bzw. nicht geprüft:**
  - KiCad-Dateien der A1 (nur `VERIFICATION.md`, `CONTROLLER.md` und `COSTS.md` gelesen);
  - `pcb-toolchain/` und `tooling-test/`;
  - die verschachtelten ZIP-Archive im Wurzelverzeichnis (`*-UEBERGABE.zip`, `R*-Referenz.zip` usw.);
  - die großen CSV-Zeitreihen der Leistungsaddition;
  - `m05-power-sharing-test/scripts/simulate.py` im Detail;
  - `GPT-Export.ps1`.
- **R4/R5** (`hardware/quja-controller-r4/`, `reviews/archive/`) wurden bewusst nicht gelesen, da nur historische Referenz.
- **NFC-Firmware** (`nfc-test-rp2040/src/main.cpp`) nur stichprobenartig auf Schreibschutz geprüft.
- **Mechanik und Gehäuse**: Im Repo gibt es kein CAD. Platzbedarf, Thermik im Gehäuse, Antennenfreiraum des WROOM-1 und Akustik konnten nicht bewertet werden.
- **Kein Git-Verlauf**: Der Stand entspricht dem ZIP-Download. Spätere Änderungen auf `origin/main` sind nicht berücksichtigt.
