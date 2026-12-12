# M05 – Unabhängiger Schaltungsreview der USB-Daten-Regelzelle (Claude, R6)

Stand: 12.12.2026. Reviewer: Claude (unabhängiger technischer Review).
Gegenstand ist der Codex-Entwurf einer einzelnen USB-Daten-Regelzelle.

| Feld | Inhalt |
|---|---|
| Geprüfter Stand | Repository-ZIP, laut Auftrag Commit `f807a36e16b7f3fbcd526f2c0d64569ef87e460e`. Das ZIP enthält kein `.git`, daher ist der Commit-Hash hier **nicht prüfbar**. |
| Geprüfte Unterlagen | `AGENTS.md`, `REQUIREMENTS.md` (M05-Bezug), `DECISIONS.md` (D-R6-009, D-R6-010), `M05-REGELZELLE-ENTWURF-R6.md`, `M05-REGELZELLE-VORPRUEFUNG-R6.md`, `m05-regelzelle-test/NETLIST.md`, `M05-REGELZELLE-SCHALTPLAN.svg`, `MODEL-CHECK.md`, `README.md` |
| Vergleichsdokumente | Eigene Berichte `reviews/M05-LEISTUNGSADDITION-KONZEPTE-CLAUDE-R6.md` und `reviews/M05-USB-SPEZIFIKATION-CLAUDE-R6.md`. Die SHA-256 der Archivkopien stimmen mit den Originalen überein (`492B97C4…E162` bzw. `ACBC782C…25D3`). |

**Was dieses Dokument ist und was nicht:**
- Es ist ein Reviewbericht. Er genehmigt keine Umsetzung und ändert keine Projektdatei.
- Es enthält keine Simulation, keine Bestellung und keine endgültige Bauteil- oder Architekturentscheidung. Die Entscheidung liegt beim Product Owner.
- Bauteilnamen in den Korrekturvorschlägen sind **Prüfkandidaten**, keine Auswahl. Bevorzugt werden Bauteile, die bereits im Entwurf vorkommen. Eine neue allgemeine Bauteilrecherche wurde nicht durchgeführt.

---

## 0. Kennzeichnung und Quellen

### Kennzeichnung der Aussagen

| Kürzel | Bedeutung |
|---|---|
| **[G]** | Garantierter Herstellerwert (Min/Max über die angegebenen Bedingungen) |
| **[T]** | Typischer Herstellerwert, keine Garantie |
| **[AM]** | Absoluter Grenzwert (Absolute Maximum Rating) |
| **[B]** | Eigene Berechnung aus den genannten Werten |
| **[A]** | Annahme oder Schätzung, ausdrücklich nicht belegt |
| **[U-Rnn]** | Anforderung aus meinem USB-Spezifikationsbericht (Kennung Rnn, dort mit Primärquelle belegt) |
| **[U-Hn]** | Zusatzhardware Hn aus demselben Bericht |

### Schweregrade

| Klasse | Bedeutung |
|---|---|
| **Kritisch** | Grundlegende Fehlfunktion, Sicherheitsproblem oder unbrauchbare Simulation |
| **Relevant** | Notwendige technische Korrektur oder fehlender Nachweis |
| **Hinweis** | Optimierung oder Dokumentationsproblem |

### Herstellerquellen

Seitenangaben sind gedruckte Seiten. Bei allen TI-Datenblättern ist die gedruckte Seite gleich der PDF-Seite.

| Kürzel | Bauteil | Dokument, Revision |
|---|---|---|
| DS-62933 | TPS62933 | TI SLUSEA4D, Juni 2021, rev. August 2022 |
| DS-25947 | TPS25947 | TI SLVSFC9C, Oktober 2020, rev. Mai 2026 |
| DS-186 | INA186 | TI SBOS318B, April 2019, rev. Juli 2021 |
| DS-9002 | TLV9001/2/4 | TI SBOS833R, Oktober 2017, rev. November 2021 |
| DS-703 | TLV703 | TI SBVS305, Stand März 2017 laut Fußzeile |
| DS-4040 | LM4040 | TI SLOS456Q, Januar 2005, rev. April 2026 |
| DS-301x | TLV3011/TLV3012/…B | TI SBOS300C, Februar 2004, rev. April 2023 |
| DS-74700 | LM74700-Q1 | TI SNOSD17G, Oktober 2017, rev. Dezember 2020 |
| DS-74701 | LM74701-Q1 | TI SNOSDB8A, rev. Dezember 2021 |
| DS-74703 | LM74703-Q1 | TI SNOSDF7A, rev. Dezember 2023 |
| – | BAT54H (Nexperia) | Datenblatt beim Hersteller nicht abrufbar (HTTP 403). Alle Diodenwerte in diesem Bericht sind daher **[A]** und vor der Simulation am Datenblatt zu prüfen. |
| – | ESP32-S3 | In diesem Review nicht geprüft. Der absolute Grenzwert der 3,3-V-Versorgung (angenommen 3,6 V) ist **[A]** und am Espressif-Datenblatt zu bestätigen. |

**MPN-Prüfung LM74702-Q1:**
- `ti.com/product/LM74702-Q1` antwortete am 12.12.2026 mit HTTP 404.
- Die Produktseiten von LM74700-Q1, LM74701-Q1, LM74703-Q1 und LM74704-Q1 antworteten mit 200.
- Auch das Datenblatt-Symlink `lm74702-q1.pdf` gibt es nicht.
- Für die Bewertung habe ich daher die dokumentierten Geschwister LM74700/01/03-Q1 herangezogen.

---

## 1. Kurzfassung

**Das Regelzellenkonzept bleibt tragfähig, der konkrete Entwurf funktioniert so aber nicht.**

Was stimmt:
- die Grundidee: Eingangsstrommessung und Strominjektion in den FB-Knoten,
- die Polarität,
- die Rechnungen zu Shunt, INA und Sollwertteiler.

Sechs Befunde verhindern derzeit eine aussagekräftige Funktionssimulation (Kritisch):

| # | Befund in einem Satz |
|---|---|
| K1 | Der Fehlerverstärker ist kein PI-Regler, sondern ein Lag-Glied mit DC-Verstärkung 11 (bzw. 10 für VSET). Die Strombegrenzung setzt daher erst bei etwa **240 / 595 / 1459 / 2765 mA** ein statt bei 80 / 470 / 1420 / 2850 mA. Für 80 und 470 mA bedeutet das eine USB-Verletzung. |
| K2 | Der FB-Teiler ist nicht festgelegt. Mit dem von TI empfohlenen Teiler (R_FBB = 10 kΩ) und R_INJ = 1 MΩ kann die Injektion den Bus um höchstens **≈ 74 mV** absenken. Wird mehr gebraucht, fällt die Begrenzung vollständig aus. |
| K3 | Die Ausgangssperre `LM74702-Q1` ist als Bauteil nicht auffindbar. Die LM7470x-Familie startet erst ab **3,9 V** an ANODE (Betriebsbereich laut Tabelle ab 4 V) und kann an einem 3,3-V-Bus nicht zuverlässig arbeiten. |
| K4 | Der FB-Abgriff liegt hinter dem Sperrelement. Ist das Element gesperrt oder aus, ist die Wandlerschleife offen: `BUCK_OUT_PRE` läuft bis zur Duty-Grenze hoch und gibt beim Durchschalten einen Überspannungsimpuls auf den Bus. |
| K5 | `TLV3012B` hat einen **Push-Pull-Ausgang**. Das Open-Drain-Gegenstück ist `TLV3011B`. Die verdrahtete UND-Freigabe `EN_SAFE` ist damit elektrisch falsch. |
| K6 | Der Buck gibt sich per Pull-up selbst frei, die Stromstufe ist nur durch Bestückung wählbar, und ein Startfenster-Timeout fehlt. Der USB-konforme Kaltstart (≤ 100 mA vor der Konfiguration) ist damit nicht gewährleistet. |

**Nach Korrektur dieser Punkte ist eine aussagekräftige Einzelzellensimulation möglich (Abschnitt 9).** Die Korrekturen sind lokal, eine Neuentwicklung der Architektur ist nicht nötig. Die wichtigste Korrektur betrifft die Ausgangssperre (K3/K4). Dafür liegt mit einem zweiten TPS25947 ein bereits im Entwurf verwendetes Bauteil als Prüfkandidat nahe.

---

## 2. Analoge Stromregelung – Nachrechnung mit den Codex-Werten

### 2.1 Tatsächliche Beschaltung laut `NETLIST.md`

| Element | Wert | Verbindung laut Netzliste |
|---|---|---|
| U3 INA186A1 | G = 25 V/V | `I_SENSE = 0,5 V/A · I_IN` |
| VSET | aus gepufferten 2,500 V | R_SET_BOT = 10,0 kΩ, R_SET_TOP = 615 k / 96,2 k / 25,2 k / 7,50 kΩ |
| U4A TLV9002 | – | + = `I_SENSE`, − = über R_ERR = 10 kΩ an VSET |
| Rückkopplung | – | R_FB = 100 kΩ von OUT nach −, C_INT = 100 nF parallel zu R_FB, **zusätzlich** R_AW = 100 kΩ parallel zu C_INT |
| Injektion | R_INJ = 1,00 MΩ + D_FB (BAT54H) | von `EA_OUT` nach `U2 FB` |
| Klemmnetz | R_CL = 10 kΩ | von `EA_OUT` zu einem Klemmknoten; DCL_L nach GND, DCL_H nach `VA_3V3` |
| FB-Teiler TPS62933 | **nicht angegeben** | – |

Lesart des Rückkopplungswiderstands:
- Die Netzliste führt R_FB und R_AW **beide** als 100 kΩ parallel zu C_INT. Sind beide bestückt, ist der wirksame Widerstand R_F = 50 kΩ.
- Der Entwurfsbericht nennt nur einen 100-kΩ-Widerstand.
- Ich rechne beide Lesarten. **A:** R_F = 100 kΩ (Bericht). **B:** R_F = 50 kΩ (Netzliste wörtlich).

Die Sollwerte rechnen sich nominal korrekt nach **[B]**:

| Stufe | VSET | ≙ I_SET |
|---|---|---|
| 80 mA | 40,0 mV | 80,0 mA |
| 470 mA | 235,4 mV | 470,8 mA |
| 1420 mA | 710,2 mV | 1420,5 mA |
| 2850 mA | 1428,6 mV | 2857 mA |

### 2.2 Übertragungsfunktion des Fehlerverstärkers [B]

Mit Z_F = R_F ∥ 1/(sC_INT) gilt für den nichtinvertierenden Differenzaufbau:

```text
V_EA(s) = V_IS · (1 + Z_F/R_ERR) − V_SET · Z_F/R_ERR
```

| Größe | Lesart A (R_F = 100 kΩ) | Lesart B (R_F = 50 kΩ) |
|---|---|---|
| DC: V_EA | 11·V_IS − 10·V_SET | 6·V_IS − 5·V_SET |
| Zeitkonstante R_F·C_INT | 10 ms | 5 ms |
| Pol | 15,9 Hz | 31,8 Hz |
| Nullstelle des I_SENSE-Pfads | (1+R_F/R_ERR)/(2π·R_F·C) = 175 Hz | 191 Hz |
| Verstärkung oberhalb der Nullstelle (I_SENSE-Pfad) | 1 (Spannungsfolger) | 1 |
| Verstärkung oberhalb des Pols (VSET-Pfad) | → 0 | → 0 |

**Folgerungen:**
- Das ist **kein PI-Regler und kein Integrator**, sondern ein Lag-Netzwerk mit endlicher DC-Verstärkung. Die Bezeichnung „begrenzter PI-/Lag-Ansatz“ in Entwurf und Netzliste trifft nur den Lag-Teil.
- Wegen der **unterschiedlichen** Verstärkungen für V_IS (11) und V_SET (10) ist der Aufbau auch kein Differenzverstärker. Die Schwelle verschiebt sich proportional zum Sollwert auf 10/11 ≈ 0,909 · I_SET, und dazu kommt ein konstanter Offset (Abschnitt 2.4).

### 2.3 Regelpolarität [B]

Die Polarität ist **korrekt**:
1. Steigt I_IN, steigt V_IS, damit V_EA und I_INJ.
2. Aus `V_BUS = V_FB·(1+R_FBT/R_FBB) − R_FBT·I_INJ` folgt, dass V_BUS sinkt.
3. Bei ohmscher Last oder bei einer niedriger priorisierten Zelle, die den Bus übernimmt, sinkt dann I_IN.

Das deckt sich mit Entwurf und Vorprüfung.

### 2.4 Beginn der Einspeisung, Diodeneinfluss und Totzone [B]

Die Injektion beginnt, wenn V_EA > V_FB + V_D:
- V_FB = 0,8 V. Garantiert sind 784–816 mV über −40…150 °C **[G]** (DS-62933, §8.5, S. 6).
- V_D ist die Vorwärtsspannung der BAT54H bei ≤ 1 µA. Ich nehme ≈ 0,05–0,2 V an, Mittelwert 0,12 V **[A]**.

Der Einsatzstrom bei Δ = 0 (Bus exakt auf dem eigenen Nennsollwert, keine Injektion nötig) ist:

```text
Lesart A:  I_ON = (V_FB + V_D + 10·V_SET) / (11 · 0,5 V/A) = 0,909·I_SET + 167 mA
Lesart B:  I_ON = (V_FB + V_D +  5·V_SET) / ( 6 · 0,5 V/A) = 0,833·I_SET + 307 mA
```

- Der konstante Anteil (167 mA bzw. 307 mA) ist eine **Totzone**: Unterhalb davon greift die Regelung bei keiner Stufe ein.
- Die Streuung der Diodenspannung (0,05…0,2 V) verschiebt I_ON um −13…+15 mA (Lesart A).
- Über die Temperatur kommen bei −1…−2 mV/K weitere ±10…20 mA hinzu **[A]**.
- Mit einem echten Integrator wäre der Diodeneinfluss stationär bedeutungslos.

### 2.5 Maximal erreichbare Absenkung des Sollwerts [B]

```text
ΔV_max = R_FBT · (V_EA,max − V_FB − V_D) / R_INJ
```

Mit V_EA,max ≈ 3,28 V ergibt sich I_INJ,max ≈ 2,36 µA. Die 3,28 V setzen sich so zusammen:
- `VA_3V3` = 3,3 V nominal. Die Toleranz des TLV703 habe ich nicht geprüft **[A]**.
- Der TLV9002 schwingt bei 10 kΩ Last und 5,5 V Versorgung bis 10 mV typisch bzw. 20 mV maximal an die Schiene **[G]** (DS-9002, §7.10, S. 17).

Der FB-Teiler fehlt in der Netzliste. TI empfiehlt R_FBB = 10 kΩ und R_FBT = 10–300 kΩ (DS-62933, §9.3.4, S. 19).

| FB-Teiler | ΔV_max | Bewertung |
|---|---|---|
| R_FBB = 10 kΩ, R_FBT = 31,25 kΩ (TI-Empfehlung, 3,3 V) | **74 mV** | Reicht für keine sinnvolle Strombegrenzung und nicht für die 150-/300-mV-Prioritätsstaffel |
| R_FBB = 100 kΩ, R_FBT = 312,5 kΩ (Rechenbeispiel der Vorprüfung) | 0,74 V | Reicht für die Staffel, aber nicht für eine durchgehende Begrenzung bis zum Brownout |

### 2.6 Stationär erreichbare Strombegrenzung je Stufe [B]

**Fall „Bus extern konstant gehalten“:** Ein anderes Netzteil oder eine niedriger priorisierte Zelle hält den Bus um Δ unter dem eigenen Nennsollwert. Die zellinterne Spannungsregelung des TPS62933 (Integrator) erzwingt FB = 0,8 V. Daraus folgen:

```text
I_INJ = Δ / R_FBT
I_IN  = I_ON + (R_INJ / R_FBT) · Δ / (G_DC · 0,5 V/A)     (G_DC = 11 bzw. 6)
```

Gilt Δ > ΔV_max, gibt es kein Gleichgewicht. Die Zelle liefert dann ungebremst, begrenzt nur durch den Strombegrenzer des TPS25947 oder des Wandlers (HS-Limit 4,2–5,8 A **[G]**, DS-62933, S. 6).

**Lesart A** (R_F = 100 kΩ). Werte in mA, „SAT“ = Begrenzung ausgefallen:

| Stufe (Soll) | I_ON (Δ = 0) | Δ = 75 mV | Δ = 150 mV | Δ = 300 mV | Strom bei Sättigung | mit R_FBT = 31,25 kΩ |
|---:|---:|---:|---:|---:|---:|---|
| 80 | **240** | 284 | 327 | 415 | 669 | SAT ab Δ > 74 mV |
| 470 | **595** | 639 | 683 | 770 | 1024 | SAT ab Δ > 74 mV |
| 1420 | 1459 | 1502 | 1546 | 1633 | 1888 | SAT ab Δ > 74 mV |
| 2850 | 2765 | 2808 | 2852 | 2939 | 3194 | SAT ab Δ > 74 mV |

Zur Tabelle: Die Spalten Δ = 75/150/300 mV und „Strom bei Sättigung“ gelten für R_FBT = 312,5 kΩ.

**Lesart B** (R_F = 50 kΩ), gleicher Aufbau:

| Stufe | I_ON | Δ = 75 mV | Δ = 150 mV | Δ = 300 mV | bei Sättigung |
|---:|---:|---:|---:|---:|---:|
| 80 | 373 | 453 | 533 | 693 | 1160 |
| 470 | 699 | 779 | 859 | 1019 | 1486 |
| 1420 | 1490 | 1570 | 1650 | 1810 | 2277 |
| 2850 | 2688 | 2768 | 2848 | 3008 | 3474 |

**Fall „eine Zelle, ohmsche Last“** (Beispiel 470-mA-Stufe, Last braucht bei 3,3 V nominal 1,0 A Eingangsstrom, η = 0,9 **[A]**, V_IN = 5 V):
- Der Gleichgewichtspunkt liegt bei **≈ 0,80 A** (R_FBT = 312,5 kΩ) bzw. **≈ 0,96 A** (R_FBT = 31,25 kΩ).

**Fall „eine Zelle, Konstantleistungslast“** (nachgeschaltete Wandler, ESP32-Last annähernd):
- Eine Busabsenkung verringert den Eingangsstrom nicht. Die Begrenzung über Spannungsabsenkung ist hier **grundsätzlich wirkungslos**, bis die Last abschaltet (Brownout).
- Das ist eine Konzepteigenschaft und kein Codex-Fehler. Sie muss aber als Zustand definiert werden (Befund R13).

### 2.7 Stationäre Regelabweichung [B]

Ursache ist die endliche DC-Verstärkung. Jeder Mikroampere Injektion kostet R_INJ/(G_DC · 0,5 V/A) = 1 MΩ/5,5 Ω ≈ **182 mA** Eingangsstrom (Lesart A). Dazu kommt die konstante Totzone aus 2.4.

### 2.8 Ausgangshub und Sättigung [B]

Der TLV9002 ist RRIO mit Eingangsbereich (V−)−0,1…(V+)+0,1 V **[G]** (DS-9002, S. 17). `I_SENSE` (bis ≈ 1,6 V bei 3 A) und `VSET` liegen im Bereich.

Der Verstärker sättigt in zwei Fällen:
- **Unten:** Er sättigt dauerhaft, solange I_IN < I_ON ist. Das ist der Normalfall im CV-Betrieb.
- **Oben:** Er sättigt, sobald Δ > ΔV_max verlangt wird. Dann ist die Begrenzung verloren (Abschnitt 2.6).

### 2.9 Clamp- und Anti-Windup-Beschaltung [B]

- **Klemmnetz:** R_CL und DCL_L/DCL_H klemmen einen Knoten auf GND bzw. `VA_3V3`. Das sind die Versorgungsschienen des OPV selbst. Der Ausgang eines RRO-OPV kann sie ohnehin nicht überschreiten, die Dioden leiten also nie.
  - Nach der Netzliste führt R_INJ von `EA_OUT` ab und nicht vom Klemmknoten. Das Klemmnetz ist dann ein Stichzweig ohne Funktion.
  - Führt R_INJ dagegen vom Klemmknoten ab, wirkt R_CL nur als Serienwiderstand.
  - **Das Klemmnetz ist in beiden Fällen wirkungslos.**
- **„R_AW = 100 kΩ parallel zu C_INT“:** Das ist elektrisch derselbe Pfad wie R_FB. Ein Anti-Windup im eigentlichen Sinn gibt es nicht, nämlich eine Begrenzung des Integratorzustands nahe der Einsatzschwelle.
  - Die Erholung aus der unteren Sättigung bestimmt τ = 10 ms (bzw. 5 ms).

### 2.10 Dynamik [B]

- Unmittelbar nach einem Lastsprung wirkt nur der Pfad mit Verstärkung 1. Die Injektion beginnt dann erst bei V_IS ≳ V_FB + V_D ≈ 0,92 V. Das entspricht **≈ 1,8 A** Eingangsstrom, unabhängig von der Stufe.
- Die volle statische Wirkung ist erst nach einigen τ erreicht, also nach etwa 20–30 ms.
- In dieser Zeit begrenzt nur der TPS25947. Dessen kleinste einstellbare Schwelle ist 0,425–0,575 A **[G]** (Abschnitt 3).
- Bei der 80- und der 470-mA-Stufe verletzt das die USB-Grenzen. Unit Loads sind absolute Maxima und keine Mittelwerte **[U-R1, U-R60]**.
- Die genauen Überschwinger muss die Simulation quantifizieren. Die Größenordnung folgt aber schon aus der Struktur.

### 2.11 Fazit und kleinste Korrektur (Startwerte, keine Freigabe)

**1. FB-Teiler festlegen.** R_FBB = 10,0 kΩ, R_FBT = 31,6 kΩ.
- So empfiehlt es TI (DS-62933, S. 19). Ergebnis: V_nom = 0,8 · (1 + 3,16) = 3,33 V **[B]**.

**2. Volle Injektionsautorität herstellen.** R_INJ ≈ 22 kΩ statt 1 MΩ.
- I_INJ,max ≈ (3,28 − 0,8 − ≈ 0,3) / 22 kΩ ≈ 99 µA, ΔV_max ≈ 3,1 V **[B]**.
- Die Begrenzung kann den Bus damit über den ganzen Bereich absenken und sättigt nicht mehr vor dem Brownout.
- Leck- und FB-Fehlerströme werden gegenüber ≈ 100 µA vernachlässigbar (Befund R3).
- Achtung: Das Kurzschlussverhalten ändert sich (Befund R13).

**3. Echter PI-Regler.** Kein DC-Widerstand in der Rückkopplung, sondern R_Z in Reihe mit C_I.
- Startwerte: C_I = 10 nF, damit τ_I = R_ERR · C_I = 100 µs. R_Z nach Phasenreserve aus der Simulation **[A]**.
- Die stationäre Abweichung reduziert sich dann auf die Offsets: INA 50 µV ≙ 2,5 mA, OPV 2 mV ≙ 4 mA **[G]**, plus Referenz- und Teilertoleranzen.

**4. Anti-Windup.** Untere Klemmung von `EA_OUT` knapp unter die Einsatzschwelle, etwa 0,6–0,7 V.
- Möglich ist das mit Diode oder Transistor auf einen niederohmigen Hilfsknoten aus der Referenz.
- Damit erholt sich die Regelung aus dem Ruhezustand in ≲ 0,2 ms statt 20–30 ms **[B]**.
- Ein OPV-Kanal dafür ist frei, wenn statt TLV9002 der TLV9004 (gleiche Familie, vier Kanäle) verwendet wird (Befund N6).

**5. Bisheriges Klemmnetz.** R_CL und DCL_L/H sowie R_AW entfallen oder werden durch Punkt 4 ersetzt.

---

## 3. Bauteile und Beschaltung

### 3.1 Prüfung der aktiven Bauteile

| Bauteil / Rolle | Herstellerdaten (Klasse, Quelle) | Befund im Entwurf |
|---|---|---|
| **U1 TPS259472ARPWR** (USB-Eingangs-eFuse) | <ul><li>2,7–23 V Betrieb, 28 V **[AM]**, −15 V verpolfest (S. 1)</li><li>Variante 472: Überspannungsklemme (OVC), OVCSEL wählbar 3,88/5,74/13,85 V; PG/PGTH; Auto-Retry (Device Comparison, S. 4)</li><li>Strombegrenzung über R_ILM: 0,425–0,575 A bei 6,65 kΩ, 3,96–4,84 A bei 750 Ω **[G]** (S. 9)</li><li>Echte Rückstromsperre mit Rückschwelle −36…−22 mV **[G]** (S. 10)</li><li>IQ(ON) 426 typ / 610 µA max (S. 9)</li><li>EN/UVLO-Schwellen: steigend 1,183–1,223 V, fallend 1,076–1,116 V; Pin „Do not leave floating“ (S. 5, S. 9)</li></ul> | <ul><li>R_ILM, C_dVdt, ITIMER, OVCSEL, EN/UVLO-Teiler und PGTH sind **nicht angegeben**.</li><li>OVCSEL muss offen bleiben (Klemme 5,25–6,2 V). An GND würde die Klemme bei 3,65–4,1 V den Buck-Eingang aushungern.</li><li>Die Klemmspannung bis **6,12 V** (S. 9) übersteigt im Fehlerfall den TLV703-Grenzwert von 6 V **[AM]**.</li><li>Als USB-Begrenzung für 80/470 mA ungeeignet (Minimum 0,425 A, Toleranz ±10 % erst ab 1 A).</li></ul> |
| **U2 TPS62933** (PFM-Buck) | <ul><li>V_IN 3,8–30 V</li><li>VIN-UVLO steigend 3,4–3,8 V, fallend 3,1–3,5 V **[G]** (S. 6)</li><li>EN-Schwelle 1,21/1,28 V, interner Pull-up 0,7 µA + 1,4 µA Hysterese; „EN pin can be floating“ = eingeschaltet (S. 6, S. 16)</li><li>V_FB ±2 %; I_FB 0,15 µA (S. 6)</li><li>Max. Duty 98 %, Prebias-Start (S. 16)</li><li>OVP bei FB > 115 %, nicht verriegelnd (§9.3.11, S. 24); Hiccup bei Dauerkurzschluss (§9.3.12, S. 24)</li></ul> | <ul><li>L, C_IN, C_OUT, C_SS, RT, C_BST und FB-Teiler fehlen.</li><li>Die interne OVP misst über FB den **Bus** und nicht `BUCK_OUT_PRE` (K4).</li><li>EN mit Pull-up: Bei offenem oder fehlendem Pull-up-Pfad schaltet der interne Pull-up den Wandler ein. Das ist nicht ausfallsicher (R7).</li></ul> |
| **U3 INA186A1** | <ul><li>V_S 1,7–5,5 V, 6 V **[AM]**</li><li>V_CM −0,2…40 V; V_OS ±50 µV; Gain-Fehler ±1 % **[G]** (S. 1, S. 4)</li><li>ENABLE nur bei DDF (SOT-23-8) und YFD; bei Low **Ausgang hochohmig** (S. 3)</li><li>V_ZL (Nullstromausgang) bis 10 mV **[G]**; BW 45 kHz **[T]** (S. 5)</li></ul> | <ul><li>Package/MPN ist nicht festgelegt. EN setzt INA186A1**IDDF** voraus.</li><li>Bei EN = Low floatet der +-Eingang des OPV, weil kein Pull-down vorhanden ist (R8).</li><li>V_ZL 10 mV entspricht 20 mA. Unproblematisch für 80 mA, aber relevant für jede Suspend-Messung.</li></ul> |
| **U4 TLV9002** (Fehlerverstärker + Referenzpuffer) | <ul><li>1,8–5,5 V</li><li>V_OS ±1,6 mV (25 °C) bzw. ±2 mV (−40…125 °C) **[G]**; RRIO (S. 17)</li><li>Eingänge diodengeklemmt an die Schienen, ±10 mA (S. 14)</li></ul> | <ul><li>Grundsätzlich geeignet.</li><li>Beide Kanäle sind belegt (EA, Puffer). Für Anti-Windup-Referenz oder einen VINDPM-Zweig **[U-H6]** bleibt kein Kanal (N6).</li><li>Unversorgt: Eingänge über Klemmdioden an `VA_3V3`. Unkritisch, da alle Eingangsquellen aus demselben `VA_3V3`/`VBUS_PROT` stammen.</li></ul> |
| **U5 TLV70333DBVR** (Analog-LDO) | <ul><li>V_IN 2–5,5 V; 6 V **[AM]** (S. 4)</li><li>Dropout 375 mV max bei 300 mA (S. 5)</li><li>Body-Diode leitet bei V_OUT > V_IN ohne Begrenzung (S. 10)</li></ul> | <ul><li>Je 1 µF an IN und OUT ist plausibel.</li><li>EN-Anschluss in der Netzliste nicht genannt.</li><li>OVC-Fehlerfall siehe U1.</li></ul> |
| **U6 „LM74702-Q1“ + Q1** (Ausgangssperre) | <ul><li>**MPN nicht auffindbar.** Familie LM74700/01/03-Q1: „3.2-V to 65-V input range (3.9-V start up)“ (DS-74700 S. 1; DS-74701 S. 1; DS-74703 S. 1)</li><li>Tabelle DS-74700, S. 6: V_ANODE Betrieb **4–60 V**, POR steigend 3,9 V, fallend 2,2–3,1 V</li></ul> | **Kritisch (K3).** Am 3,3-V-Bus startet der Controller nicht. Q1 ist ohne MPN. |
| **U7 LM4040D25** (2,5-V-Referenz) | <ul><li>D-Klasse: ±25 mV bei 25 °C, **±49 mV** über −40…85 °C **[G]**</li><li>I_Z,min 75 µA (25 °C) bzw. 80 µA (voller Bereich) (DS-4040, §6.9, S. 10)</li></ul> | Der Vorwiderstand von `VA_3V3` fehlt. Bei 0,8 V Spannungsreserve muss er ≤ (3,234 − 2,549) V / 80 µA ≈ **8,5 kΩ** sein **[B]** (R9). |
| **U8 TLV3012BIDBVR** (OVP) | <ul><li>**TLV3012x = Push-Pull, TLV3011x = Open-Drain** (DS-301x S. 1)</li><li>Pins: OUT 1, V− 2, IN+ 3, IN− 4, REF 5, V+ 6 (S. 3)</li><li>B-Version: V_REF 1,223–1,260 V; Drift ≤ 100 ppm/°C; V_OS ±6 mV (25 °C) bzw. ±9 mV (−40…125 °C); **integrierte Hysterese 2–8 mV**; Fail-safe-Eingänge (S. 1, S. 8)</li><li>t_ON (Power-on) 1,9 ms **[T]** (S. 10)</li></ul> | **Kritisch (K5).** Push-Pull widerspricht „Open-Drain `OVP_KILL`“. Pinbelegung und Hysteresenetz fehlen (R4). |
| **D_FB BAT54H** | Datenblatt nicht abrufbar | V_F im µA-Bereich und Sperrstrom über die Temperatur sind **[A]** (R3). |

### 3.2 Übereinstimmung Schaltplan, Netzliste und Entwurfsbericht

| Nr. | Stelle | Widerspruch bzw. Fehler |
|---|---|---|
| 1 | Netzliste, Bericht | `TLV3012B` „Open-Drain“. Laut Datenblatt Push-Pull (K5). |
| 2 | Netzliste | R_FB und R_AW sind beide 100 kΩ parallel zu C_INT. Der Bericht nennt einen Widerstand (Abschnitt 2.1). |
| 3 | Netzliste | Das Klemmnetz (R_CL, DCL) ist an keinen wirksamen Knoten angeschlossen (Abschnitt 2.9). |
| 4 | Netzliste | `OVP_KILL` zieht „`EN_SAFE` und U2 EN über 100-kΩ-Pull-ups“. Unklar ist, ob das ein Netz oder zwei sind. Ein einzelner Open-Drain-Ausgang kann zwei getrennte Netze nur über Dioden ziehen. |
| 5 | SVG ↔ Netzliste | Im SVG endet die `EN_SAFE`-Linie im Rechteck von **U1** (bei x = 400). Laut Netzliste geht `EN_SAFE` an U2 EN und U3 EN. Die Freigabe von U1 (EN/UVLO) ist nirgends festgelegt. |
| 6 | SVG | Es fehlen FB-Teiler, U4B-Puffer, Klemmnetz, Hysteresenetz, USB-Sink-/Freigabelogik und alle Werte. Das SVG ist als schematisch deklariert, für einen Review aber nicht prüfbar. |
| 7 | Bericht | Abschnitt „Fehler- und Toleranzsicht“ nennt eine „TLV431-/LM4040-Referenz“. Die Netzliste enthält nur LM4040D25. |
| 8 | Bericht, Netzliste | „LM74702-Q1“ ist nicht auffindbar (K3). |
| 9 | `README.md` (Testordner) | Kündigt „Hashes“ in `MODEL-CHECK.md` an. Dort stehen keine. |
| 10 | Bericht | Laut Bericht „kein Firmware-only-Schutz“. Die Quelle von `EN_SAFE` (Sink-Controller, Recovery/Reset) ist aber nicht definiert. |

Korrekt sind:
- die Polarität der FB-Injektion,
- VSET-Werte, OVP-Nennschwelle (1,242 · 2,91 = 3,614 V) und INA-Offsetumrechnung (2,5 mA),
- die Angaben zum TPS62933: 98 % Duty, Prebias-Start, nicht verriegelnder Schutz und 3,8–30 V.

---

## 4. Rückstromsperre und Feedback

### 4.1 Zustandsanalyse des aktuellen Entwurfs

Annahmen: LM7470x-Verhalten laut Geschwisterdatenblättern; Q1 als N-FET mit Body-Diode von `BUCK_OUT_PRE` (Anode) nach `CELL_BUS_OUT`.

| Zustand | Verhalten [B] auf Basis [G] | Bewertung |
|---|---|---|
| Normaler Vorwärtsbetrieb, Bus 3,3 V | Der Controller braucht zum Start V_ANODE ≥ 3,9 V und laut Tabelle ≥ 4 V Betriebsspannung. Bei 3,3 V startet er nicht, Q1 bleibt aus, der Strom fließt über die Body-Diode. Rechnung: V_F ≈ 0,7–0,9 V **[A]**, bei 3 A ≈ 2–2,7 W. | **Nicht funktionsfähig** |
| Bus extern höher gehalten | Die Body-Diode sperrt. FB > 0,8 V, der PFM-Buck schaltet nicht. Kein Rückstrom über den Leistungspfad. | Funktional richtig, aber nur dank Body-Diode |
| V_IN vorhanden, Regler deaktiviert | Der Buck schaltet nicht. Die Body-Diode sperrt Bus → `BUCK_OUT_PRE`. Eigenverbrauch aus VBUS ≈ 0,7–1,1 mA (Abschnitt 6.3). | In Ordnung |
| V_IN fehlt, Bus extern versorgt | Die Body-Diode sperrt, kein Pfad Bus → SW → HS-Body-Diode → VIN. Die OVP-Eingänge des TLV301xB sind fail-safe (DS-301x S. 1), also keine Rückspeisung in `VA_3V3`. Es bleibt der Laststrom des FB- und OVP-Teilers am Bus. | In Ordnung |
| Kaltstart mit entladenem Bus | Die Soft-Start-Rampe lädt den Bus über die Body-Diode: `BUCK_OUT_PRE` = V_BUS + V_F. Erreicht `BUCK_OUT_PRE` 3,9 V, startet der Controller und schaltet Q1 ein. Der Bus springt auf `BUCK_OUT_PRE` ≈ 3,3 V + V_F ≈ **4,0–4,2 V**. Der PFM-Buck kann nicht senken, der Bus entlädt sich nur über die Last. Danach hält die POR-Hysterese (fallend 2,2–3,1 V) den Controller bei 3,3 V knapp an. | **Überspannungsimpuls > 3,6 V** am Bus (ESP32 **[A]**). Kritisch. |
| Start mit vorgeladenem Bus | Bei Bus 3,3 V und neuem V_IN bleibt der Controller aus, bis `BUCK_OUT_PRE` ≥ 3,9 V. Dann gleicher Impuls, abgeschwächt durch den stärkeren Bus. | Kritisch, wie Kaltstart |
| Strombegrenzung aktiv (Bus wird abgesenkt) | Fällt der Bus unter ≈ 2,2–3,1 V, fällt der Controller ab (POR fallend). Es folgt Body-Diode, Anstieg von `BUCK_OUT_PRE` und erneuter Start bei 3,9 V. Ergebnis ist eine **Kippschwingung** mit Überspannungsspitzen. | Kritisch |
| Trennung Wandlerausgang ↔ Bus | Echte Trennung gibt es nur in Rückwärtsrichtung (Body-Diode). In Vorwärtsrichtung trennt nichts. | Ausreichend als Rückstromsperre, aber keine Überspannungstrennung |

### 4.2 Hebt der Regler seinen eigenen Ausgang unkontrolliert an? [B]

**Ja.** Das gilt grundsätzlich für jedes Sperrelement, solange FB dahinter liegt:
- Ist das Element gesperrt oder abgeschaltet, während der Bus unter dem Sollwert liegt, ist die Spannungsregelung des Bucks **offen**. Der Buck treibt `BUCK_OUT_PRE` bis zur Duty-Grenze (98 %, DS-62933 S. 16), also bis nahe V_IN von bis zu 5,5 V.
  - Die interne OVP (FB > 115 %, S. 24) sieht nur den Bus und greift nicht ein.
- **Mit Body-Diode** (LM7470x + FET) ist der Anstieg auf V_BUS + V_F begrenzt (≈ +0,7–0,9 V). Der Impuls entsteht beim Einschalten des FET (Abschnitt 4.1).
- **Ohne Body-Diode** (Back-to-back-Element wie TPS25947, oder Element in UVLO, im Fehler, abgeschaltet oder in der Auto-Retry-Pause) gibt es keinen Pfad. Dann gilt `BUCK_OUT_PRE` → bis ≈ 5,4 V, und beim Wiedereinschalten wird diese Ladung auf den Bus übertragen.
  - Die Höhe hängt vom Kapazitätsverhältnis C_OUT,Zelle : C_Bus ab. Beim TPS25947 begrenzt dVdt die Anstiegsgeschwindigkeit, aber nicht den Endwert.

### 4.3 Kann der gewählte Rückstromschutz im ganzen Spannungsbereich arbeiten?

**Nein.** Der Bus deckt bei aktiver Strombegrenzung etwa 0–3,45 V ab (Variante B), in der Codex-Zelle 3,3 V nominal. Die LM7470x-Familie braucht 3,9 V zum Start und arbeitet laut Tabelle ab 4 V. Das ist eine Datenblattfrage und keine Simulationsfrage.

Für den **Batteriepfad** (6–25,2 V Eingangsseite) ist die Familie dagegen grundsätzlich passend. So war sie in der Zenode-Recherche auch eingeordnet.

### 4.4 Kleinste Korrektur

**1. Sperrelement ersetzen** durch eines mit Betrieb ab ≤ 2,7 V.
- **Prüfkandidat:** ein zweiter TPS25947 am Zellausgang.
  - Betrieb 2,7–23 V, echte Rückstromsperre, Strombegrenzung, dVdt (DS-25947 S. 1, S. 9–10). Er ist bereits Teil des Entwurfs.
  - Mitzudenken: OUT-Leckstrom in der Rückstromsperre bis 234 µA (S. 10) in Richtung `BUCK_OUT_PRE`.
  - Wiedereinschaltschwelle V_FWDTH 83–125 mV (S. 10): Erst wenn `BUCK_OUT_PRE` ≈ 0,1 V über dem Bus liegt, leitet das Element wieder.
  - Mit OVCSEL an GND klemmt die Variante 472 ihren Ausgang auf 3,2–4,2 V (S. 9). Das ist ein Grobschutz gegen einen Kurzschluss des High-Side-Schalters, aber nicht ≤ 3,6 V.
- **Alternative:** ein Ideal-Dioden-Controller mit separater Versorgung, z. B. aus `VA_3V3` oder `VBUS_PROT`. Von Codex anhand des Datenblatts zu qualifizieren.

**2. FB-Abgriff entscheiden.** Zwei Varianten, die die Simulation vergleichen soll:
- **(a) FB vor dem Sperrelement.**
  - Keine offenen Schleifenzustände, damit entfällt K4 vollständig.
  - Kosten: Der Spannungsabfall am Element erscheint als lastabhängiger Droop. Beim TPS25947 sind das etwa 28 mΩ · 3 A ≈ 85 mV plus Vorwärtsregelung 4,7–16,9 mV (S. 10).
  - Der Droop muss in die Prioritätsstaffel eingerechnet werden. Bei 150 mV Staffel (Variante B) ist das knapp, bei 300 mV (Variante A) unkritisch **[B]**.
- **(b) FB hinter dem Element** wie bisher, zusätzlich mit lokaler Begrenzung.
  - Ein zweiter Teiler von `BUCK_OUT_PRE` über eine Diode auf FB bildet ein Maximum aus Bus und `BUCK_OUT_PRE` − Offset.
  - Damit bleibt `BUCK_OUT_PRE` bei gesperrtem Element ≤ V_nom + ≈ 0,15 V **[A]**.

**3. Sequenz.** Das Sperrelement muss freigegeben und betriebsbereit sein, **bevor** der Buck-EN freigegeben wird.

---

## 5. Sicherheits- und Freigabeschaltung

### 5.1 Tatsächliche OVP-Schwelle [B]

`V_TH,BUS = (V_REF ± V_OS) · (1 + R1/R2)` mit R1 = 191 kΩ und R2 = 100 kΩ.
- Für die Widerstände nehme ich ±1 % an **[A]**. Die Netzliste nennt keine Toleranz. Der Teilerfaktor liegt dann bei 2,872–2,949.
- Die Werte der TLV3011B/12B stammen aus DS-301x, S. 8.
- Beim Gesamtbereich habe ich die Referenzdrift als ±100 ppm/°C · 85 K ≈ ±0,85 % angenähert. Der CMRR-Einfluss bei V_CM ≈ 1,24 V ist mit ≈ +2,5 mV angesetzt (54 dB min, S. 8).

| Bedingung | V_REF | V_OS | Schwelle am Bus |
|---|---|---|---|
| nominal | 1,242 V | 0 | **3,61 V** |
| 25 °C, Worst Case | 1,223–1,260 V | ±6 mV | **3,50–3,73 V** |
| −40…125 °C, Worst Case | ≈ 1,212–1,271 V | ±11,5 mV | **3,45–3,78 V** |

Hysterese:
- Integriert sind 2–8 mV am Eingang, das entspricht **6–23 mV am Bus**.
- Wirkung und Pin des zusätzlichen 1-MΩ-Netzes sind **nicht bestimmbar**:
  - Für „Low bei Überspannung“ muss der Teiler an IN− und REF an IN+ liegen.
  - Mitkopplung müsste dann auf IN+ (= REF-Knoten) wirken. Der REF-Ausgang ist niederohmig (Lastregelung 0,36 mV/mA, S. 8), 1 MΩ daran bewirkt praktisch nichts.
  - Auf IN− gelegt wäre es **Gegenkopplung**, also eine Schwingungsneigung.

Bewertung der Schwelle:
- **Obergrenze 3,78 V:** liegt über dem angenommenen ESP32-S3-Grenzwert von 3,6 V **[A]**. Die OVP schützt die Last also nicht zuverlässig.
- **Untergrenze 3,45 V:** fällt mit dem oberen Prioritätssollwert in Variante B (3,45 V) zusammen. Im Codex-Aufbau (3,3 V nominal) gilt:
  - Der Bus liegt bei 3,3 · 1,02 · ≈ 1,014 ≈ 3,41 V **[B]**.
  - Hinzu kommen der Leckstromhub aus R3 und PFM-Überschwinger bei Lastabwurf.
  - Fehlauslösungen sind damit wahrscheinlich.

### 5.2 Verhalten in den geforderten Fällen

| Fall | Aktueller Entwurf [B] | Bewertung |
|---|---|---|
| Ohne Firmware | U2 EN über 100 kΩ an `VA_3V3`. Der Buck läuft etwa 0,5–1 ms nach `VA_3V3` an (RC 100 kΩ · 10 nF, Schwelle 1,21 V). Die Stufe ist fest bestückt. | USB-Startregel verletzt (K6) |
| Firmware-Absturz | Kein Keep-Alive. Die Zelle bleibt auf der zuletzt gültigen bzw. bestückten Stufe. Suspend kann nicht mehr eingehalten werden **[U-H5]**. | Relevant (R12) |
| Fehlende Analogversorgung | Der EN-Pull-up hängt an `VA_3V3` = 0 V, damit ist EN ≈ 0 V und der Buck aus. **Einzelfehler** „Pull-up offen“ (Bestückungsfehler): Der interne EN-Pull-up schaltet den Buck ohne Strombegrenzung ein (DS-62933 S. 16). | Nicht einzelfehlersicher (R7) |
| Kurzschluss/Überlast am Bus | Der Buck begrenzt zyklusweise (HS 4,2–5,8 A) mit Hiccup. Ohne funktionierende Injektion (K1/K2) fällt FB ab, UVP und Hiccup greifen. **Nach** der Korrektur mit voller Autorität kann die Injektion FB halten und Hiccup verhindern (R13). | Mit Korrektur neu zu bewerten |
| Mehrere Signale an `EN_SAFE` | Push-Pull-Ausgang gegen andere Pull-downs: Treiberkonflikt, Pegel undefiniert, im Kurzschlussfall bis 10 mA (DS-301x S. 4). | Kritisch (K5) |
| Wiederholtes Wiedereinschalten | OVP ohne Verriegelung: Abschalten, Bus fällt unter die Schwelle minus 6–23 mV, nach ≈ 1 ms EN wieder an, Soft-Start, erneute Überspannung. Das ergibt einen Hiccup-Zyklus im ms-Bereich. Hinzu kommen die Auto-Retry-Variante des TPS259472A und Brownout-Schleifen der Last bei zu kleiner Stufe. | Relevant (R4, R13) |
| Abschaltung bei extern versorgtem Bus | `OVP_KILL` schaltet nur den **eigenen** Buck ab. Kommt die Überspannung von außen (andere Zelle, Kurzschluss des High-Side-Schalters einer anderen Zelle), wirkt das nicht. Kurzschluss des eigenen High-Side-Schalters: EN bewirkt nichts, V_IN bleibt anliegen, weil `OVP_KILL` U1 nicht abschaltet. Liegt die OVP aller Zellen am gemeinsamen Bus, schalten bei einem Überschwinger **alle** Zellen ab. | Relevant (R4) |

### 5.3 Nachgewiesen, vorgesehen, offen

| Status | Schutzfunktion |
|---|---|
| **Hardwareseitig durch Herstellergarantie vorhanden** (Wert im Entwurf teils noch offen) | <ul><li>TPS25947: echte Rückstromsperre zur USB-Buchse, Überspannungsklemme 5,0–6,12 V, Strombegrenzung ≥ 0,425 A, Fast-Trip, Übertemperatur (DS-25947 S. 1, S. 9–10)</li><li>TPS62933: zyklusweise Strombegrenzung, Hiccup, OTP, FB-OVP 115 %, VIN-UVLO (DS-62933 S. 6, S. 24)</li><li>TLV301xB: Fail-safe-Eingänge, POR (DS-301x S. 1)</li></ul> |
| **Vorgesehen, aber im Entwurf nicht funktionsfähig** | Analoge Eingangsstrombegrenzung (K1, K2), Ausgangs-Rückstromsperre (K3), `OVP_KILL`/`EN_SAFE` (K5), Klemmnetz und Anti-Windup (R1) |
| **Offen** | USB-Sink-/Freigabelogik, Startfenster-Timeout, Keep-Alive, Rp-Deckel, VBUS-Erkennung, Suspend-Aus, Inrush-Sequenz, OVP-Verriegelung, Begrenzung von `BUCK_OUT_PRE` (K4) |

---

## 6. USB-Konformität

### 6.1 Einordnung der Produktentscheidung D-R6-010

**Dauerbetrieb nur mit 100 mA ist ein Ziel, keine Pflicht.** USB-Start, Enumeration und Suspend bleiben verbindlich. Daraus folgt **[B]** auf Basis von **[U-R2, U-R7]**:
- Die **80-mA-Stufe bleibt funktional nötig**, und zwar für den Start und die Enumeration an jedem Default-Rp-Port (PC, Hub). Ohne sie gibt es keinen Weg in die 500-mA-Konfiguration.
- Die Firmware muss Boot und Enumeration in etwa 80 mA abbilden: Funk aus, LEDs aus. Ob das gelingt, ist eine Firmwarefrage **[A]**.
- **Entfallen darf:** ein dauerhafter, voll funktionsfähiger Betrieb bei 100 mA, z. B. an busgespeisten Hubs **[U-R36, U-R39]**.
- Statt einer aufwendigen 100-mA-Optimierung genügt ein definierter Rückfall: Kommt innerhalb des Startfensters keine Konfiguration zustande, schaltet die Zelle ab, bis neu eingesteckt wird **[U-H4]**. Das vermeidet zugleich Brownout-Schleifen (R13).

### 6.2 Abgleich Anforderung ↔ Entwurf

| USB-Anforderung | Entwurf | Fehlt bzw. Schnittstelle |
|---|---|---|
| **Vor dem Verbinden:**<ul><li>2,5 mA, bzw. 100 mA nur ≤ 100 ms vor dem Verbinden</li><li>verbinden innerhalb von 1 s</li></ul>[U-R7, U-R8] | Buck selbstfreigegeben, Stufe nach Bestückung, I_ON ≥ 240 mA | <ul><li>EN-Grundzustand aus</li><li>Hardware-Grundstufe 80 mA</li><li>Startfenster-Timeout ≤ 1 s **[U-H4]**</li><li>PO-Entscheidung zur strikten 100-ms-Regel (USB-Bericht §6)</li></ul> |
| 100 mA unkonfiguriert, 500 mA konfiguriert, absolute Maxima [U-R1–R3, U-R60] | K1, K2, R2: stationär und dynamisch nicht eingehalten | <ul><li>Korrektur K1/K2</li><li>Stufenumschaltung zur Laufzeit (Signal `I_SEL`, Hardware-Grundzustand = niedrigste Stufe)</li><li>Nachweis des Überschwingens</li></ul> |
| Type-C Rp 1,5/3 A, Rp verfolgen, Herabstufung ≤ 60 ms [U-R21, U-R22, U-R35] | „Sink-Controller als Schnittstelle“, nicht definiert | <ul><li>Rp-Erkennung CC1/CC2 hochohmig (Rd 5,1 kΩ ±10 %) als **Hardware-Deckel** über der Firmware-Anforderung **[U-H1]**</li><li>Stufenwechsel innerhalb tSinkAdj</li></ul> |
| Suspend 2,5 mA, Mittel über 1 s, spätestens nach 10 ms [U-R29–R31] | Nur über `EN_SAFE` (Quelle offen) | <ul><li>Signal „Zelle aus“</li><li>Eigenverbrauch im Aus-Zustand ≈ 0,7–1,1 mA **[B]** (Abschnitt 6.3)</li><li>Ohne weitere Quelle ist die Tastatur dann von D nicht versorgt. Remote-Wakeup aus D allein erfordert einen Mikrostrom-Betrieb der Zelle, den die Analogregelung nicht auflösen kann (2,5 mA ≙ 1,25 mV < V_ZL 10 mV). Das ist Aufgabe von System und Firmware.</li></ul> |
| BC-1.2-DCP darf über 0,5 A einbrechen [U-R41] | nicht berücksichtigt | Eingangsspannungsregelung **[U-H6]**, für D optional (PO-Entscheidung). Dafür ist ein OPV-Kanal nötig (N6). |
| VBUS 4,0–5,5 V, transient 3,67 V [U-R49–R53] | TPS62933-UVLO fallend 3,1–3,5 V **[G]**: übersteht Transienten | <ul><li>Reserve des Wandlers bei 4,0 V und 3 A ist knapp (R6)</li><li>EN/UVLO-Teiler des TPS25947 muss unter 3,67 V freigeben bzw. halten</li></ul> |
| Inrush ≙ 10 µF ∥ 44 Ω; C_RPB 1–10 µF [U-R55–R57] | Keine Werte (C_dVdt, C_IN, C_SS, C_Bus) | Dimensionierung und Sequenz eFuse-PG → Buck-EN (R5, R7) |
| Kein Strom aus VBUS heraus [U-R66, U-R67] | TPS25947: Rückstromsperre **[G]**; Leckstrom unversorgt 4,86 µA bei 12 V (S. 10) | Erfüllt, vorbehaltlich der Werte |
| D+-Pull-up nur bei vorhandenem VBUS [U-R68] | Keine VBUS-Erkennung am Port | VBUS-Erkennung **vor** U1 **[U-H3]** |

### 6.3 Eigenverbrauch der Zelle außerhalb des Shunts [B]

Datenblatt-Maxima bzw. Rechnung, sofern nicht anders gekennzeichnet:

| Verbraucher | Strom |
|---|---|
| TPS25947 IQ(ON) | ≤ 610 µA |
| TLV703 Masse | ≤ 55 µA |
| INA186 | typ. 48 µA **[T]**, aktiv |
| TLV9002 | 2 × ≈ 60 µA **[T]** |
| LM4040 mit Vorwiderstand | ≈ 80–110 µA |
| TLV3011B | ≤ 3,6 µA |
| OVP-Teiler | ≈ 12 µA |
| Pull-ups | je 33 µA |

Summen:
- **Aktiv ≈ 0,9–1,1 mA.**
- Mit Buck aus und INA im Shutdown ≈ 0,7–0,9 mA.

Dieser Strom fließt aus `VBUS_PROT` und damit **nicht** durch den Shunt. Bei der 80-mA-Stufe ist er abzuziehen.

---

## 7. Simulationsfähigkeit

### 7.1 Fehlende Bauteilwerte

| Block | Fehlende Werte |
|---|---|
| TPS62933 | R_FBT/R_FBB, L1, C_IN, C_OUT, C_SS, RT bzw. f_SW, C_BST |
| TPS25947 (U1, ggf. zweites Exemplar) | R_ILM, C_dVdt, C_ITIMER, OVCSEL, EN/UVLO-Teiler, PGTH-Teiler |
| Fehlerverstärker | korrigierte Topologie (K1), R_Z, C_I, Anti-Windup-Knoten, R_INJ (K2) |
| Referenz | LM4040-Vorwiderstand, Pufferbeschaltung |
| OVP | Pinbelegung, Hysteresenetz bzw. Verriegelung, Toleranzen der Widerstände |
| Freigabe | eindeutige Netzdefinition `EN_SAFE`/U2 EN/U1 EN/U3 EN, Grundpegel, Zeitkonstanten |
| Ausgangssperre | Ersatzbauteil und FET (K3), FB-Abgriffsvariante (K4) |
| Bus | C_Bus der Zelle und des Systems, Lastmodell |
| USB-Quelle | Leerlaufspannung 4,75–5,5 V, Kabel ≤ 500 mV VBUS / 250 mV GND bei Nennstrom **[U-R51]**, Kabelinduktivität **[A]**, C_RPB 1–10 µF am Stecker |

### 7.2 Fehlende Schaltungsteile (für die Einzelzelle ideal modellierbar)

- Stufenwahl `I_SEL`: ideale Schalter, Grundzustand 80 mA.
- Zell-Freigabe mit Startfenster-Timeout: ideale Logik mit Verzögerung.
- Rp-Deckel: idealer Schalter. Die CC-Hardware selbst gehört nicht in diese Simulation.
- Zweite Quelle bzw. andere Zelle: Spannungsquelle mit Serienwiderstand und Ideal-Diode, Sollwert V_nom − {0 … 300 mV}.
- Lastmodelle: ohmsch, Konstantstrom, Konstantleistung mit Brownout-Schwelle, Lastsprünge.

### 7.3 Erforderliche Modelle und bekannte Grenzen

| Modell | Status laut `MODEL-CHECK.md` bzw. Annahme | Grenze bzw. Vorprüfung |
|---|---|---|
| TPS62933 `SLUM790` | Vorhanden, PSpice-verschlüsselt | <ul><li>Nur in PSpice-kompatiblen Simulatoren (z. B. PSpice for TI) sicher lauffähig</li><li>IQ und Temperatur nicht modelliert (Modellhinweis)</li><li>FB-Leckstrom vermutlich nicht modelliert, daher als Stromquelle ergänzen **[A]**</li></ul> |
| INA186A1 `SBOMBE8` | Vorhanden | Grenzen bei V_S < 5 V und großen Ausgangshüben laut TI-Hinweis; bei 3,3 V prüfen |
| TPS25947 | **Nicht beschafft** | TI-Modell auf der Produktseite prüfen **[A]**; R_ILM-, dVdt- und Rückstromschwellen gegen DS-25947 S. 9–10 verifizieren |
| TLV9002/TLV9004, TLV3011B, TLV703, LM4040 | **Nicht beschafft** | Hersteller-PSpice-Modelle **[A]**. Offsets sind in Makromodellen meist nominal und für Ecken als Quellen zu ergänzen. |
| Diode D_FB | **Nicht beschafft** | Sperrstrom über die Temperatur fehlt in SPICE-Dioden meist und ist als parametrische Stromquelle anzusetzen |
| FET bzw. Sperrelement | offen (K3) | Herstellermodell |

### 7.4 Notwendige Vorprüfungen der Modelle (vor S1)

1. Jedes Modell einzeln gegen eine Datenblattkurve bzw. einen Tabellenwert:
   - TPS62933: Anlauf, PFM bei 10 mA, Prebias-Start, V_FB, HS-Strombegrenzung.
   - TPS25947: Strombegrenzung bei zwei R_ILM-Werten, dVdt-Rampe, Ein- und Austritt der Rückstromsperre (V_REVTH, V_FWDTH).
   - INA186A1: Verstärkung, V_ZL, Bandbreite bei V_S = 3,3 V.
   - TLV9002: Ausgangshub bei 3,3 V.
   - TLV3011B: Schwelle, Hysterese, Open-Drain.
2. Simulator-Kompatibilität des verschlüsselten TPS62933-Modells nachweisen. Ohne lauffähiges Modell keine aussagekräftige Zellsimulation.
3. Offset-, Toleranz- und Leckquellen als Parameter vorbereiten:
   - V_FB ±2 %, Referenz ±2 %, INA ±1 %/±50 µV, OPV ±2 mV,
   - Diodensperrstrom 0…2 µA **[A]**, I_FB 0,15 µA.

### 7.5 Sinnvolle Reihenfolge

| Schritt | Inhalt |
|---|---|
| S0 | Modellvorprüfung (7.4) |
| S1 | Buck nur CV, ohne Injektion: Anlauf, Last 0–3 A, V_IN 4,0/5,0/5,5 V, PFM-Welligkeit, Eingangsstromform |
| S2 | DC-Kennlinie V_BUS(I_INJ) mit idealer Stromquelle an FB. Nachweis von ΔV_max und Linearität. |
| S3 | Geschlossener Strompfad, ohmsche Last, alle vier Stufen: statisch I_IN über Lastsweep; dynamisch Lastsprung unter → über Grenze, Erholung |
| S4 | Bus extern gehalten bei V_nom − {0, 75, 150, 300 mV} und über V_nom; zusätzlich Konstantleistungslast und Brownout |
| S5 | Start- und Sperrfälle: Kaltstart, Prebias, V_IN weg und wieder, EN aus/an, Sperrelement aus/an. Beide FB-Abgriffsvarianten (4.4). Stromübergabe an der Prioritätsgrenze. |
| S6 | OVP/EN: Überspannung von außen, Kurzschluss des High-Side-Schalters (ideal), Verriegelung, kein Hiccup-Zyklus |
| S7 | USB-Szenarien: Einstecken mit Quelle und Kabel gegen den Inrush-Referenzfall, Stufenwechsel 80 → 470 mA und Rp-Herabstufung, Aus-Zustand, Startfenster-Timeout |
| S8 | Toleranzecken (Worst Case bzw. Monte Carlo) für S3, S4 und S6 |

### 7.6 Messgrößen und Erfolgskriterien

Die Grenzwerte sind Vorschläge **[A]**, soweit sie nicht als USB-Anforderung gekennzeichnet sind.

| Messgröße | Kriterium |
|---|---|
| I_USB_VBUS an der Buchse, inkl. Eigenverbrauch | <ul><li>Grundstufe ≤ 100 mA, 470-Stufe ≤ 500 mA: jederzeit nach Abschluss des Inrush **[U-R1, U-R60]**</li><li>1420 ≤ 1,5 A, 2850 ≤ 3,0 A stationär, über alle Toleranzecken</li></ul> |
| Überschwinger von I_USB bei Lastsprung | Für Default-Stufen: kein Überschreiten (absolutes Maximum). Für Rp-Stufen: Dauer und Höhe dokumentiert, Zielwert ≤ 1 ms **[A]**. |
| I_USB bei extern gehaltenem Bus, Δ bis Staffel + 300 mV | Kriterien wie oben, **keine Sättigung** der Injektion |
| V_BUS | <ul><li>nie > 3,6 V **[A, ESP32]**</li><li>im Normalbetrieb ≥ 50 mV unter der minimalen OVP-Schwelle</li></ul> |
| `BUCK_OUT_PRE` | ≤ V_nom + 0,2 V in allen Sperrzuständen **[A]** |
| Inrush | Geladene Ladung und Einbruch an der Quelle höchstens wie bei 10 µF ∥ 44 Ω; Einbruch ≤ 330 mV **[U-R55]** |
| Aus-Zustand | I_USB ≤ 1,5 mA für die Zelle, damit Reserve für Pull-up und Erkennung bis 2,5 mA bleibt **[U-R29]** |
| Rückstrom | 0 in `USB_VBUS` **[U-R66]**; Bus → Zelle bei fehlendem V_IN ≤ 10 µA **[A]** |
| Regelkreis | Kein Grenzzyklus. Sprungantwort ohne Dauerschwingung. Phasenreserve ≥ 45° bzw. Überschwingen ≤ 20 % **[A]**. |
| Erholung aus Sättigung bzw. Ruhezustand | ≤ 1 ms bis zur wirksamen Begrenzung **[A]** |
| Startfenster | Abschalten ≤ 1 s ohne Firmware-Bestätigung **[U-R7]** |
| Stufenwechsel | Neue Grenze wirksam innerhalb tSinkAdj ≤ 60 ms **[U-R22]** |

---

## 8. Befundliste

Spalte „Vor Sim.“: muss vor der ersten Funktionssimulation behoben sein.

### Kritisch

**K1 – Fehlerverstärker ist Lag statt PI; Begrenzung setzt zu spät ein**
- **Komponente:** U4A, R_ERR, R_FB, C_INT, R_AW
- **Fehler:**
  - DC-Verstärkung 11/10 (bzw. 6/5), kein Integrator.
  - Einsatz bei 0,909 · I_SET + 167 mA, also 240 / 595 / 1459 / 2765 mA.
  - Lesart B: 373 / 699 / 1490 / 2688 mA.
  - Stationäre Abweichung 182 mA je µA Injektion.
- **Begründung:** Abschnitte 2.2–2.7 **[B]**. V_FB 0,8 V ±2 % (DS-62933 S. 6). USB-Grenzen sind absolute Maxima **[U-R1, U-R60]**.
- **Korrektur:** Echter PI: R_Z + C_I in Reihe, kein DC-Widerstand; R_AW entfällt. Startwert C_I = 10 nF, R_ERR = 10 kΩ, R_Z per Simulation.
- **Nachweis:** S3, S4, S8
- **Vor Sim.:** **Ja**

**K2 – Injektionsautorität unbestimmt bzw. unzureichend**
- **Komponente:** R_INJ, FB-Teiler (fehlt)
- **Fehler:**
  - Mit TI-Empfehlung R_FBB = 10 kΩ ist ΔV_max = 74 mV.
  - Wird eine größere Absenkung verlangt, fällt die Begrenzung vollständig aus. Die Zelle liefert dann bis zur Strombegrenzung des TPS25947 bzw. bis HS 4,2–5,8 A.
- **Begründung:** Abschnitt 2.5–2.6 **[B]**; DS-62933 §9.3.4 S. 19, S. 6
- **Korrektur:**
  - FB-Teiler festlegen (10,0 k/31,6 k).
  - R_INJ ≈ 22 kΩ für ΔV_max ≥ V_nom; Grenze siehe R13.
- **Nachweis:** S2, S4
- **Vor Sim.:** **Ja**

**K3 – Ausgangs-Rückstromsperre am 3,3-V-Bus nicht funktionsfähig, MPN nicht existent**
- **Komponente:** U6 „LM74702-Q1“, Q1
- **Fehler:**
  - Die Teilenummer ist bei TI nicht auffindbar.
  - Die Familie startet ab 3,9 V und arbeitet laut Tabelle ab 4 V.
  - Am 3,3-V-Bus bleibt der FET aus. Die Body-Diode leitet 3 A mit ≈ 2–2,7 W **[A]**.
  - Folgen: Spannungsimpuls beim späten Start, Kippschwingung bei Busabsenkung.
- **Begründung:** DS-74700 S. 1, S. 6; DS-74701 S. 1; DS-74703 S. 1. Produktseite 404. Abschnitt 4.1.
- **Korrektur:** Sperrelement mit Betrieb ≤ 2,7 V. Prüfkandidat zweiter TPS25947 (DS-25947 S. 1, S. 9–10), alternativ Ideal-Dioden-Controller mit separater Versorgung.
- **Nachweis:** Datenblattprüfung des Ersatzes; S5
- **Vor Sim.:** **Ja**

**K4 – FB hinter dem Sperrelement: offene Wandlerschleife, Überspannung auf `BUCK_OUT_PRE` und Bus**
- **Komponente:** U2 FB-Abgriff, Sperrelement, Ausgangskondensatoren
- **Fehler:**
  - In jedem Sperr-, UVLO-, Fehler- oder Aus-Zustand des Elements regelt der Buck `BUCK_OUT_PRE` bis zur Duty-Grenze hoch.
  - Beim Durchschalten gibt das einen Impuls auf den Bus.
  - Die interne OVP sieht nur den Bus.
- **Begründung:** DS-62933 S. 16 (98 %), S. 24 (OVP über FB); Abschnitt 4.2
- **Korrektur:**
  - (a) FB vor dem Element und Droop in der Staffel einplanen, oder
  - (b) Dioden-Maximum aus zweitem Teiler `BUCK_OUT_PRE` → FB.
  - Zusätzlich die Sequenz: Element vor Buck-EN.
- **Nachweis:** S5, Variantenvergleich
- **Vor Sim.:** **Ja** (Variante festlegen, beide simulierbar)

**K5 – OVP-Komparator hat Push-Pull-Ausgang; verdrahtetes UND unmöglich**
- **Komponente:** U8 TLV3012BIDBVR, `EN_SAFE`
- **Fehler:**
  - TLV3012x ist Push-Pull. Gegen weitere Pull-downs entsteht ein Treiberkonflikt, der Freigabepegel ist undefiniert.
  - Das 1-MΩ-Hysteresenetz ist ohne Pinangabe; die B-Version hat bereits 2–8 mV Hysterese.
- **Begründung:** DS-301x S. 1 (TLV3011 Open-Drain / TLV3012 Push-Pull), S. 3, S. 4, S. 8
- **Korrektur:** TLV3011B (gleiche Pinbelegung, gleiche B-Kennwerte, Open-Drain); Pinbelegung festlegen.
- **Nachweis:** Datenblatt; S6
- **Vor Sim.:** **Ja**

**K6 – Kaltstart nicht USB-konform: Selbstfreigabe, feste Stufe, kein Timeout**
- **Komponente:** U2 EN (100 kΩ an `VA_3V3`, 10 nF), R_SET_TOP-Bestückung, Freigabelogik
- **Fehler:**
  - Der Buck startet etwa 1 ms nach VBUS ohne Firmware und ohne Sink-Logik.
  - Die Stufe ist nur per Bestückung wählbar, nicht zur Laufzeit.
  - Startfenster-Timeout und Grundstufe fehlen.
  - Zusammen mit K1 ist der Startstrom ≥ 240 mA (statisch) und bis ≈ 1,8 A (transient) **[B]**.
- **Begründung:** **[U-R2, U-R7, U-R8, U-H4]**; DS-62933 S. 6, S. 16 (EN-Pull-up, Float = ein)
- **Korrektur:**
  - EN-Grundzustand Pull-down.
  - Freigabe = UND(U1-PG, Zellfreigabe).
  - Zellfreigabe aus Startfenster-Logik mit Grundstufe 80 mA.
  - `I_SEL` mit Hardware-Grundzustand niedrigste Stufe.
  - Für die Einzelzellen-Simulation als ideale Logik.
- **Nachweis:** S7
- **Vor Sim.:** **Teilweise:** EN-Grundzustand und Stufenumschaltung (ideal) ja; reale Logik später

### Relevant

**R1 – Klemm- und Anti-Windup-Netz wirkungslos**
- **Komponente:** R_CL, DCL_L, DCL_H, R_AW
- **Fehler:** Klemmen auf die eigenen OPV-Schienen leiten nie. R_AW ist identisch mit R_FB. Die Erholung bestimmt τ = 10 ms.
- **Quelle:** Abschnitt 2.9 **[B]**; DS-9002 S. 17
- **Korrektur:** Untere Klemmung von `EA_OUT` auf ≈ 0,6–0,7 V (Teil von K1), Klemmnetz entfernen.
- **Nachweis:** S3 (Erholungszeit)
- **Vor Sim.:** **Ja** (mit K1)

**R2 – Dynamik zu langsam für absolute USB-Grenzen**
- **Komponente:** Fehlerverstärker, Pfad mit Verstärkung 1
- **Fehler:**
  - τ = 10 ms, volle Wirkung nach 20–30 ms.
  - Unmittelbar nach Sprung erst ab ≈ 1,8 A wirksam.
  - Die eFuse-Grenze ≥ 0,425 A ist kein Ersatz für 80/470 mA.
- **Quelle:** Abschnitt 2.10 **[B]**; DS-25947 S. 9; **[U-R60]**
- **Korrektur:** Mit K1 und Anti-Windup τ_I ≈ 100 µs (Startwert); Schleifenauslegung per Simulation.
- **Nachweis:** S3, S7
- **Vor Sim.:** Nein (Gegenstand der Simulation)

**R3 – Leckströme in den FB-Knoten heben den Bus an**
- **Komponente:** D_FB (BAT54H), U2 FB
- **Fehler:**
  - Der Sperrstrom der Diode fließt aus FB heraus. Je 1 µA steigt V_BUS um 31 mV (R_FBT 31,25 k), 100 mV (100 k) bzw. 313 mV (312,5 k).
  - Zusätzlich I_FB 0,15 µA ≙ 5/15/47 mV.
  - Die Diodenwerte sind unbelegt.
- **Quelle:** DS-62933 S. 6 (I_FB); BAT54H-Datenblatt nicht verfügbar **[A]**; **[B]**
- **Korrektur:**
  - K2-Korrektur (≈ 100 µA Injektion, R_FBT 31,6 k) macht die Leckströme unkritisch.
  - Die Anti-Windup-Klemmung reduziert die Sperrspannung an D_FB.
  - Datenblatt BAT54H prüfen oder eine Si-Diode mit geringem Leckstrom verwenden.
- **Nachweis:** S8 mit Leckquelle 0…2 µA
- **Vor Sim.:** Nein (als Parameter modellieren)

**R4 – OVP: Schwelle, Hysterese, Wirkort und Verriegelung**
- **Komponente:** U8, Teiler 191 k/100 k, 1 MΩ, `OVP_KILL`
- **Fehler:**
  - Schwelle 3,45–3,78 V über die Temperatur, nominal 3,61 V.
  - Liegt über dem ESP32-Grenzwert **[A]** und kollidiert mit 3,45 V (Variante B).
  - Hysterese-Pin unklar, ggf. Gegenkopplung.
  - Keine Verriegelung, daher Hiccup.
  - Wirkt nur auf den eigenen Buck-EN und nicht auf U1. Bei gemeinsamem Bus lösen alle Zellen zugleich aus.
- **Quelle:** DS-301x S. 8; DS-25947 S. 5, S. 9; Abschnitt 5.1 **[B]**
- **Korrektur:**
  - Schutzziel festlegen (Lastgrenzwert).
  - `OVP_KILL` zusätzlich auf U1 EN/UVLO legen.
  - Verriegelung bis VBUS-Wegfall über Mitkopplung am IN+-Knoten mit Serienwiderstand zum REF-Pin.
  - Engere Schwelle nur mit genauerer Referenz erreichbar.
- **Nachweis:** S6
- **Vor Sim.:** Teilweise (Pinbelegung ja, Schwellenoptimierung nein)

**R5 – TPS25947-Außenbeschaltung fehlt; Grenzen als USB-Backstop**
- **Komponente:** U1: R_ILM, C_dVdt, ITIMER, OVCSEL, EN/UVLO, PGTH
- **Fehler:**
  - Werte fehlen; EN/UVLO darf nicht offen bleiben.
  - Strombegrenzung minimal 0,425–0,575 A, ±10 % erst ab 1 A. Damit ist sie für die 2850-mA-Stufe nicht gleichzeitig ≥ 2,85 A und ≤ 3,0 A einstellbar.
  - OVC bei OVCSEL offen bis 6,12 V > TLV703 6 V **[AM]**.
- **Quelle:** DS-25947 S. 4, S. 5, S. 9; DS-703 S. 4
- **Korrektur:**
  - R_ILM als Grobschutz (z. B. 1,0 kΩ ≙ ≈ 3,3 A typisch, mit ±10 % also ≈ 3,0–3,7 A **[B]**, aus I_LIM ≈ 3,34 kA·Ω / R_ILM nach DS-25947 S. 9).
  - OVCSEL offen; EN/UVLO-Teiler mit Freigabe unter 3,67 V.
  - LDO-Eingang z. B. über Serienwiderstand und Klemme schützen oder einen LDO mit höherer Eingangsspannung wählen.
- **Nachweis:** S0, S7
- **Vor Sim.:** **Ja** (Werte)

**R6 – TPS62933-Außenbeschaltung fehlt; Reserve bei niedrigem VBUS**
- **Komponente:** U2, L1, C_IN/C_OUT, C_SS, RT
- **Fehler:**
  - Werte fehlen.
  - Bei 4,0 V an der Buchse und 2,85 A liegt V_IN ≈ 4,0 − 2,85 · (≈ 40 mΩ eFuse warm + 20 mΩ Shunt) ≈ 3,83 V. Benötigt werden ≈ (3,3 + 3 · ≈ 0,13) / 0,98 ≈ 3,77 V **[B/A]**.
  - UVLO steigend 3,4–3,8 V **[G]**.
- **Quelle:** DS-62933 S. 6, S. 16
- **Korrektur:** EVM-nahe Werte übernehmen und den Dropout-Fall bei 4,0 V/3 A explizit simulieren.
- **Nachweis:** S1
- **Vor Sim.:** **Ja** (Werte)

**R7 – Freigabenetz widersprüchlich und nicht ausfallsicher; Sequenz fehlt**
- **Komponente:** `EN_SAFE`, U2 EN, U1 EN/UVLO, U3 EN, SVG
- **Fehler:**
  - Ein Netz oder zwei? SVG und Netzliste widersprechen sich (Abschnitt 3.2 Nr. 4/5).
  - Der Pull-up auf U2 EN ist nicht einzelfehlersicher (Float = ein).
  - Keine Sequenz U1-PG → Buck.
- **Quelle:** DS-62933 S. 6, S. 16; DS-25947 S. 5
- **Korrektur:** Ein eindeutiges Freigabeschema mit Pull-down-Grundzustand; Buck-EN = UND(U1-PG, Zellfreigabe, ¬OVP).
- **Nachweis:** S5, S6
- **Vor Sim.:** **Ja**

**R8 – INA186: ENABLE-Package und hochohmiger Ausgang**
- **Komponente:** U3
- **Fehler:**
  - EN gibt es nur bei DDF/YFD.
  - Bei Disable ist der Ausgang hochohmig, der OPV-Eingang floatet.
  - V_ZL ≤ 10 mV ≙ 20 mA.
- **Quelle:** DS-186 S. 3, S. 5
- **Korrektur:** MPN INA186A1IDDF…; Pull-down ≈ 1 MΩ an `I_SENSE`.
- **Nachweis:** S5
- **Vor Sim.:** Ja (Pull-down)

**R9 – Referenz: Vorwiderstand fehlt; Toleranzkette 2850 mA**
- **Komponente:** U7 LM4040D25, Sollwertteiler, Shunt
- **Fehler:**
  - Der Vorwiderstand ist nicht angegeben (≤ 8,5 kΩ).
  - Toleranzkette ±49 mV (±2 %) plus INA ±1 % plus Shunt ±1 % **[A]** plus Teiler ≈ 0,9 % plus Offsets ergibt eine 2850-Stufe von bis zu **≈ 2,99 A** **[B]**. Keine Reserve zu 3,0 A.
- **Quelle:** DS-4040 S. 10; DS-186 S. 1
- **Korrektur:** Vorwiderstand festlegen; genauere Referenzklasse oder Sollwert auf ≈ 2,75 A senken.
- **Nachweis:** S8
- **Vor Sim.:** Ja (Vorwiderstand)

**R10 – Messumfang und Eigenverbrauch**
- **Komponente:** Shunt-Position
- **Fehler:** ≈ 0,9–1,1 mA Eigenverbrauch fließen außerhalb des Shunts.
- **Quelle:** DS-25947 S. 9; Abschnitt 6.3 **[B]**
- **Korrektur:** Sollwerte um den Eigenverbrauch reduzieren, Budget im Aus-Zustand festlegen.
- **Nachweis:** S7
- **Vor Sim.:** Nein

**R11 – PFM-Pulsströme am Eingang**
- **Komponente:** C_IN, Eingangsfilter
- **Fehler:**
  - Shunt und Quelle sehen PFM-Pakete. Ein RC aus Shunt und eFuse glättet nicht (τ ≈ 1 µs).
  - Bei absoluten Maxima ist das Interpretation und Risiko **[U-H9]**.
- **Quelle:** DS-62933 S. 16 (PFM)
- **Korrektur:** LC- oder Ferritfilter vorsehen, Wert nach S1.
- **Nachweis:** S1, S7
- **Vor Sim.:** Nein

**R12 – USB-Schnittstellen fehlen**
- **Komponente:** Zellgrenze zu Sink-Logik und MCU
- **Fehler:** `I_SEL` mit Grundzustand, Rp-Deckel **[U-H1]**, VBUS-Erkennung **[U-H3]**, Startfenster **[U-H4]**, Keep-Alive **[U-H5]**, Aus für Suspend, optional VINDPM **[U-H6]**.
- **Quelle:** Abschnitt 6.2
- **Korrektur:** Schnittstellenliste mit Grundzuständen definieren. In der Einzelzellen-Simulation ideal modellieren.
- **Nachweis:** S7
- **Vor Sim.:** Teilweise (Definition ja)

**R13 – Grenzfälle der Spannungsabsenkung: Konstantleistungslast, Brownout, Kurzschluss**
- **Komponente:** Gesamtzelle
- **Fehler:**
  - Bei Konstantleistungslast wirkt die Absenkung nicht.
  - Ohne Timeout drohen Brownout-Schleifen.
  - Mit voller Autorität kann die Injektion FB bei Kurzschluss auf 0,8 V halten. Bei 10 k ∥ 31,6 k braucht das ≈ 105 µA ≈ I_INJ,max **[B]**. Hiccup würde dann unterdrückt.
- **Quelle:** DS-62933 S. 24; Abschnitt 2.6 **[B]**
- **Korrektur:**
  - Autorität so wählen, dass die Busuntergrenze unter Brownout, aber über dem UVP-Kriterium liegt, oder eine Abschaltung nach Sättigungsdauer vorsehen.
  - Startfenster-Timeout als Brownout-Schutz.
- **Nachweis:** S4, S6
- **Vor Sim.:** Nein (Simulation klärt)

### Hinweise

**N1 – Dokumentation**
- **Komponente:** Entwurf, Netzliste, SVG, README
- **Befund:** Siehe Abschnitt 3.2: TLV431-Nennung, „PI“, „Open-Drain“, fehlende Hashes, SVG unvollständig, SVG-Titel „Stufe 4“ mehrdeutig.
- **Korrektur:** Bereinigen und ein vollständiges Schaltbild mit Werten erstellen.
- **Vor Sim.:** Nein

**N2 – MPN-Präzisierung**
- **Komponente:** U3, U4, Q1, D_FB
- **Befund:** Package bzw. MPN fehlt.
- **Korrektur:** Vollständige MPN nennen.
- **Vor Sim.:** Nein

**N3 – Sollwertlage 3,3 V gegenüber der Staffel**
- **Komponente:** FB-Teiler, OVP
- **Befund:** Die Einzelzelle regelt 3,3 V. In Variante B läge die D-Zelle bei 3,45 V und damit an der minimalen OVP-Schwelle.
- **Korrektur:** OVP an der Staffel ausrichten.
- **Vor Sim.:** Nein

**N4 – Auto-Retry oder Latch-Off**
- **Komponente:** U1 TPS259472**A**
- **Befund:** Die Auto-Retry-Variante kann wiederholt in eine Überlast einschalten. Latch-Off (…472L) gibt es (DS-25947 S. 4).
- **Korrektur:** Bewusst entscheiden (Codex/PO).
- **Vor Sim.:** Nein

**N5 – Redundanter Strommonitor**
- **Komponente:** U1 ILM
- **Befund:** ILM liefert eine Stromüberwachung mit ±6 % ab 1 A (DS-25947 S. 1).
- **Korrektur:** Als Plausibilitätskanal für die MCU nutzbar.
- **Vor Sim.:** Nein

**N6 – OPV-Kanäle**
- **Komponente:** U4
- **Befund:** Beide Kanäle sind belegt. Für Anti-Windup-Hilfsknoten bzw. VINDPM fehlt ein Kanal.
- **Korrektur:** TLV9004 (gleiche Familie, vier Kanäle, DS-9002) prüfen.
- **Vor Sim.:** Nein

**N7 – Kosten**
- **Komponente:** Korrekturen
- **Befund:** Ein zweiter TPS25947, eine zusätzliche Klemme und Logik sind Mehrkosten. Sie dürfen nicht mit null angesetzt werden (AGENTS.md).
- **Korrektur:** BOM-Zeilen ergänzen.
- **Vor Sim.:** Nein

**N8 – Modellcheck unvollständig**
- **Komponente:** `MODEL-CHECK.md`
- **Befund:** Nur 3 von etwa 9 aktiven Modellen sind beschafft (Abschnitt 7.3).
- **Korrektur:** Ergänzen.
- **Vor Sim.:** Ja (S0)

---

## 9. Abschlussbewertung

### 1. Ist das grundsätzliche Regelzellenkonzept weiterhin tragfähig?

**Ja.**
- Die Prinzipien sind korrekt und bleiben gültig: Eingangsstrommessung, positive Strominjektion in den FB-Knoten mit senkender Wirkung, Prioritätsbildung über gestaffelte Sollwerte.
- Die gefundenen kritischen Fehler liegen in **Dimensionierung, Topologie des Fehlerverstärkers, Bauteilauswahl der Ausgangssperre, Komparatorvariante und Freigabe-Grundzuständen**. Ein grundlegender Konzeptfehler ist nicht nachgewiesen.

Eine Konzeptgrenze ist jetzt klar benannt: Strombegrenzung durch Spannungsabsenkung wirkt nur, wenn eine andere Quelle übernimmt oder die Last spannungsabhängig ist. Bei Konstantleistungslast allein endet sie im Brownout. Das ist beherrschbar, muss aber als definierter Zustand umgesetzt werden (R13, Startfenster).

### 2. Welche Korrekturen muss Codex vornehmen?

**Vor der ersten Funktionssimulation:**

| # | Korrektur | Befund |
|---|---|---|
| 1 | Fehlerverstärker als echter PI-Regler mit Anti-Windup-Klemmung; Klemmnetz und R_AW entfernen | K1, R1 |
| 2 | FB-Teiler festlegen; R_INJ für volle Autorität (≈ 22 kΩ bei 10 k/31,6 k) | K2 |
| 3 | Ausgangssperre durch ein ab ≤ 2,7 V arbeitendes Element ersetzen (Prüfkandidat zweiter TPS25947) | K3 |
| 4 | FB-Abgriffsvariante festlegen: vor dem Element, oder dahinter mit Dioden-Maximum; Sequenz Element vor Buck | K4 |
| 5 | TLV3012B → TLV3011B; Pinbelegung, Hysterese bzw. Verriegelung definieren | K5, R4 |
| 6 | Freigabe: Pull-down-Grundzustand; Buck-EN = UND(U1-PG, Zellfreigabe, ¬OVP); `I_SEL` mit Grundzustand niedrigste Stufe; Startfenster als ideale Logik | K6, R7, R12 |
| 7 | Alle fehlenden Werte (TPS25947, TPS62933, LM4040-Vorwiderstand, INA-Pull-down, Bus-C) und vollständige MPN | R5, R6, R8, R9, N2 |
| 8 | Fehlende Herstellermodelle beschaffen und vorprüfen | N8, Abschnitt 7.4 |

**Danach bzw. parallel:**
- Schutzziel und Schwelle der OVP (R4).
- Eigenverbrauch einrechnen (R10).
- Eingangsfilter (R11).
- Toleranzreserve der 2850-Stufe (R9).
- Dokumentation (N1).
- Kosten (N7).

### 3. Welche offenen Fragen dürfen durch Simulation geklärt werden?

**Durch Simulation klärbar:**
- Kompensationswerte (R_Z, C_I) und Stabilität mit gehaltenem Bus und mit mehreren Lastarten.
- Höhe und Dauer der Stromüberschwinger, Erholungszeiten.
- Vergleich der FB-Abgriffsvarianten (K4) einschließlich Übergabe an der Prioritätsgrenze.
- Verhalten bei Prebias, Start und V_IN-Verlust mit dem neuen Sperrelement.
- PFM-Eingangsstromform und Filterbedarf.
- Kurzschluss- und Hiccup-Verhalten bei voller Autorität.
- Reserve des Wandlers bei 4,0 V/3 A.
- Toleranzecken.

**Nicht durch Simulation klärbar:**

| Frage | Klärung durch |
|---|---|
| Existenz der MPN, Push-Pull vs. Open-Drain, LM7470x-Startspannung | Datenblatt, bereits geklärt |
| ESP32-S3-Grenzwert | Espressif-Datenblatt |
| BAT54H-Kennwerte | Hersteller-Datenblatt |
| Auslegung der USB-Regeln (strikte 100-ms-Regel, PSD, bMaxPower) | PO-Entscheidungen aus dem USB-Bericht |
| Firmware-Strombedarf beim Boot | Messung bzw. Firmware |

### 4. Ist anschließend eine aussagekräftige Einzelzellensimulation möglich?

**Ja, unter drei Bedingungen:**
1. Die Korrekturen 1–8 aus Antwort 2 sind umgesetzt.
2. Das verschlüsselte TPS62933-Modell läuft nachweislich im gewählten Simulator (S0).
3. Die USB-Steuerseite ist als ideale Logik mit definierten Grundzuständen modelliert.

**Im aktuellen Stand nein:**
- Eine Simulation würde vor allem die hier analytisch nachgewiesenen Fehler K1–K4 reproduzieren.
- Für die Ausgangssperre existiert kein Modell, weil das Bauteil nicht existiert.

---

## 10. Grenzen dieses Reviews

- Es wurde keine Simulation und keine Messung durchgeführt. Alle Zahlen sind Herstellerdaten oder eigene Rechnungen mit den genannten Annahmen.
- Textextraktion aus PDF:
  - Die Spaltenzuordnung in Datenblatttabellen wurde aus extrahiertem Text gelesen.
  - Bei Einzelwerten ohne eindeutige Spalte ist das kenntlich gemacht. Betroffen sind die POR-Schwelle steigend LM74700-Q1 (3,9 V) und I_FB TPS62933 (0,15 µA).
  - Ich empfehle, diese Werte im Original gegenzulesen.
- BAT54H und ESP32-S3 sind nicht geprüft, alle Werte dazu sind **[A]**.
- Die Toleranz des TLV703-Ausgangs ist nicht geprüft **[A]**.
- Den Commit `f807a36…` konnte ich nicht verifizieren, weil das ZIP kein `.git` enthält.
- Die genannten Startwerte (C_I, R_INJ, Klemmspannung, Kriterien mit **[A]**) sind Arbeitswerte für die Simulation, keine Dimensionierungsfreigabe.
- Keine Bauteil- oder Architekturentscheidung. Die Entscheidung trifft der Product Owner.
