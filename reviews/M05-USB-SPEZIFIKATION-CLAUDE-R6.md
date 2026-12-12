# M05 – USB-Anforderungen an die Energieversorgung (Claude, R6)

Stand: 2026-12-12 · Bearbeiter: Claude (Anthropic) · Status: **Spezifikationsprüfung, keine Architekturentscheidung, keine Bauteilfreigabe**

**Bezug:**
- `M05-LEISTUNGSADDITION-KONZEPTE-CLAUDE-R6.md`, Konzept 1 „Regelzelle“. Diese Datei bleibt unverändert. Notwendige Korrekturen stehen in Abschnitt 7.
- Annahme aus `REQUIREMENTS.md` (Z. 29–30): **Beide Anschlüsse sind USB-C-Buchsen.**
  - Anschluss **D**: USB-C mit Daten und Strom, außen.
  - Anschluss **P**: USB-C, nur 5-V-Versorgung, im Energie- bzw. Powerbankfach.
- USB-PD wird nicht verwendet (`REQUIREMENTS.md` Z. 39).
- Die Tastatur ist ein **USB-2.0-Full-Speed-Gerät** (ESP32-S3).

---

## 0. Kennzeichnung und Quellen

| Marke | Bedeutung |
|---|---|
| **[V]** | Verbindliche Anforderung der Spezifikation („shall“, „must“, „may not“, Grenzwert in einer Tabelle) |
| **[E]** | Empfehlung oder Beispiel der Spezifikation („should“, „recommended“, „example“, informative Tabelle) |
| **[S]** | Eigene Schlussfolgerung bzw. Auslegung |
| **[I]** | Interpretationsfrage: Die Spezifikation lässt die Anwendung auf die Tastatur offen. Entscheidung durch den Product Owner. |
| **[A]** | Nicht spezifikationsgestützte Annahme, z. B. Verhalten realer Geräte |

### Verwendete Primärquellen

Alle Quellen wurden am 2026-12-12 von usb.org heruntergeladen. Seitenangaben gelten als **gedruckte Seitenzahl**; in Klammern steht die PDF-Seite, wo beide abweichen.

| Kürzel | Dokument | Revision / Stand | Paket (usb.org) | Seitenzuordnung |
|---|---|---|---|---|
| **U2** | Universal Serial Bus Specification | Revision 2.0 (27.04.2000) | `usb_20_20250603.zip`, Datei `usb_20.pdf` | gedruckt = PDF − 28 |
| **U2-SUS** | ECN „Suspend Current Limit Changes“ (2,5 mA) | im Paket U2 | `Suspend Current ECN.pdf` | S. 1–2 |
| **U2-VBUS** | ECN „USB 2.0 VBUS Max Limit“ (5,50 V) | im Paket U2 | `USB 2.0 ECN VBUS Max Limit.pdf` | S. 1–5 |
| **U2-CAP** | ECN „Device Capacitance“ | im Paket U2 | `Device Capacitance ECN.pdf` | S. 1–2 |
| **U2-CT** | ECN „USB 2.0 Connect Timing Update“ | im Paket U2 | `Connect Timing ECN.pdf` | S. 1–6 |
| **U2-LPM** | ECN „Link Power Management“ | im Paket U2 | `USB2_LinkPowerMangement_ECN[final].pdf` | S. 3–4 |
| **U3** | Universal Serial Bus 3.2 Specification | Revision 1.1, Juni 2022 | `usb_32_202206_1.zip` | gedruckt = PDF − 31 |
| **TC** | USB Type-C Cable and Connector Specification | **Release 2.5, März 2026** | `USB Type-C 2.5 Release 202603.zip` | gedruckt = PDF |
| **BC** | Battery Charging Specification | Revision 1.2, 15.03.2012, inkl. Errata | `BCv1.2_070312.zip`, Datei `BC1.2 plus errata 2012-3-15.pdf` | gedruckt = PDF − 11 |

**Hinweis zur Extraktion:** Die U2-PDF ist mit Rechte-Einschränkung verschlüsselt (leeres Benutzerpasswort). Den Text habe ich mit einem eigenen Extraktor (RC4-Entschlüsselung, Seitenmarken) gelesen. Für Tabellen wurden die Werte aus dem Fließtext zugeordnet. Bei Unklarheiten ist die Stelle angegeben, damit sie im Original gegengelesen werden kann.

---

## 1. Kurzfassung

1. **Datenanschluss D, vor der Verbindung:** Vor dem Verbinden (D+-Pull-up aktiv) darf ein Gerät mit „gutem Akku“ bzw. ein busgespeistes Gerät nur **2,5 mA** ziehen. **100 mA** sind nur in den **letzten 100 ms vor dem Verbinden** erlaubt (TUNIT_CON). Verbinden muss es sich spätestens **1 s nach VBUS-gültig** (U2-CT S. 5–6) **[V]**.
   - Folge: Eine „Hardware-Default-Stufe 90 mA ohne Firmware“ ist nur dann konform, wenn die Firmware innerhalb von 100 ms verbindet, oder wenn die Hardware die Stufe nach Ablauf selbst wieder abschaltet **[S]**.
2. **Anschluss D, Stromgrenzen:**
   - Vor der Konfiguration höchstens **100 mA**, danach höchstens **500 mA** (USB 2.0). Ein Unit Load ist ein **absolutes Maximum, kein Mittelwert** (U2 §7.2.1, S. 171) **[V]**.
   - **USB 3.x ändert daran nichts:** Ein Gerät im Full-Speed-Betrieb unterliegt den USB-2.0-Regeln (U3 §11.4, S. 463) **[V]**.
   - Die Stufe **850 mA (für 900 mA) ist für diese Tastatur ohne Anwendung** **[S]**.
3. **Type-C-Stromankündigung über Rp/CC:**
   - Kündigt die Quelle 1,5 A oder 3,0 A an, darf die Senke diesen Strom **ohne Enumeration** ziehen. Die **Suspend-Regeln entfallen** dann (TC §4.6.1.1, S. 225) **[V]**.
   - Pflichten der Senke: CC fortlaufend überwachen und bei Herabstufung **innerhalb tSinkAdj ≤ 60 ms** reduzieren (TC Tab. 4-32, S. 247) **[V]**.
4. **Anschluss P bei „Default“-Rp (Netzteil, Powerbank, PC über Kabel):** Das ist die wichtigste offene Interpretationsfrage.
   - Als **Power Sinking Device (PSD)** dürfte die Tastatur 500 mA ziehen (TC §4.6.2.1, S. 226) **[V]**.
   - Ein PSD darf aber **keine USB-Kommunikationsfunktion haben** (TC S. 32, S. 226). Die Tastatur hat eine, nur eben am anderen Anschluss **[I]**.
   - Ohne PSD-Einstufung und ohne BC-1.2-Erkennung bleibt bei Default-Rp nur der USB-2.0-Rahmen. Für ein nicht verbundenes Gerät ist das **≤ 2,5 mA**. Anschluss P wäre dann an Default-Quellen praktisch nutzlos **[S]**.
5. **BC 1.2 (optional):**
   - Ein DCP erlaubt bis **1,5 A** **[V]**. Garantiert sind aber nur **0,5 A** bei 4,75–5,25 V (I_DCP min. 0,5 A, BC Tab. 5-2, S. 45). Darüber darf die Spannung bis 2,0 V einbrechen (BC §4.4.1, S. 40) **[V]**.
   - Die Regelzelle bräuchte dafür eine **zusätzliche Eingangsspannungsregelung (VINDPM-artig)** **[S]**.
   - Die Anwendbarkeit auf eine nicht ladende Tastatur ist formal fraglich: Die BC-Definition des „Portable Device“ verlangt „can draw charging current“ (BC §1.4.10, S. 3) **[I]**.
6. **Rückspeisung:** „No device shall supply (source) current on VBUS at its upstream facing port at any time“ (U2 §7.2.1, S. 171; U3 §11.4.1, S. 464) **[V]**.
   - Der D+-Pull-up darf nur bei vorhandenem VBUS versorgt werden (U2 §7.2.1, S. 171) **[V]**.
   - Daraus folgt: Die Firmware braucht ein **VBUS-Detect-Signal von Anschluss D** **[S]**.
7. **VBUS-Spannung an der Tastatur:**
   - Maximum 5,50 V (U2-VBUS) **[V]**.
   - Minimum bei Type-C mit 3-A-Kabel unter Volllast: **≈ 4,0 V**. Das folgt aus 4,75 V − 0,5 V (VBUS-Leitung) − 0,25 V (GND-Leitung), TC §4.4.1, S. 151 **[S]**. Transient sind **3,67 V** möglich (U3 §11.4.2, S. 467) **[V]**.
   - Der in der Konzeptstudie angenommene Bereich von 4,4–5,25 V war zu eng **[S]**.
8. **Zur Regelzelle:**
   - **Unzulässig:** Analogversorgung nur aus dem gemeinsamen Bus (Kaltstartfall). Die USB-Zellen brauchen eine **lokale Versorgung aus dem eigenen VBUS** **[S]**.
   - **TPS25947:** Sie deckt Rückstromsperre, OVP, UVLO und Einschaltsteuerung ab. Sie kann aber **nicht** die Grenzen 100 mA, 500 mA oder 2,5 mA einhalten (I_LIM ≥ 0,5 A; ±10 % erst ab 1 A) **[S]**.
   - **Zusätzlich nötig:**
     - Rp-Erkennung,
     - VBUS-Detect,
     - Aus-Zustand / Timeout-Abschaltung,
     - Firmware-Lebenszeichen (Keep-Alive),
     - gegebenenfalls BC-1.2-Erkennung und Eingangsspannungsregelung.

---

## 2. Anforderungskatalog nach Thema

### 2.1 Stromaufnahme vor und nach der Enumeration (USB 2.0)

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R1 | Unit Load = 100 mA. „The number of unit loads a device can draw is an **absolute maximum, not an average over time**.“ Alle Geräte starten als Low-Power. Der Wechsel zu High-Power erfolgt per Software. | [V] | U2 §7.2.1, S. 171 (PDF 199) |
| R2 | High-Power-Geräte: „must draw no more than one unit load upon power-up and may draw up to five unit loads after being configured“. „Devices must also ensure that the maximum operating current drawn by a device is one unit load, until configured.“ | [V] | U2 §7.2.1, S. 171 |
| R3 | Tabellenwerte: I_CCINIT (unkonfiguriert) 100 mA; I_CCHPF (High-Power-Funktion) 500 mA; I_CCLPF 100 mA | [V] | U2 Tab. 7-7, S. 178 (PDF 206); übernommen in U2-VBUS S. 4 |
| R4 | Self-Powered-Funktionen: „May draw up to one unit load from VBUS to allow the USB interface to function when the remainder of the function is powered down.“ | [V] | U2 §7.2.1, S. 171 |
| R5 | Verliert ein Gerät seine externe Quelle, darf es seinen Busstrom **nicht über den in der Konfiguration gemeldeten Wert** erhöhen (bMaxPower, Einheit 2 mA) | [V] | U2 §9.6.3, Tab. 9-10, S. 266 (PDF 294) |
| R6 | Wechselt die Energiequelle eines Geräts und unterstützt die Konfiguration nur eine Versorgungsart, verliert es Konfiguration und Adresse | [V] | U2 §9.1.1.2, S. 242 (PDF 270) |
| R7 | **Vor dem Verbinden (Connect Timing ECN):**<ul><li>Gerät mit gutem Akku bzw. busgespeist: ab VBUS-gültig nur I_SUSP (2,5 mA).</li><li>I_UNIT (100 mA) nur während T_UNIT_CON ≤ 100 ms vor dem Verbinden.</li><li>Verbinden innerhalb T_SVLD_CON_PWD ≤ 1 s nach VBUS-gültig.</li><li>V_SESS_VLD liegt bei 0,8–4,0 V.</li></ul> | [V] | U2-CT S. 5–6 (Δt1–Δt3, Tab.-7-14-Ergänzungen) |
| R8 | Nach dem Verbinden: I_UNIT erlaubt für T_CON_ISUSP ≤ 1 s, auch bei Bus-Idle. Danach gelten die Suspend-Regeln. Wird das Gerät konfiguriert, gilt der konfigurierte Strom. | [V] | U2-CT S. 5–6 (Δt7, Δt8) |
| R9 | Erleichterung für Geräte mit „Dead/Weak Battery“: bis zu 100 mA vor dem Verbinden (bis 2 min), nach dem Verbinden 5 × I_UNIT | [V] für PDs | U2-CT S. 5; BC §2.2, S. 4 |
| R10 | **Anwendbarkeit von R9 auf die Tastatur:** Die Tastatur hat keinen ladbaren Akku. Leere AA-Zellen machen sie formal nicht zum BC-„Portable Device“, denn §1.4.10 verlangt „can draw charging current“. | [I]/[S] | BC §1.4.10, S. 3 |

**Hinweis zur Praxis, ohne Spezifikationsrang:** Das Connect Timing ECN hält selbst fest, dass viele Geräte vor dem Verbinden mehr Strom ziehen und dass die Konformitätsprüfung Suspend-Strom erst später prüft (U2-CT S. 1–3). Für die Entscheidung gilt dennoch der Wortlaut R7 **[S]**.

### 2.2 USB 2.0, USB 3.x und Type-C mit USB-2.0-Datenverbindung

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R11 | „The USB 2.0 power distribution requirements still apply when a USB 3.2 device is operating at high-speed, full-speed, or low-speed.“ | [V] | U3 §11.4, S. 463 (PDF 494) |
| R12 | Enhanced SuperSpeed (USB 3.x): Unit Load 150 mA, 6 Unit Loads (900 mA) nach Konfiguration. Abs. Maximum, kein Mittelwert. | [V] | U3 §11.4.1, S. 463–464 |
| R13 | **Folgerung:** Die Tastatur (FS) darf auch an einem USB-3.x-Port nur 100 mA unkonfiguriert und 500 mA konfiguriert ziehen | [S] | aus R11 |
| R14 | Type-C „Default“-Strom: „as-configured for high-power operation current value as defined by the USB Specification (500 mA for USB 2.0 ports; 900 mA or 1,500 mA for USB 3.2 ports …)“. Bei Default-Rp folgt die Senke der jeweiligen USB-Spezifikation (Enumeration), BC 1.2 oder PSD-Regel. | [V] | TC §4.6.2.1, S. 226; Tab. 4-20, S. 227 |
| R15 | Rangfolge der Quellenregeln: USB PD > Type-C 3,0 A > Type-C 1,5 A > BC 1.2 > Default USB Power (USB 3.2 / USB 2.0) | [V] | TC Tab. 4-19, S. 225 |
| R16 | „All USB Type-C ports shall tolerate being connected to USB power source supplying default USB power, e.g., … a legacy USB charger that always supplies VBUS.“ | [V] | TC S. 225 |

### 2.3 Stromfreigabe über Rp/CC (Type-C Current)

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R17 | Die Senke terminiert in Unattached.SNK CC1 und CC2 **unabhängig über Rd** gegen GND und „shall not drive VBUS or VCONN“ | [V] | TC §4.5.2.2.3.1, S. 180 |
| R18 | Rd 5,1 kΩ. **Nur ±10 % erlaubt eine Stromerkennung**, ±20 % bzw. Klemme nicht. Gilt als „total equivalent resistance into the Sink CC pin including all internal resistances“. | [V] | TC Tab. 4-28, S. 245 |
| R19 | Quellen-Rp an 4,75–5,5 V: Default 56 kΩ ±20 %, 1,5 A 22 kΩ ±5 %, 3,0 A 10 kΩ ±5 %. Legacy-Kabel (Typ A → Typ C) und Captive-Kabel an einem Host: **56 kΩ ±5 % = Default**. | [V] | TC Tab. 4-27 mit Note 1, S. 245; Kabeltabelle Note 1, S. 45 |
| R20 | Senkenseitige Spannungsbereiche (Beispielrechnung für Rd ±10 %): <ul><li>vRd-USB 0,277–0,612 V</li><li>vRd-1.5 0,746–1,164 V</li><li>vRd-3.0 1,369–2,042 V</li><li>Schwellen 0,613–0,745 V bzw. 1,165–1,368 V</li><li>Trennung < 0,276 V</li></ul> | **[E]**: Die Tabelle ist im Kapitel „CC Voltage Threshold Examples“ informativ. Verbindlich ist die Herleitung aus Tab. 4-27/4-28. | TC §4.11.3.2.2, Tab. 4-36, S. 254 |
| R21 | Eine Senke, die mehr als Default ziehen will, „shall track vRd“ und die Power-Sub-States umsetzen. Erst nach Stabilität ≥ tRpValueChange (10–20 ms) umschalten. Bei Herabstufung **innerhalb tSinkAdj** reduzieren. | [V] | TC §4.6.2.1, S. 227; §4.5.2.3.1–4.5.2.3.3, S. 201–202 |
| R22 | tSinkAdj max. **60 ms** | [V] | TC Tab. 4-32, S. 247 |
| R23 | tCCDebounce 100–200 ms (Attach-Erkennung). tPDDebounce 10–20 ms. | [V] | TC Tab. 4-34, S. 250 |
| R24 | Die Quelle „shall protect itself from a Sink that draws current more than the port’s USB Type-C Current advertisement“ | [V] für die Quelle | TC §4.6.2.1, S. 227 |
| **W** | **Dokumentfehler in TC R2.5:** §4.6.2.1 (S. 227) verweist für Senkenspannungen auf „Table 4-38/4-39“. Das sind in R2.5 die **Quellen**-Tabellen (S. 256–257). Gemeint sind Tab. 4-35/4-36. | [S] | TC S. 227 gegen S. 254–257 |

### 2.4 Default-Strom, 1,5 A, 3 A und PSD

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R25 | Bei Default-Rp gibt es vier Möglichkeiten: <ol><li>Enumeration nach USB 2.0/3.2,</li><li>USB-PD-Vertrag,</li><li>BC-1.2-Erkennung,</li><li>„attaches as a USB Type-C Power Sinking Device (PSD), after which the Sink **may draw up to 500 mA** and shall meet the inrush requirement for USB 2.0“.</li></ol> | [V] | TC §4.6.2.1, S. 226 |
| R26 | PSD: „Sink which draws power but has **no other USB or Alternate Mode communication function**“. „A PSD shall fully support USB Type-C Current operation …“ | [V] | TC Begriffe S. 32; §4.6.2.1, S. 226 |
| R27 | **Anwendung auf Anschluss P:** Am Anschluss P selbst gibt es keine Kommunikation, das Gerät hat aber eine am Anschluss D. Ob „Sink“ den Port oder das Gerät meint, lässt der Text offen. | **[I]** | – |
| R28 | Rp 1,5 A bzw. 3,0 A: Die Senke darf bis 1,5 A bzw. 3,0 A ziehen. Die Quelle muss VBUS beim angekündigten Strom im Spezifikationsbereich halten. | [V] | TC §4.5.2.3.2.1/§4.5.2.3.3.1, S. 202; §4.6.2.1, S. 227 |

### 2.5 Suspend und Resume

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R29 | Suspend-Strom **2,5 mA** für alle Geräte außer ICUSB, unabhängig von Low- oder High-Power und von Remote-Wakeup. Einzuschließen ist der Strom von VBUS durch Pull-up und Pull-down. Der ältere Wert 500 µA in U2 §7.2.3 und Tab. 7-7 ist durch das ECN ersetzt. | [V] | U2-SUS S. 1–2; ersetzt U2 §7.2.3, S. 176 |
| R30 | Mittelwert über jedes 1,0-s-Intervall. Spitzen ≤ Geräteallokation (100 bzw. 500 mA). Anstieg ≤ **100 mA/µs**. | [V] | U2 §7.2.3, S. 176; U2-SUS S. 2 |
| R31 | Übergang: nach > 3,0 ms Idle beginnen. Spätestens **10 ms** nach Busruhe nur noch Suspend-Strom. Im Suspend den Pull-up weiter versorgen. | [V] | U2 §7.1.7.6, S. 154–155 (PDF 182–183) |
| R32 | Remote-Wakeup-Geräte müssen „drive resume signaling upstream within 10 ms of starting to draw the higher, non-suspend current“. Geräte ohne Remote-Wakeup dürfen den höheren Strom nur nicht suspendiert ziehen. | [V] | U2 §7.2.3, S. 176; analog U3 §11.4.3, S. 468–469 |
| R33 | Beim Aufwachen den Einschaltstrom begrenzen (Ziel-Droop am Hub 330 mV). „Current drawn from the hub does not exceed the maximum current capability of the port at any time while the device is waking up.“ | [V] | U2 §7.2.3, S. 176 |
| R34 | LPM-L1 (falls unterstützt): „no explicit power draw requirements“ | [V] | U2-LPM S. 3–4 |
| R35 | **Type-C mit Rp 1,5/3,0 A:** „the Sink is allowed to continue to draw current from VBUS during USB suspend“. Die Pflicht zur Rp-Verfolgung bleibt. Die Suspend-Regeln gelten nur bei Default-Rp. | [V] | TC §4.6.1.1, S. 225 |

### 2.6 Hubs

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R36 | Busgespeiste Hubs: „External ports in a bus-powered hub can supply **only one unit load per port**“. Self-Powered-Hubs liefern 5 UL pro Port, akkubetriebene 1 oder 5 UL. | [V] | U2 §7.2.1, S. 171 |
| R37 | Low-Power-Hub-Port: VBUS 4,40–5,50 V. Ein busgespeister Hub darf 350 mV verlieren. Transient kann der Hub von 4,400 auf 4,070 V fallen. | [V] | U2 §7.2.2 + Fig. 7-47, S. 175; U2-VBUS S. 3 |
| R38 | Type-C-Hubs folgen U2/U3. Ihre DFPs erfüllen die Source-Anforderungen. | [V] | TC §4.7, S. 231–232 |
| R39 | **Folgerung:** An einem busgespeisten Hub erhält eine Konfiguration mit bMaxPower > 100 mA keine Freigabe. Die Tastatur bliebe dann unkonfiguriert und **funktionslos als HID**, sofern die Firmware keine alternative Konfiguration bzw. Re-Enumeration anbietet. | [S] (Host-Verhalten **[A]**) | aus R2, R36 |

### 2.7 Netzteile und Powerbanks ohne Datenverbindung, BC 1.2

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R40 | SDP (PC/Hub-Port): erwartet ≤ 2,5 mA, wenn nicht verbunden oder suspendiert; ≤ 100 mA verbunden und unkonfiguriert; ≤ 500 mA konfiguriert | [V] | BC §1.4.13, S. 3 |
| R41 | DCP: D+ mit D− kurzgeschlossen. Spannung V_CHG 4,75–5,25 V bis **I_DCP min. 0,5 A**. Darf unter I_DEV_CHG (1,5 A) nicht abschalten, solange V > V_DCP_SHTDWN (2,0 V). | [V] | BC §1.4.7, S. 3; §4.4.1, S. 40; Tab. 5-1/5-2, S. 44–45 |
| R42 | PD am Charging Port: ≤ I_DEV_CHG (1,5 A) und VBUS nicht unter 2,0 V ziehen. Erlaubt „without having to be configured or follow the rules of suspend“. | [V] | BC §4.6.1, S. 42; §1.2, S. 1 |
| R43 | CDP (Host-Port mit Ladefunktion): Nennstrom 1,5–5 A, mit Datenverbindung | [V] | BC §1.4.4, S. 2; Tab. 5-2, S. 45 |
| R44 | Erkennung durch PD: DCD-Timer und Primary Detection sind Pflicht. Secondary Detection ist optional. | [V] | BC §4.6.2, S. 42–43 |
| R45 | Auf Type-C: Eine BC-1.2-fähige Senke, die bei Default-Rp keinen BC-1.2-Port findet, begrenzt auf die Standard-USB-Werte (Tab. 4-19) | [V] | TC §4.6.2.2, S. 228 |
| R46 | I_UNIT „averaged over 250 ms“, I_SUSP „averaged over 1 s“ (BC-Kontext) | [V] im BC-Kontext | BC Tab. 5-2 Note 4, S. 45 |
| R47 | Proprietäre Ladesignaturen (Spannungsteiler an D+/D−) sind **nicht** USB-IF-spezifiziert | [S] | – |
| R48 | **Powerbanks** treten als normale Type-C- bzw. Legacy-Quelle auf. Ihre automatische Abschaltung bei geringem Strom ist **nicht spezifiziert**. Bei der Priorität USB-D vor USB-P kann P fast stromlos sein, die Powerbank schaltet dann ab. | [A] | – |

### 2.8 VBUS-Spannung an der Tastatur

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R49 | Quelle (High-Power-Port): **4,75–5,50 V**. Low-Power-Port: 4,40–5,50 V. | [V] | U2-VBUS S. 3–4 (ersetzt 5,25 V in U2 §7.2.2/Tab. 7-7) |
| R50 | Legacy-Kabel: ≤ 125 mV VBUS-Abfall und ≤ 125 mV GND-Abfall. High-Power-Funktionen „must operate with a 4.75 V minimum input voltage at the connector end of their upstream cables“. Low-Power-Funktionen ab 4,40 V. Laut BC Fig. 4-3 Note 1 bedeutet das 4,5 V an der Geräteseite. | [V] | U2 §7.2.2, S. 175; §7.2.1.3/.4, S. 173–174; BC S. 42 |
| R51 | Type-C-Kabel: IR-Drop ≤ **500 mV VBUS** und ≤ **250 mV GND** beim Nennstrom des Kabels, einschließlich Kontakte | [V] | TC §4.4.1, S. 151 |
| R52 | **Folgerung für die Tastatur:**<ul><li>Bei 3 A über ein 3-A-Kabel liegt die Differenzspannung am Eingang bei mindestens **≈ 4,00 V** (4,75 − 0,50 − 0,25).</li><li>Bei 1,5 A ist sie anteilig größer, ≈ 4,38 V, sofern der Spannungsabfall linear mit dem Strom skaliert.</li><li>Maximum 5,50 V (bei leichter Last, TC §4.4.2, S. 152).</li></ul> | [S] | aus R49–R51 |
| R53 | USB 3.2: Konfiguration ab 4,00 V an der Gerätebuchse. Transient bis **3,67 V**. | [V] | U3 §11.4.2, S. 467; S. 468 |
| R54 | Type-C vSinkDisconnect: Schwelle 0,8–3,67 V. Die Senke darf oberhalb 3,67 V also nicht als getrennt gelten. | [V] | TC Tab. 4-3, S. 153 |

### 2.9 Einschaltstrom, Eingangskapazität, Soft-Start

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R55 | Maximale Last am Kabelende beim Anstecken: **10 µF parallel 44 Ω**. Mehr Kapazität nur mit Einschaltstrombegrenzung, die diese Charakteristik nachbildet. Droop am Hub ≤ 330 mV. | [V] | U2 §7.2.4.1, S. 177 |
| R56 | VBUS-Kapazität am Gerätestecker: **C_RPB 1,0–10 µF** über 0–5,25 V, „regardless of whether the USB device is powered or unpowered“ | [V] | U2-CAP S. 2 (ändert §7.2.4.2 und Tab. 7-7) |
| R57 | Type-C-Senke: VBUS-Kapazität ≤ 10 µF, solange nicht in Attached.SNK | [V] | TC Tab. 4-3, S. 153 |
| R58 | Wechsel in eine höhere Leistungskonfiguration: Droop ≤ 330 mV. Erfüllbar, wenn die Änderung der kapazitiven Last ≤ 10 µF bleibt. | [V] / Erfüllungsweg [E] | U2 §7.2.4.1, S. 177 |
| R59 | PSD bei Default-Rp: muss die USB-2.0-Inrush-Anforderung erfüllen | [V] | TC §4.6.2.1, S. 226 |

### 2.10 Kurzzeitige Überschreitung

| # | Regel | Art | Quelle |
|---|---|---|---|
| R60 | **Keine Toleranz im Normalbetrieb:** Unit Loads sind absolute Maxima, keine Mittelwerte (USB 2.0 und USB 3.2) | [V] | U2 §7.2.1, S. 171; U3 §11.4.1, S. 463 |
| R61 | Suspend: Mittelung über 1 s. Spitzen bis zur Allokation, Anstieg ≤ 100 mA/µs. | [V] | R30 |
| R62 | Nach dem Verbinden: bis 1 s mit I_UNIT ohne Suspend-Pflicht | [V] | R8 |
| R63 | Type-C-Herabstufung: bis tSinkAdj ≤ 60 ms darf der alte Strom weiterfließen | [V] | R22 |
| R64 | BC-Kontext: I_UNIT über 250 ms gemittelt. **Widerspricht R60.** Gilt nur innerhalb von BC 1.2. | [V] im BC-Kontext | R46 |
| R65 | Beim Anstecken: Inrush nach R55 (Lastnachbildung 10 µF ‖ 44 Ω) | [V] | R55 |

### 2.11 Rückstrom in einen abgeschalteten Anschluss

| # | Anforderung | Art | Quelle |
|---|---|---|---|
| R66 | „No device shall supply (source) current on VBUS at its upstream facing port at any time.“ | [V] | U2 §7.2.1, S. 171; U3 §11.4.1, S. 464 |
| R67 | Type-C Unattached.SNK: „shall not drive VBUS or VCONN“ | [V] | TC §4.5.2.2.3.1, S. 180 |
| R68 | Pull-up D+ nur bei vorhandenem VBUS. Nach VBUS-Wegfall „must remove power from the D+/D− pull-up resistor within **10 seconds**“. | [V] | U2 §7.2.1, S. 171 |
| R69 | Nur PDs mit BC 1.2: VBUS nach Wegfall innerhalb T_VLD_VLKG ≤ 500 ms auf < 0,7 V entladen | [V] für PDs | BC §4.6.3, S. 43; Tab. 5-1, S. 44; Timing S. 48 (PDF 59) |

### 2.12 Fehlende, abgestürzte oder noch nicht gestartete Firmware

Hierzu enthalten die Spezifikationen **keine eigenen Regeln**. Es gelten unverändert die Grenzen des jeweiligen Bus- und Anschlusszustands. Daraus folgt **[S]**:

- **Firmware nie gestartet:** Das Gerät verbindet nie. Nach R7 gelten **≤ 2,5 mA** am Anschluss D. Eine dauerhaft aktive 90-mA-Stufe ohne Firmware ist **nicht konform**.
- **Firmware im Betrieb abgestürzt** (Pull-up noch aktiv, Host suspendiert): Das Gerät müsste nach R29–R31 in 10 ms auf ≤ 2,5 mA gehen und kann es nicht.
  - Abhilfe: Hardware-Rückfall über ein Firmware-Lebenszeichen (Keep-Alive), siehe 5.4.
  - Watchdog-Reset: Der Pull-up fällt weg, das Gerät gilt als getrennt. Es gilt wieder R7.
- **Type-C Rp 1,5/3,0 A:** Die Grenzen hängen nur von CC ab (R21, R35). Sie sind **vollständig in Hardware** einhaltbar, auch ohne Firmware.

---

## 3. Zustandsmatrix

Ströme gelten **am VBUS-Pin der Tastatur, einschließlich aller Eigenverbräuche** (R29). „HW“ = Hardwaremaßnahme, „FW“ = Firmwaremaßnahme.

### 3.1 Anschluss D (USB-C, Daten + Strom)

| Zustand | Erkennung | Zulässiger Strom | Quelle | HW | FW |
|---|---|---|---|---|---|
| **D0** kein VBUS | VBUS < V_SESS_VLD (0,8–4,0 V); CC offen | **0**; keine Rückspeisung | R66–R68 | Rückstromsperre (eFuse RCB). VBUS-Detect zur MCU. Rd immer bestückt. C_RPB 1–10 µF. | Pull-up aus bzw. ≤ 10 s nach VBUS-Wegfall |
| **D1** VBUS da, Rp **Default**, noch nicht verbunden (Boot, keine FW) | VBUS gültig; vRd-USB-Bereich | **≤ 2,5 mA**; ≤ 100 mA nur in den letzten ≤ 100 ms vor dem Verbinden; Verbinden ≤ 1 s | R7 | Zelle startet mit Default-Stufe (≤ 100 mA inkl. Overhead). **Hardware-Timeout:** ohne FW-Freigabe nach ≤ 1 s Zelle aus (≤ 2,5 mA) | Pull-up so früh wie möglich, Ziel ≤ 100 ms nach VBUS-gültig. Freigabe-Signal an die Zelle. |
| **D2** verbunden, nicht konfiguriert | Pull-up aktiv, FW kennt den USB-Zustand | **≤ 100 mA** (abs. Max.). Die ersten 1 s ohne Suspend-Pflicht. | R2, R3, R8 | Stufe ≤ 100 mA | Lasten (LED, Funk, Audio) gesperrt bzw. aus anderen Quellen |
| **D3** konfiguriert (bMaxPower ≤ 500 mA) | SET_CONFIGURATION | **≤ bMaxPower ≤ 500 mA** (abs. Max.); auch an USB-3.x-Ports | R2, R3, R5, R11 | Stufe ≤ 500 mA | Stufe erst nach SET_CONFIGURATION anheben. Bei Bus-Reset bzw. Dekonfiguration zurück auf D2. |
| **D3h** busgespeister Hub | Host verweigert Konfiguration > 100 mA | **≤ 100 mA** | R36, R39 | – | **Produktentscheidung:** bMaxPower ≤ 100 mA melden oder Re-Enumeration mit 100-mA-Konfiguration |
| **D4** Suspend (Rp Default) | 3 ms Idle (FW/USB-Peripherie) | **≤ 2,5 mA** Mittel/1 s, inkl. Pull-up-Strom aus VBUS; Spitzen ≤ Allokation; ≤ 100 mA/µs | R29–R31 | „Aus“-Stufe der Zelle. Restverbrauch (eFuse aus, Teiler) ≪ 2,5 mA. | Zelle D aus, wenn P oder Batterie vorhanden. Sonst Gesamtgerät auf ≤ 2,5 mA (Schlaf). Binnen 10 ms. |
| **D5** Resume / Remote Wakeup | Resume-Signal bzw. Tastendruck | zurück auf D3-Allokation. Remote Wakeup: Resume-Signal ≤ 10 ms nach Stromanstieg. Inrush begrenzt. | R32, R33 | Zelle mit Strombegrenzung wieder ein (kein ungeregelter Anlauf) | Reihenfolge: Resume-Signal, dann Stufe hoch |
| **D6** LPM-L1 (optional) | LPM-Token | keine eigene Grenze, also Allokation D3 | R34 | – | – |
| **D7** Rp **1,5 A / 3,0 A** (mit oder ohne Enumeration) | vRd-1.5 / vRd-3.0, stabil ≥ tRpValueChange | **≤ 1,5 A / ≤ 3,0 A**. Suspend-Regeln **entfallen**. Herabstufung binnen **≤ 60 ms**. | R21, R22, R28, R35 | **Rp-Komparatoren setzen die Obergrenze in Hardware** (auch ohne FW) | darf nur darunter wählen |
| **D8** BC 1.2 CDP (optional) | BC-Primary/Secondary-Detection | ≤ 1,5 A ohne Konfigurations- und Suspend-Pflicht | R42, R43 | BC-Detektor (ESP32-S3-Unterstützung **[A]**, ungeprüft) | – |
| **D9** FW abgestürzt (Pull-up noch aktiv) | Keep-Alive fehlt | nominell weiter D2/D3/D4. **Suspend nicht einhaltbar.** | – | **Keep-Alive-Rückfall:** fehlt das Lebenszeichen > T, Zelle auf Stufe ≤ 100 mA oder aus | Lebenszeichen nur im fehlerfreien Hauptloop |
| **D10** VBUS weg, Gerät läuft aus P/Batterie | VBUS-Detect | 0, keine Rückspeisung; Pull-up ≤ 10 s aus | R66, R68 | RCB, VBUS-Detect | Pull-up abschalten |

### 3.2 Anschluss P (USB-C, nur Strom)

| Zustand | Erkennung | Zulässiger Strom | Quelle | HW | FW |
|---|---|---|---|---|---|
| **P0** kein VBUS | VBUS-Detect, CC offen | 0, keine Rückspeisung | R66, R67 | RCB | – |
| **P1** Rp **Default** (Type-C-Netzteil/Powerbank mit Default, PC-Port, Legacy-Kabel 56 kΩ) | vRd-USB | **[I]**: <ul><li>**PSD-Auslegung:** ≤ 500 mA, Inrush nach USB 2.0 (R25, R59).</li><li>**Streng ohne PSD/BC:** keine Enumeration möglich, also ≤ 2,5 mA (R7, R40).</li></ul> | R25–R27, R40 | Rp-Komparatoren. Default-Ceiling je nach PO-Entscheidung 470 mA oder „aus“. | – |
| **P1b** Default + **BC-1.2-DCP** erkannt (optional) | D+/D−-Kurzschluss-Erkennung | ≤ 1,5 A, aber **nur 0,5 A garantiert bei 4,75 V**. Darüber Spannungseinbruch bis 2,0 V zulässig. | R41, R42, R45 | **D+/D− an P verdrahten.** BC-Detektor. **Eingangsspannungsregelung** (Stromrücknahme bei V_P < ≈ 4,4 V). | – |
| **P2** Rp **1,5 A** | vRd-1.5 | ≤ 1,5 A; Herabstufung ≤ 60 ms | R21, R22, R28 | Rp-Ceiling in HW | optional darunter |
| **P3** Rp **3,0 A** | vRd-3.0 | ≤ 3,0 A; Herabstufung ≤ 60 ms | wie P2 | wie P2 | – |
| **P4** Powerbank-Abschaltung bei geringem Strom | VBUS-Wegfall | – | **[A]** | – | Optional Mindestlast aus P bzw. Prioritätstausch (PO-Entscheidung) |
| **P5** FW fehlt/abgestürzt | – | wie P1–P3, nur Hardware | – | Rp-Ceiling wirkt ohne FW. Default-Fall nach PO-Entscheidung zu P1. | – |

---

## 4. Auswirkungen auf das Regelzellenkonzept

### 4.1 Frage 1: Sind 90/470/850/1420/2850 mA ausreichend konservativ?

**Statische Toleranzrechnung** **[S]**:
- INA186: Verstärkungsfehler ±1 % **[G]**, Offset ±50 µV **[G]**. Über 20 mΩ ergibt das ±2,5 mA.
- Shunt ±1 %, Referenz ±0,5 %, Teiler ±0,2 % **[A]**.
- Summe: **±2,7 % + 2,5 mA**.
- Hinzu kommt der Eigenverbrauch **vor** dem Shunt (siehe 4.2): ≤ ≈ 1,2 mA.

| Stufe | Grenzwert | Worst case [S] | Bewertung |
|---|---|---|---|
| 90 mA | 100 mA (abs. Max.) | 90 · 1,027 + 2,5 + 1,2 ≈ **96,1 mA** | Statisch knapp konform. **Keine Reserve für Dynamik.** Absenken auf **80 mA** (≈ 85,9 mA). |
| 470 mA | 500 mA | ≈ **486 mA** | ausreichend (≈ 14 mA Reserve) |
| 850 mA | 900 mA | – | **entfällt**: Die FS-Tastatur unterliegt USB 2.0 (R11, R13). Nur für BC-1.2 am USB-3-Port relevant, und dort nur für PDs (BC §1.7). |
| 1420 mA | 1,5 A | ≈ **1462 mA** | ausreichend |
| 2850 mA | 3,0 A | ≈ **2931 mA** | ausreichend |
| **fehlt** | **2,5 mA** (unverbunden, Suspend) | – | Eine „Aus“-Stufe ist nötig. Zellabschaltung per EN, nicht per Regelung. |
| **fehlt** | 500 mA PSD (P, Default) | – | 470-mA-Stufe nutzbar, falls der PO die PSD-Auslegung wählt |

**Dynamik** (der eigentliche Engpass) **[S]**:
- Nach R60 gibt es keine Mittelung. Liefert die D-Zelle in CV und springt die Last über die Grenze, überschwingt der Eingangsstrom für die Dauer der Integratorreaktion. Das kann **< 1 ms** sein **[A]**, ist aber nicht null.
- Bei **80 mA** ist das nur relevant, wenn D allein versorgt (D1/D2). Dann hält der CC-Kreis die Grenze nur, indem der Bus einbricht. Das ist sicher, führt aber zum Brownout.
- **Folgerung:** In D1/D2 muss die Firmware die Last klein halten. Die Hardware muss das Überschwingen so kurz halten, dass es über die **Eingangskapazität hinter dem Shunt** geglättet wird.
- Für die PFM-Bursts des TPS62933 (I_PEAK_MIN 0,75 A **[T]**) gilt dasselbe: Der VBUS-Strom muss über C_in so geglättet sein, dass seine Spitzen unter der Stufe liegen. Eine Messbandbreite nennt die Spezifikation nicht **[S]**.

### 4.2 Frage 2: Zusätzliche Eigenverbrauchsanteile

Der INA misst nur, was **hinter** dem Shunt fließt. Alles davor ist von der Stufe abzuziehen. Im Suspend zählt der **gesamte** VBUS-Strom (R29).

| Verbraucher | Wert | Lage | Quelle |
|---|---|---|---|
| TPS25947 eingeschaltet | 428 µA typ. / **610 µA max.** | vor Shunt | SLVSFC9C S. 9 **[G]** |
| TPS25947 Shutdown (EN low) | 4,4 µA typ. / 28,7 µA max. | vor Shunt | ebd. **[G]** |
| UV/OV-Teiler eFuse | ≈ 10–50 µA (Wahl) | vor Shunt | **[S]** |
| VBUS-Detect-Teiler zur MCU | ≈ 10–20 µA | vor Shunt | **[S]** |
| Lokaler LDO für Analogteil (siehe 4.4) | IQ ≈ 1–25 µA je nach Typ **[A]** + Last | hinter Shunt, falls möglich | – |
| INA186 | ≤ 65 µA (25 °C) / ≤ 90 µA (Temp.) | hinter Shunt | SBOS318B S. 5 **[G]** |
| OPV, Referenz (TLV431-Klasse: Mindestkatodenstrom ~0,1 mA **[A]**), Rp-Komparatoren | ≈ 0,1–0,3 mA | hinter Shunt | **[A]** |
| TPS62933 (PFM, nicht schaltend) | 12 µA **[T]** | hinter Shunt | SLUSEA4D S. 6 |
| FB-Teiler am Bus | ≈ 80 µA | Busseite, aus dem Wandlerausgang | **[S]** |
| **D+-Pull-up** 1,5 kΩ → 15 kΩ Host-Pull-down | ≈ 3,3 V / 16,5 kΩ ≈ **0,2 mA**. Zählt im Suspend nur, wenn aus VBUS versorgt (R29). | Bus | U2 §7.1.5.1, S. 141 |
| C_RPB-Leckstrom, TVS | ≪ 10 µA **[A]** | vor Shunt | – |

**Bilanz Suspend mit eingeschalteter D-Zelle** **[S]**: ≈ 0,9–1,3 mA Zellen-Overhead + 0,2 mA Pull-up. Für das übrige Gerät bleiben ≈ **1,0–1,4 mA**.
- **Bilanz mit abgeschalteter D-Zelle** (P oder Batterie versorgt): nur ≈ 30–100 µA aus VBUS. Unkritisch.
- **Empfehlung:** Im Suspend die D-Zelle abschalten, wann immer eine andere Quelle verfügbar ist.

### 4.3 Frage 3: Verhalten im Kaltstart

**Geforderter Ablauf für Anschluss D** **[S]**, abgeleitet aus R7, R8, R55–R59:

1. **Anstecken:**
   - Nur C_RPB (1–10 µF) vor der eFuse sieht VBUS direkt (R55, R56).
   - Die Rd-Widerstände sind passiv bestückt (R17).
2. **eFuse:**
   - UV-Schwelle so wählen, dass sie bei der minimalen VBUS-Spannung sicher eingeschaltet bleibt. Einschalten ≈ 3,8–4,0 V, Abschalten ≈ 3,5 V. Die Spannung kann bis 3,67 V einbrechen (R53, R54).
   - Den Ausgang per dVdt so langsam hochfahren, dass der Ladestrom der Kapazität hinter der eFuse plus Analogversorgung **≤ ≈ 20 mA** bleibt (I = C · dV/dt).
3. **Analogteil zuerst:**
   - Der lokale LDO (aus VBUS hinter der eFuse) versorgt Referenz, INA, OPV und Rp-Komparatoren.
   - **Erst wenn diese Versorgung gültig ist**, gibt ein Supervisor bzw. ein EN-Teiler den Buck frei.
4. **Buck-Soft-Start mit bereits aktiver Strombegrenzung:**
   - Default-Stufe 80 mA (bzw. Rp-Ceiling).
   - Der Bus lädt dann mit ≈ 0,1 A. 300 µF auf 3,45 V brauchen ≈ 10 ms.
5. **Zeitfenster:**
   - Ab VBUS-gültig läuft der Hardware-Timeout (≤ 1 s, R7).
   - Ohne Freigabe-Signal der Firmware (= „verbunden“) schaltet die Zelle danach ab (≤ 2,5 mA).
   - Ein Wiederanlauf erst nach erneutem VBUS-Anstieg. Alternativ ein langes Wiederholintervall. Das ist eine **PO-Entscheidung**: Ohne erneuten Anlauf bleibt ein Gerät mit defekter Firmware dunkel, bis man es neu ansteckt.
6. **Strikte 100-ms-Regel:**
   - Busgespeist dürfen ≤ 100 mA nur in den letzten 100 ms vor dem Verbinden fließen (R7). Nach dem Wortlaut muss der ESP32-S3 also **innerhalb von ≈ 100 ms nach VBUS-gültig** den Pull-up setzen, sonst sind davor nur 2,5 mA zulässig. Das ist für einen ESP32 aus dem Kaltstart nicht erreichbar, außer der ROM-Bootloader verbindet sofort.
     - Ob die USB-Serial-JTAG-Einheit des ESP32-S3 den Pull-up direkt nach dem Reset aktiviert: **[A]**, im ESP32-S3-TRM zu prüfen.
     - Ein späterer Wechsel auf USB-OTG (TinyUSB) bedeutet Trennen und Neuverbinden. Das ist zulässig, es gilt dann wieder R7/R8.
   - **Abweichungsrisiko dokumentieren:** Die Konformitätsprüfung misst Vorverbindungsströme laut U2-CT S. 1–3 in der Praxis kaum. Der Wortlaut bleibt aber verbindlich **[S]**.
7. **Ist der Bus bereits versorgt** (Batterie oder P aktiv): Die D-Zelle bleibt **aus**, bis die Firmware verbunden ist. Dann gibt es keinen Konflikt mit R7.

**Für Anschluss P** **[S]**:
- Gleicher Analog-zuerst-Ablauf.
- Das Ceiling kommt **sofort** aus der Rp-Erkennung. Beim Attach mindestens tCCDebounce abwarten (100–200 ms, R23). Bis dahin gilt die Default-Regel nach P1.

### 4.4 Frage 4: Analogversorgung nur aus dem gemeinsamen Bus?

**Für die USB-Zellen nicht zulässig** **[S]**. Begründung:

1. **Kaltstart nur mit USB:** Bus = 0 bedeutet keine Referenz und keinen INA/OPV, also keine Strombegrenzung. Es greifen nur Soft-Start und eFuse-I_LIM ≥ 0,5 A **[G]**. Das verletzt R2/R7 (100 mA bzw. 2,5 mA) und R55 bei großer Buskapazität.
2. **Buseinbruch bei Überlast oder Quellenverlust:** Die Begrenzung fällt genau dann aus, wenn sie gebraucht wird.
3. **Rp-Ceiling ohne Firmware** (R21, R35) braucht versorgte Komparatoren, bevor die Zelle Strom zieht.

**Zulässige Lösung** **[S]**:
- Jede USB-Zelle bekommt einen lokalen Analog-LDO **aus dem eigenen VBUS** (hinter der eFuse, also OVP-geschützt; Eingangsfestigkeit ≥ OVLO-Schwelle).
- Die Zellfreigabe wird an „Analogversorgung gültig“ gekoppelt.
- Ein Dioden-ODER mit dem Bus ist optional. Es darf aber **keinen** Rückstrompfad Bus → VBUS öffnen (R66).
- **Batteriezelle:** Busversorgung bleibt zulässig, denn für sie gibt es keine USB-Pflichten. Dann gilt wie bisher: Kaltstart nur mit Soft-Start-Begrenzung.

### 4.5 Frage 5: Was kann die TPS25947, was nicht?

Datenblatt SLVSFC9C, Rev. C, Mai 2026.

| USB-Anforderung | TPS25947 | Beleg / Bemerkung |
|---|---|---|
| Keine Rückspeisung auf VBUS (R66, R67) | **erfüllt**: echte Rückstromsperre, Back-to-Back-FETs, Schwelle −22…−36 mV, t_RCB 1 µs **[T]** | S. 10–11, 35. Restleckstrom 10,1 µA **[T]** bei 21,5 V. Bei ≈ 3,4 V geringer **[A]**. |
| Schutz gegen Überspannung bei nicht konformen Quellen | **erfüllt**: OVLO einstellbar (1,183–1,223 V Schwelle) **[G]**, Abschaltung 1,2 µs **[T]**; IN bis 23 V Betrieb, 28 V abs. max. **[G]** | S. 7–11 |
| UVLO / Betrieb bis 3,67 V (R53, R54) | **erfüllt**, wenn die Schwelle passend gelegt ist (EN/UVLO 1,183–1,223 V **[G]**). VIN min. 2,7 V **[G]**. | S. 8–9 |
| Einschaltsteuerung hinter C_RPB (R55, R58) | **erfüllt**: dVdt einstellbar (C_dVdt = 2000 / SR [pF, V/ms]) | S. 11, 29–30 |
| Stromgrenze 100 mA / 500 mA (R2, R3) | **nicht erfüllt**: I_LIM 0,5–6 A, ±10 % erst > 1 A **[G]**. ITIMER erlaubt kurz 2 × I_LIM **[T]**. | S. 1, 9–11, 30–34 |
| 2,5 mA Suspend / unverbunden (R7, R29) | **nicht als Begrenzung**. Nur Abschaltung über EN (Shutdown 28,7 µA max. **[G]**). Eigenverbrauch eingeschaltet 0,61 mA max. **[G]**. | S. 9 |
| Strommessung für den CC-Kreis | **ungeeignet unter ≈ 1 A**: ILM ±6 % erst ≥ 1 A **[G]**. Für 80/470 mA ist der INA nötig. | S. 1, 10 |
| Rp-/CC-Auswertung, tSinkAdj (R21, R22) | **nicht vorhanden** | – |
| BC-1.2-Erkennung | **nicht vorhanden** | – |
| VBUS-Detect für den Pull-up (R68) | **nicht als Ausgang**. Der PG/FLT-Pin (je Variante) kann mitbenutzt werden **[A]**. Sonst ein eigener Teiler. | S. 4 |
| Firmware-Ausfall | **nicht erkennbar**. Kann aber per EN durch eine Keep-Alive-Schaltung abgeschaltet werden. | – |

**Fazit:** Die TPS25947 ist ein geeignetes **Schutz- und Schaltelement** (Rückstrom, OVP, UV, Inrush, harte Notgrenze). Sie ist **kein** Element zur USB-Stromkonformität.

### 4.6 Frage 6: Welche USB-Eigenschaften brauchen zusätzliche Hardware?

| Nr. | Funktion | Warum | Umfang [S]/[A] |
|---|---|---|---|
| H1 | **Rp-Erkennung je Anschluss** (CC1 und CC2, je zwei Schwellen) mit Hardware-Ceiling auf I_soll | R21, R22, R35; muss ohne FW wirken | 2 Ports × 2 CC × 2 Schwellen. Komparatoren **hochohmig**: Rd muss inkl. aller Lasten bei 5,1 kΩ ±10 % bleiben (R18). Mittelung von CC1/CC2 über Widerstände ist **nicht zulässig** **[S]**. Alternative: ADC der MCU, dann aber firmwareabhängig. |
| H2 | **Lokale Analogversorgung aus VBUS** je USB-Zelle + Freigabekopplung | Frage 4 | LDO + Supervisor bzw. EN-Teiler |
| H3 | **VBUS-Detect** D und P zur MCU | R68 (Pull-up), D10, P0 | Teiler + ggf. Schmitt-Trigger. Eigenverbrauch einplanen. |
| H4 | **Aus-Zustand und Startfenster-Timeout** der D-Zelle | R7, R29; FW fehlt | RC-Monoflop ab VBUS-gültig, das die Freigabe ≤ 1 s hält |
| H5 | **Keep-Alive-Rückfall** (retriggerbare Freigabe, z. B. AC-gekoppelter Takt) | D9: abgestürzte FW mit aktivem Pull-up | ein Monoflop/RC pro Zelle. Rückfall auf ≤ 80 mA oder aus (PO-Entscheidung). |
| H6 | **Eingangsspannungsregelung** (Strom zurücknehmen bei V_VBUS < Schwelle) | BC-DCP darf über 0,5 A einbrechen (R41). Schwache Powerbanks und Kabel **[A]**. | Zweiter Fehlerverstärker im gleichen Integrator: Dioden-ODER der Stromabweichung und der Unterspannungsabweichung. Geringer Mehraufwand, macht die Zelle robuster. |
| H7 | **BC-1.2-Erkennung** (optional, nur nach PO-Entscheidung) | P1b, D8; Anwendbarkeit [I] | D+/D− an P verdrahten. Detektor-IC oder MCU mit V_DP_SRC 0,5–0,7 V, Vergleich mit V_DAT_REF 0,25–0,4 V (BC Tab. 5-1, S. 44). DCD-Timer Pflicht (R44). |
| H8 | **Eingangskapazitäten** nach USB | R55–R57 | 1–10 µF direkt an VBUS (vor eFuse). Alles Weitere hinter dVdt-gesteuerter eFuse. |
| H9 | **Glättung des Eingangsstroms** hinter dem Shunt | R60; PFM-Bursts 0,75 A **[T]** | ausreichendes C_in zwischen Shunt und Buck **[N]** |

---

## 5. Konsequenzen und Korrekturbedarf an der Konzeptstudie

Die Konzeptstudie wird gemäß Auftrag **nicht geändert**. Diese Punkte wären bei einer Überarbeitung einzuarbeiten **[S]**:

1. **USB-Eingangsbereich** 4,4–5,25 V → **≈ 4,0–5,5 V statisch, 3,67 V transient** (R49–R54). Der TPS62933 bleibt geeignet: UVLO fallend 3,1–3,5 V, steigend max. 3,8 V **[G]**. Das Wiederanlaufen nach einem Transienten unter 3,5 V ist zu prüfen.
2. **Stromstufen:**
   - 90 → **80 mA**.
   - **850 mA streichen.**
   - „Aus“ und Startfenster-Timeout ergänzen.
   - Die Firmware-Stufen hängen am USB-Zustand (D1–D9), nicht nur an Rp.
3. **Analogversorgung der USB-Zellen aus dem eigenen VBUS** statt aus dem Bus (4.4).
4. **Rp-Erkennung:** Die Konzeptstudie nennt „ein Rp-Komparator pro USB-Port“. Nötig sind aber **CC1 und CC2 getrennt mit je zwei Schwellen**. Die Erkennung muss hochohmig sein, denn Rd muss einschließlich aller Lasten 5,1 kΩ ±10 % bleiben (R18). Eine Widerstandsmittelung von CC1 und CC2 ist deshalb unzulässig.
5. **Suspend:** Die D-Zelle wird abgeschaltet, nicht auf 2,5 mA geregelt. Bei Type-C 1,5/3,0 A entfällt die Suspend-Pflicht (R35).
6. **Neue Zusatzfunktionen:** Keep-Alive-Rückfall (H5) und Eingangsspannungsregelung (H6).
7. **Firmware-Pflichten** als Teil der Sicherheitsarchitektur dokumentieren:
   - Pull-up nur bei VBUS,
   - Stufenanhebung erst nach SET_CONFIGURATION,
   - Rücksetzen bei Bus-Reset,
   - Suspend binnen 10 ms,
   - Remote-Wakeup-Reihenfolge.

---

## 6. Offene Entscheidungen für den Product Owner

1. **Anschluss P bei Default-Rp:**
   - (a) PSD-Auslegung, 500 mA (R25–R27), oder
   - (b) BC-1.2-DCP-Erkennung, bis 1,5 A mit Spannungseinbruch, Anwendbarkeit [I], oder
   - (c) streng, P ist an Default-Quellen nicht nutzbar.
2. **Busgespeiste Hubs an D:** bMaxPower ≤ 100 mA melden (immer konform, weniger USB-Leistung) oder 500 mA melden (am busgespeisten Hub unkonfiguriert, als HID funktionslos **[A]**), oder Re-Enumeration.
3. **Firmware tot / Startfenster-Timeout:** nach Ablauf dauerhaft aus, bis neu angesteckt wird, oder periodischer Wiederanlauf. Letzterer überschreitet den 2,5-mA-Mittelwert.
4. **Strikte 100-ms-Regel vor dem Verbinden (R7):** erfüllen (ROM-/Bootzeit des ESP32-S3 prüfen) oder als dokumentierte Abweichung akzeptieren.
5. **Powerbank-Abschaltung (R48):** hinnehmen oder eine Mindestlast bzw. Prioritätsoption für P vorsehen.

---

## 7. Grenzen dieser Prüfung

- **Nicht ausgewertet:**
  - USB PD (nicht verwendet),
  - USB4,
  - die BC-1.2-Kapitel 3 (Detektionsalgorithmen im Detail) und 6 (ACA),
  - die Konformitätsprüfvorschriften (Compliance Test Specifications) der USB-IF. Die konkrete Messpraxis, z. B. die Messbandbreite für „absolute Maximum“, ist deshalb **nicht** belegt.
- **Tabellenwerte** aus PDF-Textextraktion. Spaltenzuordnung (Min/Max) aus dem Textfluss. Vor einer Freigabe ist ein Gegenlesen der zitierten Tabellen im Original-PDF empfohlen, besonders U2 Tab. 7-7, TC Tab. 4-27/4-28/4-32/4-34/4-36 und BC Tab. 5-1/5-2.
- **USB 2.0 Kap. 11** (Hub-Details) wurde nur für die Port-Stromgrenzen herangezogen.
- **ESP32-S3** (Pull-up-Verhalten nach Reset, BC-1.2-Unterstützung) ist **nicht** geprüft **[A]**.
- **Keine Simulation, keine Bauteilauswahl.** Die genannten Bauteildaten stammen aus der Konzeptstudie bzw. deren Datenblattprüfung.

### Arbeitsdateien

Die heruntergeladenen Spezifikationspakete, die Textauszüge und der PDF-Extraktor liegen nur lokal beim Bearbeiter und gehören nicht ins Repo. Die USB-IF-Dokumente dürfen nur unter den Bedingungen der USB-IF weitergegeben werden.
