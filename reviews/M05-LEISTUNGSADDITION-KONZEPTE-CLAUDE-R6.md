# M05 – Priorisierte Leistungsaddition: Konzeptstudie (Claude, R6)

Stand: 2026-12-12 · Bearbeiter: Claude (Anthropic) · Status: **Konzeptvorschlag, keine Architekturentscheidung, keine Freigabe**

Grundlage: Entwicklungsauftrag „M05 Energieversorgung“ (übermittelt durch den Product Owner) und der Repo-Stand aus dem ZIP vom 2026-12-11. Die Entscheidung trifft der Product Owner.

> **Hinweis zum Anforderungsstand:** Der Auftrag nennt **sechs AA-Zellen (6–9,6 V)** und als Fehlbestückung **sechs Li-Ionen-14500 (25,2 V)**. In `REQUIREMENTS.md` meines Repo-Stands stehen noch **vier AA-Zellen** und **16,8 V / 24 V**. Dieses Dokument folgt dem Auftrag. `REQUIREMENTS.md` sollte nachgezogen werden.

## Kennzeichnung der Aussagen

| Marke | Bedeutung |
|---|---|
| **[G]** | Garantierte Herstellerangabe (Min/Max im Datenblatt) |
| **[T]** | Typischer Wert (Datenblatt, nicht garantiert) |
| **[B]** | Eigene Berechnung |
| **[A]** | Technisch plausible, aber unbestätigte Annahme |
| **[N]** | Noch erforderliche Simulation oder Messung |
| **[U]** | USB-Spezifikationswert, hier **nicht** an der Primärquelle geprüft |

### Verwendete Datenblätter

Alle Datenblätter wurden am 2026-12-12 von ti.com gelesen. PDF-Seite und gedruckte Seite sind bei allen identisch.

| Teil | Dokument | Revision |
|---|---|---|
| TPS62932/TPS62933/F/P/O | SLUSEA4 | D, Aug. 2022 |
| TPS25947xx | SLVSFC9 | C, Mai 2026 |
| LM74502/LM74502H | SNOSDE5 | A, Mai 2022 |
| INA180 | SBOS741 | H, Juli 2022 |
| INA186 | SBOS318 | B, Juli 2021 |
| LM66100 | SLVSEZ8 | A, Juni 2019 |
| LM66200 | SLVSG04 | Erstausgabe, Nov. 2021 |

**Nicht geprüft:**
- USB 2.0 und USB Type-C. Die Primärdokumente sind nur als große ZIP-Downloads verfügbar, ein Download wurde nicht durchgeführt. Die mit **[U]** markierten Werte (100 mA, 2,5 mA, Rp-Schwellen, VBUS-Toleranzen) müssen gegen die Spezifikation geprüft werden.
- Alle Preise. Sie sind Schätzungen **[A]** und für Zenode bzw. eine Distributorabfrage vorgesehen.

---

## 0. Kurzfassung

1. **Empfehlung zur Weiterverfolgung: Konzept 1 („Regelzelle“).**
   - **Aufbau je Quelle:**
     - ein Schutz-Frontend (eFuse bzw. OV-Controller),
     - ein Standard-Buck mit PFM/Diodenemulation (TPS62933, 3,8–30 V),
     - ein Strommessverstärker (INA186),
     - ein Integrator, der bei Erreichen des Eingangsstromlimits Strom in den FB-Knoten des Bucks einspeist.
   - **Topologie:** Dieselbe Schaltung (gleiche Bauteiltypen und Werte bis auf wenige Widerstände) passt für alle drei Quellen. Nur das Schutz-Frontend unterscheidet sich: USB braucht Rückstromsperre zur Buchse, die Batterie braucht 25,2-V-Festigkeit und OV-Abschaltung.
   - **Variante B** (direkte Addition auf 3,3 V) ist mit dieser Zelle machbar, **aber nur mit 150 mV Staffelung**. Bei 100 mV Staffelung kann sich die Priorität toleranzbedingt umkehren **[B]**.
2. **Variante A mit 4,6/4,3/4,0 V funktioniert für die USB-Pfade nicht wie gedacht.** 4,6 V liegt oberhalb der Spannung, die ein USB-Port unter Last am Gerät sicher liefert **[U]**. Die USB-Datenquelle liefe damit regelmäßig im Dropout. Ihre Priorität hinge von Kabel und Host ab, nicht mehr vom Sollwert. Variante A ist nur mit niedrigeren Zwischenspannungen sinnvoll (z. B. 4,20/3,95/3,70 V) und braucht dann einen zentralen 3,3-V-Regler für 3,6–4,3 V Eingang. Den TPS62933 kann man dafür nicht verwenden (VIN min 3,8 V).
3. **Grundsätzlich anderer Ansatz, Konzept 3:** lineare Konstantstromquelle mit Spannungsbegrenzung für die USB-Pfade. Die Regelung ist einfach und rückstromsicher, kostet aber 1,5–2,5 W Verlust. Wirtschaftlich und thermisch ist das für 2 A Dauerlast ungünstig. Es eignet sich als Rückfallebene, falls Konzept 1 an der PFM-Rückstromfrage (Risiko K1-R1) scheitert.
4. **Konzept 2 (digitale Aufteilung durch das MCU)** spart keine analogen Bauteile. Der Grund: Ein Betrieb ohne Firmware muss USB-konform bleiben, und die eFuse kann nicht unter 0,5 A begrenzen **[G]**. Ein analoger Hardware-Stromregelkreis bleibt deshalb nötig. Sinnvoll ist das MCU nur zur Sollwertvorgabe (Limit-Stufen, Prioritätswahl). Diese Rolle hat es in Konzept 1 bereits.
5. **Kosten** für Konzept 1, alle drei Pfade inklusive Rp-Erkennung und Bulk-Kondensatoren: **ca. 9–13 EUR bei 10 Stück [A]**. Das ist deutlich weniger als die im Repo geprüfte Kombination TPS62133 + MAX17613A (12–16 USD **pro Pfad**). Für das 75-EUR-Ziel ist es trotzdem ein großer Block.
6. **Größte offene Nachweise:**
   - Verhalten des TPS62933 (PFM) bei extern über Sollwert gehaltenem Ausgang. Das Datenblatt sagt dazu **nichts** **[N]**.
   - Stabilität des äußeren Stromregelkreises zusammen mit der USB-Kabelinduktivität (negative Eingangsimpedanz) **[N]**.
   - Bulk-Kapazität und Soft-Start im Hinblick auf das 100-mA-Pre-Enumeration-Limit **[N]**.

---

## 1. Grundprinzip und warum eine Regelung am FB-Knoten

### 1.1 Funktionsprinzip (bestätigt, mit Präzisierung)

Das Prinzip „gestaffelte CV-Sollwerte und kontinuierliche CC-Begrenzung am Eingang“ ist für die geforderte Priorisierung tragfähig. Es ist die einfachste bekannte Lösung, die **ohne Firmware** priorisiert:

- **Funktionsweise:** Die Quelle mit dem höchsten CV-Sollwert hält den Bus. Erreicht sie ihr Eingangsstromlimit, wird sie zur Stromquelle, und der Bus sinkt auf den nächsten Sollwert.
- **Zustandsabhängige Busspannung:** Die Busspannung zeigt an, welche Quelle gerade „führt“. Das ist eine Eigenschaft des Konzepts, kein Fehler. In Variante B müssen deshalb alle Verbraucher den ganzen Sollwertbereich tolerieren.
- **Transienten deckt die führende Quelle:** Bei einem Lastsprung liefert zunächst die Quelle, die gerade in CV regelt, den Sprung über ihre schnelle Spannungsregelung. Erst danach reduziert der langsamere Stromregelkreis sie wieder auf ihr Limit. Der Eingangsstrom überschwingt kurzzeitig (Größenordnung: Lastsprung × Zeitkonstante des Stromreglers). Die Busspannung bleibt dabei stabil. Die USB-Konformität im Millisekundenbereich muss daher über die Zeitkonstante des Stromreglers und die harte eFuse-Grenze nachgewiesen werden **[N]**.

### 1.2 Warum nicht einfach eine eFuse im Strombegrenzungsbetrieb vor einem Buck?

Ein Schaltregler wirkt an seinem Eingang wie eine **Konstantleistungslast**, hat also eine negative differentielle Eingangsimpedanz. Begrenzt eine eFuse den Strom, sinkt die Eingangsspannung des Bucks. Der Buck zieht dann **mehr** Strom, und die Eingangsspannung kollabiert bis zur UVLO. Es folgen Wiederanlauf und Schwingung. Die eFuse begrenzt in dieser Phase linear (TPS25947: Übertemperatur bei 154 °C, Auto-Retry nach 110 ms **[T]**, SLVSFC9C S. 30–34, §7.3.5).

→ Eine **kontinuierliche** Eingangsstrombegrenzung vor einem Schaltregler gelingt nur, wenn die Begrenzung in die Regelung des Wandlers eingreift, also am FB-Knoten oder an der Sollwertvorgabe. Die eFuse bleibt als **harte Zweitgrenze**, ist aber kein CC-Element. Das entspricht dem Hinweis im Auftrag: Hiccup oder Foldback ist kein Ersatz für einen kontinuierlichen CC-Betrieb.

### 1.3 Ausgangsstromlimit ≠ Eingangsstromlimit

Für einen Buck gilt `I_in = V_out · I_out / (η · V_in)` **[B]**. Bei USB-Eingang 4,4–5,25 V **[U]** und η = 0,85–0,93 **[A]** schwankt das Verhältnis um etwa ±13 %. Eine reine Ausgangsstrombegrenzung bräuchte ≈ 25 % Sicherheitsabschlag. Damit gingen bei einem 500-mA-Port ≈ 125 mA nutzbarer Strom verloren. Gemessen wird deshalb **am Eingang, hinter der eFuse und vor dem Buck**.

---

## 2. Konzept 1 – Universelle Eingangsstrom-Regelzelle (empfohlen)

### 2.1 Funktionsbeschreibung

Jede Quelle erhält eine Zelle aus vier Funktionsblöcken:

1. **Schutz-Frontend:** OVP, UVLO, Rückstromsperre zur Quelle, Einschaltstrom und harte Stromgrenze.
2. **Buck-Wandler** mit PFM/Diodenemulation: CV-Regelung und Spannungswandlung.
3. **Eingangsstrommessung:** Shunt + INA186.
4. **Stromregler:** Integrator. Bei `I_in > I_soll` speist er über Diode und Widerstand Strom in den FB-Knoten des Bucks ein. Dadurch sinkt dessen Ausgangsspannung, bis der Eingangsstrom wieder dem Sollwert entspricht (CC).

Die Ausgänge der drei Bucks gehen **direkt** auf den gemeinsamen 3,3-V-Bus, ohne Ideal-Diode am Ausgang. Den Rückstrom sperrt das Frontend am Eingang (siehe 2.6). Die FB-Teiler messen die Busspannung direkt, damit keine Diodenspannung in die Staffelung eingeht.

### 2.2 Blockschaltbild

```
 USB-Daten-VBUS ──►[TPS25947 eFuse]──►[Rs 20mΩ]──►[TPS62933 Buck]──┬──► 3,3-V-BUS (3,15…3,45 V)
                    OV/UV/RCB/ILIM      │            ▲ FB           │
                    dVdt, EN            │  ┌─────────┴───────┐      │
                                        └─►│ INA186A1 (×25)  │      │
                                           │ → Integrator    │◄─ I_soll (Referenz-Leiter,
                                           │ → Diode/R → FB  │      Rp-Obergrenze, GPIO)
                                           └─────────────────┘      │
 USB-Strom-VBUS ──►[TPS25947]──►[Rs]──►[TPS62933]  (gleiche Zelle) ─┤
                                                                    │
 6×AA ──►[LM74502 + 2×N-FET]──►[Rs]──►[TPS62933]  (gleiche Zelle) ──┤
          OV-Cut-off ≈11 V,              EN-Teiler = UVLO           │
          Verpolschutz 65 V                                         ├──► Bulk-C (≥ 300 µF)
                                                                    └──► Bus-Monitor (PG/Lastabwurf)
 Gemeinsam: Präzisionsreferenz 1,24 V (TLV431-Klasse), 2 Rp-Komparatorpaare (USB-Ports)
```

### 2.3 Konkrete Bauteilkandidaten

| Funktion | Kandidat | Relevante, geprüfte Angaben |
|---|---|---|
| Buck (alle 3 Zellen) | **TPS62933** (3 A, PFM, SS-Pin), SOT583 | <ul><li>VIN 3,8–30 V **[G]**, abs. max. 32 V **[G]** (SLUSEA4D S. 5, §8.1/§8.3)</li><li>VFB 800 mV, **784–816 mV über −40…150 °C (±2 %)**, 788–812 mV bei 0–85 °C **[G]** (S. 6, §8.5)</li><li>IQ 12 µA **[T]**</li><li>PFM mit Nullstromabschaltung des Low-Side-FETs (Diodenemulation) (S. 19 §9.3.2, S. 26 §9.4.3)</li><li>Vorgeladener Ausgang: monotoner Start (S. 22 §9.3.7)</li><li>Max. Duty 98 % **[T]**</li><li>Ausgangs-OVP bei 112–118 % **[G]**: High-Side-FET aus, ohne Latch (S. 24 §9.3.11)</li><li>Hiccup: wenn FB < 65 % VREF für 256 µs im Stromlimit (S. 25 §9.3.12)</li><li>**Nicht** die F-Variante: Sie lässt negativen Induktorstrom zu (S. 25)</li></ul> |
| Frontend USB | **TPS259470A** (einstellbare OVLO, aktive Strombegrenzung, Auto-Retry) | <ul><li>VIN 2,7–23 V **[G]**, IN abs. max. 28 V **[G]** (SLVSFC9C S. 7–8)</li><li>Echte Rückstromsperre mit Back-to-Back-FETs, Schwelle −22…−36 mV **[G]**, t_RCB 1 µs **[T]** (S. 10–11, S. 35)</li><li>I_LIM 0,5–6 A, ±10 % ab 1 A **[G]**</li><li>EN/UVLO 1,183–1,223 V **[G]**</li><li>IQ an: 428 µA **[T]** / 610 µA **[G]** (S. 9)</li></ul> |
| Frontend Batterie | **LM74502** + 2 N-MOSFETs (Back-to-Back, VDS ≥ 40 V) | <ul><li>VS abs. ±65 V **[G]**</li><li>Betrieb 4–60 V **[G]** (SNOSDE5A S. 4–5)</li><li>OV-Schwelle 1,165–1,333 V (**±6,6 %**) **[G]**, Abschaltung ≤ 1 µs **[G]** (S. 6)</li><li>IQ 65 µA max. **[G]**</li><li>Laut Datenblatt **keine** Rückstromsperre als Funktion, nur Verpolschutz (S. 1)</li></ul> |
| Strommessung | **INA186A1** (×25) | <ul><li>Gleichtakt bis 40 V, abs. 42 V **[G]**: 25,2 V sind abgedeckt</li><li>Offset ±50 µV max. **[G]**</li><li>Verstärkungsfehler ±1 % **[G]**</li><li>IQ 65 µA max. (25 °C) **[G]**</li><li>Versorgung 1,7–5,5 V (SBOS318B S. 4–5)</li></ul> |
| Fehlerverstärker | <ul><li>RRIO-OPV 1,8–5,5 V, ≤ 60 µA, z. B. TLV9001</li><li>oder Diskretlösung TLV431 + PNP</li></ul> | **nicht geprüft [A]** |
| Referenz | TLV431 / LM4040-1.2 (0,5–1 %) | **nicht geprüft [A]** |
| Shunt | 20 mΩ, 1 %, 0603/0805 | – |
| Induktivität | 2,2–4,7 µH, I_sat ≥ 5 A, ca. 4×4 mm | Auslegung **[N]**. I_sat muss über dem HS-Limit von 5,8 A max. liegen **[G]**, sonst Kompromiss |

**Verworfene Alternativen für die Rückstromsperre:**
- **LM66100:** I_RCB 0,5–1 A (SLVSEZ8A S. 5). Vor dem Abschalten kann also ein erheblicher Rückstrom fließen.
- **LM66200:** I_RCB 1,4 A typ. / **4 A max.** **[G]** (SLVSG04 S. 6).
- Beide sind für eine Busverschaltung mit Fremdspeisung ungeeignet.

### 2.4 Konzeptionelle Beschaltung (Zelle, Variante B)

**FB-Netzwerk:**
- R1 (Bus → FB), R2 (FB → GND), Rinj (Injektionsknoten → FB).
- Injektion über Kleinsignaldiode (BAS16-Klasse, geringer Leckstrom), weil der OPV-Ausgang im Ruhezustand nahe 0 V liegt. Ohne Diode würde Rinj den FB-Knoten nach unten ziehen und so V_out **erhöhen**.

**Sollwerte** (VREF = 0,8 V, R2 = 10 kΩ) **[B]**:

| Zelle | Soll | R1 (E96) | Ergebnis nominal |
|---|---|---|---|
| USB-Daten | 3,45 V | 33,2 kΩ | 3,456 V |
| USB-Strom | 3,30 V | 31,6 kΩ | 3,328 V → besser 31,2 kΩ (E192) = 3,296 V |
| Batterie | 3,15 V | 29,4 kΩ | 3,152 V |

**Stromerfassung:**
- Rs = 20 mΩ, INA186A1 (×25) → 0,5 V/A.
- 3 A ergeben 1,5 V, 100 mA ergeben 50 mV. Der Offset entspricht ≤ 1,25 mV am Ausgang (≤ 2,5 % bei 100 mA) **[B]**.
- Shuntverlust bei 2 A: 80 mW **[B]**.

**Stromregler** (Integrator):
- Nichtinvertierender Eingang: INA-Ausgang. Invertierender Eingang: I_soll-Referenzspannung. Kondensator Ci in der Gegenkopplung.
- Ausgang über Diode und Rinj auf FB.
- Rinj = R1/3 (≈ 11 kΩ). Damit genügt ein Injektionshub bis ≈ 2,6 V, um den Bus von 3,45 V auf 0 V zu ziehen. Das reicht für einen OPV mit 3,3-V-Versorgung **[B]**.

**Sollwert I_soll:**
- Präzisionsreferenz 1,24 V, daraus ein Widerstandsteiler mit Open-Drain-geschalteten Parallelwiderständen.
- **Default bei Hi-Z** (MCU im Reset oder ohne Firmware): niedrigste Stufe.
  - USB-Daten: 90 mA.
  - USB-Strom: Stufe nach Rp-Erkennung, sonst 90 mA.
  - Batterie: Maximalstrom der Batterie, z. B. 1,5 A **[A]**.
- **Hardware-Obergrenze:** ein Rp-Komparator pro USB-Port begrenzt I_soll per Dioden-Minimum. Die Firmware kann nur **unterhalb** dieser Obergrenze wählen. Die USB-Konformität hängt damit nicht allein von der Firmware ab.
- Stufen mit ≈ 5 % Abschlag gegen die Toleranzkette: **90 / 470 / 850 / 1420 / 2850 mA** **[B]**.

**Prioritätsumschaltung:** pro Zelle ein zusätzlicher, per N-FET (2N7002-Klasse, Gate mit Pull-down) zuschaltbarer R2'-Widerstand. Damit hat jede Zelle zwei Sollwerte (Default / alternativ).
- USB-Daten und USB-Strom tauschen: beide Zellen schalten um.
- Batterie deaktivieren: EN des TPS62933 bzw. LM74502 über Open-Drain.
  - Default: Batterie **aktiv**, damit das Gerät ohne Firmware nicht dunkel bleibt.
  - Diese Default-Festlegung ist eine **Product-Owner-Frage**.

**Analogversorgung** (INA, OPV, Referenz):
- Empfohlen: aus dem **3,3-V-Bus**. Das ist für alle drei Zellen gleich und funktioniert ohne Hilfsregler.
- Konsequenz: Beim Kaltstart (Bus = 0) ist der Stromregler zunächst inaktiv. Der Einschaltstrom wird dann nur durch Soft-Start (C_SS) und eFuse-dVdt begrenzt (siehe Risiko K1-R4).

**Batterie-UVLO:**
- EN-Teiler am TPS62933 (EN steigend 1,21 V typ. / 1,28 V max., fallend 1,1 V min. **[G]**), z. B. Abschaltung ≈ 5,4 V (0,9 V/Zelle).
- **Einschränkung:** Ohne Einzelzellüberwachung schützt das eine einzelne schwache NiMH-Zelle in der 6er-Serie **nicht** vor Umpolung. Siehe Widerspruch W1 im Review zu `REQUIREMENTS.md`.

**Batterie-OV-Abschaltung:**
- LM74502-OV-Teiler auf nominal ≈ 11,0 V. Wegen ±6,6 % Schwellentoleranz liegt die Abschaltung zwischen 10,3 und 11,7 V **[B]**. Das liegt sicher über 9,6 V und deutlich unter 18 V, der Leerspannung entladener 6×Li-Ion.

### 2.5 Regelkreise und Polarität (Selbstprüfung)

**FB-Gleichung** im eingeregelten Zustand, wenn die Diode leitet **[B]**:

```
(V_bus − V_ref)/R1 + (V_inj − V_D − V_ref)/R_inj = V_ref/R2
⇒ V_bus = V_ref·(1 + R1/R2) − (R1/R_inj)·(V_inj − V_D − V_ref)
⇒ ∂V_bus/∂V_inj = −R1/R_inj  < 0
```

**Kette im Stromregelkreis:**
- I_in steigt → INA-Ausgang steigt → OPV-Integrator läuft hoch → V_inj steigt → V_bus sinkt → P_out sinkt → I_in sinkt.
- **Gegenkopplung ✓.**
- Der Integrator wird so beschaltet, dass er bei `V_INA > V_soll` hochintegriert. Der INA geht also auf den nichtinvertierenden Eingang, die Referenz und die Rückführung über Ci auf den invertierenden.
- Typischer Fehler: Wird dieser Kreis als invertierender Integrator ausgeführt, entsteht eine **Mitkopplung**. Das muss als Erstes simuliert werden **[N]**.

**Sättigung und Windup:**
- Ohne Strombegrenzung läuft der Integrator gegen 0 V, und die Diode sperrt. Erreicht der Strom das Limit, muss der Ausgang erst bis V_ref + V_D ≈ 1,4 V hochlaufen. Das verzögert den Eingriff.
- Abhilfe: Ausgang nach unten klemmen (z. B. Schottky gegen eine ~1,2-V-Hilfsspannung) oder Ci klein halten.
- Während der Verzögerung fängt die eFuse-Hartgrenze nur grobe Fehler ab: I_LIM ≥ 0,5 A **[G]**, mit ITIMER-Toleranz bis 2× I_LIM **[T]**.
- Folge: Am 100-mA-Port ist während dieser Zeit **kein** harter Schutz unterhalb 0,5–1 A vorhanden **[B]**. Die zulässige Überschwingdauer ist zu klären **[U]/[N]**.

**Kopplung mehrerer Kreise:** Zu jedem Zeitpunkt regelt genau eine Zelle in CV. Alle Zellen mit höherem Sollwert sind Stromquellen (CC), alle mit niedrigerem Sollwert ruhen.
- Eine Stromquelle parallel zu einer Spannungsquelle ist regelungstechnisch unkritisch.
- Kritisch ist die **Übergabe**, wenn die Last genau an der CC-Grenze der führenden Zelle liegt. Dann wechselt die Busspannung zwischen zwei Sollwerten. Bei zu schnellem Stromregler kann das zu Grenzzyklen führen.
- Auslegungsregel **[A]**: Durchtrittsfrequenz des Stromreglers ≤ 1/10 der Buck-Regelbandbreite, Phasenreserve ≥ 45° über alle drei Zustände **[N]**.

**Ausgangs-OVP der ruhenden Zellen:** Hält die USB-Daten-Zelle den Bus auf 3,51 V (Maximum mit Toleranz), sieht die Batteriezelle (Soll 3,15 V) 111 % ihres Sollwerts. Das liegt **unter** der OVP-Schwelle von 112 % min. **[G]**, also kein Eingriff.
- Knapp, aber unkritisch: Selbst wenn die OVP auslöst, schaltet sie den High-Side-FET nur **ohne Latch** ab.
- In Variante A (4,2 V gegen 3,7 V, ≈ 114 %) würde sie auslösen. Auch das wäre funktional harmlos.

**Start bei bereits vorhandener Busspannung:** Der TPS62933 startet laut Datenblatt monoton in einen vorgeladenen Ausgang (S. 22) und schaltet nicht, solange FB über VREF liegt. ✓

**Toleranzkette der Sollwerte** **[B]**:

| Beitrag | Betrag |
|---|---|
| VFB | ±1,5 % (0–85 °C) **[G]** |
| Teiler 0,1 % | ±0,2 % |
| PFM-Welligkeit/-Offset | ≈ ±0,5 % **[A]** |
| **Summe** | **≈ ±2,2 % ≈ ±75 mV** bei 3,3 V |

Die Spannungsfälle in Leitungen und Kontakten gehen nicht ein, weil FB am Bus misst.

| Staffelung | Minimaler Abstand zweier benachbarter Sollwerte (worst case) | Bewertung |
|---|---|---|
| 3,45 / 3,30 / 3,15 V | 150 − 2·75 = **0 mV** (bei ±1,5 %: 150 − 2·57 = 36 mV) | grenzwertig |
| 3,40 / 3,30 / 3,20 V | 100 − 2·57 = **−14 mV** | Inversion möglich |

**Konsequenz:**
- Auch 150 mV sind nur mit 0,1-%-Teilern **und** bei realistischen statt Worst-Case-Temperaturen sicher.
- Eine Inversion (z. B. USB-Strom vor USB-Daten) ist sicherheitstechnisch **harmlos**: Jede Zelle hält ihr Stromlimit ein. Sie verletzt aber die **gewünschte Reihenfolge**.
- Abhilfe ohne Mehrkosten: **einmaliger Abgleich** oder Messung im Test und Auswahl von R1. Alternativ eine Staffelung von 175 mV (3,50/3,325/3,15 V), sofern alle Verbraucher bis 3,55 V qualifiziert sind **[N]**.

**Statischer Busbereich:** 3,15 − 0,075 = 3,075 V bis 3,45 + 0,075 = 3,525 V **[B]**.
- Bis zur Untergrenze von 3,0 V bleiben unter Batteriebetrieb nur **≈ 75 mV** für Lastsprünge.
- Bulk-Kapazität (≥ 300 µF, Polymer + Keramik) und Lastsprungmessung sind Pflicht **[N]**.
- Variante B ist damit **machbar, aber eng**. Variante A hat hier deutlich mehr Reserve (siehe 5.2).

### 2.6 Verhalten in den geforderten Betriebsfällen

| Fall | Verhalten |
|---|---|
| **CV** | Die führende Zelle regelt den Bus auf ihren Sollwert. Die ruhenden Zellen haben FB > VREF und schalten nicht (PFM, IQ ≈ 12 µA **[T]**). |
| **CC** | Die führende Zelle erreicht I_soll. Der Integrator speist ein, die Zelle wird zur Stromquelle, der Bus fällt auf den nächsten Sollwert. Die nächste Zelle übernimmt den Rest in CV. |
| **Quellenverlust** | <ul><li>USB-Stecker gezogen: Die Eingangsspannung der Zelle fällt. Der TPS62933 geht unter 3,1–3,5 V in UVLO **[G]**, die eFuse in UV.</li><li>Folge: Der Bus fällt auf den nächsten Sollwert. Die nächste Zelle muss den gesamten Laststrom übernehmen, Hochlauf aus PFM-Ruhe.</li><li>Den Einbruch begrenzen Bulk-C und die Reaktionszeit der nächsten Zelle **[N]**.</li><li>Kritisch ist der Fall, dass die nächste Zelle in **CC** gerät: Dann bricht der Bus ein. Daher ein **Busmonitor** (Komparator ≈ 3,05 V → IRQ an die Firmware für Lastabwurf: LED/Audio/Funk).</li></ul> |
| **Extern gespeister Ausgang** | Der Bus liegt über dem Sollwert der Zelle (andere Quelle führt), Zelle mit oder ohne Eingangsspannung: <ul><li>**Mit Eingangsspannung:** FB > VREF, keine Schaltpulse. Kein negativer Induktorstrom laut PFM-Beschreibung (Nullstromabschaltung). Das ist **nicht explizit spezifiziert** (Risiko K1-R1).</li><li>**Ohne Eingangsspannung:** Pfad Bus → L → SW → Body-Diode des High-Side-FETs → VIN des Bucks. Der Eingangsknoten lädt sich auf ≈ V_bus − 0,7 V ≈ 2,7 V **[B]**.<ul><li>USB: Die TPS25947 sperrt (V_OUT > V_IN) → **VBUS an der Buchse bleibt spannungsfrei** ✓ (Leckstrom ≈ 10 µA **[T]**).</li><li>Batterie: Die Back-to-Back-FETs des LM74502 sind bei fehlender Batterie aus, beide Body-Dioden sperren gegeneinander ✓.</li><li>Bei eingesetzter Batterie (≥ 5,4 V > 2,7 V) entsteht kein Rückstrom ✓.</li></ul></li></ul> |
| **Fehlbestückung 6×Li-Ion 25,2 V** | <ul><li>LM74502-OV schaltet die FETs ab (≤ 1 µs **[G]**). Der Buck sieht 0 V.</li><li>Selbst bei Versagen des Frontends überlebt der TPS62933 die 25,2 V (VIN bis 30 V **[G]**) und regelt.</li><li>Gefährlich bliebe dann die **Tiefentladung** der Li-Zellen bis zur UVLO-Schwelle von 5,4 V (0,9 V/Zelle). Deshalb ist die OV-Abschaltung die eigentliche Schutzfunktion.</li><li>**Einstecktransienten:** Federkontakte + Kabelinduktivität + Keramik-C können die Spannung bis ≈ 2× überschwingen lassen, also > 40 V **[A]**. Deshalb FET-VDS ≥ 40 V (besser 60 V), Bedämpfung mit Elko/RC, Messung **[N]**.</li><li>**Teilfehlbestückung:** z. B. 1 Li-Ion (3,2 V) + 5 Alkaline → ≈ 9,7 V → **nicht** erkannt. Die Li-Zelle kann tiefentladen werden. Ohne Einzelzellmessung bleibt das ein **Restrisiko**.</li></ul> |
| **Verpolte Batterie (ganzer Satz)** | LM74502 schützt bis −65 V **[G]**. Eine **einzelne** verkehrt eingelegte Zelle ist elektrisch nicht erkennbar: geringere Spannung, Zelle wird umgekehrt durchflossen. Das ist ein Restrisiko, Halterkonstruktion beachten. |
| **Kurzschluss am Bus** | Der Stromregler sättigt, FB < 65 % → Hiccup des TPS62933 nach 256 µs **[T]**. Zusätzlich hart: eFuse bzw. Batteriepfad. Ohne Firmware sicher ✓. |
| **Firmware tot** | <ul><li>Alle Steuerleitungen sind hochohmig, die Pull-downs setzen die Defaults: Priorität Standard, Batterie aktiv, I_soll minimal bzw. nach Rp.</li><li>Das Gerät läuft, wenn das Minimum reicht. An einem 100-mA-Port ohne Rp-Freigabe reicht es **nicht**: Brownout, aber sicher.</li></ul> |
| **USB-Suspend** | 2,5 mA **[U]** kann nur die Firmware einhalten: Last abschalten bzw. USB-Daten-Zelle per EN abschalten, wenn eine andere Quelle vorhanden ist. Hardware-Eigenverbrauch der USB-Daten-Zelle **[T]/[G]**: siehe 2.7. |

### 2.7 Wirkungsgrad, Verluste, Eigenverbrauch

**Wirkungsgrad:**
- Buck 5 V → 3,4 V bei 0,5–2 A: η ≈ 88–92 % **[A]**. Die Kurven im SLUSEA4D wurden nicht ausgewertet. Bei 9 V → 3,15 V: ≈ 85–90 % **[A]**.
- Bei 6,6 W Last und einer führenden Zelle entstehen ≈ 0,6–0,9 W Verlust im Buck, ≈ 0,08 W im Shunt und ≈ 0,05–0,15 W in der eFuse (R_ON nicht geprüft **[A]**).
- Gesamt ≈ **0,8–1,1 W**, η_gesamt ≈ 86–89 % **[B/A]**.

**Eigenverbrauch der aktiven USB-Daten-Zelle:**

| Bauteil | Wert |
|---|---|
| TPS25947 | 428 µA typ. / 610 µA max. **[T/G]** |
| INA186 | ≤ 65 µA **[G]** |
| OPV | ≈ 30–60 µA **[A]** |
| TPS62933 | 12 µA **[T]** |
| FB-Teiler | ≈ 80 µA |
| **Summe** | **≈ 0,6–0,8 mA [B]** |

Das sind rund 30 % des 2,5-mA-Suspend-Budgets **[U]**. Für das restliche Gerät bleiben ≈ 1,7 mA. Das ist eine harte, aber erreichbare Grenze für die übrige Elektronik **[N]**.

**Eigenverbrauch der Batteriezelle im Aus-Zustand:** LM74502 mit EN aus: 1,5 µA max. **[G]**, plus OV-Teiler (≈ 10 µA bei 1 MΩ). Das ist vernachlässigbar.

### 2.8 Kosten, Bauteilanzahl, Platz

Alle Preise sind Schätzungen **[A]**, 10 Stück, Distributor bzw. LCSC. Prüfung durch Zenode empfohlen.

| Position | je Zelle | Bemerkung |
|---|---|---|
| TPS62933 | 0,50–0,90 € | |
| Induktivität 3,3 µH / 5 A | 0,20–0,40 € | |
| TPS25947 (USB) bzw. LM74502 + 2 FETs (Batterie) | 1,00–1,60 € bzw. 0,80–1,40 € | |
| INA186A1 | 0,40–0,70 € | |
| OPV, Diode, Shunt, Ci | 0,30–0,50 € | |
| Kondensatoren (Cin, Cout, SS), Widerstände, 2N7002 | 0,30–0,50 € | |
| **Summe je Zelle** | **2,70–4,20 €** | ≈ 25–30 Bauteile |
| Gemeinsam: Referenz, Rp-Komparatoren (2 Ports), Busmonitor, Bulk-C | 1,00–1,60 € | ≈ 12–15 Bauteile |
| **M05 gesamt (3 Zellen)** | **≈ 9–13 €** | ≈ 90–105 Bauteile |

**Platz** **[A]**:
- Je Zelle ≈ 2–3 cm² einseitig. Bestimmend sind Induktivität, eFuse (QFN) und Shunt.
- Gesamt mit gemeinsamen Teilen ≈ 8–11 cm².
- Hinzu kommt die Bulk-Kapazität (Polymer-Elko ≈ 0,5–1 cm²).

**Einsparoptionen ohne Funktionsverlust** **[A]**:
- Ein Dual-OPV für zwei Zellen.
- **Für die Batteriezelle die TPS25947 statt LM74502 nur dann, wenn** 25,2 V + Transienten sicher unter 28 V abs. max. bleiben. Das ist **nicht** der Fall, daher LM74502.
- TLV431 + PNP statt OPV als Fehlerverstärker spart ≈ 0,1–0,2 € je Zelle. Dafür ist der Strom-Sollwert schlechter einstellbar.

### 2.9 Kritische Risiken Konzept 1

| ID | Risiko | Einstufung | Nachweis |
|---|---|---|---|
| K1-R1 | **Rückstrom bzw. Rückwärts-Boost des TPS62933 (PFM) bei extern gehaltenem Bus.** Das Datenblatt beschreibt nur die Nullstromabschaltung und spezifiziert I_LS_ZC nicht. Der „extern über Sollwert gehaltene Ausgang“ ist nicht spezifiziert. | Annahme **[A]**, kritisch | Messung: Bus extern auf 3,6 V, Zelle mit und ohne VIN, Strom in die Zelle < 50 µA? Auch über Temperatur. Zusätzlich eine TI-Anfrage. |
| K1-R2 | **Stabilität** des äußeren Stromreglers mit USB-Kabelinduktivität, Cin und negativer Eingangsimpedanz des Bucks (Middlebrook). Dazu Grenzzyklen an der Übergabeschwelle. | **[N]** | SPICE mit dem TI-Transientenmodell des TPS62933 (falls verfügbar), Kabelmodell 1–2 m. Bode-Messung im Muster. |
| K1-R3 | **Sollwertinversion** bei enger Staffelung (siehe Toleranzkette). | **[B]** | Toleranzanalyse plus Musterstreuung. Bei Bedarf Abgleich. |
| K1-R4 | **Einschaltstrom** am 100-mA-Port: Bulk ≥ 300 µF auf 3,45 V in 2 ms bedeutet ≈ 0,5 A Ausgangsstrom. Der Stromregler ist beim Kaltstart noch inaktiv (Analogversorgung aus dem Bus). | **[B]** | C_SS größer wählen (z. B. 47–100 nF ⇒ ≈ 7–14 ms) oder Analogversorgung aus VIN. Messung gegen USB-Inrush-Regel **[U]**. |
| K1-R5 | **PFM-Burst-Welligkeit:** I_PEAK_MIN = 0,75 A **[T]** pro Puls → Welligkeit und Spannungsoffset bei leichter Last. Beides verringert den Staffelungsabstand. | **[N]** | Messung bei 10/100/500 mA. |
| K1-R6 | **Windup-Verzögerung:** In dieser Zeit wirkt nur die eFuse-Hartgrenze (≥ 0,5 A). | **[B]** | Klemmschaltung, Messung des Überschwingens. |
| K1-R7 | **Teilfehlbestückung, einzelne Zelle verpolt, NiMH-Umpolung** ohne Einzelzellüberwachung. | bekannt | Produktentscheidung, siehe Review W1. |
| K1-R8 | **USB-Werte nicht verifiziert:** 100 mA, 2,5 mA, Rp-Schwellen, Inrush. | **[U]** | Spezifikation USB 2.0 Kap. 7.2 und USB Type-C (aktuelle Rev.) prüfen. |

---

## 3. Konzept 2 – MCU-geführte Stromaufteilung mit analogem Sicherheitsnetz

**Idee:** Das ist eine andere Regelungsarchitektur.
- Alle drei Bucks regeln CV.
- Das MCU (z. B. der vorhandene STM32G0 von M03) misst über ADC die drei Eingangsströme (INA) und die Busspannung.
- Über PWM-RC-Filter auf die FB-Knoten verschiebt es die Sollwerte der Zellen. So teilt es die Last in beliebiger Priorität auf.
- Die Priorität ist damit voll konfigurierbar, auch dynamisch (z. B. „Batterie schonen“).

**Polarität:** wie 2.5. Höhere PWM-Spannung auf FB ergibt eine niedrigere Busspannung.

**Problem:** Die Anforderung „sicher ohne Firmware“ gilt auch für die USB-Stromgrenzen.
- Ohne Firmware wäre die einzige Grenze die eFuse. Ihr kleinstes I_LIM ist 0,5 A **[G]** (SLVSFC9C S. 1), in den Toleranzen erst ab 1 A auf ±10 % garantiert.
- Ein 100-mA-Port ohne Konfiguration wäre also **nicht** hardwaresicher.
- Damit braucht es doch wieder einen analogen Stromregler pro USB-Zelle als Rückfallebene. Das ist Konzept 1 plus Firmware.

**Weitere Nachteile:**
- Die Regelbandbreite ist durch ADC/PWM/Firmware begrenzt (≈ 0,1–1 kHz).
- Bei MCU-Reset springen alle Zellen auf CV-Default.
- Der Firmware-Anteil wird sicherheitsrelevant.
- Der STM32G030 hat keinen DAC und ein knappes Pin-Budget (Review K5).

**Bewertung:** Als eigenständiges Konzept nicht empfehlenswert. Die **Teilidee** ist aber übernehmbar und in Konzept 1 enthalten: Das MCU **stellt Sollwerte ein** (Stromstufen, Prioritätswahl, Batterie-Enable). Die Hardware regelt und begrenzt.

| Kriterium | Wert |
|---|---|
| Kosten | ≈ Konzept 1 − OPV (−0,3 €/Zelle) + Firmwareaufwand. Mit der nötigen Rückfallebene ≈ Konzept 1 **[A]**. |
| Risiken | Firmware wird sicherheitsrelevant. Pinbedarf 3 ADC + 3 PWM + EN. Verhalten bei Reset. |

---

## 4. Konzept 3 – Lineare Konstantstromquellen mit Spannungsbegrenzung (USB) auf Zwischenbus

Das ist der im Auftrag genannte „echte Konstantstromregler, erweitert um eine Spannungsbegrenzung“, umgesetzt in Variante A.

### 4.1 Funktion und Blockschaltbild

```
USB-Daten ─►[P-FET + Shunt]──┐  CC-Regler (OPV) + CV-Begrenzung (OPV), Dioden-Minimum aufs Gate
USB-Strom ─►[P-FET + Shunt]──┼──► Zwischenbus 3,7…4,3 V ──►[zentraler Buck, 2,5–5,5 V Eingang, 100 % Duty] ──► 3,3 V
6×AA ─►[LM74502]─►[Regelzelle K1, Soll 3,70 V]─┘
```

**Pro USB-Pfad:**
- Ein P-MOSFET (R_DS(on) ≤ 20 mΩ, DPAK/PowerPAK). Die Rückstromsperre erfolgt durch Abschalten bei V_out > V_in (Komparator) oder durch Back-to-Back-P-FETs.
- Zwei Regelverstärker, deren Ausgänge über Dioden auf das Gate wirken („wer zuerst begrenzt, gewinnt“):
  - Stromregler (Shunt → INA → OPV),
  - Spannungsregler (Bus → Teiler → OPV).

Das ist das Prinzip eines Labornetzteils.

**Sollwerte:**
- USB-Daten: **nur CC**, keine eigene CV. Die Busspannung ist dann V_USB − Pfadverlust ≈ 4,3–5,1 V. Eine CV-Klemme bei ≈ 4,4 V ist für den zentralen Buck nicht nötig. Sie würde aber den Bereich der Zwischenbusspannung eingrenzen.
- USB-Strom: CV 3,95 V.
- Batterie: 3,70 V.

### 4.2 Regelkreise und Polarität

**Stromregler:** I steigt → INA steigt → OPV-Ausgang steigt → Gate-Source-Spannung des P-FET sinkt (Gate Richtung Source) → R_DS steigt → I sinkt. Gegenkopplung ✓, wenn der OPV den Gate-Knoten nach **oben** (zur Source) zieht.

**Spannungsregler:** analog über die Busspannung.

Beide wirken als Minimum. Der Kreis ist **linear und schnell**. Es gibt keine Schaltregler-Eingangsimpedanz am USB und keine PFM-Rückstromfrage.

### 4.3 Verlustleistung (der eigentliche Haken) [B]

Annahmen: Last 6,6 W, zentraler Buck η ≈ 0,92 [A] → ≈ 7,2 W am Zwischenbus.

| Fall | Linearverlust |
|---|---|
| USB-Strom führt allein bei 3,95 V | I ≈ 1,82 A. Verlust (5,0 − 3,95) × 1,82 ≈ **1,9 W** in einem FET |
| USB-Daten 0,5 A CC (Bus 3,95 V) + USB-Strom Rest 1,32 A | (5,0 − 3,95) × 1,82 ≈ **1,9 W**, verteilt auf zwei FETs |
| USB-Daten allein bei 3 A Freigabe (Bus ≈ 4,8 V) | (5,0 − 4,8) × 1,5 ≈ 0,3 W, unkritisch |

Gesamtwirkungsgrad im ungünstigen Fall ≈ 6,6 / (7,2 + 1,9) ≈ **73 %** gegenüber ≈ 87 % bei Konzept 1.

Thermisch sind 1,9 W im Tastaturgehäuse ohne Luftstrom deutlich (DPAK + ≥ 4 cm² Kupfer). Bei 9 V Batterie entfällt das, weil die Batterie über einen Buck läuft.

### 4.4 Bewertung

| Kriterium | Bewertung |
|---|---|
| Einfachheit der Regelung | **sehr gut**: klassisch, linear, gut simulierbar |
| Rückstrom | sicher durch Back-to-Back-FET bzw. Komparator |
| Kosten **[A]** | USB-Pfad ≈ 1,2–1,8 € (FET 0,3–0,5, Dual-OPV 0,3, INA 0,5, Rest). Batteriezelle wie K1 ≈ 3 €. Zentraler Buck ≈ 0,8–1,2 €. **Gesamt ≈ 7–10 €** zuzüglich Kühlkupfer. |
| Wirkungsgrad | schlecht bei USB-Strombetrieb (≈ 73 %) |
| Variante B | **ungeeignet**: linear von 5 V auf 3,3 V wären ≈ 3,4 W Verlust |
| Risiko | Thermik, USB-Toleranz gegen CV-Sollwert USB-Strom (siehe 5.2), zentraler Buck mit 100 % Duty bei 3,7 V Eingang (Bauteil **nicht geprüft**) |

**Einsatz:** Rückfallebene, falls K1-R1 (PFM-Rückstrom) oder K1-R2 (Stabilität) nicht beherrschbar sind. Oder **gemischt**: USB-Daten linear (CC-only, geringe Verluste bei 100–900 mA), USB-Strom und Batterie mit K1-Zellen.

---

## 5. Gemeinsame oder unterschiedliche Regelschaltung?

### 5.1 Ergebnis

**Eine gemeinsame Regelschaltung** ist sinnvoll: Buck TPS62933, INA186A1, Integrator, FB-Injektion. Der Grund ist der Eingangsbereich des TPS62933 von 3,8–30 V. Er deckt
- USB (4,4–5,25 V **[U]**, UVLO steigend max. 3,8 V **[G]**),
- Batterie 6–9,6 V
- und den Fehlerfall 25,2 V ab.

Damit sind Bauteile, Layout-Block, Simulation und Testverfahren identisch. Unterschiedlich sind nur:
- **Frontend:** TPS25947 für USB, LM74502 + FETs für die Batterie. Grund: 28 V abs. max. **[G]** der TPS25947 ist für 25,2 V + Einstecktransienten zu knapp. Umgekehrt bietet der LM74502 **keine** Rückstromsperre zur Buchse und keine Strommessung, was USB braucht.
- **Widerstandswerte:** R1 (Sollwert), I_soll-Leiter, EN/UVLO-Teiler, OV-Teiler.

Getrennte, je Quelle optimierte Implementierungen wären **nicht** wesentlich einfacher. Konzept 3 ist zwar je USB-Pfad einfacher, aber nicht wirtschaftlicher.

### 5.2 Eignung für Variante A und Variante B

| Kriterium | Variante B (direkt, 3,45/3,30/3,15 V) | Variante A (Zwischenbus) |
|---|---|---|
| Staffelungsreserve **[B]** | 150 mV gegen ±57–75 mV je Zelle → 0–36 mV Reserve | z. B. 4,20/3,95/3,70 V: 250 mV gegen ±85 mV → ≥ 80 mV Reserve |
| USB-Toleranz | **irrelevant**: Der Buck entkoppelt, da V_in ≥ 4,4 V > 3,45 V + Dropout | **kritisch**: Der höchste Sollwert muss unter V_USB,min − Pfadverlust liegen (≈ 4,4 − 0,15 = 4,25 V **[U]/[B]**). 4,6 V aus dem Auftragsbeispiel liegt darüber. Die USB-Daten-Zelle läuft dann im Dropout, ihre Priorität hängt vom Kabel ab. |
| Verbraucher-Spannungsfenster | 3,075–3,525 V statisch, Lastsprungreserve nach unten ≈ 75 mV | 3,3 V konstant, unabhängig von der Quelle |
| Zusätzlicher Regler | keiner | zentraler Buck 3,6–4,3 V → 3,3 V, 3 A, 100 % Duty. **TPS62933 nicht geeignet** (VIN min 3,8 V, UVLO fallend 3,1–3,5 V). Anderes Bauteil, **nicht geprüft**. |
| Wirkungsgrad **[A]** | ≈ 86–89 % | ≈ 80–84 % (zwei Stufen) |
| Mehrkosten **[A]** | – | +0,8–1,5 € |
| Ausgangs-OVP ruhender Zellen | unkritisch (≤ 111 %) | löst aus (≈ 114 %), funktional harmlos |
| Gesamturteil | **bevorzugt**, sofern die Verbraucherqualifikation für 3,05–3,55 V gelingt und Lastsprünge nachgewiesen werden | robuster gegen Toleranzen, teurer, schlechter. Sinnvoll, falls ein Verbraucher (Audio, NFC-HF) eine konstante 3,3-V-Versorgung braucht |

---

## 6. Vergleich der Konzepte

Skala 1–5, 5 = beste Bewertung; Einstufung aus Abschnitt 2–5, **[A]**.

| Kriterium | K1 Regelzelle | K2 MCU-geführt | K3 Linear-CC (Var. A) |
|---|---|---|---|
| Einfachheit (Hardware) | 3 | 3 (+ Firmware) | 4 |
| Einfachheit (Nachweis) | 3: drei gekoppelte Kreise, PFM-Frage | 2: Firmware sicherheitsrelevant | 4: linear, klassisch |
| Kosten | 3 (≈ 9–13 €) | 3 (≈ K1) | 3–4 (≈ 7–10 € + Kupfer) |
| Wirkungsgrad | 4 (≈ 87 %) | 4 | 2 (≈ 73–80 %) |
| Zuverlässigkeit ohne Firmware | 5 | 2 (ohne Rückfallebene) | 5 |
| Wiederverwendbarkeit | 5: eine Zelle für 3,8–30 V | 4 | 2: USB-spezifisch |
| Priorität konfigurierbar | 3: zwei Sollwerte je Zelle | 5 | 3 |
| Variante B | ja (eng) | ja | nein |
| Variante A | ja (mit anderem zentralem Buck) | ja | ja |

---

## 7. Geprüfte und verworfene Ansätze (Kurzbegründung)

| Ansatz | Grund für Verwerfung |
|---|---|
| eFuse in aktiver Strombegrenzung vor Buck als CC-Element | Instabil wegen Konstantleistungslast, siehe 1.2. Thermisch nicht für Dauerbetrieb gedacht. |
| Reine Ausgangsstrombegrenzung (CC/CV-Buck-ICs, Kfz-Lade-ICs) | Kein Eingangsstromlimit. ≈ 25 % Derating nötig, siehe 1.3. |
| TPS2121 / Power-MUX / Dioden-ODER | Umschaltung bzw. höchste Spannung gewinnt. Keine Addition, laut Auftrag ausgeschlossen. |
| Ideal-Dioden LM66100 / LM66200 am Bus | Rückstrom bis zur Sperrung 0,5–4 A **[G]**. Für Busverschaltung ungeeignet. |
| VINDPM-Prinzip (Quellenspannung als Stromindikator) | USB-Hosts sacken nicht definiert ab. Die Grenze würde nicht eingehalten. |
| Lade-ICs mit Supplement-Modus (NVDC-Power-Path) | Für 1S-Li-Zellen gebaut. Ohne Batterie bzw. mit 6×AA außerhalb der Spezifikation. |
| TPS62933F (FCCM) | Lässt negativen Induktorstrom zu (SLUSEA4D S. 25) → Rückspeisung bei extern gehaltenem Bus. |
| LED-Treiber-ICs (Hochseiten-CC-Buck) | Last zwischen VIN und Treiber, nicht massebezogen. Nicht busfähig. |
| Kaskadierte Stromaufteilung (Fehlerverstärker → Strombedarf → Verteilung nach Priorität) | Elegant und exakt, aber deutlich aufwendiger als die Spannungsstaffelung. Nur sinnvoll, wenn Variante B an der Toleranz scheitert und Variante A nicht gewollt ist. |

---

## 8. Notwendige Simulationen und Nachweise

Reihenfolge nach Risiko. Lehre aus Review K1: **Jede Simulation erhält einen Plausibilitätscheck der Leistungsbilanz** (P_in = P_out + Verluste, Vorzeichen der Quellenströme). Fehlschlagende Prüfungen sind Abbruchkriterium, nicht Fußnote.

1. **Laborprüfung PFM-Rückstrom (K1-R1):** TPS62933-EVM oder Musterzelle. Bus extern 3,6 V. Messung des Stroms in Zelle und Eingang mit und ohne VIN, 0–60 °C. Ein ≈ 30-€-Versuch, der über K1 entscheidet.
2. **SPICE-Einzelzelle** (TI-Modell, sonst Mittelwertmodell):
   - Polaritätsprüfung des Integrators,
   - CC-Genauigkeit bei 90/470/850/1420/2850 mA,
   - Windup-Überschwingen,
   - Kaltstart-Einschaltstrom.
3. **SPICE drei Zellen gekoppelt:**
   - Laststufen 0,1 → 2,0 → 0,1 A in allen Quellenkombinationen,
   - Übergabeschwellen (Grenzzyklen),
   - Quellenverlust unter Last,
   - Phasenreserve des Stromreglers mit Kabelmodell.
4. **Toleranz-Monte-Carlo der Staffelung:** VFB ±2 %, Teiler, Offset → Inversionswahrscheinlichkeit für 100/150/175 mV.
5. **Verbraucherqualifikation** 3,05–3,55 V: ESP32-S3, PSRAM, SD, NFC, MAX98357A, M07 **[N]**.
6. **Musteraufbau:**
   - Lastsprung mit Bulk-C,
   - Busmonitor,
   - USB-Konformität (Inrush, 100 mA vor Enumeration, Suspend, Rp-Obergrenze ohne Firmware),
   - Batterie-OV mit 6×14500 **mit realem Einstecken** (Transientenmessung),
   - Verpolung,
   - Kurzschluss.
7. **Thermik** (nur bei K3 oder Mischform): FET-Temperatur bei 1,9 W im Gehäuse.

---

## 9. Offene Fragen an den Product Owner

1. Batterie-Default ohne Firmware: **aktiv** (Gerät läuft) oder **inaktiv** (Batterie geschont)?
2. Ist eine Busspannung von 3,05–3,55 V (Variante B) für alle Verbraucher akzeptabel, oder soll ein konstantes 3,3 V Vorgabe werden? Letzteres führt zu Variante A.
3. Darf die Priorität bei Toleranzinversion temporär abweichen? Sicher ist es trotzdem. Oder ist ein Abgleich im Test zulässig?
4. Muss die USB-Strom-Buchse ohne Rp-Freigabe (Default-USB-Netzteil) mehr als 100 mA liefern? Falls ja: BC1.2-DCP-Erkennung als Zusatzfunktion (Hardware-IC oder Firmware) **[U]**.
5. Bestätigung der neuen Batterieauslegung (6×AA, 25,2 V) in `REQUIREMENTS.md`.

---

## 10. Grenzen dieser Studie

- **Nicht ausgewertet:**
  - Kennlinien (Wirkungsgrad, Loop-Bandbreite) aus den Datenblättern,
  - Schaltfrequenz und Kompensationsdaten des TPS62933,
  - R_ON der TPS25947.
- **Ungeprüfte Angaben:** Alle Werte mit **[A]**, insbesondere Preise, OPV- und Referenz-Kandidaten sowie der zentrale Buck für Variante A.
- **USB-Werte [U]:** stammen aus Spezifikationswissen und sind nicht an der Primärquelle geprüft.
- **Keine Simulation durchgeführt.** Alle Regelungsaussagen sind analytisch.
- Die bestehenden Repo-Simulationen (`m05-linear-feed-test`, `m05-lt3033-feed-test`, `m05-power-sharing-test`) wurden **nicht** weiterverwendet. Ihre Ergebnisse sind laut Review K1 ohnehin nicht belastbar.
