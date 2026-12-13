# quja' R6 – Unabhängiger technischer Review: M05-Akku-PowerPath-Entwurf

Stand: 13.12.2026 · Reviewer: Claude (unabhängig, nicht am Entwurf beteiligt)
Status: Reviewbefund. **Keine Sicherheits- oder Fertigungsfreigabe.** Alle Rechnungen
beruhen auf Datenblattwerten oder ausdrücklich genannten Annahmen, nicht auf Messungen.

## 0. Grundlage und Zugänglichkeit

**Repository:** `Cyberman-tM/quja_hardware`, Branch `main`, Commit
`ebe1231dd5ab76e1269a5198cd69fc57d60134db`. Das war beim Abruf auch der Stand von `main`.
Alle angeforderten Dateien wurden direkt an diesem Commit gelesen:

| Datei | Zugriff |
|---|---|
| `REQUIREMENTS.md` | ok |
| `M05-AKKU-POWERPATH-ENTWURF-R6.md` | ok |
| `m05-akku-powerpath-entwurf/NETLIST.md` | ok |
| `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md` | ok |
| `POWER-BUDGET-R6.md` | ok |
| zusätzlich: `…/M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch`, `…/M05-ERC.json`, `…/README.md`, `OPEN_ISSUES.md` (nur M05-Einträge) | ok |

**Originaldatenblätter:**

| Bauteil | Dokument | Herkunft |
|---|---|---|
| MAX77757 | Rev 2, 19-100986, 6/21 (dieselbe Revision wie im Entwurf zitiert) | LCSC-Spiegel des ADI-Dokuments (C25108177), weil analog.com automatisierte Abrufe abweist |
| TPS63802 | SLVSEU9D (Rev. D, 01/2021) | ti.com |
| TPS25947 | SLVSFC9C (05/2026) | ti.com |
| INA3221 | aktuelle TI-Fassung | ti.com |

**Nicht zugänglich (ausdrücklich gemeldet):** das Datenblatt des MAX4906 und die
MAX77757-EV-Kit-Unterlage (`MAX77757HEVKIT360-…pdf`). Beide werden von analog.com blockiert.
Aussagen zu U3 stützen sich deshalb nur auf den Abschnitt „D+/D− Multiplexing“ (S. 30,
Figure 12) und Figure 14 des MAX77757-Datenblatts. Die Pinbelegung des MAX4906 ist
**ungeprüft**; die Netzliste nennt allerdings auch keine Pinnummern für U3.

Seitenangaben „DS S. x“ beziehen sich auf das jeweils genannte Datenblatt.

---

## 1. Gesamturteil

1. **Pinbelegung:** Die Pinbelegungen von MAX77757 (24-FC2QFN) und TPS63802 (VSON-10) im
   Entwurf stimmen vollständig mit den Datenblättern überein. Auch die passive
   Referenzbeschaltung des MAX77757 ist korrekt übernommen (CHGIN 2,2 µF/16 V,
   BYP 10 + 22 µF/16 V, SYS 2 × 10 µF/10 V, BATT 10 µF/10 V, VDD/PVL je 2,2 µF/10 V,
   BST 0,1 µF/6,3 V, 0,47 µH). Die Induktivität des MAX77757 fehlt allerdings in der BOM.
2. **USB-Strompolitik (schwerster funktionaler Befund):** Die vorgesehene Strompolitik
   lässt sich mit dem TPS25947 nicht umsetzen, denn sein kleinster einstellbarer Grenzstrom
   liegt bei 0,5 A (0,425–0,575 A). Hinzu kommt ein grundsätzlicher Konflikt: Die autonome
   BC1.2-Erkennung des MAX77757 läuft bei jeder CHGIN-Validierung neu und verträgt sich
   über den MUX nicht mit Enumeration und Suspend.
3. **Kritische Sicherheitslücken:**
   - **Temperaturfenster:** Das NTC-Fenster der H-Variante lässt sich mit passiver
     Beschaltung nicht auf eine LiFePO₄-typische Obergrenze von 45 °C legen. Die
     HOT-Abschaltung liegt bei etwa 55–60 °C.
   - **Verpolung:** Im Akkupfad gibt es keinen Verpolungsschutz.
   - **Unterspannung:** Eine betriebliche Unterspannungsabschaltung mit Wiederanlaufsperre
     fehlt vollständig. Weder MAX77757 noch TPS63802 bringen eine passende Funktion mit.
   - **Akkustrom:** Der Akkustrompfad (JST-PH, PCM, IFAST-Referenzwert) ist für die
     auftretenden Ströme nicht ausgelegt.
4. **Konsistenz der Unterlagen:** Der KiCad-Schaltplan ist mit der Netzliste nicht
   konsistent (andere Referenzbezeichner, Platzhaltersymbole mit falscher Pinzahl, keine
   einzige Verbindung). Das Ergebnis „ERC 0 Verstöße“ ist deshalb ohne Aussagekraft.
5. **Vereinfachungspotenzial bei gleichwertiger Sicherheit:**
   - **USB-Pfad:** MUX und BC1.2-Pfad entfallen. Der TPS25947 wird durch einen
     strombegrenzenden Schalter mit kleinen Stromstufen ersetzt; dazu kommt eine
     CC-basierte Hardware-Freigabe.
   - **ENBST:** wird fest auf GND gelegt.
   - **Kalt-/Offen-/Kurzschlussfall des NTC:** Diese Fälle deckt das IC selbst ab, eine
     externe Fensterlogik dafür entfällt. Hinzu kommt nur ein Hot-Komparator am zweiten NTC.
   - **Lade-Latch:** entfällt.
   - **TPS63802-EN mit präziser Schwelle:** übernimmt Unterspannungsabschaltung,
     Anlaufsperre und OFF-Funktion zugleich.

---

## 2. Befundübersicht

Kategorien: **K** = kritischer Fehler, **F** = funktionaler Fehler, **A** = fehlende
Ausarbeitung, **N** = fehlender Nachweis, **V** = Verbesserungsvorschlag.

| ID | Kat. | Prüfpunkt | Kurzbefund |
|---|---|---|---|
| K1 | K | 4 | HOT-Schwelle der H-Variante ≈ 55–60 °C; ein 0…45-°C-Ladefenster ist mit einem NTC passiv nicht erreichbar |
| K2 | K | 5, 11 | Kein Verpolungsschutz im Akkupfad; JST-PH-Packs verschiedener Hersteller sind nicht einheitlich gepolt |
| K3 | K | 5 | Steckverbinder- und Strombudget: Supplement bis ≈ 2,5–3 A, IFAST-Referenz 3,15 A, Entlade-OCP erst bei 6 A gegenüber JST-PH 2 A |
| K4 | K | 8 | Keine betriebliche Unterspannungsabschaltung und keine Wiederanlaufsperre; der TPS63802 entlädt bis 1,25 V |
| F1 | F | 3 | TPS25947: kleinster Grenzstrom 0,425–0,575 A, damit sind 100 mA und 500 mA nicht durchsetzbar |
| F2 | F | 3 | BC1.2 über MUX kollidiert mit Enumeration und Suspend; DCD-Timeout führt zu 3 A; der MAX77757 hat keinen STBY-Pin |
| F3 | F | 3 | Suspend: der MAX77757 zieht 2,7–4 mA aus CHGIN; INOKB kann „gesteckt“ und „suspendiert“ nicht unterscheiden; ein VBUS-Detektor fehlt |
| F4 | F | 7, 9 | Anlauf-Verklemmung: SYS-Power-Up-Begrenzung (50 mA bis 2,0 V) gegen TPS63802-Start ab 1,7 V |
| F5 | F | 4 | Widerspruch in der Ladelogik: `CHG_KILL_L` im Reset aktiv, die MCU darf nicht freigeben, also lädt niemand |
| F6 | F | 4 | 6-h-Ladetimer (min. 4,8 h) reicht für einen 6-Ah-Pack bei begrenzter USB-Leistung nicht |
| F7 | F | 1, 7 | FB-Teiler `R_BOT = 100 kΩ` liegt auf der Datenblattgrenze (≤ 100 kΩ), mit Toleranz wird sie überschritten |
| F8 | F | 2 | KiCad: Referenzbezeichner und Symbole widersprechen der Netzliste, keine Netze |
| F9 | F | 1, 2 | THM-Beschreibung „NTC an PVL“ ist falsch; NTC-Rückleiter, Shuntpolaritäten und Verpolschutz fehlen in der Netzliste |
| F10 | F | 10 | Drei INA3221-Kanäle für vier geforderte Messgrößen; der 3V3-Shunt verschlechtert die Regelung |
| A1 | A | 3, 6 | USB-Zustandsautomat in Hardware fehlt (Default, konfiguriert, CC ≥ 1,5 A, Suspend); CHGIN-UVLO 4,8 V gegen VBUS-Abfall |
| A2 | A | 9 | ON–OFF–RECOVERY ohne Schaltung; TPS63802 ohne Ausgangsentladung; Reset und „nur USB“ undefiniert |
| A3 | A | 4 | Hot-Abschaltung, zweiter NTC und Entkopplung der MCU am THM-Pin (Grenzwert 2,2 V) fehlen |
| A4 | A | 10 | Shuntwerte, Polaritäten, Kelvinführung und Offset-Konzept des INA3221 fehlen |
| A5 | A | 1, 7 | Induktivität des MAX77757 nicht in der BOM; Sättigungsströme und wirksame Kapazitäten beider Wandler offen |
| A6 | A | 4 | „IFAST DNP“ ist undefiniert; ein konservativer Wert muss bestückt werden |
| A7 | A | 5, 11 | Keine platinenseitige Absicherung zwischen Pack und IC (unbekanntes Fremd-PCM) |
| A8 | A | 4 | Ladetimer per THM-Toggle oder CHGIN-Unterbrechung rücksetzbar; Rolle des Timers im Sicherheitskonzept ungeklärt |
| A9 | A | 3, 11 | ESD/TVS: ein „D1“ für VBUS, CC und Daten ist nicht ausreichend spezifiziert |
| N1 | N | 7 | TPS63802: 2 A plus Reserve erst ab VIN ≈ 2,6–2,8 V; IC-Verluste ≈ 0,6–1,0 W, thermisch grenzwertig |
| N2 | N | 5, 7 | Spannungsbudget im Akkupfad: ≈ 0,4–0,65 V Abfall bei 3 A |
| N3 | N | 6 | Supplement-Übergänge sind im Datenblatt nicht zeitlich spezifiziert; Lastsprung und USB-Abzug nur per Messung belegbar |
| N4 | N | 3, 7 | USB ohne Pack: 3,3 V/2 A brauchen ≈ 1,65 A aus 5 V, also nur mit 3-A-Typ-C-Quelle |
| N5 | N | 3, 6 | Zusammenspiel AICL des MAX77757 mit dem vorgeschalteten Strombegrenzer ist nicht belegt |
| V1 | V | 3, 12 | MUX und BC1.2 streichen; DP/DN des MAX77757 offen lassen |
| V2 | V | 3, 12 | TPS25947 durch einen Strombegrenzer mit aktiver Begrenzung und umschaltbaren Stufen ersetzen |
| V3 | V | 11, 12 | ENBST fest auf GND |
| V4 | V | 4, 12 | Externe NTC-Fensterlogik und Lade-Latch streichen, nur Hot-Komparator behalten |
| V5 | V | 8, 9 | TPS63802-EN mit präziser Schwelle für UV, Anlaufsperre und OFF nutzen, plus Latch |
| V6 | V | 10 | INA3221: CH1 USB, CH2 BAT, CH3 SYS; 3V3 abgeleitet oder per In-Loop-Shunt |
| V7 | V | 7 | 511 kΩ/91 kΩ nach TI; Induktivität mit niedrigem DCR (Klasse XFL4015) |

---

## 3. Befunde je Prüfpunkt

### Prüfpunkt 1 – Pinbelegungen und Referenzbeschaltungen

**Bestätigt korrekt:**
- **MAX77757** (DS S. 9–10, Pin-Tabelle): Alle 24 Pins im Entwurf, Abschnitt 4, stimmen.
  - 1 BST, 2 INOKB, 3 STAT, 4 CC2, 5 CC1, 6 DP, 7 DN, 8 ENBST
  - 9 GND, 10 VDD, 11 THM, 12 IFAST, 13/14 BATT, 15/16 SYS, 17 PVL
  - 18/19 PGND, 20/21 LX, 22 BYP, 23/24 CHGIN
  - Die Kondensatorwerte entsprechen DS S. 30, Table 4. `MAX77757HEFG360+` ist laut
    Ordering Information (DS S. 34) die LiFePO₄-Variante mit 3,60 V und HOT/COLD-Stopp.
- **TPS63802** (Table 7-1): 1 EN, 2 MODE, 3 AGND, 4 FB, 5 PG, 6 VOUT, 7 L2, 8 GND, 9 L1,
  10 VIN. Die Pinbelegung ist korrekt, ebenso die Pinfunktionen: EN und MODE dürfen nicht
  floaten, MODE = LOW bedeutet Power-Save, PG ist Open-Drain. VFB beträgt 500 mV.

**F7 – FB-Teiler auf der Datenblattgrenze (funktionaler Fehler, gering)**
- **Ursache:** Der Entwurf nutzt `R_TOP = 560 kΩ` und `R_BOT = 100 kΩ`. TI fordert dagegen
  wörtlich, dass R2 (FB nach GND) 100 kΩ „must not exceed“ (§10.2.2.5). Ein 1-%-Widerstand
  mit 100 kΩ Nennwert kann bis zu 101 kΩ haben.
- **Auswirkung:** Die Datenblattbedingung ist nicht garantiert eingehalten. Zusätzlich
  verursacht der FB-Biasstrom (max. 100 nA) bei R1‖R2 ≈ 85 kΩ einen Fehler von bis zu
  ≈ 56 mV am Ausgang.
- **Korrektur:** TI-Werte aus Table 10-5 verwenden: R1 = 511 kΩ, R2 = 91 kΩ. Daraus ergibt
  sich VOUT = 0,5 V × (1 + 511/91) = 3,308 V.

**F9 – Falsche beziehungsweise unvollständige THM-Beschreibung (funktionaler Fehler, Dokumentation)**
- **Ursache:** Die Netztabelle im Entwurf (Abschnitt 3, Zeile `THM`) nennt einen „externen
  10-kΩ-NTC an PVL“. Laut DS S. 10 gehört der NTC aber von THM nach GND und der
  Biaswiderstand (= R25 des NTC) von THM nach PVL. Die Netzliste (Zeile 44) ist hier
  richtig, verbindet aber nur `J3.NTC` mit THM; der NTC-Rückleiter (J3 Pin 2 nach GND)
  fehlt.
- **Auswirkung:** Wer die Netztabelle wörtlich überträgt, beschaltet den NTC invertiert.
  Hohe Temperatur würde dann als kalt gelesen.
- **Korrektur:** Die Netztabelle auf „NTC THM nach GND, R_BIAS PVL nach THM“ korrigieren
  und `J3.2 → GND` in die Netzliste aufnehmen, als eigene, ruhige Masserückführung zum
  GND-Pin 9 und nicht über PGND.

**A5 – Induktivitäten und wirksame Kapazitäten (fehlende Ausarbeitung)**
- **Ursache:** `L_U2` (0,47 µH am MAX77757) steht zwar in der Netzliste, fehlt aber in der
  Teil-BOM. Dort steht nur L1 für U4.
- **Anforderungen MAX77757:** Zulässig sind 0,47–1 µH (DS S. 32). Die empfohlenen Teile
  haben einen I_SAT von 5,5–6,6 A. Die Buck-Strombegrenzung liegt bei 5,16–6,84 A
  (DS S. 4), daher sollte I_SAT ≥ 6 A sein.
- **Anforderungen TPS63802:** Die wirksame Induktivität muss 0,37–0,57 µH betragen (§8.3).
  Die Peak-Strombegrenzung liegt im Boost bei bis zu 5,75 A (§8.5); die empfohlenen Teile
  haben I_SAT 5,4–5,5 A (Table 10-2). Die wirksame Kapazität muss am Eingang ≥ 4 µF und
  am Ausgang ≥ 7 µF betragen (§8.3, VO > 2,3 V). Nominal empfiehlt TI 10 µF am Eingang
  und 22 µF am Ausgang.
- **Korrektur:** Beide Induktivitäten mit I_SAT ≥ 6 A spezifizieren. Für U4 eine Bauform
  mit niedrigem DCR wählen, etwa die Klasse XFL4015-471 (7,6 mΩ) statt DFE201612E
  (26 mΩ); siehe N1. Am 3V3-Ausgang wegen der Funk- und SD-Lastsprünge mindestens
  2 × 22 µF/6,3 V X5R oder 1 × 47 µF vorsehen. „Gemäß TI-Referenz“ im Entwurf durch
  konkrete Werte ersetzen.

### Prüfpunkt 2 – Konsistenz Entwurfsbericht ↔ Netzliste ↔ KiCad

**F8 – KiCad-Schaltplan widerspricht der Netzliste; ERC ohne Aussagekraft (funktionaler Fehler und fehlender Nachweis)**

| Objekt | NETLIST.md / Entwurf | KiCad `.kicad_sch` |
|---|---|---|
| U1 | TPS25947 | MAX77757 (als `Conn_01x08`, 8 statt 24 Pins) |
| U2 | MAX77757 | TPS63802 (als `Conn_01x06`, 6 statt 10 Pins) |
| U3 | MAX4906 | INA3221 (als `Conn_01x08`, 8 statt 16 Pins) |
| U4 | TPS63802 | „Hardware THM/NTC inhibit + latch TBD“ |
| U5 | INA3221 | fehlt |
| J3 | NTC-Stecker | „M01/M14 control interface TBD“ |
| TPS25947, MAX4906, Shunts, L, C, R, NTC | vorhanden | fehlen |
| Verbindungen | ~40 Netze | **0** Drähte, **0** Labels, alle Pins `no_connect` |

- **Ursache:** Das Blatt besteht nur aus Platzhaltern. Die Projektdatei `.kicad_pro` ist
  3 Byte groß, also faktisch leer. Ein ERC über unverbundene, durchgehend als `no_connect`
  markierte Pins kann keinen Fehler finden.
- **Auswirkung:** Die Angabe „ERC 0 Verstöße“ (Entwurf, Abschnitt „KiCad- und ERC-Ergebnis“)
  belegt nichts über die Beschaltung. Die vertauschten Referenzbezeichner erzeugen
  Verwechslungsgefahr, sobald jemand auf Basis der KiCad-Datei weiterarbeitet.
- **Korrektur:** Die Referenzbezeichner im KiCad an die Netzliste angleichen, also
  `NETLIST.md` als Master. Echte Symbole mit vollständiger Pinzahl verwenden (Herstellersymbol
  oder selbst erstelltes Symbol mit allen Pins) und die Netze der Netzliste als Labels
  eintragen. Das ERC-Ergebnis erst danach als Nachweis führen. Bis dahin sollte im Entwurf
  stehen: „ERC ohne Aussagekraft (Platzhalter)“.

**Weitere Inkonsistenzen:**
- **Shuntpolaritäten (F9):** Der Entwurf, Abschnitt 4 (INA3221), sagt „Die
  Shuntpolaritäten sind im Netzlistenfile festgelegt“. Die Netzliste enthält aber nur
  `IN2+/IN2− → BAT_BIDIR_SENSE+/−` ohne Angabe, welche Seite Pack und welche IC ist.
  Dasselbe gilt für CH1: die Lage vor oder nach U1 ist offen.
- **Verpolschutz:** Das Schaltbild im Entwurf (Abschnitt 2) zeigt
  `J_PACK(+) ── Verpol-/Packschutz ── BAT_SENSE ── BATT`. In der Netzliste steht dagegen
  `U2.BATT -- C_BATT -- BAT_SENSE -- J2.PACK+`, ohne jedes Schutzelement (siehe K2).
- **Shunt-Lage:** Das Schaltbild im Entwurf zeigt einen `SYS_SENSE` zwischen SYS und U4.
  Netzliste und Kanalzuordnung kennen keinen SYS-Shunt, dort ist CH3 = 3V3-Last
  (siehe F10).
- **Veralteter Arbeitswert:** `POWER-BUDGET-R6.md`, Zeile 25, nennt noch den TPS63070 als
  M05-Arbeitswert mit mindestens 1,5 A. Das widerspricht dem Entwurf (TPS63802) und der
  Anforderung 2 A. Die Stelle sollte als historisch markiert werden.
- **STBY-Pin:** Die Machbarkeitsstudie, Tabelle Abschnitt 2, Zeile „Suspend“, verweist
  beim MAX77757 auf eine „STBY-/Systemlogik gemäß Datenblatt“. **Der MAX77757 hat keinen
  STBY-Pin** (DS S. 9). Suspend kann nur über den vorgeschalteten Schalter erfolgen
  (siehe F3).

### Prüfpunkt 3 – USB-Strombegrenzung, CC/BC1.2, Datenumschaltung, Enumeration, Suspend

**F1 – TPS25947 kann die USB-Stromstufen nicht durchsetzen (funktionaler Fehler)**
- **Ursache:** Der Grenzstrom ist laut Datenblatt nur in einem Bereich von 0,5 bis 6 A
  einstellbar (Features). R_ILM muss zwischen 549 Ω und 6650 Ω liegen (Recommended
  Operating Conditions). Bei R_ILM = 6,65 kΩ liegt I_LIM bei 0,425 / 0,500 / 0,575 A
  (Electrical Characteristics).
  - Ein offener ILM-Pin setzt den Grenzstrom auf einen nicht spezifizierten Wert „nahe
    null“.
  - Ein ILM-Kurzschluss nach GND wird als Fehler erkannt.
- **Auswirkung:**
  - Weder die Stufe ≤ 100 mA (nicht konfiguriert) noch die Stufe ≤ 500 mA (konfiguriert,
    hier max. 575 mA) ist erreichbar.
  - `USB_ILIM_DEFAULT` bleibt „konservativ niedrig“ nur auf dem Papier.
  - Das Ziel „USB-konformer Start“ aus `REQUIREMENTS.md` ist damit nicht erfüllbar.
- **Korrektur:** siehe V2.

**F2 – BC1.2-Erkennung über MUX kollidiert mit Enumeration und Suspend (funktionaler Fehler)**
- **Ursache:** Der MAX77757 führt CC- und BC1.2-Erkennung bei jedem Einstecken durch, das
  heißt bei jeder CHGIN-Validierung (DS S. 1, 10, 27). Damit die Erkennung funktioniert,
  muss D+/D− über einen Umschalter zum MAX77757 gehen, und erst nach INOKB darf auf die MCU
  umgeschaltet werden (DS S. 30, Figure 12).
  - Bei unbekanntem Ladertyp **oder Data-Contact-Detect-Timeout** stellt der MAX77757
    seinen Eingangsstrom auf **3 A** (DS S. 15 „Input Current Limit“, S. 27).
  - Vor der Erkennung gilt eine Default-Begrenzung von 500 mA (Table 1).
- **Auswirkung:**
  - **Vor der Enumeration:** Damit die Erkennung vor der Enumeration laufen kann, muss
    CHGIN anliegen. Dann zieht das System aber bis zu 500 mA vor der Konfiguration.
  - **Nach Suspend/Resume:** Jede Unterbrechung von CHGIN (Suspend über U1, AICL-Abschaltung
    bei 50 mA, siehe N5) startet die Erkennung neu. Wird der MUX dazu auf den MAX77757
    geschaltet, sieht der Host einen Disconnect und es folgt eine Re-Enumeration. Bleibt
    der MUX beim ESP32, endet die Erkennung im DCD-Timeout (0,7–0,9 s, DS S. 7) und damit
    bei **3 A**.
  - **Insgesamt:** Die BC1.2-Erkennung ist in einem Datengerät keine tragfähige Basis für
    die Stromfreigabe. Der eigene 500-mA-Wert des MAX77757 für SDP (423–500 mA, DS S. 4)
    nützt nur, wenn die Erkennung ungestört läuft.
- **Korrektur:** V1 und V2. Die Stromfreigabe hängt dann allein am externen Begrenzer und
  an der CC-Ankündigung; der MAX77757 begrenzt nur noch sekundär.

**F3 – Suspend und VBUS-Erkennung (funktionaler Fehler)**
- **Ursache:**
  - Der MAX77757 nimmt aus CHGIN 2,7–4 mA auf, auch ohne zu schalten und mit vollem Akku
    (DS S. 4, I_IN). Dazu kommen 0,11 mA über R_INSD = 44 kΩ.
  - USB-Suspend erlaubt höchstens 2,5 mA, also muss U1 im Suspend **vollständig
    abschalten**.
  - Damit fällt INOKB, und `M01_USB_DET` (Netzliste Zeile 32, abgeleitet von INOKB) kann
    nicht mehr zwischen „gesteckt, Suspend“ und „abgezogen“ unterscheiden. Ein Abgriff von
    VBUS vor U1 fehlt.
- **Auswirkung:**
  - Die Firmware kann einen USB-Abzug im Suspend nicht erkennen.
  - Ein Gerät mit eigener Versorgung darf seinen D+-Pull-up nicht treiben, wenn VBUS fehlt
    (USB 2.0, Back-Drive-Verbot). Ob der ESP32-S3 den Pull-up nach dem Reset sofort setzt
    (USB-Serial-JTAG), ist **zu prüfen**. Ohne VBUS-Signal kann die Firmware das nicht
    regeln.
- **Korrektur:**
  - `VBUS_DET`: hochohmiger Teiler von `USB_VBUS_RAW` (vor U1) zu einem ESP32-Eingang.
    Pegel so wählen, dass bei VBUS 4,4–5,5 V die Schwelle VIH ≥ 0,75 × 3,3 V sicher
    erreicht wird, ohne 3,6 V zu überschreiten. Die Rückspeisung bei abgeschalteter 3V3 über
    den Teiler begrenzen (≥ 100 kΩ oder Transistorstufe).
  - Suspend implementieren als „U1 aus“; der Akku versorgt dann das System.

**A1 – USB-Zustandsautomat in Hardware (fehlende Ausarbeitung)**
- **Vorschlag**, umsetzbar mit V2:

  | Zustand | Bedingung | Stromgrenze an VBUS |
  |---|---|---|
  | Default (Reset, ohne Firmware, OFF) | Hardware-Grundzustand | ≤ 100 mA (Nennwert mit Toleranz < 100 mA; Mindestwert > 60 mA, siehe N5) |
  | Konfiguriert | MCU-Ausgang mit Pull-down, nach `SET_CONFIGURATION` mit bMaxPower = 500 mA | ≤ 500 mA |
  | Typ-C-Ankündigung ≥ 1,5 A | **Hardware-Komparator** an CC1/CC2: vRd > ≈ 0,66 V bedeutet Rp 1,5 A oder 3 A (vgl. MAX77757-Schwellen V_UFP_RD0.5 = 0,61–0,70 V und V_UFP_RD1.5 = 1,16–1,31 V, DS S. 8) | 1,5 A oder 3 A; laut Typ-C-Spezifikation ohne Enumeration zulässig |
  | Suspend | MCU | Aus (≤ 2,5 mA gesamt) |

  - Der CC-Komparator wird aus VBUS oder SYS versorgt. Er gilt auch im OFF-Zustand, damit
    an Typ-C-Ladegeräten ohne Firmware geladen wird.
  - Legacy-Ladegeräte (DCP über A-auf-C-Kabel, Rp Default) erhalten dann nur ≤ 100 mA.
    Diese Einschränkung sollte bewusst akzeptiert und dokumentiert werden.
- **CHGIN-Einschaltschwelle:** Der MAX77757 validiert CHGIN erst oberhalb von 4,6–4,8 V
  steigend (V_CHGIN_UVLO, DS S. 3) und regelt per AICL auf 4,4–4,6 V (DS S. 4). An
  Host-Ports darf VBUS am Gerät nach Kabelabfall auf etwa 4,4–4,75 V sinken. Jeder
  Serienwiderstand vor CHGIN (Begrenzer, Shunt, Ferrit) verschärft das: An schwachen Ports
  startet der Lader möglicherweise nie. Den Widerstand vor CHGIN minimieren (Shunt
  ≤ 20 mΩ) und das Verhalten bei VBUS = 4,4 V im Prüfplan aufnehmen.

**A9 – ESD/TVS (fehlende Ausarbeitung)**
- **Ursache:** Ein einziges „D1“ für VBUS, CC und D+/D− ist nicht spezifizierbar. Die
  Datenleitungen brauchen eine niedrige Kapazität, CC braucht eine Arbeitsspannung von
  mindestens 5,5 V, VBUS eine Leistungs-TVS.
- **Grenzwerte:** CC und DP/DN dürfen am MAX77757 höchstens 6,0 V sehen (DS S. 3).
- **Korrektur:** Getrennte Bauteile vorsehen: Daten-ESD (z. B. 2-Kanal, < 1 pF), CC-ESD
  (≥ 5,5 V Arbeitsspannung), VBUS-TVS. Die Klemmspannung der VBUS-TVS muss unter den
  Grenzwerten des neuen Begrenzers liegen.

### Prüfpunkt 4 – Autonome Ladefunktion, NTC, Fehlerzustände, fehlende Firmware

**K1 – Temperaturfenster der H-Variante für LiFePO₄ zu weit; passiv nicht korrigierbar (kritischer Fehler, Konzept)**
- **Ursache:** Die THM-Schwellen sind fest auf PVL bezogen (DS S. 6): COLD 72,5–75,5 %,
  HOT 21,5–24,5 %, mit 1 % Hysterese. Daraus ergibt sich mit R_BIAS = R25 = 10 kΩ:

  | NTC | COLD-Stopp | HOT-Stopp |
  |---|---|---|
  | β = 3435 (EV-Kit-NTC, DS S. 24) | −1,5 … +1,9 °C | **57 … 63 °C** |
  | β = 3950 | +1,7 … +4,7 °C | **53 … 57 °C** |

  - Für ein Fenster von 0…45 °C müsste R_NTC(0 °C)/R_NTC(45 °C) = (0,74/0,26)/(0,23/0,77)
    ≈ **9,5** sein.
  - Ein 10-kΩ-NTC liefert aber nur 5,9 (β 3435) beziehungsweise 7,7 (β 3950).
  - Serien- oder Parallelwiderstände verkleinern dieses Verhältnis weiter. Verschiebt man
    das Fenster über R_BIAS so, dass HOT bei 45 °C liegt, rutscht COLD auf −4 °C (β 3950)
    beziehungsweise −10 °C (β 3435). Laden unter 0 °C ist für LiFePO₄ unzulässig
    (Lithium-Plating).
- **Auswirkung:** Der Entwurf geht davon aus, dass „NTC-Bias und Fenstergrenzen“ rechnerisch
  passend gewählt werden können (Abschnitt 5, Punkt 2). Das ist nicht möglich. Liegt die
  vom Packhersteller zugelassene Ladeobergrenze bei 45 °C (typisch für LiFePO₄; das
  EREMIT-Datenblatt ist zu bestätigen), lädt die Schaltung bis 53–63 °C.
- **Korrektur:** siehe A3. COLD-Stopp, offener NTC und kurzgeschlossener NTC werden
  dagegen bereits vom IC fail-safe abgedeckt:
  - **Offen:** THM ≈ PVL, also 100 % > COLD, also Ladestopp.
  - **Kurzschluss:** THM ≈ 0 %, also unter V_CHGR_EN (4,5–7,5 %), also Lader aus.
  - **Kalt:** bei R_BIAS = R25 etwa 0–5 °C.

**A3 – Hot-Abschaltung, zweiter NTC und THM-Entkopplung (fehlende Ausarbeitung)**
- **Vorschlag:**
  - Ein **zweiter NTC** sitzt im Träger. `REQUIREMENTS.md` sieht ohnehin „zwei bedrahtete
    10-kΩ-NTCs“ vor.
  - Daran hängt ein Nanopower-Komparator mit Referenz und Hysterese. Er wird aus SYS
    versorgt; PVL und VDD sind laut DS S. 9–10 nicht für externe Lasten vorgesehen.
  - Über einen N-MOSFET (Open-Drain) zieht er THM bei mindestens 45 °C (Packvorgabe) unter
    V_CHGR_EN. Damit sind zwei unabhängige Sensoren und Pfade vorhanden.
- **Nicht am THM-Knoten selbst messen:** Ein Komparator, der THM selbst überwacht und THM
  bei „heiß“ nach unten zieht, sieht danach 0 V, also „heiß“, und verriegelt sich selbst.
- **MCU-Sperre über eigenen FET:** Auch die MCU-Sperre muss über einen separaten FET mit
  Gate-Pull-down laufen. THM verträgt höchstens 2,2 V (DS S. 3). Ein direkt angeschlossener
  ESP32-GPIO würde den THM-Knoten bei abgeschalteter 3V3 über seine ESD-Dioden belasten
  und die Temperaturmessung verfälschen.
- **Filter:** Am THM-Knoten wegen der Kabelführung zum Träger einen Filterkondensator
  (z. B. 100 nF) vorsehen.

**F5 – Widerspruch in der Ladefreigabelogik (funktionaler Fehler)**
- **Ursache:** Mehrere Stellen der Unterlagen schließen sich gegenseitig aus:
  - Die Netzliste (Default states) setzt `CHG_KILL_L` „asserted for … reset-safe state“.
  - Der Entwurf (Abschnitt 5) fordert, dass ein fehlender MCU-Pin keine Ladefreigabe
    erzeugt.
  - `NETLIST.md` verlangt außerdem: „MCU allein darf nicht freigeben“.
  - Ist die Sperre im Reset aktiv und darf die MCU nicht freigeben, gibt es keinen Zustand,
    in dem geladen wird. Ohne MCU, also im OFF-Zustand, wird nie geladen.
- **Auswirkung:** Entweder lädt das Gerät nie, oder die Logik wird später informell
  aufgeweicht.
- **Korrektur:** Das Sicherheitsprinzip so formulieren:
  - Laden ist erlaubt, **wenn alle Hardwarebedingungen erfüllt sind**, unabhängig vom
    MCU-Zustand. Hardwarebedingungen sind das NTC-Fenster des ICs plus der
    Hot-Komparator (A3) und gegebenenfalls Pack-Präsenz.
  - Die MCU kann **nur zusätzlich sperren** (Open-Drain gegen GND); ein fehlender oder
    hochohmiger MCU-Pin bedeutet „keine zusätzliche Sperre“.
  - Damit hängt keine Sicherheitsfunktion an der Firmware, und autonomes Laden im
    OFF-Zustand funktioniert.

**F6 – Ladetimer gegen Packkapazität und USB-Leistung (funktionaler Fehler)**
- **Ursache:** t_FC (CC plus CV) beträgt 6 h mit ±20 % Genauigkeit, also mindestens 4,8 h
  (DS S. 6). Danach folgt ein Timer-Fault, der nur durch Abziehen und erneutes Anlegen von
  CHGIN verlassen wird (DS S. 22).
  - Ein 6-Ah-Pack bei 1 A Ladestrom braucht allein etwa 6 h.
  - An einem 500-mA-Host mit Systemlast bleiben realistisch 0,2–0,4 A Ladestrom. Die
    Systemlast hat Vorrang (DS S. 20–21).
- **Auswirkung:** Am PC oder mit gedrosseltem USB endet die Ladung regelmäßig im Timer-Fault
  vor der Vollladung. STAT wird hochohmig, der Nutzer muss neu stecken.
- **Korrektur:** In der Systemauslegung die erwartete Ladedauer gegen 4,8 h nachweisen. Wo
  das nicht reicht, bewusst entscheiden und dokumentieren: entweder ein definiertes
  Re-Arming über CHGIN-Unterbrechung (U1 kurz aus) mit **hardwareseitig begrenzter**
  Wiederholungszahl, oder Teilladung akzeptieren (siehe A8).

**A8 – Ladetimer ist rücksetzbar (fehlende Ausarbeitung, Sicherheitskonzept)**
- **Ursache:** Laut Zustandsdiagramm (DS S. 17/19) und Text (DS S. 19–20) gilt:
  - THM unter V_CHGR_EN führt in den Buck-Zustand, der Timer pausiert. Ein suspendierter
    Timer führt in INIT, wo der Timer auf 0 gesetzt wird.
  - Aus „any state“, also auch aus Timer-Fault, führt der Weg über THM-Low in den
    Buck-Zustand.
  - Ein THM-Toggle durch die MCU oder jede CHGIN-Unterbrechung, etwa durch USB-Suspend
    oder Resume, setzt den Timer also zurück. Die Machbarkeitsstudie (Abschnitt 4,
    „Sicherheitstimer“) fordert dagegen, dass zyklisches Firmware-Rücksetzen nicht als
    Umgehung dienen darf.
- **Bewertung:** Für LiFePO₄ mit CV bei 3,60 V (−0,9/+0,3 %) bleiben unabhängige
  Schutzebenen: CV-Begrenzung im IC, NTC-HOT plus Hot-Komparator, Überladeschutz im
  Pack-PCM. Der Timer ist die dritte oder vierte Ebene.
- **Korrektur:** Im Sicherheitskonzept festhalten, dass der Timer **nicht als unabhängige
  Sicherheitsfunktion** zählt, und die anderen Ebenen als tragend nachweisen. Eine eigene
  Hardware-Ladezeitüberwachung wäre unverhältnismäßig.

**A6 – IFAST „DNP bis Packstrom festgelegt“ (fehlende Ausarbeitung)**
- **Ursache:** Ein offener IFAST-Pin ist im Datenblatt nicht spezifiziert. Table 3
  (DS S. 29) beginnt bei 2,4 kΩ für 500 mA.
- **Korrektur:** Nie unbestückt lassen. Als Arbeitswert bis zur Packfreigabe 6,65 kΩ
  (1,0 A, Top-off 50 mA) oder 2,4 kΩ (0,5 A) bestücken. Den Referenzwert 24,9 kΩ (3,15 A)
  nur nach Pack-, PCM- und Steckernachweis einsetzen (siehe K3).

**Positiv bestätigt:** Ohne Firmware lädt der MAX77757 vollständig autonom (DS S. 1:
„No Firmware or Communication Required“). Das IC deckt außerdem ab:
- Thermische Rückregelung ab 130 °C Sperrschichttemperatur
- Precharge mit 55 mA bis 0 V; damit lässt sich ein Pack mit ausgelöstem PCM wieder öffnen
  (DS S. 20)
- Reverse-Leakage-Schutz zum Eingang
- Abschaltung bei 13,7 V (OVLO) und Spannungsfestigkeit bis 16 V

Eine Fehlbestückung mit einem Li-Ion-Pack ist beim **Laden** mit der 3,60-V-Variante
unkritisch, weil der Pack nur unterladen wird. Der Aufwand für die Chemie-Codierung kann
sich deshalb auf die Entladeseite und die Mechanik konzentrieren.

### Prüfpunkt 5 – Akkustrombegrenzung, PCM, Steckverbinder, Quellenverlust

**K2 – Kein Verpolungsschutz im Akkupfad (kritischer Fehler)**
- **Ursache:** Die Netzliste verbindet `J2.PACK+` direkt mit BATT. Die Polarität von
  JST-PH-Packs ist zwischen Anbietern nicht einheitlich; vertauschte Belegungen sind bei
  Handelspacks verbreitet. Die Anforderung verlangt aber herstellerunabhängigen Ersatz und
  einen Verpolungsschutz, der nicht von Firmware abhängt.
- **Auswirkung:** BATT verträgt höchstens −0,3 V (DS S. 3). Ein verpolter Pack treibt über
  die Body-Dioden des ICs einen Kurzschlussstrom, der nur durch das PCM begrenzt wird.
  Folgen sind Zerstörung des ICs und Erwärmungs- beziehungsweise Brandgefahr am Stecker.
- **Korrektur:** P-MOSFET im Pluspfad, Drain zum Pack und Source zu BATT, Gate über
  Widerstand an GND, mit Gate-Schutz. Der Kanal leitet in beide Richtungen, Laden bleibt
  also möglich. Bei Verpolung sperrt er.
  - Anforderung: R_DS(on) ≤ 15–20 mΩ, spezifiziert bei V_GS = −2,5 V; Strom ≥ 4 A.
  - Alternativ ein mechanisch eindeutig codierter Packstecker, der nicht JST-PH ist. Bei
    Fremdpacks ist der FET die robustere Lösung.

**K3 – Steckverbinder- und Strombudget im Akkupfad (kritischer Fehler; von den Autoren als Blocker geführt, hier quantifiziert)**
- **Akkuströme im Supplement:** Bei 6,6 W Last (3,3 V/2 A), η = 0,88 und einer USB-Stufe
  von 500 mA liefert USB nach dem Lader etwa 2,1 W.
  - Es fehlen etwa 5,4 W am Eingang des TPS63802. Bei 3,0 V Pack sind das **≈ 1,8 A**.
  - Mit der 100-mA-Stufe sind es **≈ 2,3 A**.
  - Im reinen Akkubetrieb bei 2,8 V Pack und 2 A Last sind es **≈ 2,7 A**.
- **Schutzschwellen:**
  - Der MAX77757 begrenzt die Entladung erst bei **6 A** (Mindestwert, 6 ms Entprellung,
    0,15 s Retry; DS S. 6 und S. 23).
  - Unterhalb davon schützt nur das unbekannte Pack-PCM (typische Auslösung 4–10 A).
  - IFAST 24,9 kΩ ergibt 3,15 A Ladestrom.
  - JST-PH ist mit 2 A spezifiziert.
- **Auswirkung:** Stecker und Kabel werden im Normalbetrieb über ihrer Nennbelastung
  betrieben. Im Fehlerfall fließt bis zur PCM-Auslösung ein Vielfaches davon.
- **Korrektur:**
  - **Bemessungsregel:** Steckverbinder und Kabel müssen mindestens den
    PCM-Auslösestrom des zugelassenen Packs für dessen Auslösezeit tragen, nicht nur den
    Betriebsstrom.
  - **Steckverbinder:** mit mindestens 3 A Dauer- und ausreichend Kurzzeitstrom; Kabel
    AWG22 oder stärker.
  - **Ladestrom:** IFAST ≤ Steckernennstrom.
  - **Lastmanagement:** Ein Lastmanagement, das die Volllast nur bei ausreichender
    USB-Stufe zulässt, ist zulässig, aber reine Firmware. Es ersetzt die Bemessung nicht.

**A7 – Platinenseitige Absicherung (fehlende Ausarbeitung)**
- **Ursache:** Der Bereich zwischen J2 und dem MAX77757 umfasst Steckerpins, C_BATT, Shunt
  und den neuen P-FET. Er ist nur durch das PCM eines Fremdpacks geschützt.
- **Korrektur:** Eine SMD-Sicherung direkt an J2 vorsehen, z. B. 5 A träge. Sie gilt
  unabhängig vom Pack. Ihr Widerstand gehört ins Spannungsbudget N2.

**N2 – Spannungsbudget im Akkupfad (fehlender Nachweis)**
- **Abschätzung bei 3 A** (Annahmen, zu messen):

  | Element | Widerstand |
  |---|---|
  | Pack-Ri | 20–40 mΩ |
  | PCM | 10–30 mΩ |
  | Kabel 2 × 100 mm | ≈ 15–17 mΩ |
  | Kontakte | 2 × 5–15 mΩ |
  | P-FET | 15–20 mΩ |
  | Shunt | 10–20 mΩ |
  | Sicherung | 5–15 mΩ |
  | Q_BAT | 13–20 mΩ (DS S. 4 / S. 14) |
  | **Summe** | **≈ 100–200 mΩ** |

  - Im Supplement kommt V_BSREG ≈ 70 mV hinzu (DS S. 5).
  - Ergebnis: **≈ 0,4–0,65 V Abfall**. Bei 3,0 V Ruhespannung liegt SYS dann bei nur
    2,35–2,6 V, also im Grenzbereich des TPS63802 (N1) und der UV-Schwelle (K4).
- **Korrektur:** Das Budget als Tabelle führen. Shunt ≤ 10 mΩ (INA3221 bei 6 A:
  60 mV ≪ 163,84 mV) und FET ≤ 15 mΩ wählen.

**Verhalten bei Quellenverlust:**
- **USB-Abzug:** Q_BAT übernimmt im Supplement- oder Reverse-Regelbetrieb (DS S. 14).
  Zeitverhalten siehe N3.
- **Akku-Abzug unter Last bei schwacher USB-Stufe:** SYS bricht ein, weil der Lader
  höchstens die USB-Stufe liefert. Das ist zu erwarten; es betrifft das Thema
  Versorgungsausfallwarnung und SD-Schreibschutz.
- **Akku-Hot-Plug:** Unter 2,0 V SYS begrenzt der MAX77757 auf 35–80 mA (DS S. 6, S. 22),
  mit kurzer Stromspitze vor dem Ansprechen. Zur Wechselwirkung mit dem TPS63802 siehe F4.

### Prüfpunkt 6 – Supplement Mode und dynamische Lastwechsel

- **Echte Leistungsaddition bestätigt:** Laut Datenblatt verteilt der Smart Power Selector
  die Leistung zwischen USB und Akku; übersteigt die Last die Eingangsgrenze, liefert der
  Akku zusätzlich (DS S. 11, S. 14: „supplement mode provides additional current from the
  battery … up to B2SOVRC“). Die Systemlast hat dabei Vorrang vor dem Ladestrom. Damit ist
  die Produkteigenschaft aus `REQUIREMENTS.md` (echter Supplement Mode, keine reine
  Umschaltung) **grundsätzlich erfüllt**.

**N3 – Übergänge zeitlich nicht spezifiziert (fehlender Nachweis)**
- **Ursache:** Im DONE-Zustand regelt SYS auf V_BATTREG = 3,6 V und Q_BAT ist aus
  (DS S. 14). Bei einem Lastsprung über die Eingangsgrenze fällt SYS auf
  V_BATT − V_BSREG, und Q_BAT muss erst einschalten. Das Datenblatt nennt dafür keine
  Reaktionszeit.
- **Größenordnung:** Mit 2 × 10 µF SYS plus etwa 10 µF am TPS63802-Eingang fällt SYS bei
  einem Lastsprung von 1,5 A mit ≈ 50 mV/µs. Eine Reaktionszeit von 10 µs würde
  ≈ 0,5 V Einbruch bedeuten.
- **Auswirkung:** Für den TPS63802 selbst unkritisch (UVLO fallend 1,2–1,29 V). Kritisch
  wird es aber mit einer UV-Abschaltung über EN (V5), die bei niedrigem Akkustand
  fälschlich auslösen kann.
- **Korrektur:**
  - Zusätzliche SYS-Pufferkapazität vorsehen (≥ 47–100 µF, wirksam).
  - Ein RC-Filter am EN-Teiler vorsehen (Zeitkonstante ≈ 0,5–1 ms).
  - **Messung:** Lastsprung 0,25 → 2 A bei USB 100 mA, 500 mA und 1,5 A, jeweils im
    Lade-, DONE- und Buck-Zustand; USB-Abzug unter 2 A Last. Gemessen werden SYS, 3V3,
    PG und I_BAT.

**N5 – AICL im Zusammenspiel mit dem vorgeschalteten Begrenzer (fehlender Nachweis)**
- **Erwartetes Verhalten:** Ist der externe Begrenzer kleiner eingestellt als die interne
  Grenze des MAX77757, fällt CHGIN, bis die AICL bei 4,4–4,6 V den Eingangsstrom anpasst
  (DS S. 15). Das ist grundsätzlich stabil, **sofern der Begrenzer aktiv begrenzt**. Ein
  Circuit-Breaker-Typ, etwa TPS259474x, schaltet ab, und es entsteht ein Zyklus aus
  Abschalten, Wiederanlauf und erneuter Erkennung.
- **Randbedingung:** Fällt die AICL auf 50 mA (I_CHGIN_REG_OFF) bei zu niedriger Spannung,
  schaltet der MAX77757 den Eingang ab und validiert neu (DS S. 14–15). Die Untergrenze der
  Default-Stufe muss deshalb sicher über etwa 60–70 mA liegen.
- **Nachzuweisen:** Stabilität, kein Takten und Verhalten bei VBUS 4,4 V.

### Prüfpunkt 7 – Dimensionierung des TPS63802

**N1 – Worst-Case-Ausgangsleistung, Transienten und Thermik (fehlender Nachweis, mit Zahlen)**

Datenblattbasis:
- 2 A bei 3,3 V gilt für VIN ≥ 2,3 V nur als **typischer Wert bei 25 °C** (§8.5,
  V_IN;LOAD, ohne Min/Max-Grenze).
- Peak-Strombegrenzung im Boost **4,0 A min**, 5 A typ., 5,75 A max (§8.5).
- R_DS(on) 43/18/47/30 mΩ.
- RθJA 81 °C/W nach JEDEC (§8.4).

Rechnung nach Gl. 2 (§10.2.2.2) mit η = 0,88, f = 2,1 MHz und L_eff,min = 0,37 µH:

| VIN (SYS) | I_PEAK bei 2 A | max. I_OUT bei I_LIM,min = 4 A | Leitverluste IC (25 °C) |
|---:|---:|---:|---:|
| 2,3 V | 3,71 A | 2,18 A | ≈ 0,90 W |
| 2,5 V | 3,39 A | 2,41 A | ≈ 0,77 W |
| 2,8 V | 2,95 A | 2,78 A | ≈ 0,63 W |
| 3,0 V | 2,68 A | 3,06 A | ≈ 0,55 W |

**Bewertung:**
- **Stromreserve:** 2 A plus etwa 30 % Transientenreserve sind bei η = 0,88 erst ab
  VIN ≈ 2,7–2,8 V belastbar. Bei 2,5 V bleiben etwa 20 %, bei 2,3 V fast keine Reserve.
- **SYS im Akkubetrieb:** Wegen N2 liegt SYS bei 2 A Last etwa 0,3–0,5 V unter der
  Ruhespannung des Packs.
- **Thermik:** Mit Schaltverlusten und dem R_DS(on)-Anstieg bei hoher Temperatur ergeben
  sich etwa 0,7–1,1 W im IC. Mit JEDEC-RθJA sind das 57–90 K Erwärmung. Bei 40 °C
  Gehäuseinnentemperatur liegt die Sperrschicht damit an der Grenze von 125 °C
  (§8.3). Ein gutes Layout senkt RθJA deutlich, das ist aber nachzuweisen.
- **Folgerung:**
  - Die betriebliche Mindestspannung für Volllast muss bei SYS ≈ 2,8 V liegen. Darunter
    begrenzt das Lastmanagement (Firmware, funktional) auf den Grundbetrieb. Das kostet
    bei LiFePO₄ nur wenige Prozent Kapazität, weil die Spannungskurve unterhalb von 2,9 V
    steil fällt.
  - Die harte UV-Abschaltung (K4/V5) liegt darunter.
  - Für „2 A Dauer“ ist eine thermische Messung am Layout Pflicht.
- **Induktivität und Kondensatoren:** siehe A5.

**N4 – USB-Betrieb ohne Pack (fehlender Nachweis, Hinweis)**
- 3,3 V/2 A entsprechen bei η_gesamt ≈ 0,8 etwa 8,2 W, also **≈ 1,65 A aus 5 V**. Ohne Pack
  ist Volllast also nur an Typ-C-Quellen mit 3 A möglich; schon 1,5-A-Quellen reichen nicht.
- Das Wunschziel „100 mA ohne Zusatzquelle“ entspricht etwa 0,4 W an 3,3 V. Das ist mit
  aktivem ESP32-Funk nicht erreichbar. Laut Anforderung ist das zulässig, gehört aber als
  Systemgrenze dokumentiert.

### Prüfpunkt 8 – Betriebliche Unterspannungsabschaltung

**K4 – Fehlt vollständig (kritischer Fehler)**
- **Ursache:**
  - Der MAX77757 hat **keinen** Unterspannungsabschalter auf der Akkuseite und keine
    Akku-Trennung über einen Pin. Die einzige Ausnahme ist der Überstrom-Fehler
    (DS S. 22–23).
  - Der TPS63802 arbeitet nach dem Start bis VIN 1,2–1,29 V (§8.5).
  - Damit endet die Entladung erst am PCM des Fremdpacks, mit unbekannter Schwelle
    (bei LiFePO₄ oft 2,0–2,5 V).
  - Die Anforderung „kein wiederholtes Einschalten bei erschöpftem Pack“ ist nicht
    umgesetzt.
- **Auswirkung:** Tiefentladung bis zur PCM-Schwelle und Ruhestrom danach. Außerdem
  Relaxations-Oszillation: Nach dem Abschalten erholt sich der Pack um 0,1–0,3 V, das
  System schaltet wieder ein, bricht unter Last ein und schaltet erneut ab. Das ist genau
  das verbotene wiederholte Einschalten.
- **Korrektur:** siehe V5. EN des TPS63802 mit präziser Schwelle aus einem SYS-Teiler
  ansteuern, ergänzt um einen Latch, der erst durch USB-Präsenz (VBUS_DET oder INOKB) oder
  durch OFF→ON am Hauptschalter zurückgesetzt wird.

### Prüfpunkt 9 – Hardwareseitiges ON–OFF–RECOVERY

**A2 – Schaltung fehlt (fehlende Ausarbeitung)**
- **Ursache:** Der Entwurf nennt nur „`3V3_EN` hardware-controlled, konkrete Schalterlogik
  offen“.

**Randbedingungen aus den Datenblättern:**
1. Der TPS63802 hat **keine aktive Ausgangsentladung**. Nach dem Abschalten fällt 3V3 nur
   über die Last. Ein schnelles OFF→RECOVERY setzt den ESP32 deshalb nicht sicher zurück.
2. PG geht bei EN = LOW sofort auf LOW (§9.3.6, Table 9-1) und bleibt beim Hochlauf bis
   95 % VOUT auf LOW.
3. Der MAX77757 kann den Akku nicht vom System trennen; es gibt weder Ship-Mode noch
   einen Pin. „RECOVERY ausschließlich über USB“ lässt sich daher nur als
   **Freigabe nur bei vorhandenem VBUS** umsetzen, nicht als „ohne Akkuenergie“.
4. F4: Der Wandler darf erst starten, wenn SYS über V_SYSPU liegt.

**Vorschlag (DPDT, ON–OFF–ON):**
- **Pol A, EN-Pfad:**
  - **ON:** Der obere Widerstand des EN-Teilers liegt an SYS (UV-Schwelle, V5).
  - **RECOVERY:** Der obere Widerstand liegt an `USB_VBUS_RAW` (eigener Teiler). Der
    Wandler läuft dann nur mit VBUS.
  - **OFF:** Der obere Widerstand ist offen, der untere Widerstand zieht EN auf LOW.
  - Der Schalter führt dabei nur µA, nicht den Laststrom, wie in `REQUIREMENTS.md`
    gefordert.
- **Pol B, Startmodus:** In RECOVERY wird GPIO0 (Strap) des ESP32 auf LOW gelegt; in ON
  bleibt er offen (Pull-up).
- **Reset:** **PG des TPS63802 mit CHIP_PU des ESP32 verbinden** (Open-Drain an RC).
  Jedes OFF sowie jeder Unterspannungs- oder Überlastfall erzeugt dadurch unabhängig von
  der Ladung im 3V3-Kondensator einen definierten Reset. Der Strap wird bei steigendem
  CHIP_PU gelesen, also nach PG.
- **Nachzuweisen:** Mindestdauer von EN-LOW in der Schaltermittelstellung; CHIP_PU-Low-Zeit
  gemäß ESP32-Datenblatt; schnelles ON↔RECOVERY.

### Prüfpunkt 10 – Dreikanal-Energiemessung mit INA3221

**F10 – Kanalzuordnung erfüllt die Anforderung nicht; 3V3-Shunt im Regelpfad (funktionaler Fehler)**
- **Ursache:**
  - `REQUIREMENTS.md` fordert getrennt gemessen: USB-Eingangsleistung, SYS, 3,3-V-Last und
    Batteriestrom, also **vier** Größen. Der INA3221 hat drei Kanäle; SYS fehlt.
  - Ein Shunt zwischen VOUT und Last (CH3) liegt außerhalb der Rückkopplung. Mit 20 mΩ
    fehlen bei 2 A statisch 40 mV, dazu kommt ein Lastsprungfehler.
- **Korrektur (V6):** CH1 USB, CH2 BAT, CH3 **SYS** (Shunt zwischen SYS und VIN des
  TPS63802; dort stört der Spannungsabfall nicht). Die 3V3-Last wird dann entweder über die
  am Prüfstand vermessene Wirkungsgradkurve des TPS63802 abgeleitet (Anforderung
  entsprechend präzisieren) oder durch einen vierten Messpunkt erfasst. Das kann ein
  einkanaliger Monitor sein oder, falls ein TPS25947 bleibt, dessen ILM-Stromausgang
  (165–200 µA/A, ±6 %) am ESP32-ADC.
- **Alternative für 3V3:** Den Shunt in die Rückkopplung legen; R1 greift dann lastseitig
  nach dem Shunt ab. Das erfordert einen Stabilitätsnachweis.

**A4 – Shunts, Polarität, Offset (fehlende Ausarbeitung)**
- **Datenblattwerte INA3221:**
  - Shunt-Vollausschlag ±163,84 mV, LSB 40 µV, Offset **±80 µV max.**, Verstärkungsfehler
    0,25 %
  - Bus-LSB 8 mV, **Bus-Offset ±16 mV max.**
  - IN−: 10 µA ‖ 670 kΩ
  - Versorgung 2,7–5,5 V
  - Eingänge auch ohne Versorgung zulässig (keine Sequenzierungsauflagen)
  - Die Grenze für den Critical-Alert steht nach dem Einschalten auf Vollausschlag, ist
    also aus.
- **Folgerungen:**
  - **BAT mit 10 mΩ:** LSB 4 mA, Offset bis ±8 mA. Ruheströme im BLE-Betrieb (einige
    10 mA) sind damit nur grob messbar; Coulomb-Zählung driftet. Abhilfe: den Offset im
    DONE-Zustand kalibrieren, dort ist Q_BAT aus und I_BAT ≈ 0 (DS S. 14).
  - **Ladezustand:** LiFePO₄ hat ein flaches Spannungsplateau, der Bus-Offset von ±16 mV
    macht eine Spannungsschätzung praktisch unbrauchbar. Den Ladezustand ausschließlich
    über Coulomb-Zählung bestimmen.
  - **USB-Shunt:** ≤ 20 mΩ, wegen A1 (CHGIN-UVLO).
  - **Polarität:** `IN+` = Versorgungsseite (Pin-Tabelle). Für BAT festlegen: `IN+` am
    BATT-Pin des ICs, `IN−` packseitig, dann bedeutet positiv „Laden“. Die Busspannung wird
    am `IN−` gemessen, also packseitig. Für USB entscheiden, ob vor oder nach dem Begrenzer
    gemessen wird; vor dem Begrenzer zeigt die Busspannung VBUS auch im Suspend.
  - **Leitungsführung:** Kelvin-Abgriffe vorsehen; Adresse über A0 festlegen; PV, TC,
    Warning und Critical definiert abschließen oder ungenutzt kennzeichnen.
- **Abgrenzung:** Die INA3221-Alarme werden per Firmware konfiguriert und sind deshalb
  **keine Hardware-Sicherheitsfunktion**. Sie dürfen im Sicherheitskonzept nicht als solche
  zählen.

### Prüfpunkt 11 – Fehlende, redundante oder unnötig komplexe Schutzfunktionen

Was die ICs tatsächlich abdecken (Datenblattbezug) und was extern bleibt:

| Funktion | Durch IC abgedeckt | Extern erforderlich |
|---|---|---|
| Eingangsüberspannung | MAX77757: OVLO 13,4–14 V, 16 V fest (DS S. 3) | nichts zusätzlich (USB ohne PD); die OVP des TPS25947 ist redundant |
| Rückstrom zum USB-Eingang | MAX77757 „Reverse Leakage Protection“ (DS S. 11), ENBST aus | RCB des TPS25947 redundant |
| USB-Stromstufen 100/500 mA, Suspend | **nein** (min. 500 mA, unbekannt ergibt 3 A) | **ja**: Begrenzer (V2) und Zustandslogik (A1) |
| Inrush an VBUS | nein (Q_CHGIN schaltet voll durch) | ja, über den Begrenzer |
| NTC offen, kurzgeschlossen, kalt | ja (DS S. 6, S. 24) | nein |
| NTC heiß bei 45 °C | **nein** (53–63 °C) | **ja** (A3) |
| Ladetimer | ja, aber rücksetzbar (A8) | Doku |
| Akku-Entladeüberstrom | ab 6 A (DS S. 23) | Steckerbemessung und Sicherung (K3, A7) |
| Akku-Verpolung | nein | **ja** (K2) |
| Akku-Unterspannung | nein | **ja** (K4, V5) |
| Anlauf bei Hot-Plug | SYS-Power-Up 50 mA | EN-Sperre (F4) |
| Reverse-Boost | über ENBST, interner Pull-down 235 kΩ | ENBST fest auf GND (V3) |
| 3V3-Überspannung | TPS63802 OVP 5,5–5,9 V | nein |

Unnötig komplex beziehungsweise redundant:
- **MUX:** der MUX samt BC1.2-Pfad (V1)
- **`CHG_KILL_L`:** als Sammelsignal aus Fenster, Präsenz und Latch (V4)
- **`USB_RUN_PERMIT`:** mit Timeout-Logik; wird durch A1 ersetzt
- **ENBST:** externer Pull-down zusätzlich zum internen

### Prüfpunkt 12 – Vereinfachung und Kostenreduktion

| Vorschlag | Wegfall | Zusatz | Sicherheitswirkung |
|---|---|---|---|
| **V1** MUX/BC1.2 streichen; DP/DN des MAX77757 offen (vgl. DS S. 31: nicht genutzte USB-Pins offen lassen), CC bleibt am MAX77757 (Rd) | MAX4906 (Schätzwert 0,5–2 €), Datenleitungs-Stub, GPIO, Umschaltlogik | – | neutral; die USB-Stromfreigabe hängt dann am Begrenzer (A1). Der Mischbetrieb (CC beschaltet, DP/DN offen) ist im Datenblatt nicht beschrieben; erwartet wird ein DCD-Timeout, danach setzt der MAX77757 intern 3 A. Das ist zulässig, weil der Begrenzer maßgeblich ist, muss aber am EV-Kit bestätigt werden |
| **V2** TPS25947 durch Strombegrenzer mit **aktiver** Begrenzung und Stufen über R_ILIM-Umschaltung ersetzen (Anforderungen: Grenzwert einschließlich Toleranz ≤ 100 mA beziehungsweise ≤ 500 mA, Mindestwert > 60 mA, Abschaltstrom ≪ 2,5 mA; Klasse wie TI TPS2553/TPS2554 – Datenblatt **nicht** geprüft, vor Auswahl verifizieren) | TPS25947 (zu ≈ 1 € geschätzt) | Schalter mit Stufen (Schätzwert 0,3–0,6 €), CC-Komparator (0,2–0,4 €) | positiv: USB-Konformität wird hardwareseitig durchgesetzt |
| **V3** ENBST fest auf GND | R_ENBST, Netz | – | positiv: Reverse-Boost ist physisch ausgeschlossen |
| **V4** externe Fensterlogik und Lade-Latch streichen; nur Hot-Komparator mit zweitem NTC | Komparator-Fenster, Latch | 1 Komparator, 1 NTC, 1 FET | gleichwertig bis besser (zwei Sensoren) |
| **V5** TPS63802-EN mit präziser Schwelle (1,07–1,13 V steigend, 0,97–1,03 V fallend, Leckstrom ≤ 0,2 µA; §8.5; TI verweist selbst auf die Application Note „Prevent Battery Overdischarge with Precise Threshold Enable Pin“) als UV-Abschaltung, Anlaufsperre und OFF; plus Latch | separater Supervisor | Teiler, RC, Latch (2 Transistoren) | positiv: schließt K4 und F4 |
| **V6** INA3221: CH1 USB, CH2 BAT, CH3 SYS | – | ggf. 4. Messpunkt | neutral |
| **V7** 511 kΩ / 91 kΩ, Induktivität mit niedrigem DCR | – | – | Thermik positiv |

**Bemessung V5** (Datenblatt plus Annahme 1 % Widerstände):
- EN-Teiler aus SYS, z. B. R_oben = 150 kΩ, R_unten = 100 kΩ.
  - Einschalten bei 2,75 V nominal (2,68–2,83 V), Ausschalten bei 2,5 V nominal
    (2,43–2,58 V).
  - Teilerstrom ≈ 11 µA; der Fehler durch EN-Leckstrom liegt unter 30 mV an SYS.
  - Ein hochohmigerer Teiler (MΩ) wäre wegen der 0,2 µA Leckstrom zu ungenau.
- Die obere Einschaltschwelle muss **unter** V_SYSMIN,min = 2,91 V liegen (3,0 V −3 %,
  DS S. 5–6). Sonst würde der Wandler bei angestecktem USB und tief entladenem Pack nicht
  starten. Das ist hier erfüllt.
- Die Einschaltschwelle liegt **über** V_SYSPU,max = 2,1 V. Das löst F4.
- Die Hysterese von 0,25 V reicht gegen Erholungseffekte unter 2 A Last nicht. Deshalb ist
  ein Latch nötig: Ist EN einmal unter die Schwelle gefallen, bleibt der Wandler aus, bis
  VBUS anliegt oder der Hauptschalter OFF→ON durchläuft.
- RC am EN gegen Lastsprung-Einbrüche (N3).

**Ruhestrom im OFF-Zustand** (Datenblattwerte):
- MAX77757 im reinen Akkubetrieb 30–50 µA (DS S. 3)
- TPS63802 0,05–0,6 µA
- INA3221 ohne Versorgung vernachlässigbar
- Der EN-Teiler ist im OFF offen.
- Zusammen etwa 35–55 µA. Für einen 6-Ah-Pack ist das unkritisch und erfüllt
  „geringer Abschaltreststrom“.

**Kostenhinweis:** Die Summe aus V1–V5 ist etwa kostenneutral bis leicht günstiger
(Schätzung, keine Angebote). Der größte Einzelposten bleibt der MAX77757 (LCSC
C25108177, ≈ 7,69 USD bei 10 Stück laut Machbarkeitsstudie). Eine Alternative dazu wird
hier nicht vorgeschlagen, weil kein technischer Anlass besteht.

### Zusatz zu Prüfpunkt 7/9 – F4 Anlauf-Verklemmung (funktionaler Fehler)

- **Ursache:** Solange SYS < V_SYSPU (1,9–2,1 V) ist, begrenzt der MAX77757 den Strom von
  BATT nach SYS auf 35–80 mA (DS S. 6, S. 22). Der TPS63802 startet ab VIN 1,6–1,79 V
  steigend (§8.5). Ist `3V3_EN` beim Einstecken des Packs schon aktiv, zieht der Wandler
  ab etwa 1,7 V Strom. Bei 1,9 V × 50 mA stehen weniger als 0,1 W zur Verfügung; der
  ESP32-Start braucht deutlich mehr.
- **Auswirkung:** SYS kann unter 2,0 V hängen bleiben (Verklemmung) oder pendeln.
  Betroffen ist jeder Pack-Hot-Plug im ON-Zustand.
- **Korrektur:** EN erst oberhalb von V_SYSPU,max freigeben, wie in V5.

---

## 4. Empfohlene Reihenfolge der Korrekturen

1. **Unterlagen bereinigen (F8, F9):** Netzliste als Master festlegen. Das KiCad-Blatt
   anpassen oder ausdrücklich als „ohne Aussagekraft“ kennzeichnen. THM-Beschreibung,
   NTC-Rückleiter, Verpolschutz und Shuntpolaritäten nachtragen.
2. **USB-Architektur (F1, F2, F3, A1, V1, V2):** Begrenzer mit Stufen, CC-Komparator,
   VBUS_DET, MUX entfernen.
3. **Akkupfad (K2, K3, A7, N2):** P-FET, Sicherung, Stecker- und Kabelbemessung gegen die
   PCM-Daten des Packs, Spannungsbudget.
4. **Ladesicherheit (K1, A3, F5, A6, A8, F6):** zweiter NTC mit Hot-Komparator,
   Freigabeprinzip „Hardware erlaubt, MCU sperrt nur zusätzlich“, IFAST-Arbeitswert,
   Timer-Bewertung.
5. **3V3-Steuerung (K4, F4, A2, V5):** EN-Teiler mit Latch, PG an CHIP_PU, Pole des
   Hauptschalters.
6. **Nachweise (N1–N5):** Thermik des TPS63802, Lastsprünge, AICL mit Begrenzer,
   VBUS 4,4 V. Das sind EV-Kit- beziehungsweise Testaufbau-Messungen gemäß Entwurf,
   Abschnitt 8. Die dortigen Prüfschritte ergänzen um: Pack-Hot-Plug im ON-Zustand,
   verpolten Pack (nur mit strombegrenzter Laborquelle statt echtem Pack), Timer-Fault an
   einer 500-mA-Quelle, NTC-HOT-Schwelle mit beiden Sensoren.

## 5. Prüfgrenzen dieses Reviews

- Das MAX4906-Datenblatt und die MAX77757-EV-Kit-Unterlage waren nicht zugänglich (siehe
  Abschnitt 0). Pinbelegung und Versorgung von U3 sind ungeprüft; der Befund V1 macht U3
  aber ohnehin entbehrlich.
- Die Eckdaten der Packs (EREMIT 32700) wurden nicht neu recherchiert. Ladeobergrenze,
  PCM-Schwellen und Innenwiderstand sind als Annahmen gekennzeichnet und vor der Auswahl
  zu bestätigen.
- Die als Klasse genannten Ersatzbauteile (V2: TPS2553/TPS2554; A5: XFL4015) wurden **nicht**
  gegen ihr Datenblatt geprüft.
- Aussagen zum ESP32-S3 (D+-Pull-up nach Reset, CHIP_PU-Timing, VIH) beruhen auf
  allgemeinem Datenblattwissen und sind am ESP32-S3-Datenblatt zu verifizieren.
- Es gab keine Simulation, keine Messung und keine Layoutbewertung.
