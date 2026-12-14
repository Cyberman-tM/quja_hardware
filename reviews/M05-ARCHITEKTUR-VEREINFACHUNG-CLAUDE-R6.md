# quja' R6 – M05: Architekturprüfung und vereinfachter Lösungsweg

Stand: 14.12.2026 · Verfasser: Claude (unabhängig) · Referenz: `main` @ `be05c7b`
Status: **Lösungsvorschlag. Keine Bauteil-, Sicherheits- oder Fertigungsfreigabe,
keine Bestellung.** Werte sind wie folgt gekennzeichnet:
- **[DB]** Herstellerdatenblatt, geprüft
- **[R]** Berechnung
- **[S]** Schätzung oder Annahme
- **[ungeprüft]** Kandidat, Datenblatt hier nicht gelesen

## 0. Grundlage

**Repository:** Gelesen am Commit `be05c7ba04fa…`; das ist zugleich der aktuelle Stand von `main`. Alle genannten Dateien waren zugänglich:
- `AGENTS.md`, `REQUIREMENTS.md`, `DECISIONS.md`, `OPEN_ISSUES.md` (M05-Teile)
- `POWER-BUDGET-R6.md`, `BOM-KOSTEN-R6.md`, `M05-INTEGRATION-KOSTEN-R6.md`
- `M05-MAX77787-AP3-LADESICHERHEIT-R6.md`, `M05-SYSTEMVERSORGUNG-RECOVERY-R6.md`
- `m05-akku-powerpath-entwurf/` (NETLIST.md, KiCad-Netzlistenexport, ERC, PDF)
- zusätzlich `M05-USB-INTEGRATIONSVERGLEICH-R6.md` und der Review-Status

**Datenblätter:**

| Bauteil | Dokument | Quelle / Status |
|---|---|---|
| MAX77787 | Rev 1, 5/23 (19-101433) | LCSC-Spiegel des ADI-Dokuments, **gelesen** |
| MAX77787 EV-Kit | 319-100838 Rev 0, 11/21 | LCSC-Spiegel, **gelesen** |
| TPS63802 | SLVSEU9D | aus dem Vorreview |
| INA3221 | – | aus dem Vorreview |
| MAX77757 | Rev 2 | aus dem Vorreview |
| TPS3840, SN74LVC1G74, INA219, TLV7032, MOSFET-Kandidaten | – | **nicht gelesen**; Pinnummern und Grenzwerte dieser Teile vor der Symbolerstellung prüfen |

analog.com blockiert weiterhin automatisierte Abrufe.

---

## 1. Ergebnis in Kürze

1. **Zu komplex:** Die Architektur ist an drei Stellen unnötig aufwendig, und alle drei lassen sich mit Funktionen lösen, die der MAX77787 bereits mitbringt:
   - USB-Strombegrenzer U1 mit Zustandslogik U8 und CC-Komparator U7
   - DP/DM-MUX U3
   - die NTC-Fensterlogik U6 mit Lade-Latch
2. **Datenblattbefund, der den AP3-Plan kippt:** CHGENB = HIGH schaltet bei gültigem CHGIN nicht nur das Laden ab, sondern auch **Q_BAT aus** (DS Table 2: „CHGENB=1, STBY=0 → CHGIN FET ON, Q_BAT OFF“).
   - Der geplante Grundzustand „CHGENB dauerhaft HIGH, Hardware-Fenster gibt frei“ trennt den Akku also bei jedem USB-Anschluss vom System. **Supplement Mode ist dann unmöglich.**
   - Die Kombination CHGENB = 1 mit STBY = 1 führt das EV-Kit als **„Invalid“** (EVK Table 2).
   - Folge: CHGENB eignet sich nicht als dauerhafte Ladesperre. Es eignet sich aber gut als **USB-Startzustand vor der Konfiguration**: USB versorgt nur das System, der Akku ist abgetrennt (siehe B1).
3. **USB-Konformität ohne externen Begrenzer:**
   - Die Hardware-Obergrenze von 500 mA liefert der MAX77787 selbst: Bei offenen DP/DN fallen DCP-, CDP- und herstellerspezifische Erkennung weg, und INLIM unbestückt bedeutet 500 mA (423–500 mA) [DB].
   - Mehr als 500 mA gibt es nur bei einer Typ-C-Ankündigung von 1,5 oder 3 A. Diese Ströme sind laut Typ-C-Spezifikation ohne Enumeration zulässig.
   - **Vor der Konfiguration:** CHGENB per VBUS-Pull-up auf HIGH. Das System läuft nur aus USB, es wird nicht geladen, die Aufnahme entspricht der Startlast.
   - **Suspend:** STBY = HIGH, CHGIN-Strom 0,2 mA [DB].
   - **Ergebnis:** U1, U3, U7 und U8 entfallen.
4. **Akkupfad:** Verpolungsschutz, Abtrennung in beiden Richtungen, OFF/RECOVERY-Trennung und Unterspannungsabschaltung lassen sich in **einem** Block bündeln:
   - zwei P-MOSFETs gegeneinander geschaltet (back-to-back)
   - eine Freigabe, die nur aus dem Pack selbst gespeist wird
   - Begründung, warum ein einzelner P-FET oder ein N-FET am Minuspol nicht reicht: Abschnitt 2.3
5. **Temperatur:** Ein Komparator am zweiten NTC zieht THM bei 43 °C (nominal) auf GND. Der MAX deckt KALT, NTC offen und NTC kurz selbst ab. Derselbe Komparator erkennt zusätzlich, ob der Akkuträger steckt.
6. **Unterspannung und Wiederanlaufsperre:** TPS3840 und 74LVC1G74 aus dem AP4-Entwurf bleiben. Sie wandern aber in die **Pack-Domäne**, und der Latch schaltet den Akkupfad ab, nicht nur 3V3. Danach fließt aus dem Pack nur noch Leckstrom; ein Wiedereinschalten ist nur über OFF→ON oder über USB möglich.
7. **MAX77787 als Basis:** Funktional ist er der passendste der bisher betrachteten Controller. Kritisch sind nicht seine Funktionen, sondern Bauform und Beschaffung:
   - 0,4-mm-WLP mit mindestens 4 innenliegenden Signal-Balls → Via-in-Pad und Mehrlagenplatine
   - LCSC listet nur die J-Variante (Bestand 0, 3,72 USD bei 10 Stück); das EV-Kit kostet dort 285,90 USD (Bestand 0)
   - Empfehlung: Vor dem Layout ein Bestückungsangebot einholen. Ist es unwirtschaftlich, wird die **gleiche Architektur** mit dem MAX77757HEFG360+ (QFN) plus einem kleinen VBUS-Schalter umgesetzt (Abschnitt 2.2).
8. **Kosten M05 komplett (ohne Pack):** etwa **14–36 USD netto** je Gerät bei 10 Stück. Mit Umsatzsteuer und Versandanteil sind das grob **17–44 EUR** (Abschnitt 6). Allein M05 belegt damit 23–59 % des 75-EUR-Ziels. Der Pack kommt mit 50 % hinzu.

---

## 2. Architekturkritik

### 2.1 Was im aktuellen Entwurf unnötig komplex ist

| Block (KiCad) | Zweck | Warum er entfallen kann |
|---|---|---|
| U1 TPS25200 + U8 Zustandslogik + ILIM-Umschaltung | 100/500-mA-Stufen, Suspend | **Begrenzung:** Der MAX begrenzt bei Rp-Default und offenen DP/DN hart auf ≤ 500 mA [DB S. 5, 33–35]. **Vor der Konfiguration:** CHGENB-HIGH-Grundzustand, Aufnahme = Startlast, kein Laden (B1). **Suspend:** STBY [DB S. 32]. **Weitere Funktionen:** OVP bis 16 V, Rückstromsperre und Eingangsschalter sind im MAX enthalten [DB S. 17, 19]. **Grenze:** U1 begrenzt ohnehin nicht garantiert auf ≤ 100 mA (40–130 mA, `NETLIST.md`). |
| U7 CC-Komparator | Erkennung Rp 1,5/3 A | Den MAX-eigenen Eingangsstrom stellt die CC-Auswertung des MAX ein [DB S. 34]. Einen eigenen Komparator braucht es nur für die Option „Laden im OFF-Zustand“ (Entscheidung E2). |
| U3 DP/DM-MUX | BC1.2 über D+/D− | Den MUX verlangt das Datenblatt nur, wenn die MCU **und** BC1.2 dieselben Leitungen nutzen [DB S. 37]. Mit offenen DP/DN am MAX geht D+/D− direkt zum ESP32. Folge: Ältere Ladegeräte ohne Typ-C-Ankündigung (DCP) werden nicht automatisch erkannt (E6). |
| U6 Fenster + Lade-Latch + CHGENB-Freigabe | Hardware-Ladesperre | **Vom MAX abgedeckt:** offener NTC → COLD-Stopp, kurzgeschlossener NTC → unter V_CHGR_EN → Lader aus, Kälte-Stopp [DB S. 7–8]. **Fehlt nur:** die Abschaltung bei Hitze unter 45 °C. Dafür reicht ein Komparator (B4). Ein CHGENB-Latch würde nach Abschnitt 1, Punkt 2 den Supplement-Betrieb verhindern. |
| R_INLIM, R_VSET (DNP/24,9 kΩ) | Einstellung | **Unbestückt ist die sicherste Wahl:** VSET offen = 3,60 V, INLIM offen = 500 mA [DB S. 35]. Ein falscher Widerstand könnte 4,2 V oder 3 A einstellen; eine offene Lötstelle führt nur auf den sicheren Wert. |
| U9/U10 auf SYS, nur 3V3_EN | UVLO und Latch | Das Prinzip ist richtig. Die Pack-Entnahme durch den MAX (30–50 µA) und eine Akkuabtrennung im RECOVERY-Zustand löst es aber nicht → die Teile wandern in die Pack-Domäne (B5). |
| U11 INA219 zusätzlich zu U5 | 4. Messstelle | **bleibt**; das ist die einfachste anforderungsgerechte Lösung (B8) |

### 2.2 Ist der MAX77787HEWX+ eine sinnvolle Basis?

**Funktional ja.** Die Datenblattlage im Einzelnen:
- **Supplement Mode:** echte Leistungsaddition. Überschreitet die SYS-Last die Eingangsgrenze, fällt SYS auf V_BATT − 70 mV und der Akku liefert zu [DB S. 19–20].
- **USB-C:** CC-Auswertung für 0,5/1,5/3 A, Rd 5,1 kΩ ±10 % und eine CC-Klemmung für den Fall eines leeren Akkus [DB S. 9, 34].
- **Suspend:** STBY schaltet den DC/DC-Wandler ab; der Akku versorgt das System, der CHGIN-Strom liegt bei 0,2 mA. Das Datenblatt nennt dafür nur einen Wert ohne Min/Max.
- **Laden:** 3,60 V mit −0,9/+0,3 % bei 25 °C [DB S. 6]. Die H-Variante hat keine Erhaltungsladung (Trickle) und stoppt bei HOT und COLD.
- **Schutz am Akkuausgang:** Entladeüberstrom 6 A mit 6 ms Entprellung; BATT→SYS-Widerstand 13 mΩ; Dauerstrom SYS/BATT 4,5 A RMS (Absolute Maximum) [DB S. 3, 5, 8].

**Bauform und Bestückung (Bewertung, kein Angebot):**
- Ballraster 6 × 6 bei 0,4 mm Pitch.
- Zwischen zwei Pads ist kein Leiterbahndurchgang möglich: bei rund 0,25 mm Pad bleiben 0,15 mm Lücke.
- Nicht über die Oberlage erreichbar sind deshalb mindestens D2 INOKB, D3 CHGENB, E2 ENBST und E3 STBY; dazu C4 STAT und C5 PGND, falls genutzt.
- Benachbarte Balls desselben Netzes (CHGIN, BYP, LX, SYS, BATT) lassen sich auf der Oberlage zusammenführen.
- **Folge:** gefüllte und verdeckelte Via-in-Pad-Bohrungen auf einer mindestens 4-lagigen Platine. Die Bestückung braucht Röntgenkontrolle. Für den Carrier M14 bedeutet das, dass die **ganze Platine** 4-lagig wird.
- **Entlastung:** STAT offen lassen, ENBST über Via-in-Pad hart auf GND (B2).

**Beschaffung (Stand LCSC, 14.12.2026):**
- MAX77787JEWX+: 3,72 USD bei 10 Stück, Bestand 0.
- MAX77787HEWX+: bei LCSC nicht gelistet; bei DigiKey als HEWX+T gelistet, Preis hier nicht ermittelt.
- MAX77787JEVKIT: 285,90 USD, Bestand 0.
- Bestückt JLCPCB oder ein ähnlicher Dienstleister, wäre der Baustein vermutlich beizustellen oder über Global Sourcing zu beschaffen.

**Rückfalloption mit identischer Architektur:** MAX77757HEFG360+, LCSC C25108177, 7,52 USD bei 10 Stück, QFN.

| Funktion | MAX77787 | MAX77757 |
|---|---|---|
| Suspend | STBY | eigener Schalter zwischen VBUS und CHGIN, VBUS_DET davor; z. B. Lastschalter oder P-FET mit Treiber, ≈ 0,2–0,5 USD [S] |
| Startzustand vor Konfiguration | CHGENB | Ladesperre über THM-Pulldown; der Akku bleibt dabei am System |
| Bauform | WLP, Via-in-Pad, 4 Lagen | QFN, voraussichtlich ohne Via-in-Pad |
| Unverändert | – | Akkupfad (B3), Temperatur (B4), UV/Latch (B5), Schalter/Reset (B6), 3V3 (B7), Messung (B8) |

**Empfehlung (E1):**
1. Zuerst ein Bestückungsangebot einholen: M14 in 4 Lagen mit Via-in-Pad, MAX77787HEWX+ beigestellt, Röntgen.
2. Kostet das mehr als etwa 3 USD je Gerät mehr als die QFN-Variante oder ist die H-Variante nicht beschaffbar, auf den MAX77757 wechseln.
3. Funktional verliert man dabei nur STBY und CHGENB. Beide werden durch je einen FET ersetzt.

### 2.3 Warum der Verpolungsschutz anders gelöst werden muss

**Einzelner P-FET** (Gate auf GND, „Standardlösung“): Er versagt, sobald die Platinenseite selbst Spannung führt.
- Hält der Lader BATT bei gesteckter USB-Versorgung auf 3,6 V und wird ein verpolter Pack eingesetzt, gilt V_GS = −3,6 V.
- Der FET schaltet ein und verbindet −3,3 V mit BATT.
- Absolute Maximum für BATT: −0,3 V [DB S. 3].

**N-FET am Minuspol mit Gate aus PACK+:** Er versagt aus demselben Grund. PACK+ ist mit BATT verbunden und wird von der Platinenseite hochgehalten.

**Abhilfe:** Zwei gegeneinander geschaltete P-FETs, deren Body-Dioden sich gegenseitig sperren.
- Im ausgeschalteten Zustand sperren sie in beiden Richtungen; dadurch zeigt der Packpin die **echte Packpolarität**.
- Die Einschaltfreigabe hängt in Reihe an einem FET, dessen Gate an genau diesem Packpin liegt. Ist der Pack verpolt, ist sein Gate negativ und die Freigabe fehlt.
- **Restfall:** Die FETs sind bereits eingeschaltet, der Pack wird abgezogen und verpolt neu gesteckt. Dagegen hilft eine Trägererkennung über den zweiten NTC (B4/E5).
- Damit ist die im AP3-Dokument geforderte „Trennung in beiden Richtungen“ konkret umgesetzt.

---

## 3. Bevorzugte Lösungsarchitektur

```text
 USB-C J1 ─ESD─┬─RSH1 20mΩ─► CHGIN  MAX77787H  SYS ─RSH3 10mΩ─► TPS63802 ─RSH4 10mΩ─► 3V3
               │  (INA CH1)          CC1/CC2 ◄─ J1      (INA CH3)    EN ◄─ SW-Pol B + SYS-Teiler
               ├─► VBUS_DET (ESP32)  DP/DN offen; D+/D− direkt J1↔ESP32
               └─100k─► CHGENB  ◄─ N-FET ◄─ ESP32 CHG_ALLOW
                                 STBY ◄─ ESP32 USB_SUSPEND
                                 BATT ─RSH2 10mΩ (INA CH2)─ Q2B ═ Q2A ─ F1 5A ─ J2 Pack
                                 THM ◄─ NTC-A (J3) + 9,09k von PVL; ◄─ Hot-FET (Komparator, NTC-B)
 Pack-Domäne (gespeist aus J2.+ über SW-Pol A in Stellung ON, nur µA):
   Q3 (Polarität) ─ Q6 (Träger da) ─ [Q4 (UV-Latch Q) ‖ Q5 (VBUS)] → zieht Q2-Gate auf GND
   TPS3840 (Pack-UV) → /CLR, 74LVC1G74 (Latch), TLV7032 (Hot / Träger)
 Reset: TPS63802 PG ─► ESP32 CHIP_PU (10k/1µF);  RECOVERY: SW-Pol B Kontakt 2 → GPIO0 LOW
```

### Betriebszustände

| Schalter | USB | Akkupfad Q2 | 3V3 | Laden | Bemerkung |
|---|---|---|---|---|---|
| ON | nein | ein (Pack ok, Träger da, nicht UV-verriegelt) | ein, sobald SYS ≥ 2,68–2,83 V | – | Akkubetrieb |
| ON | ja | ein | ein | nach Freigabe (B1), Temperatur über THM | Supplement aktiv, solange CHGENB = 0 |
| ON | ja, Pack UV-verriegelt | ein über VBUS-Pfad Q5 | ein | ja | nach dem Abziehen wieder getrennt; Neustart über OFF→ON |
| OFF | egal | **aus** (Pol A offen, Latch ohne Versorgung) | aus (Pol B offen) | nein (Option O2: ja, E2) | Packentnahme ≈ 1–5 µA [R] |
| RECOVERY | ja | **aus** | ein, nur aus USB | nein | GPIO0 = LOW → ROM-Download, kein BT/WLAN |
| RECOVERY | nein | aus | aus | – | keine Akkuenergie im System |

---

## 4. Schaltungsblöcke

### B1 – USB-Eingang, Stromaufnahme, Suspend

**Bauteile:**
- **J1:** USB-C-Buchse mit 16 Kontakten, nur USB 2.0.
- **ESD Datenleitungen:** 2 Kanäle unter 1 pF, z. B. TPD2E2U06 oder USBLC6-2 [ungeprüft].
- **ESD CC1/CC2:** Arbeitsspannung mindestens 5,5 V; CC verträgt höchstens 6 V [DB S. 3].
- **VBUS:** TVS 5 V, Klemmspannung unter 16 V. Das genügt, weil CHGIN bis 16 V spannungsfest ist [DB].

**USB-Strategie:**

| Situation | CHGENB | STBY | Garantierte Obergrenze | Tatsächliche Aufnahme |
|---|---|---|---|---|
| eingesteckt, ESP32 im Reset oder vor `SET_CONFIGURATION` | HIGH (VBUS-Pull-up) | LOW (interner Pulldown) | MAX ≤ 500 mA bei Rp-Default; 1,5/3 A nur bei Typ-C-Ankündigung | Startlast ≈ 50–90 mA aus 5 V [S, messen]; kein Laden, Q_BAT aus |
| konfiguriert (bMaxPower 500 mA) | LOW (ESP32) | LOW | 423–500 mA [DB] | Last plus Ladestrom, AICL |
| Typ-C Rp 1,5 A oder 3 A | LOW (ESP32 liest CC über ADC) | LOW | 1300–1500 bzw. 2600–3000 mA [DB] | zulässig ohne Enumeration |
| älteres DCP, Powerbank mit A-Buchse | LOW, wenn nach ≈ 2 s kein Bus-Reset/SOF kommt (Firmware-Heuristik) | LOW | ≤ 500 mA (INLIM offen) [DB] | E6 |
| Suspend | LOW | HIGH | – | ≈ 0,4 mA [R]: 0,2 (STBY) + 0,11 (R_INSD 44 kΩ) + 0,05 (CHGENB-Teiler) + INA |
| Pack fehlt, Suspend | – | – | – | ohne Akku nicht funktionserhaltend darstellbar (Abschnitt 7) |

**CHGENB-Netz (Ball D3):**
- 100 kΩ von VBUS (steckerseitig, nach dem TVS) auf CHGENB.
- Mit dem internen Pulldown von 235 kΩ ergibt sich V = 0,70 · VBUS, also **3,1–3,85 V** bei VBUS 4,4–5,5 V [R]. Das liegt sicher über VIH 1,4 V und unter dem Grenzwert 6 V [DB].
- Ohne VBUS liegt CHGENB auf 0 V. Laut Datenblatt gilt die Pin-Tabelle nur bei gültigem CHGIN; dass der Akkubetrieb dann unbeeinflusst bleibt, ist **Messpunkt M1**.
- Freigabe: N-MOSFET, Drain an CHGENB, Gate an ESP32 `CHG_ALLOW` mit 100 kΩ Pulldown. Im Reset ist der FET aus.
- Option E2: Ein zweiter N-FET, angesteuert vom CC-Komparator, parallel dazu.

**Weitere Pins:**
- **STBY (Ball E3):** direkt an einen ESP32-GPIO; der interne Pulldown sorgt für den Grundzustand „normal“. Reihenfolge für Suspend: erst CHGENB auf LOW, dann STBY auf HIGH. CHGENB = 1 mit STBY = 1 ist laut EV-Kit „Invalid“.
- **VBUS_DET:** 1 MΩ / 1,5 MΩ von VBUS (vor dem Shunt) an einen ESP32-Eingang → 2,6–3,3 V [R]. Rückspeisung bei abgeschaltetem 3V3 höchstens ≈ 3 µA.
- **INOKB (D2):** 200 kΩ Pull-up auf 3V3 [DB S. 36], an einen ESP32-GPIO.
- **CC-Auswertung durch die Firmware:** CC1/CC2 je über 100 kΩ an zwei ADC-Eingänge, die Rd von 5,1 kΩ bleibt praktisch unbelastet. Schwellen: < 0,61 V = Default, 0,70–1,16 V = 1,5 A, > 1,31 V = 3 A.
- **D+/D−:** direkt zwischen J1 und dem ESP32; DP/DN am MAX bleiben **offen**. Diese Kombination aus beschaltetem CC und offenen DP/DN beschreibt das Datenblatt nicht ausdrücklich. Erwartet wird: DCD-Timeout nach 0,7–0,9 s, dann „unknown“, dann R_INLIM, also 500 mA → **Messpunkt M3**.
- **Zur Einordnung:** Die USB-Stromgrenzen sind Konformität, keine Sicherheitsfunktion; der Host-Port hat eine eigene Überstromabschaltung. Die harte Grenze von 500 mA bei Rp-Default liefert trotzdem die Hardware.

### B2 – MAX77787HEWX+: Ballbelegung und Beschaltung [DB S. 14–15, 35–39]

| Ball | Pin | Beschaltung |
|---|---|---|
| A1 | BST | 100 nF / 6,3 V nach LX |
| A2, B2, C2 | CHGIN | von RSH1; 2,2 µF / 16 V nach GND |
| A3, B3, C3 | BYP | 10 µF + 22 µF / 16 V nach PGND; keine Last |
| A4, A5, B4, B5 | LX | 0,47 µH, z. B. Cyntec HTGH25201T-R47MSR-68 (I_SAT 6,6 A, 16,5 mΩ) oder SEMCO CIGT201610EHR47MNE (5,9 A, 18 mΩ) [DB Table 9] |
| A6, B6, C5 | PGND | Via-in-Pad bei C5 |
| B1 | INLIM | **unbestückt** (= 500 mA); Footprint für 24,9 kΩ vorhalten |
| C1 | VSET | **unbestückt** (= 3,60 V, fehlersicher) |
| C4 | STAT | **offen**; die Information liefert der INA (CH2) |
| C6 | PVL | 2,2 µF / 10 V; daneben 9,09 kΩ nach THM (B4) |
| D1 | IFAST | Arbeitswert 6,65 kΩ = 1,0 A / Abschaltstrom 50 mA, nach Packfreigabe 14,0 kΩ = 2,0 A. **Achtung:** offen = 3,15 A → Pfad dafür bemessen (B3) |
| D2 | INOKB | 200 kΩ auf 3V3 → ESP32 (Via-in-Pad) |
| D3 | CHGENB | B1 (Via-in-Pad) |
| D4, D5, D6 | SYS | 2 × 10 µF / 10 V; weiter zu RSH3 |
| E1 / F1 | CC2 / CC1 | J1, über CC-ESD |
| E2 | ENBST | **hart auf GND** (Via-in-Pad); kein OTG |
| E3 | STBY | ESP32 (Via-in-Pad) |
| E4, E5, E6 | BATT | 10 µF / 10 V; zu RSH2 |
| F2 / F3 | DP / DN | offen |
| F4 | VDD | 2,2 µF / 10 V |
| F5 | GND | Masse |
| F6 | THM | NTC-A nach GND (J3), Filter 10 nF, Drain des Hot-FET |

Hinweis: Seite 1 des Datenblatts schreibt „Charging can be stopped by pulling CHGENB low“. Das widerspricht der Pin-Tabelle, Abschnitt CHGENB und Table 2 (HIGH = Laden aus). Maßgeblich ist Table 2.

### B3 – Akkupfad: Verpolschutz, Abtrennung, Absicherung

**Bauteile:**

| Ref. | Bauteil | Anforderung / Wert |
|---|---|---|
| F1 | SMD-Sicherung 5 A, träge, direkt an J2 [S] | muss 3,15 A (IFAST offen) und Supplement-Spitzen ohne Auslösen tragen; Widerstand ≤ 15 mΩ ins Budget |
| Q2 | Doppel-P-MOSFET mit gemeinsamer Source (back-to-back), Gates verbunden | je FET R_DS(on) ≤ 10 mΩ bei V_GS = −2,5 V, V_DS ≤ −12 V, I_D ≥ 6 A, SOA für die PCM-Auslösung. Kandidat nach Datenblattprüfung festlegen [ungeprüft] |
| R_GS | 1 MΩ von der gemeinsamen Source (MID) zum Gate | Grundzustand aus |
| Q3 | Polaritätsprüfung, N-FET mit V_GS(th),max ≤ 1,0 V (z. B. DMG1012T [ungeprüft]) | Gate von PACK_RAW über 1 MΩ, 2,2 MΩ nach GND |
| Q6 | Träger-Präsenz, Gate vom Komparator B4-B | Q3 und Q6 in Reihe |
| Q4 ‖ Q5 | Q4: Gate = Latch-Ausgang Q (B5); Q5: Gate = VBUS-Teiler 100 kΩ/150 kΩ | die Kette Q3–Q6–(Q4‖Q5) zieht das Q2-Gate über 47 kΩ (Einschaltflanke) auf GND |

**Berechnungen [R]:**
- **Gate von Q3:** 0,69 · V_Pack. Bei 2,6 V Pack sind das 1,8 V, also mehr als V_th,max 1,0 V. Bei verpoltem Pack −2,3 V; Q3 bleibt aus, das Gate wird nicht überlastet.
- **Durchlass:** 2 × 10 mΩ bei 2,5 A → 50 mV und 125 mW. Ruhestrom Gate-Ansteuerung: 3,6 µA (ON), 1,1 µA (Teiler Q3).
- **Schutzwirkung:** Q2 sperrt bei Verpolung, fehlender Freigabe, OFF, RECOVERY und UV in beiden Richtungen. Er ergänzt damit Q_BAT im MAX, ohne von ihm abzuhängen.
- **Einschalten:** Die 47 kΩ in der Pulldown-Kette dämpfen den Einschaltstrom in C_BATT (10 µF). Ob das PCM dabei nicht als Kurzschluss auslöst, ist **Messpunkt M9**.
- **Ausschalten:** dauert mit R_GS = 1 MΩ einige Millisekunden. Deshalb muss beim Trägerwechsel die Präsenzerkennung Q6 zuerst greifen.

**Steckverbinder (E3):**
- JST-PH ist mit 2 A pro Kontakt zu knapp.
- **Variante a:** 4-poliger JST-PH, je zwei Kontakte für + und −. Die Stromaufteilung auf die Kontakte ist nicht garantiert, daher mit etwa 1,5 A je Kontakt rechnen [S].
- **Variante b:** JST-XH, 3 A je Kontakt [S].
- **Variante c:** ein eigener Stecker für 5 A.
- **NTCs:** über einen eigenen J3 mit 3 Kontakten (NTC-A, NTC-B, gemeinsamer Rückleiter direkt an GND bei Ball F5).
- **Bemessungsregel:** Stecker, Kabel (mindestens AWG 22) und F1 müssen den PCM-Auslösestrom des freigegebenen Packs für die Dauer der PCM-Auslösung tragen.

### B4 – Temperatur, Ladefreigabe und Trägererkennung

**NTC-A am MAX (THM):**
- Vorwiderstand **9,09 kΩ** von PVL statt 10 kΩ.
- Rechnung [R] für einen idealen NTC mit 10 kΩ und β = 3435, COLD-Schwelle 72,5–75,5 % [DB]:
  - Kälte-Stopp zwischen **+0,5 °C und +4,0 °C**, mit 10 kΩ wären es −1,5…+1,9 °C.
  - Damit wird unter 0 °C sicher nicht geladen; mit NTC-Toleranz ±1 °C.
- Der HOT-Stopp des MAX verschiebt sich auf etwa 61–66 °C. Er wird nicht gebraucht, weil der Komparator früher abschaltet.

**NTC-B mit TLV7032** (Doppelkomparator, Gegentaktausgang, wenige µA [ungeprüft]):
- **Versorgung:** aus PACK_SW (Pack-Domäne, ON).
- **Messprinzip:** NTC-B nach GND, 10,0 kΩ nach PACK_SW. Ratiometrisch, also ohne Referenz.
- **Komparator A, Hitze:**
  - Schwellenteiler 19,3 kΩ / 10,0 kΩ → Verhältnis 0,3413, entspricht **43,0 °C** nominal.
  - Steilheit an der Schwelle ≈ −9,6 mV/K bei 3,2 V [R].
  - Toleranzen: R25 ±1 %, β ±1 %, Widerstände 1 %, Offset → ±1,5 K. Damit liegt der Stopp sicher bei höchstens 45 °C.
  - Hysterese ≈ 3 K über 750 kΩ Mitkopplung [R].
  - Der Ausgang steuert einen N-FET mit niedrigem R_DS(on), Drain an THM: THM fällt unter V_CHGR_EN (4,5–7,5 % PVL) und der Lader schaltet ab.
- **Komparator B, Trägerpräsenz:**
  - Schwelle Verhältnis 0,93 (75 kΩ / 1 MΩ). Ein offener NTC liefert 1,0, ein NTC bei −20 °C 0,886 [R].
  - Ausgang an das Gate von Q6: NTC-B offen bzw. Träger gezogen → Akkupfad aus.
- **Fehlerfälle:** NTC-B kurzgeschlossen → Verhältnis 0 → wird als „heiß“ erkannt → Ladesperre. Beide Sensorfehler führen damit in den sicheren Zustand.
- **Ladefreigabe (Prinzip):** Die Hardware erlaubt das Laden, solange MAX-THM und Komparator A zustimmen; die Firmware kann nur zusätzlich sperren (CHGENB, B1). Ein MCU-Reset führt zu „kein Laden, USB-only“. Damit hängt keine Sicherheitsfunktion an der Firmware.
- **Zum Ladetimer:** Er beträgt 6 h ±20 % [DB] und reicht bei 1 A für 6 Ah nicht aus (E8). Er gilt nicht als unabhängige Sicherheitsebene; tragend sind die CV-Regelung, NTC-A, NTC-B und das Pack-PCM.

### B5 – Unterspannungsabschaltung und Wiederanlaufsperre (Pack-Domäne)

**Bauteile und Anschluss:**
- **Versorgung:** `PACK_SW` = J2.+ (nach F1, vor Q2) über SW-Pol A, Stellung ON, 100 Ω, 1 µF.
- **U9, TPS3840DL26 [ungeprüft]:**
  - VDD = PACK_SW, Schwelle 2,6 V fallend, ≈ 5 % Hysterese.
  - Open-Drain-Ausgang → `/CLR`, 100 kΩ Pull-up auf PACK_SW. CT offen, also kurze Verzögerung.
  - Sie misst die Packklemme unter Last, vor den Abfällen an Q2 und am Shunt.
- **U10, SN74LVC1G74DCU** (Pinbelegung 1 CLK, 2 D, 3 /Q, 4 GND, 5 Q, 6 /CLR, 7 /PRE, 8 VCC – gegen Datenblatt prüfen):
  - VCC = PACK_SW, D = CLK = GND.
  - `/PRE`: Einschalt-Reset per RC, 100 kΩ nach VCC und 100 nF nach GND. Beim Einschalten ist `/PRE` für etwa 7 ms LOW, Q geht auf 1.
  - Q steuert das Gate von Q4.

**Ablauf:**
1. **ON mit gutem Pack:** `/PRE` setzt Q = 1. U9 gibt `/CLR` nach wenigen µs frei, also früher als `/PRE` endet. Q2 schaltet ein.
2. **ON mit leerem Pack:** `/CLR` bleibt LOW, solange `/PRE` aktiv ist, und auch danach. Q = 0, Q2 bleibt aus.
3. **Unterspannung im Betrieb:** `/CLR` geht LOW, Q = 0, Q2 öffnet. Das System geht aus; ohne USB fließt aus dem Pack nur noch µA-Strom.
4. **Erholung:** Der Pack erholt sich um 0,1–0,3 V, `/CLR` wird wieder HIGH, Q bleibt aber 0. **Kein Pendeln.**
5. **Neustart:** Nur über OFF→ON (U10 verliert seine Versorgung und startet mit `/PRE` neu) oder über USB (Q5 überbrückt, es wird geladen).

**Zusätzlich die Schwelle des TPS63802-EN (B6):**
- 2,43–2,58 V fallend [aus AP4].
- Sie liegt unter der Pack-Schwelle und schützt den Wandler beim Hochlauf vor der SYSPU-Verklemmung: SYSPU liegt bei 1,9–2,1 V und 35–80 mA [DB S. 8].

**Ruhestrom und Wirkung:**
- Im ON-Zustand ohne USB: Pack-Domäne ≈ 170 µA, davon NTC-B-Teiler ≈ 160 µA, plus 30–50 µA für den MAX [R].
- Nach einer UV-Abschaltung oder im OFF-Zustand: ≈ 1–5 µA. Die Wiederanlaufsperre und der „geringe Abschaltreststrom“ sind damit erfüllt.

### B6 – ON–OFF–RECOVERY und ESP32-Reset

**Schalter SW1** (DPDT ON–OFF–ON, SK-23D07; führt nur µA):
- **Pol A:** Mittelkontakt an J2.+ über 100 Ω. Kontakt 1 (ON) → `PACK_SW` (B5). Kontakt 2 (RECOVERY) bleibt frei, der Pack bleibt also getrennt.
- **Pol B:** Mittelkontakt = SYS über R_oben 150 kΩ (1 %).
  - Kontakt 1 (ON) → EN des TPS63802, dort R_unten 100 kΩ und 10 nF nach GND.
  - Kontakt 2 (RECOVERY) → Knoten `REC`. Von dort über eine Schottky-Diode an EN und an das Gate eines N-FET, der GPIO0 auf LOW zieht; 1 MΩ Pulldown.
  - OFF: Pol B offen, EN auf LOW, 3V3 aus, auch wenn USB anliegt.

**EN-Schwelle** [R aus DB-EN-Werten, siehe AP4]:
- Einschalten bei SYS 2,64–2,86 V. Das liegt über V_SYSPU,max 2,1 V und unter V_SYSMIN,min 2,91 V.
- Die RC-Zeitkonstante von 0,6 ms überbrückt kurze Einbrüche bei Lastsprüngen.
- Im RECOVERY-Zustand verschiebt sich die Schwelle um die Diodenspannung, das ist bei SYS aus USB (≥ 3,0 V) ohne Bedeutung.

**Reset:**
- `CHIP_PU` des ESP32: 10 kΩ nach 3V3, 1 µF nach GND, und der Open-Drain-Ausgang PG des TPS63802 an CHIP_PU.
- Bei EN = LOW geht PG sofort auf LOW (TPS63802 Table 9-1), unabhängig davon, wie lange 3V3 noch geladen bleibt. CHIP_PU wird dadurch definiert auf LOW gezogen.
- Beim Hochlauf geht PG erst bei ≥ 95 % VOUT frei; danach steigt CHIP_PU über das RC an. GPIO0 ist zu diesem Zeitpunkt bereits gültig (Schalterkontakt) und wird als Strap gelesen.
- **Nachzuweisen:** Sinkfähigkeit von PG (1 µF von 3,3 V in < 5 ms entladen braucht ≥ 0,7 mA) sowie die Mindest-LOW-Zeit von CHIP_PU, auch bei schnellem Schalten von ON über OFF nach RECOVERY (**M12**).
- **RECOVERY:** startet den ROM-Download-Modus über USB-Serial-JTAG. Dort laufen weder BT noch WLAN, und der Pack ist physisch getrennt.

### B7 – 3,3-V-Versorgung, 2 A Dauerstrom

**Beschaltung des TPS63802DLAR** (Pins [DB]: 1 EN, 2 MODE, 3 AGND, 4 FB, 5 PG, 6 VOUT, 7 L2, 8 GND, 9 L1, 10 VIN):
- MODE → GND (Power-Save), FB-Teiler 511 kΩ / 91 kΩ → 3,31 V.
- L = XFL4015-471 (5,4 A, 7,6 mΩ).
- C_IN 10 µF, C_OUT 2 × 22 µF plus 22 µF nach dem Shunt; die wirksamen Werte müssen ≥ 4 µF bzw. ≥ 7 µF betragen.

**Wann sind 2 A erreichbar?**
- Mit USB liegt SYS bei 3,0–3,6 V oder bei V_BATT. Der Wandler arbeitet dann überwiegend als Abwärtswandler oder nahe 1:1, 2 A sind unkritisch.
- Kritisch ist nur Volllast aus einem fast leeren Pack. Aus dem Vorreview [R]: I_OUT,max bei I_LIM,min = 4 A beträgt 2,78 A bei VIN 2,8 V, aber nur 2,18 A bei 2,3 V.
- Die Anforderung „2 A plus Reserve“ ist deshalb bis **SYS ≥ 2,8 V** belastbar. Darunter liegt die UV-Abschaltung bei 2,6 V Pack.
- Akku-only-Lasten (BLE, Matrix, Status, Audio ≈ 0,25–0,6 A) sind auch bis 2,6 V unkritisch.
- Die Thermik bei 2 A Dauerstrom (≈ 0,6–0,9 W im IC) wird auf dem 4-Lagen-Board günstiger ausfallen als mit RθJA 81 K/W, ist aber **Messpunkt M8**.

### B8 – Vier Energiemessstellen

| Messgröße | Baustein / Kanal | Shunt | Lage | Auflösung |
|---|---|---|---|---|
| USB | INA3221 CH1 | 20 mΩ | IN+ steckerseitig, IN− zu CHGIN | 2 mA/LSB; Bus = VBUS, auch im Suspend |
| Akku (bidirektional) | INA3221 CH2 | 10 mΩ | IN+ = BATT-Seite, IN− = Packseite → positiv = Laden | 4 mA/LSB, Offset ±8 mA → im DONE-Zustand kalibrieren |
| SYS | INA3221 CH3 | 10 mΩ | zwischen SYS und VIN des TPS63802 | 4 mA/LSB |
| 3V3-Last | INA219 | 10 mΩ | zwischen C_OUT und Last, PGA ±40 mV | Abfall 20 mV bei 2 A, unkritisch |

- **Pins INA3221** [DB]: 1 IN−3, 2 IN+3, 3 GND, 4 VS, 5 A0, 6 SCL, 7 SDA, 8 Warning, 9 Critical, 10 PV, 11 IN−1, 12 IN+1, 13 TC, 14 IN−2, 15 IN+2, 16 VPU.
- **Adressen:** A0 → GND für INA3221 = 0x40; A1/A0 des INA219 so wählen, dass ≠ 0x40.
- **Versorgung:** beide aus 3V3, im OFF-Zustand ohne Versorgung (zulässig [DB INA3221]). Shunts mit Kelvin-Anschluss.
- **Alarmausgänge:** keine Sicherheitsfunktion.

---

## 5. Was im KiCad-Entwurf entfällt, sich ändert oder neu hinzukommt

| Status | Referenzen / Bauteile |
|---|---|
| **Entfällt** | U1, U3, U6, U7, U8, R3 (ENBST-Pulldown, wird hart auf GND gelegt), R2/R_VSET/R_INLIM-Bestückung, die Netze `USB_ILIM_DEFAULT`, `USB_RUN_PERMIT`, `CHG_KILL_L` und die THM-Fensterlogik |
| **Ändert sich** | R1 → 9,09 kΩ; U9 und U10 in die Pack-Domäne, Latch-Ausgang an Q4; SW1-Pole neu belegt; Q2 als Doppel-P-FET mit der Kette Q3–Q6; U5 CH3 → SYS; U11 → 3V3 |
| **Neu** | CHGENB-Netz (1 R, 1 N-FET); TLV7032 mit NTC-B-Teilern; THM-FET; Q3–Q6 (zwei Doppel-N-FETs); CC-ADC-Abgriffe; REC-FET für GPIO0 |
| **Bilanz** | 5 ICs weniger (U1, U3, U6, U7, U8), 1 IC mehr (TLV7032), etwa 6 kleine FETs mehr. Jeder Block ist damit vollständig beschrieben, kein TBD-Platzhalter bleibt. |

---

## 6. Kosten der vollständigen M05-Lösung bei 10 Geräten

Preisstand 14.12.2026. Kennzeichnung:
- **[P]** Preisindikator aus dem Repository oder von LCSC
- **[S]** Schätzung ohne Quelle
- **[O]** offen

| Position | je Gerät (USD) | Status |
|---|---:|---|
| MAX77787HEWX+ | 3,5–6,0 | [O] nur JEWX+ bei LCSC gelistet: 3,72 USD bei 10 Stück [P], Bestand 0 |
| Spulen MAX + TPS63802 (XFL4015-471) | 1,2–2,5 | [S] |
| TPS63802DLAR | 0,85 | [P] |
| INA3221 + INA219 | 2,6–4,1 | [P] INA219 ≈ 1,09; INA3221 [S] |
| TPS3840 + SN74LVC1G74 + TLV7032 | 1,0–1,9 | [P] '74 = 0,44; Rest [S] |
| Q2 Doppel-P-FET, 6 kleine N-FETs | 0,4–1,5 | [S] |
| USB-C-Buchse, ESD Daten/CC, VBUS-TVS | 0,4–1,3 | [S] |
| Shunts (4×), Sicherung F1 | 0,15–0,9 | [S] |
| NTC 2× bedrahtet, J2/J3 mit Gegenstücken und Crimpkontakten | 0,4–1,6 | [S] |
| Passivbauteile (≈ 45 Stück) | 0,4–1,0 | [S]; 22 µF ab 0,038 [P] |
| **Bauteile gesamt** | **≈ 11–22** | |
| Bestückung: Einrichtung Sonderbauteile (≈ 15–20 Typen × ≈ 3 USD / 10 Geräte), Lötstellen, ggf. Beistellung | 3–8 | [S], Angebot nötig |
| Mehrkosten Leiterplatte: M05-Fläche, 4 Lagen statt 2, Via-in-Pad, Röntgen | 1,5–6 | [S]; entfällt teilweise beim MAX77757 |
| **M05 ohne Pack, netto** | **≈ 15,5–36** | |
| mit 20 % USt., Versand- und Zollanteil (1 USD ≈ 0,90–0,95 EUR [S]) | **≈ 17–44 EUR** | |
| Schalter SW1 | – | bereits in M12 mit 0,30 EUR geplant, nicht doppelt gezählt |
| Akkupack EREMIT 32700 LiFePO4 mit PCM und Kabel | [O] Schätzung 8–20 EUR | voll in den Gesamtkosten, 50 %* im 75-EUR-Ziel |
| Akkuträger, Halterungen | 0 | eigener Druck |

**Variante MAX77757:**
- Baustein +3,8 USD.
- VBUS-Schalter +0,2–0,5 USD.
- Leiterplattenmehrkosten −1 bis −4 USD.
- Ergebnis: etwa kostengleich, dafür ohne Beistellungs- und Via-in-Pad-Risiko.

**Zusatzkosten nach Produkteigenschaft** (nach AGENTS.md, Schätzung):

| Eigenschaft | Mehrkosten |
|---|---|
| Priorisierte Leistungsaddition (gegenüber einem reinen Lader) | ≈ 0 (im MAX enthalten) |
| Flexible Energieversorgung mit Akku: Q2-Block, NTC-B, UV/Latch | ≈ 2–5 USD |
| Vier Messstellen | ≈ 3–5 USD |
| Laden im OFF-Zustand (O2) | ≈ 0,4–0,8 USD |

---

## 7. Anforderungen mit unverhältnismäßigem Aufwand

Keine Anforderung wird hier gestrichen. Die Konsequenzen möglicher Änderungen sind nur aufgezeigt.

| Anforderung | Aufwandstreiber | Mögliche Änderung (Nutzerentscheidung) | Konsequenz |
|---|---|---|---|
| 3,3 V / 2 A Dauerstrom auch im Supplement-Betrieb an schwacher USB-Quelle | Akkustrom bis ≈ 2,5 A → Stecker, Kabel, PCM, F1, Q2 auf 3 A+ ausgelegt | Volllast nur bei USB ≥ 1,5 A oder mit Firmware-Lastmanagement auf ≤ 1,5 A Akkustrom | Bemessung auf den PCM-Auslösestrom bleibt trotzdem nötig; Einsparung gering (Steckerwahl) |
| USB-Suspend ohne Pack | MAX zieht aus CHGIN 2,7–4 mA > 2,5 mA [DB]; ohne Akku gibt es keine Versorgung im Suspend | „Suspend ohne Pack = geordnetes Abschalten und Neuanmeldung“ zulassen | Ohne Pack kein Remote-Wakeup und kein Erhalt des Zustands; mit Pack voll konform |
| Ladeobergrenze ≤ 45 °C (LiFePO4-typisch, Packdatenblatt offen) | Der MAX-H stoppt erst bei 53–66 °C | keine; ein Komparator ist die günstigste Lösung | ≈ 0,5 USD |
| Fehlsteckschutz beim Wechsel unter USB-Spannung | Präsenzerkennung über den Träger nötig, weil Q2 nicht schnell genug öffnet | Packwechsel nur im OFF-Zustand plus mechanisch codierter Stecker | Q6 und Komparator B entfallen; Restrisiko bei Fehlbedienung, begrenzt durch PCM und F1 |
| Laden an älteren DCP/A-Netzteilen ohne Firmware | ohne BC1.2 kann die Hardware „Netzteil“ nicht von „Host vor Konfiguration“ unterscheiden | Firmware-Heuristik im ON-Zustand; im OFF-Zustand nur Typ-C-Ladegeräte (E2) | Laden im OFF-Zustand nur mit USB-C-Ladegerät |
| 100-mA-Dauerbetrieb (Wunschziel) | – | – | mit CHGENB-Startzustand plausibel erreichbar: ESP32-USB plus Scan-MCU ≈ 45–70 mA aus 5 V [S]; messen |

---

## 8. Offene Nutzerentscheidungen

- **E1 – Controller:** MAX77787HEWX+ (4 Lagen, Via-in-Pad, Beistellung) oder MAX77757HEFG360+ (QFN, LCSC) bei gleicher Architektur. Grundlage ist ein Bestückungsangebot.
- **E2 – Laden im OFF-Zustand:**
  - **O1:** nein. Einfach, der Pack ist im OFF-Zustand immer getrennt.
  - **O2:** ja. Zusätzlich nötig sind ein CC-Komparator, der CHGENB auf LOW zieht, ein VBUS-Pfad zu Q2, der in RECOVERY gesperrt bleibt, und eine Versorgung der Pack-Domäne per Diodenverknüpfung aus SYS.
- **E3 – Steckverbinder und maximaler Akkustrom:** PH 4-polig mit je zwei Kontakten, XH, oder ein eigener Stecker; zugehöriger IFAST-Endwert.
- **E4 – Temperaturfenster:** laut Packdatenblatt; Arbeitswert 43 °C nominal.
- **E5 – Trägerpräsenz:** Präsenzerkennung (empfohlen) oder Wechsel nur im OFF-Zustand.
- **E6 – Ältere DCP-Netzteile:** Firmware-Heuristik akzeptiert?
- **E7 – Suspend ohne Pack:** Abschaltung und Neuanmeldung akzeptiert?
- **E8 – Ladetimer:** Teilladung an 500-mA-Hosts akzeptieren oder IFAST ≥ 2 A nach Packfreigabe.

---

## 9. Entwicklungsarbeit gegenüber physischen Nachweisen

### 9.1 Fehlende Entwicklungsarbeit (am Schreibtisch, ohne Messung)

1. Datenblätter prüfen: TPS3840DL26 (Pins, CT, Hysterese, Bestellbarkeit), SN74LVC1G74 (Verhalten beim Einschalten), TLV7032, INA219, Kandidaten für Q2 und die N-FETs, ESD-Bauteile, Steckverbinder.
2. Packdatenblatt EREMIT 32700 auswerten: PCM-Schwellen und -Zeiten, Ladefenster, Ri, Kabel.
3. KiCad: WLP-Symbol und -Footprint mit Fan-out-Studie, Blöcke B1–B8 übernehmen, ERC nach dem Entfernen der entfallenden Blöcke.
4. ESP32-GPIOs zuordnen: `CHG_ALLOW`, `USB_SUSPEND` (STBY), VBUS_DET, INOKB, CC1/CC2-ADC, I²C, CHIP_PU, GPIO0.
5. Firmware-Zustandsautomat für USB (Tabelle B1), Lastmanagement, Abschalten des D+-Pull-ups ohne VBUS.
6. Bestückungsangebot (E1) und vollständige Preisliste.

### 9.2 Physische Nachweise (EV-Kit oder Testaufbau; Lithiumfehlerfälle nur mit Laborquelle)

| Nr. | Nachweis | Grund |
|---|---|---|
| **M1** | Q_BAT bei CHGENB = 1 **mit und ohne** CHGIN; Supplement bei CHGENB = 0 | entscheidend für B1 |
| **M2** | Verhalten bei THM unter V_CHGR_EN: Läuft der Abwärtswandler weiter, ist Supplement möglich? | Hitzesperre |
| **M3** | CC beschaltet, DP/DN offen: Eingangsgrenze bei Rp Default/1,5/3 A, A-auf-C-Kabel, DCP, Powerbank | B1 |
| **M4** | Tatsächliche CHGIN-Aufnahme: Start vor der Konfiguration, konfiguriert, Suspend (STBY 0,2 mA ist nur ein Einzelwert) | USB-Konformität |
| **M5** | Einschaltstrom beim Einstecken (BYP 32 µF hinter Q_CHGIN) | USB-Inrush |
| **M6** | AICL bei VBUS 4,4 V und Kabelabfall | schwache Ports |
| **M7** | Lastsprung 0,25 → 2 A bei USB 100/500/1500 mA; USB-Abzug unter Last | Supplement |
| **M8** | Temperatur des TPS63802 bei 2 A, VIN 2,8 V und 3,6 V | 2-A-Dauerstrom |
| **M9** | Q2: Verpolung, nur mit strombegrenzter Laborquelle; Trägerwechsel unter USB; Einschaltstrom gegen PCM; Ausschaltzeit | B3 |
| **M10** | UV-Latch: Schwelle unter Last, kein Wiedereinschalten, OFF→ON, Freigabe über VBUS | B5 |
| **M11** | NTC: Komparatorschwelle mit Widerstandsemulation, NTC-A/B offen und kurzgeschlossen, Kälte-Stopp mit 9,09 kΩ | B4 |
| **M12** | Reset: schnelles Schalten ON→OFF→RECOVERY, LOW-Zeit von CHIP_PU, GPIO0-Strap | B6 |
| **M13** | Spannungsabfall und Erwärmung im Packpfad bei 2,5 A und 3,15 A | B3 |
| **M14** | Ladetimer an einer 500-mA-Quelle mit einem 6-Ah-Pack | E8 |
| **M15** | Ruheströme in ON (Leerlauf), OFF und nach einer UV-Abschaltung | B5 |

## 10. Grenzen dieses Berichts

- Ein Teil der genannten Hilfsbauteile wurde **nicht** am Datenblatt geprüft (Abschnitt 0); ihre Pinnummern und Grenzwerte sind vor der Übernahme zu verifizieren.
- Das Verhalten des MAX77787 bei CHGENB = 1 ohne CHGIN und bei THM-LOW ist im Datenblatt nicht eindeutig beschrieben. Deshalb sind M1 und M2 Voraussetzung für B1 und B4.
- Preise sind Momentaufnahmen oder Schätzungen. Es gibt kein Angebot, keine Simulation und keine Layoutbewertung über die Fan-out-Abschätzung hinaus.
