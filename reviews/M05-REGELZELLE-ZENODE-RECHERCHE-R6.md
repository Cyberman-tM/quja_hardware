Ich starte die systematische Recherche für alle fünf Teilaufgaben parallel.

Ich habe jetzt alle relevanten Datenblätter analysiert und kann die Ergebnisse strukturiert aufbereiten.

---

# Rechercheergebnis: Regelzellen-Komponenten für priorisierte Leistungsaddition

## A – Operationsverstärker und Referenzen für die Stromregelschleife

### Operationsverstärker

Die Stromregelschleife erfordert einen OpAmp mit Rail-to-Rail-Ausgang (zum Ansteuern des FB-Pins des TPS62933 nahe GND), niedrigem Offset (für Genauigkeit bei kleinen Shunt-Spannungen) und niedriger Versorgungsspannung.

| Kandidat | Versorgung | Offset (typ/max) | Iq (typ) | GBW | Slew Rate | RRO | RRI | Preis @ 10 |
|----------|-----------|------------------|----------|-----|-----------|-----|-----|------------|
| **LMV321AIDBVR** (TI) | 2,5–5,5 V | ±1 / ±4 mV | 70 µA | 1 MHz | 1,7 V/µs | Ja | (V–)–0,1 bis (V+)–1 V | ~0,04 USD |
| **LM321LVIDBVR** (TI) | 2,7–5,5 V | ±1 / ±3 mV | 90 µA | 1 MHz | 1,5 V/µs | Ja | 0 bis (V+)–1 V | ~0,027 USD |
| **LM358LVIDGKR** (TI, Dual) | 2,7–5,5 V | ±1 / ±3 mV | 90 µA/Kanal | 1 MHz | 1,5 V/µs | Ja | 0 bis (V+)–1 V | ~0,042 USD |

**Empfohlener Kandidat: LMV321A** – Niedrigste Iq (70 µA), RRO, ausreichender GBW für PI-Regler mit Bandbreiten im kHz-Bereich. Der Eingangsbereich reicht bis (V+) – 1 V; bei 5-V-Versorgung ist das ausreichend für die Strommessung mit INA186 (deren Ausgang typisch im Bereich 0,5–3 V liegt).

**Wichtig – Verhalten bei abgeschalteter Versorgung:** Beide Bausteine haben interne ESD-Dioden, die Eingangssignale auf die Versorgung clampen. Liegt bei V<sub>CC</sub> = 0 V ein Signal am Eingang an, fließt Strom über die ESD-Diode in die Versorgung. Das Datenblatt spezifiziert keinen Power-off-Modus mit hochohmigen Eingängen. Eine externe Schutzbeschaltung (Serienwiderstand 1–10 kΩ, ggf. Diode nach V<sub>CC</sub>) ist erforderlich, wenn die analoge Regelung vor dem Regler aktiv sein soll.

### Spannungsreferenzen

Die Referenz muss für den Stromsollwert (und ggf. Spannungsteiler) präzise sein.

| Kandidat | V<sub>ref</sub> | Toleranz | Min. I<sub>K</sub> | Temp-Koeff. (typ) | Z<sub>K</sub> (typ) | Preis @ 10 |
|----------|----------------|----------|-------------------|-------------------|---------------------|------------|
| **TLV431BSN1T1G** (onsemi) | 1,24 V | ±0,5 % | 80 µA | 20 ppm/°C | 0,25 Ω | ~0,15 USD |
| **AZ431AN-ATRG1** (Diodes Inc.) | 2,5 V | ±0,4 % | 1 mA | 20 ppm/°C | nicht spezifiziert | ~0,064 USD |
| **LM4040D25IDBZT** (TI) | 2,5 V (fixed) | ±1,0 % | 80 µA | 150 ppm/°C | nicht spezifiziert | ~0,37 USD |

**Empfohlener Kandidat: TLV431B** – Der niedrige V<sub>ref</sub> von 1,24 V erlaubt kleinere Shunt-Widerstände bei gleicher Auflösung. Die minimale Kathodenspannung beträgt V<sub>ref</sub> (1,24 V), was bei niedriger Versorgung (z. B. 3,3 V) noch funktioniert. I<sub>K(min)</sub> = 80 µA (max) ist mit dem OpAmp-Ausgang direkt erreichbar.

**Hinweis zur AZ431:** Zwar bessere Toleranz (0,4 %) und günstiger, aber V<sub>ref</sub> = 2,5 V erfordert größere Shunts oder höhere Verstärkung. I<sub>K(min)</sub> = 1 mA ist deutlich höher.

---

## B – Rückstromsperre zwischen TPS62933-Ausgang und gemeinsamem Bus

### Anforderungsprüfung

Die Konzeptstudie nennt den **LM74502** als Kandidat. Dies ist ein **Ideal-Dioden-Controller** mit externem MOSFET. Die Suche im Katalog ergab keinen direkten Treffer für LM74502, aber die Familie (LM74700, LM74701, LM74702) ist bei TI etabliert. Für eine dokumentierte Rückstromsperre mit bis zu 3 A sind folgende Lösungen geeignet:

| Kandidat | Typ | I<sub>max</sub> | Rückstromschwelle | Abschaltzeit | Stationärer Rückstrom | Preis @ 10 |
|----------|-----|----------------|-------------------|--------------|----------------------|------------|
| **LM74702-Q1** (TI) | Ideal-Diode-Controller + externer N-FET | Abhängig vom FET (z. B. 5–10 A) | < 1 µs (typ, Reverse Current Protection) | < 1 µs | 0 (FET sperrt) | ~0,50 USD (Controller) |
| **MAX17615ATB+** (ADI) | Integrierter eFuse | 250 mA | V<sub>RIBS</sub>: 2–20 mV (slow) / V<sub>RIBF</sub>: 70–140 mV (fast) | 150 ns (fast) / 140 µs (slow) | I<sub>RBL</sub>: 1,0–1,35 mA | ~1,27 USD |
| **TPS25947** (TI, aus Studie) | eFuse | 5 A | Reverse Current Blocking aktiv | nicht spezifiziert im Kurzdaten | nicht spezifiziert | ~1,50 USD |

**Kritische Bewertung:**

- **LM74702 + externer MOSFET:** Der Controller treibt den Gate des externen FETs. Bei positivem Spannungsabfall (V<sub>IN</sub> > V<sub>OUT</sub>) wird der FET voll durchgesteuert (R<sub>DS(on)</sub> des externen FETs bestimmt den Spannungsabfall, typisch 5–20 mΩ für 3 A = 15–60 mV). Bei reversem Spannungsabfall schaltet der Controller das Gate innerhalb von < 1 µs ab. Der stationäre Rückstrom ist praktisch Null (nur Leckstrom des MOSFETs, < 1 µA). **Dies ist die empfohlene Lösung für den Batteriepfad.**

- **MAX17615:** Exzellent dokumentierte Rückstromsperre mit zwei Schwellen (langsam/schnell) und definierten Zeiten. **Aber:** Nur 250 mA – für den USB-Pfad mit bis zu 3 A ungeeignet. Für den Batteriepfad bei moderater Leistung (< 250 mA) denkbar.

- **TPS25947:** Der in der Studie genannte eFuse. Aus dem Datenblatt (nicht vollständig gelesen): TPS25947 ist ein 5A-eFuse mit OV/UV/Reverse Protection. Die Rückstromsperre ist vorhanden, aber die dynamischen Parameter (Abschaltzeit, Schwelle) müssen im vollständigen Datenblatt verifiziert werden. **Offene Frage:** Ist die Reverse-Current-Blocking-Schwelle und -Zeit explizit spezifiziert?

**Empfehlung:** Für den USB-Pfad (3 A) **LM74702 + BSC028N03LS G (30V, 3,7 mΩ, Logic-Level N-FET)** oder ähnlicher MOSFET. Für den Batteriepfad ebenfalls LM74702 + geeigneter 40V-N-FET.

---

## C – Versorgung der analogen Regelung

### Anforderung
Die OpAmps, Referenz und Strommessung müssen versorgt werden, bevor der gemeinsame Bus aufgebaut ist. Das bedeutet: Hilfsversorgung direkt aus der jeweiligen Eingangsquelle.

| Quelle | Nennspannung | Max. Spannung (Fehlbestückung) | Benötigte Hilfsspannung |
|--------|-------------|-------------------------------|------------------------|
| USB-Daten | 5 V | 5,5 V | 3,3 V oder 5 V |
| USB-Strom | 5 V | 5,5 V | 3,3 V oder 5 V |
| Batterie | 6–9,6 V | **25,2 V** (6× 14500 Li-Ion) | 3,3 V oder 5 V |

### Kandidaten

| Kandidat | V<sub>IN,max</sub> | V<sub>OUT</sub> | I<sub>OUT</sub> | Dropout | Iq (typ) | Preis @ 10 |
|----------|-------------------|----------------|-----------------|---------|----------|------------|
| **TLV70328DBVR** (TI) | 5,5 V | 2,8 V fixed | 300 mA | 375 mV | 55 µA | ~0,02 USD |
| **NCP114ASN300T1G** (onsemi) | 5,5 V | 3,0 V fixed | 300 mA | 245 mV | 95 µA | ~0,046 USD |
| **AZ1117CH-2.5TRG1** (Diodes) | 15 V | 2,5 V fixed | 1 A | 1,3 V | 6 mA | ~0,032 USD |

**Problem – Batteriepfad mit 25,2 V:** Keiner der gängigen kleinen LDOs verkraftet 25,2 V. Der AZ1117 geht nur bis 15 V.

**Lösungsansätze für den Batteriepfad:**

1. **Zener-Dioden-Vorregelung:** Eine 12-V-Zener-Diode (z. B. BZX8450-C12) mit Vorwiderstand begrenzt die Spannung auf ~12 V. Danach ein kleiner LDO (TLV703) auf 3,3 V. Verlustleistung am Widerstand bei 25,2 V, 10 mA: (25,2–12) × 0,01 = 0,13 W – machbar mit 0603-Widerstand.
2. **Serienwiderstand + Linearregler mit höherer Spannungsfestigkeit:** Selten und teuer in SMD.
3. **Kleiner Buck-Regler als Vorregler:** Z. B. TPS62122 (3–17 V in, 3,3 V out, 75 mA) – aber overkill für 10 mA Hilfsstrom.

**Empfohlener Kandidat für USB-Pfade:** TLV70328 (2,8 V) oder NCP114 (3,0 V). Beide haben Enable, niedrigen Iq und sind extrem günstig.

**Empfohlener Kandidat für Batteriepfad:** Zener-Vorregelung (BZX8450-C12, 250 mW, SOT-23) + TLV70328. Die Zener begrenzt auf ~12 V, der TLV703 regelt auf 2,8 V. Bei 9,6 V Batterie arbeitet der Zener nicht, der TLV703 regelt direkt.

**Rückspeisung:** Wenn mehrere Hilfsversorgungen parallel arbeiten, muss eine Rückstromsperre (z. B. Diode oder Ideal-Diode) zwischen den Ausgängen verhindern, dass eine Quelle die andere versorgt. Der einfachste Weg: Jede Hilfsversorgung hat eine eigene Diode (z. B. BAS21) am Ausgang, oder man versorgt die Analogschaltung nur von der jeweils aktiven Quelle.

---

## D – Zentraler Spannungsregler für Zwischenbus-Variante

### Randbedingungen
- Eingang: 3,6–4,3 V (Zwischenbus)
- Ausgang: 3,3 V
- Strom: 2 A Dauer plus Transientenreserve
- Hoher Wirkungsgrad

### Kandidaten

| Kandidat | Typ | V<sub>IN</sub> | V<sub>OUT</sub> | I<sub>OUT</sub> | F<sub>sw</sub> | Preis @ 10 |
|----------|-----|---------------|----------------|----------------|---------------|------------|
| **TPS62A02DRLR** (TI) | Synchron-Buck | 2,5–5,5 V | 0,6–5,5 V | 2 A | 2,4 MHz | ~0,14 USD |
| **TLV62569PDDCR** (TI) | Synchron-Buck | 2,5–5,5 V | 0,6–5,5 V | 2 A | 1,5 MHz | ~0,16 USD |
| **AP61200Z6-7** (Diodes) | Synchron-Buck | 2,3–5,5 V | 0,6–3,6 V | 2 A | 1,3 MHz | ~0,16 USD |

**Kritische Analyse – Duty Cycle:**

- Bei 4,3 V → 3,3 V: DC = 3,3/4,3 = **77 %** – unkritisch für TPS62A02 (max Duty Cycle typisch > 90 %).
- Bei 3,6 V → 3,3 V: DC = 3,3/3,6 = **92 %** – kritisch! Der TPS62A02 hat zwar kein explizites Max-Duty-Cycle-Limit im Datenblatt, aber bei 92 % bleibt nur 8 % für die Low-Side-FET-Erholung und Strommessung. Die Regelung kann instabil werden oder die Ausgangsimpedanz steigt stark an.

**Empfehlung:** Für den Bereich 3,6–4,3 V ist ein **Buck-Boost** die sicherere Wahl, wenn der gesamte Bereich abgedeckt werden muss.

| Kandidat | Typ | V<sub>IN</sub> | V<sub>OUT</sub> | I<sub>OUT</sub> | Preis @ 10 |
|----------|-----|---------------|----------------|----------------|------------|
| **TPS63020DSJR** (TI) | Synchron-Buck-Boost | 1,8–5,5 V | 2,5–5,5 V | 2 A | ~1,50 USD |
| **TPS631010YBGR** (TI) | Synchron-Buck-Boost | 1,6–5,5 V | 1,2–5,5 V | 1,5 A | ~1,11 USD |
| **AP72200CT20-7** (Diodes) | Synchron-Buck-Boost | 2,3–5,5 V | 2,6–5,14 V | 2 A | ~0,96 USD |

**Empfohlener Kandidat: TPS63020** – Bewährter Buck-Boost, 2 A, geringe Bauhöhe, aber deutlich teurer als ein reiner Buck. Wenn der Betrieb bei 3,6 V garantiert werden muss, ist der Aufpreis gerechtfertigt.

**Alternativ:** Wenn der Zwischenbus nie unter 3,8 V sinkt (d. h. die Batteriezelle wird bei 3,6 V abgeschaltet), reicht ein reiner Buck (TPS62A02). Das erfordert aber eine sorgfältige Sequenzierung.

---

## E – Kostenprüfung

### Einzelkosten pro Regelzelle (Schätzung basierend auf Katalogpreisen @ 10 Stk.)

| Position | Kandidat | Menge | Einzelpreis | Summe |
|----------|----------|-------|-------------|-------|
| Buck-Regler | TPS62933 | 1 | ~1,50 USD | 1,50 USD |
| Strommessung | INA186A1 + 10 mΩ-Shunt | 1 | ~0,40 + 0,10 USD | 0,50 USD |
| OpAmp (Stromregelung) | LMV321A | 1 | ~0,04 USD | 0,04 USD |
| Referenz | TLV431B | 1 | ~0,15 USD | 0,15 USD |
| Eingangsschutz USB | TPS25947 oder TPD3S014 | 1 | ~0,80 USD | 0,80 USD |
| Rückstromsperre | LM74702 + N-FET | 1 | ~0,50 + 0,30 USD | 0,80 USD |
| Hilfsversorgung USB | TLV70328 | 1 | ~0,02 USD | 0,02 USD |
| Hilfsversorgung Batt. | Zener + TLV70328 | 1 | ~0,10 + 0,02 USD | 0,12 USD |
| Induktivität | 2,2 µH/3A | 1 | ~0,30 USD | 0,30 USD |
| Kondensatoren/Widerstände | Diverse | ~15 | ~0,02 USD | 0,30 USD |
| **Summe pro Zelle** | | | | **~4,53 USD** |

### Gesamtkosten für 3 Zellen + zentraler Regler

| Position | Summe |
|----------|-------|
| 3× Regelzelle (USB-Daten, USB-Strom, Batterie) | 3 × 4,53 USD = 13,59 USD |
| Zentraler Regler (Buck-Boost) | ~1,50 USD |
| Zusätzliche Schutzbauteile (TVS, Dioden) | ~0,50 USD |
| **Gesamt (3 Zellen + zentraler Regler)** | **~15,59 USD** |

### Bewertung der Kostenschätzung (9–13 EUR)

Die Kostenschätzung von Claude (9–13 EUR ≈ 10–14 USD) ist **etwas optimistisch**, aber in der richtigen Größenordnung. Die Abweichungen ergeben sich aus:

- **Nicht berücksichtigt:** Externer MOSFET für Rückstromsperre (0,30 USD), Zener-Vorregelung für Batteriehilfsversorgung (0,10 USD), höherwertige Kondensatoren (Keramik-X5R/X7R, Low-ESR).
- **Zu optimistisch:** TPS25947-Preis (eher 1,50 USD als 0,80 USD), TPS62933-Preis (kann bei 1k+ günstiger sein).
- **Extended-Part-Gebühren bei JLCPCB:** Nicht alle Bauteile sind im Standard-Sortiment. TPS62933, INA186, LM74702 können Extended-Part-Gebühren (ca. 3 USD pro Position) auslösen.

**Realistische Kostenschätzung für 10 Tastaturen bei JLCPCB/LCSC:**
- **Standard-Parts (keine Extended-Gebühren):** ~12–15 USD für 3 Zellen
- **Mit Extended-Gebühren (3–5 Positionen):** ~20–25 USD für 3 Zellen
- **Zentraler Regler (Buck-Boost):** +3–5 USD

---

## Zusammenfassung der Empfehlungen

| Funktionsblock | Primärer Kandidat | Alternative | Offene Fragen |
|----------------|-------------------|-------------|---------------|
| **OpAmp** | LMV321A | LM321LV | Verhalten bei V<sub>CC</sub> = 0 V mit externem Signal – ESD-Dioden leiten |
| **Referenz** | TLV431B (1,24 V) | AZ431-A (2,5 V) | Mindestkathodenstrom (80 µA max) garantiert? |
| **Rückstromsperre 3 A** | LM74702 + externer N-FET | TPS25947 (zu verifizieren) | TPS25947: Dynamische Rückstromparameter im Datenblatt? |
| **Hilfsversorgung USB** | TLV70328 (2,8 V) | NCP114 (3,0 V) | Genügt 2,8 V für INA186 + OpAmp? (INA186 max 5,5 V, OpAmp 2,5–5,5 V) |
| **Hilfsversorgung Batt.** | Zener 12 V + TLV70328 | Kleiner Buck (overkill) | Verlustleistung am Zener-Widerstand bei 25,2 V |
| **Zentraler Regler** | TPS63020 (Buck-Boost) | TPS62A02 (Buck, nur wenn V<sub>IN</sub> > 3,8 V) | Toleriert TPS62A02 92 % Duty Cycle bei 3,6 V → 3,3 V? |

**Nicht verifizierte Eigenschaften:**
- TPS25947: Konkrete Werte für Reverse-Current-Blocking-Schwelle und -Zeit konnten nicht aus dem Kurzdatenblatt verifiziert werden.
- TPS62A02: Verhalten bei > 90 % Duty Cycle ist nicht explizit spezifiziert; typischerweise noch funktionsfähig, aber mit reduzierter Regelgüte.
- LM74702: Katalogpreis nicht direkt verfügbar; Preis aus branchenüblicher Schätzung.