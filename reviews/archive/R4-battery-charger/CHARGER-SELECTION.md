# Ladecontroller für quja'

Stand: 07.12.2026. Grundlage ist [BATTERY-SELECTION.md](BATTERY-SELECTION.md).
Verglichen werden nur 1S-LiFePO₄-taugliche Controller mit 3,65-V-Option,
Temperaturüberwachung und dokumentierter Abschaltlogik.

**Aktualisierungsstand:** Die frühere Präferenz für den BQ25186 ist nach der
Reset-Sicherheitsprüfung **überholt**. Der BQ25186 wird in diesem Dokument nicht
mehr als bevorzugte Lösung geführt. Die nachfolgende LTC4098-3.6-Prüfung ergänzt
und ersetzt die frühere Auswahlbewertung, ohne einen Schaltplan festzulegen.

## Kurzfazit

**[ÜBERHOLT] Empfehlung für die nächste technische Prüfung: BQ25186 statt BQ25185.** Er
behält die kleine lineare Power-Path-Lösung bei, erlaubt 3,65 V in 10-mV-Schritten,
I²C-Programmierung, USB-/Eingangsstrombegrenzung und einen auf bis zu 720 min
auslegbaren Sicherheitstimer. Der BQ25185 bleibt die einfachere, günstigere
Fallback-Option, ist mit seinem aktuellen 360-min-Timer für langsames Laden eines
3.0–4.0-Ah-Packs jedoch knapp.

Ein Schaltregler ist thermisch klar besser, aber für quja' voraussichtlich nur
dann wirtschaftlich, wenn regelmäßig mit etwa 0,8–1,0 A geladen werden muss oder
die Wärmeabfuhr der linearen Lösung nicht ausreicht. Der zusätzliche Induktor,
Strommesswiderstand, Power-Path-Bauteile, Layoutaufwand und EMI-Prüfung sprechen
gegen ihn als Standardlösung.

## Vergleich

| Controller | Topologie / Power Path | LiFePO₄ / 3,65 V | USB-/Lastanpassung | NTC / Timer | Bewertung für quja' |
|---|---|---|---|---|---|
| **TI BQ25185**; [Datenblatt](https://www.ti.com/lit/ds/symlink/bq25185.pdf) | Linear, integrierter BATFET und SYS-Power-Path; Akku- und Adapterbetrieb | Ja, 3,65 V; 5 mA–1 A | Eingangslimit und VINDPM; geeignet für begrenzte USB-Quellen | 10 kΩ, β(25/85)=3435 K; aktueller Sicherheitstimer 360 min, Vorladung 25 % davon | Kleinste und wahrscheinlich billigste Lösung. Für 3000–4000 mAh bei 0,2–0,3C Timer-/Ladezeitrisiko; thermisch bei 1 A bis etwa 1,8 W worst case. |
| **TI BQ25186**; [Datenblatt](https://www.ti.com/lit/ds/symlink/bq25186.pdf) | Linear, integrierter BATFET und SYS-Power-Path; Akku- und Adapterbetrieb | Ja, 3,5–4,65 V in 10-mV-Schritten, daher 3,65 V | I²C-Stromsetzung, Eingangslimit, VINDPM und DPPM; expliziter Betrieb ohne Akku ist im Datenblatt gezeigt | Konfigurierbare JEITA-NTC-Schwellen; 180–720 min, optional 2×-Timer bei DPM/thermischer Reduktion | **Beste einheitliche Lösung.** Nur 10-Pin-WSON, wenige externe Bauteile; I²C-Initialisierung und stabile Defaultwerte erforderlich. |
| **TI BQ24172**; [Datenblatt](https://www.ti.com/lit/ds/symlink/bq24172.pdf) | Synchroner Buck, Power-Path-Selector; externe Eingangs-/Batterie-FETs und Induktor erforderlich | FB erlaubt 3,65 V hardwareseitig; LiFePO₄-Anwendung muss wegen des allgemeinen Li-Ion-Datenblatts konkret validiert werden | DPM und präzise Eingangsstromregelung; gut für schwache USB-Quellen | NTC Hot/Cold, programmierbarer TTC-Sicherheitstimer; Akkuerkennung | **Thermisch beste Alternative**, bis ca. 94 % Wirkungsgrad. 24-Pin-VQFN, externe FETs, 10-mΩ-Sense, Induktor und mehr Layout-/EMI-Risiko; voraussichtlich teurer bei JLCPCB. |
| **TI BQ25171-Q1**; [Datenblatt](https://www.ti.com/lit/ds/symlink/bq25171-q1.pdf) | Linear, kein integrierter echter System-Power-Path; Last parallel zu Akku möglich | LiFePO₄, VSET ab 3,5 V; 3,65 V prinzipiell einstellbar | Keine vergleichbare USB-DPM-/Power-Path-Regelung; Last reduziert direkt den Ladestrom | NTC, 30-min Vorladung, 10-h Fast-Charge-Timer; 10-kΩ-NTC/103AT empfohlen | Einfacher 16-/20-Pin-Fallback, aber für quja' wegen Akkuentnahme, Betrieb ohne Akku und sauberem Power Path **nicht bevorzugt**. |

## Ladezeit, USB-Leistung und Wärme

Bei 5 V Eingang und linearer Ladung wird die Differenz zwischen Eingang und
Akku in Wärme umgesetzt. Näherungsweise entstehen bei 3,2 V Akku:

- 0,5 A: etwa 0,9 W im Ladepfad,
- 0,75 A: etwa 1,35 W,
- 1,0 A: etwa 1,8 W,

jeweils vor Berücksichtigung von Strombegrenzung und thermischer Regelung. Ein
Schaltregler reduziert diese Verlustleistung deutlich, erzeugt aber Schalt- und
EMI-Aufwand.

Für die qualifizierten Pack-Richtwerte ergibt sich bei konstantem Ladestrom
ohne CV-Auslauf ungefähr:

| Pack | 0,5 A | 0,75 A | 1,0 A |
|---|---:|---:|---:|
| 1500 mAh | 3,0 h | 2,0 h | 1,5 h |
| 3000 mAh | 6,0 h | 4,0 h | 3,0 h |
| 3800–4000 mAh | 7,6–8,0 h | 5,1–5,3 h | nicht für jeden Pack zulässig |

CV-Auslauf, Systemlast, USB-Suspend/DPM und thermische Stromreduktion kommen
hinzu. Der BQ25185-Timer von 360 min ist daher bei 3000–4000 mAh mit 0,5 A
nicht ausreichend robust. Der BQ25186 sollte mit mindestens 6 h, bei stark
begrenztem Strom mit 12 h beziehungsweise aktiviertem 2×-Timer validiert werden.

## Eine Hardware für mehrere Akkupacks

Eine einheitliche Hardware ist möglich, wenn alle freigegebenen Packs dieselben
elektrischen Schnittstellen liefern:

- 1S LiFePO₄, 3,65 V Ladeschluss;
- NTC 10 kΩ bei 25 °C mit β nahe 3435 K oder dokumentierter Anpassung;
- gleiche Polarität und verpolungssicherer Stecker;
- Pack-PCM mit abgestimmten Überstrom-/Kurzschlussgrenzen;
- ein gemeinsamer, konservativer maximaler Ladestrom.

Eine Pack-Identifikation ist für die reine Sicherheit nicht erforderlich, wenn
die Hardware auf den kleinsten zulässigen Pack begrenzt wird. Für schnelle und
timerfeste Ladung ist sie jedoch sinnvoll: Ein verifiziertes Pack-Profil kann
Ladestrom, Timer und NTC-Grenzen setzen. Die Freigabe darf nicht allein aus
einem ungesicherten Widerstand oder Stecker abgeleitet werden; unbekanntes oder
inkonsistentes Pack muss auf sicheren, niedrigen Ladestrom oder Ladestopp fallen.

Praktischer Kompromiss: BQ25186 mit sicherem Default von 0,5–0,75 A, danach
explizite kabelgebundene Pack-Freigabe für 1,0 A nur bei Packs, deren Datenblatt
und NTC/PCM-Nachweise vorliegen. Die BQ25186-Konfiguration muss gegen Reset,
fehlende Firmware und Akkuwechsel hardwareseitig sicher bleiben.

## Kosten- und Auswahlentscheidung

- **BQ25185:** niedrigste Integrations- und Softwarekosten, aber Timer- und
  Verlustleistungsnachteil.
- **[ÜBERHOLT] BQ25186:** Die frühere Präferenz als beste Gesamtlösung gilt
  wegen des 4,20-V-Reset-Defaults nicht mehr.
- **BQ24172:** nur als thermische Sondervariante weiterverfolgen; die größere
  BOM und die externe Power-Path-Stufe machen die JLCPCB-Kosten voraussichtlich
  höher.
- **BQ25171-Q1:** nicht als quja'-Standard vorsehen, da der erforderliche
  System-Power-Path fehlt.

Vor einer Schaltplanentscheidung sind mit realen Packs zu prüfen: USB-Strom vor
und nach Enumeration, Ladezeit bis CV/Termination, DPM-Verhalten mit Tastatur-
Last, IC-Temperatur, Akkuentnahme während Ladebetrieb, NTC-Steckerfehler und
Timerablauf bei 1500-, 3000- und 3800-mAh-Profilen.

## Gezielte Sicherheitsprüfung BQ25186

### Kritischer Befund: Reset-Default ist nicht LiFePO₄-sicher

Der BQ25186 speichert die Ladeparameter nur solange VIN beziehungsweise VBAT
oberhalb der jeweiligen Unterspannungsschwellen bleiben. Beim Einschalten,
Register-Reset und Watchdog-Reset werden die beschreibbaren Register auf ihre
Defaults zurückgesetzt. Der Resetwert von `VBAT_CTRL` ist `0x46`; mit
`VBATREG = 3,5 V + Code × 10 mV` entspricht das **4,20 V**, nicht 3,65 V.
`CHG_DIS` steht im Resetwert außerdem auf Laden freigegeben. [TI-Datenblatt](https://www.ti.com/lit/ds/symlink/bq25186.pdf)

Das ist für einen LiFePO₄-Pack ein Ausschlusskriterium, solange keine
unabhängige Hardware verhindert, dass nach einem Reset geladen wird.

| Ereignis | Verhalten des BQ25186 | Sicherheitsbewertung |
|---|---|---|
| Einschalten | Register-Defaults, einschließlich 4,20-V-Ladeschluss; `/CE` ist intern mit etwa 5 MΩ nach Low gezogen und aktiviert Laden bei gültigem VIN | **Nicht als LiFePO₄-Default verwendbar** |
| Register-Reset | Alle R/W-Register zurück auf Default; Laden bleibt freigegeben und 4,20 V werden ausgewählt | **Kritisch** |
| Watchdog-Reset | Nach 40/160 s ohne I²C-Transaktion je nach Einstellung: Register-Reset oder Hardware-Reset; Hardware-Reset schaltet FETs zunächst aus, setzt danach aber Defaults und schaltet sie wieder ein | ESP32-Ausfall kann anschließend 4,20-V-Laden auslösen |
| I²C-Ausfall | Kein sicherer Hold-last-value-Mechanismus; Parameter bleiben zunächst erhalten, bis ein Reset/Power-Cycle erfolgt | Kommunikationsfehler allein genügt nicht als sichere Abschaltung |
| ESP32-Ausfall | Watchdog kann resetten; die resultierenden Defaults sind für LiFePO₄ falsch | Nicht ausreichend ausfallsicher |
| `/CE` high | Deaktiviert den Ladevorgang hardwareseitig; `/CE` low oder offen aktiviert ihn | Als externe Ladefreigabe brauchbar, aber nur mit definiertem Pull-up und sicherem Fehlerzustand |
| Akkuentnahme / Wiedereinsetzen | Power-Path und Ladezustandsautomat erkennen gültige BAT-Bedingungen; der Ladevorgang kann bei gültigem VIN erneut beginnen | Funktional geeignet, aber Reset-/Defaultproblem bleibt bestehen |
| Tastatur ausgeschaltet | Laden kann grundsätzlich ohne reguläre Tastatur-Firmware erfolgen | Nur sicher, wenn die Ladeparameter bereits hardwareseitig sicher sind |

Der BQ25186 besitzt keine externe Pin-Konfiguration für 3,65 V und keinen
analogen unabhängigen 3,65-V-Spannungsbegrenzer. Ein `/CE`-Gatter kann den
Ladevorgang sperren, ersetzt aber keine sichere Spannungsregelung. Eine externe
Komparatorschaltung würde den BQ25186 bei 4,20 V nur hart abschalten und wäre
kein sauberer LiFePO₄-Ladecontroller.

### Konservativer 500-mA-Betrieb und Sicherheitstimer

500 mA ist als gemeinsamer Ladestrom für die qualifizierten Packs plausibel.
Der BQ25186 bietet dafür einen Resetwert von 500 mA für das Eingangs-Limit,
aber der Fast-Charge-Strom muss per I²C gesetzt werden. Der Timer-Resetwert
beträgt 6 h; 3 h, 6 h und 12 h sind konfigurierbar. `2XTMR_EN` verlangsamt den
Timer nur bei DPM, VINDPM, thermischer Regelung oder bestimmten NTC-Zuständen;
bei Precharge und TS_Cool gilt diese Verlängerung nicht. [Timer- und Registerbeschreibung](https://www.ti.com/lit/ds/symlink/bq25186.pdf)

Für 3.000–4.000 mAh sind 6 h bei 500 mA wegen CV-Auslauf, USB-DPM und
Systemlast nicht belastbar. 12 h ist der sachgerechte Sicherheits-Timer, aber
ebenfalls nur nach Messung mit den freigegebenen Packs.

### Vergleich mit hardwarekonfiguriertem BQ25185

Der BQ25185 setzt 3,65 V über `ILIM/VSET` und etwa 500 mA über externe
Widerstände hardwareseitig fest. Damit gibt es keine I²C-Initialisierung und
keinen Reset auf 4,20 V; `/CE` kann als unabhängige Ladefreigabe verwendet
werden. Er lädt daher auch bei ausgeschalteter oder ausgefallener Tastatur
mit einem sicheren Spannungs-Default. [BQ25185-Datenblatt](https://www.ti.com/lit/ds/symlink/bq25185.pdf)

Der Nachteil bleibt der feste **360-min-Sicherheitstimer**; TI hat diesen Wert
gegenüber einer früheren 720-min-Angabe reduziert. Für 1.500 mAh ist er
geeignet, für 3.000–4.000 mAh bei 500 mA jedoch nicht robust. Der BQ25185 ist
somit sicherer gegen Reset-Fehler, aber keine vollständige Lösung für den
gesamten Kapazitätsbereich.

### Begründete Empfehlung

1. **BQ25186 nicht unverändert als Standard einsetzen.** Ein I²C-Write beim
   Einschalten und ein ESP32-Watchdog reichen wegen des 4,20-V-Reset-Defaults
   nicht aus.
2. Der BQ25186 wäre nur mit zusätzlicher, immer aktiver Hardware zulässig, die
   `/CE` bei jedem Einschalten, Reset, Watchdog- und Hostfehler sicher high hält
   und Laden erst nach verifizierter 3,65-V-/500-mA-Konfiguration freigibt. Das
   macht die Lösung abhängig von einer zusätzlichen Steuer-/Supervisorlogik und
   widerspricht dem Ziel des firmwareunabhängigen Ladens.
3. **Für die nächste Hardwareprüfung ist der hardwarekonfigurierte BQ25185 die
   sicherheitstechnisch bessere Basis**, sofern zunächst 1.500-mAh-Packs oder
   eine externe, ausdrücklich qualifizierte Timerstrategie vorgesehen werden.
   Für 3.000–4.000 mAh bleibt der 360-min-Timer ein offener Ausschluss- bzw.
   Validierungspunkt; der BQ25185 bietet selbst keinen längeren Timer.

Eine Pack-Identifikation ist für die Sicherheitsfreigabe nicht erforderlich,
wenn alle Packs mit 500 mA, 3,65 V und derselben NTC-Kennlinie betrieben werden.
Die offene Frage ist damit nicht die Pack-ID, sondern die Wahl eines Controllers
mit **hardwarefestem LiFePO₄-Spannungsdefault und ausreichend langem Timer**.

## Varianten A/B: hardwarekonfigurierte Ladebaugruppen

Diese Ergänzung bewertet die vollständige Ladebaugruppe einschließlich
Power-Path, USB-Strombegrenzung, Strommessung, NTC-Netzwerk, Timer, Induktor,
FETs, Kondensatoren, Widerständen und Schutzbeschaltung. Kosten sind grobe
Kleinserien-Schätzungen für Bauteile plus Bestückung bei JLCPCB, ohne Platine,
Stecker und Versand; die tatsächliche LCSC/JLCPCB-Auswahl ist vor dem Layout zu
bestätigen.

### Variante A: BQ25185, 500 mA, begrenzte Packkapazität

Der BQ25185 setzt 3,65 V über `ILIM/VSET` und den Ladestrom über `ISET`
hardwareseitig. Damit bleiben Spannung und Strom auch bei Firmware-, I²C- oder
Reset-Problemen unverändert. Power Path, USB-Eingangslimit, VINDPM, NTC und
Akkuerkennung sind integriert; Laden bei ausgeschalteter Tastatur ist möglich.
Der 5-V-Eingang hat allerdings nur begrenzte Reserve gegenüber Kabelabfall.

Bei 500 mA ist 1.500 mAh mit etwa 3,5–4,5 h realistisch. 3.000 mAh benötigen
etwa 6,5–8 h und überschreiten damit den festen 360-min-Timer; 3.800–4.000 mAh
sind nicht freigabefähig. Daraus folgt eine sinnvolle harte Kapazitätsgrenze von
etwa **1.500 mAh**, höchstens etwa 2.000 mAh nach Messung.

Die Verlustleistung liegt bei 5 V und 3,2 V Akku näherungsweise bei 0,9 W im
CC-Betrieb; Kabelabfall reduziert die verfügbare Ladeleistung und kann die
Ladezeit verlängern. Die Baugruppe benötigt typischerweise etwa 6–8 passive
Bauteilpositionen plus Akku-NTC und Stecker, ungefähr 5–7 unterschiedliche
Bauteiltypen. Eine Kleinserien-Schätzung liegt bei **ca. 3–6 EUR pro
bestückter Ladebaugruppe**. Der BQ25185 ist bei LCSC gelistet; JLCPCB-Feeder,
Bestückbarkeit und Preis sind vorab zu bestätigen. [LCSC-Kategorielisting](https://www.lcsc.com/category/1616.html)

### Variante B1: BQ24172, hardwarekonfigurierter Schaltregler

Der BQ24172 regelt die Akkuspannung über einen externen FB-Teiler; 3,65 V ist
damit hardwareseitig festlegbar und nicht resetabhängig. Der TTC-Kondensator
setzt einen nicht abzuschaltenden Fast-Charge-Timer von 1–10 h; die Vorladung
hat einen festen 30-min-Timer. Das TTC darf nicht auf einen Deaktivierungspegel
gelegt werden. DPM begrenzt den Eingangsstrom, der Power-Path-Selector trennt
Adapter und Akku, und die dokumentierte Akkuerkennung behandelt Entnahme und
Wiedereinsetzen. [TI-Datenblatt](https://www.ti.com/lit/ds/symlink/bq24172.pdf)

Für 500 mA ist ein 20-mΩ-Strommesswiderstand erforderlich; 5-V-USB ist innerhalb
der 4,5-V-Untergrenze nur mit kurzem beziehungsweise ausreichend niederohmigem
Kabel belastbar. Mit 5,0 V am IC und 3,2 V Akku sind etwa 85–90 % Wirkungsgrad
realistisch, also grob 0,2–0,3 W Verlust bei 500 mA. Ladezeiten liegen bei
1.500 mAh bei etwa 3,5–4,5 h, bei 3.000 mAh bei 6,5–8 h und bei 4.000 mAh bei
8,5–10,5 h. Ein 10-h-Timer ist für die größte Packklasse knapp; die reale
CV-Phase und USB-DPM müssen dafür nachgewiesen werden.

Die vollständige Baugruppe benötigt zusätzlich zum IC mindestens Induktor,
20-mΩ-Sense, zwei Eingangs-/Power-Path-FETs, Batterie-FET, FB-Teiler,
TTC-Kondensator, NTC-Teiler, Eingangsstrommessung, mehrere Entkopplungen und
Schutz-/Gate-Bauteile: grob **20–30 Positionen und 12–16 Bauteiltypen**.
Der BQ24172 ist bei LCSC gelistet, aber alt und nicht in jedem JLCPCB-Setup
gleich gut verfügbar. Grobe Kleinserienkosten: **ca. 8–14 EUR bestückt**.
Der höhere Bestückungs-, Layout- und EMI-Aufwand ist gegenüber BQ25185 deutlich.
[LCSC-BQ24172](https://www.lcsc.com/es/product-detail/C73368.html)

### Variante B2: TI BQ24105-Q1, hardwarekonfigurierter Schaltregler

Der BQ24105-Q1 besitzt integrierte Schalt-FETs, Power Path, NTC, Akkuerkennung
und einen TTC-Timer von etwa 25–572 min. Für LiFePO₄ nennt TI ausdrücklich eine
3,6-V-Anwendung; 3,65 V ist über den FB-Teiler zwar hardwareseitig einstellbar,
aber nicht die im LiFePO₄-Beispiel empfohlene Spannung. [TI-LiFePO₄-Anwendung](https://www.ti.com/lit/ds/symlink/bq24105-q1.pdf)

Damit ist der BQ24105-Q1 für die verbindliche 3,65-V-Anforderung nur ein
**eingeschränkt geeigneter Vergleichskandidat**. Bei 500 mA sind etwa 3,5–4,5 h
für 1.500 mAh und 7–9 h für 3.000 mAh realistisch; 4.000 mAh benötigen etwa
9–12 h und liegen außerhalb des maximalen Timers. Die thermische Verlustleistung
liegt grob bei 0,25–0,4 W.

Die Baugruppe braucht etwa **14–22 Positionen und 10–14 Bauteiltypen**; wegen
externer Strommessung, Induktor, Timer- und FB-Netzwerk ist sie deutlich
aufwendiger als BQ25185. LCSC führt den IC, eine JLCPCB-Bestückung ist jedoch
wegen des älteren QFN-Teils und der vielen passiven Werte vorab zu prüfen.
Schätzung: **ca. 7–12 EUR bestückt**. [LCSC/Distributor-Hinweis](https://www.digipart.com/part/BQ24105IRHLRQ1)

### Vergleich mit LTC4098-3.6 als Hersteller-Alternative

Der LTC4098-3.6 von Analog Devices ist ein eigenständiger USB-PowerPath-
LiFePO₄-Lader mit hardwarefesten **3,60 V**, USB-Eingangsstromregelung,
NTC-Überwachung, Akkuentnahme-/Instant-on-Verhalten und unabhängigen
Schutzfunktionen. Der Timer beendet die Ladung eine Stunde nach Erreichen der
Floatspannung; er muss nicht per Firmware zurückgesetzt werden. [ADI-Datenblatt und Produktseite](https://www.analog.com/en/products/ltc4098-3.6.html)

Er ist thermisch attraktiv und für USB besonders passend, erfüllt aber die
verbindliche 3,65-Vorgabe nicht exakt. Der feste 3,60-V-Wert bedeutet zudem
leicht reduzierte nutzbare Packkapazität. Die Baugruppe liegt grob bei **16–24
Positionen und 10–14 Bauteiltypen**, etwa **7–13 EUR bestückt**; LCSC führt das
Teil (C687318), die JLCPCB-Verfügbarkeit ist zu bestätigen. [LCSC-LTC4098-3.6](https://www.lcsc.com/product-detail/C687318.html)

### Ergebnis

| Lösung | Kapazitätsbereich ohne Pack-ID | Timer | Wärme | vollständige Baugruppe | Entscheidung |
|---|---:|---|---|---|---|
| BQ25185, 500 mA | sicher etwa bis 1.500 mAh | fest 6 h | hoch, ca. 0,9 W | klein, ca. 3–6 EUR | **Variante A bevorzugt**, wenn die Kapazität begrenzt wird |
| BQ24172, 500 mA | etwa 1.500–3.800 mAh nach Messung | 1–10 h, Hardware-TTC | niedrig, ca. 0,2–0,3 W | groß, ca. 8–14 EUR | technisch stärkste B-Option, aber 5-V-Reserve und LiFePO₄-Validierung offen |
| BQ24105-Q1 | etwa bis 3.000 mAh | 25–572 min | niedrig | mittel/groß, ca. 7–12 EUR | wegen Timer und 3,6-V-LiFePO₄-Vorgabe nicht ausreichend |
| LTC4098-3.6 | etwa 1.500–4.000 mAh | 1 h nach Float | niedrig | mittel/groß, ca. 7–13 EUR | nur bei Freigabe von 3,60 V weiterverfolgen |

**Empfehlung:** Für die aktuelle Anforderung ist **Variante A mit BQ25185 und
einer harten Grenze von 1.500 mAh** die einfachste und sicherste Lösung. Soll
der größere 3.000–4.000-mAh-Pack ohne Pack-ID unterstützt werden, ist der
BQ24172 die aussichtsreichste hardwarekonfigurierte Schaltreglerbasis, aber nur
nach Nachweis von 5-V-Kabelreserve, 3,65-V-LiFePO₄-Eignung, Timerreserve und
vollständiger JLCPCB-BOM. Eine Änderung der Architektur oder ein Schaltplan ist
damit noch nicht beschlossen.

## LTC4098-3.6 gegenüber BQ25185

### 1. 3,60 V, Kapazität und Lebensdauer

Der LTC4098-3.6 regelt hardwarefest auf 3,600 V mit ±0,5 % spezifizierter
Regelgenauigkeit. Das ist für LiFePO₄ nur dann freizugeben, wenn der konkrete
Packhersteller 3,60 V ausdrücklich als Ladeschluss zulässt. [ADI-Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/409836f.pdf)

Eine allgemeingültige Kapazitätsdifferenz zwischen 3,60 V und 3,65 V gibt es
nicht. Bei typischen 1S-LiFePO₄-Zellen liegt die zusätzliche Ladungsmenge im
letzten Spannungsbereich nahe der Ladeknicke; als technische Planungsannahme
sind bei 20–25 °C und moderatem Ladestrom etwa **0–5 % weniger entnehmbare
Kapazität** bei 3,60 V plausibel. Das ist keine Herstellerzusage: Zelltyp,
Ladestrom, Temperatur und Entladeschlussspannung können den Unterschied deutlich
vergrößern. Für quja' ist daher der jeweilige Hersteller-Entladekurve oder ein
Kapazitätstest bei 3,60 V maßgeblich.

Die niedrigere Spannung reduziert die Zeit im oberen Ladezustandsbereich und
verringert damit typischerweise die Belastung der Zelle; Vorteile bei Alterung,
Lagerung und Sicherheitsmarge sind plausibel. Ein Pack-PCM sollte bei 3,60 V
normalerweise nicht in seine Überladeschwelle laufen. Erwartet werden deshalb
keine Probleme mit Überlade-, Überstrom- oder Kurzschlussschutz; die Freigabe
bleibt trotzdem packabhängig, insbesondere wenn der Hersteller eine höhere
Mindest-Ladespannung für die interne Schutzlogik verlangt.

### 2. Exaktes Timerverhalten

Der LTC4098-3.6 hat keinen Gesamt-Ladetimer, der ab dem Einstecken von USB
läuft. Der Ablauf ist:

- Unter etwa 2,85 V gilt der Akku als nicht ansprechender Akku. Bleibt die
  Spannung dort 30 Minuten, wird der Ladevorgang als Bad Battery beendet.
- Oberhalb dieses Bereichs lädt der Controller mit Konstantstrom, soweit die
  verfügbare USB-Leistung reicht. DPM beziehungsweise die Systemlast reduzieren
  den tatsächlichen Akkustrom, ohne einen Firmware-Timer zu benötigen.
- Erst wenn BAT 3,600 V erreicht, beginnt der **separate 1-h-Sicherheitstimer**
  im Konstantspannungsbetrieb. Nach Ablauf wird der Ladestrom abgeschaltet.
- NTC-Unter-/Übertemperatur pausiert die Ladung; wenn bereits Float erreicht ist,
  pausiert auch der Sicherheitstimer.
- Ein Absinken unter die Recharge-Schwelle von typischerweise 3,5 V oder ein
  VBUS-UVLO-Zyklus startet den Ladezyklus und den Timer neu. Das ist
  hardwareseitiges Ladeverhalten, kein regelmäßiges softwareseitiges Zurücksetzen.

Für einen gesunden 1.500–4.000-mAh-Pack gibt es damit **keine Kapazitätsgrenze
durch den 1-h-Timer**, weil die CC-Phase davor liegt. Die realistische Grenze
ist die 30-min-Bad-Battery-Erkennung bei stark entladenem oder durch hohe
Systemlast nicht ausreichend ansteigendem Akku. Der Hersteller weist ausdrücklich
darauf hin, dass hohe Systemlast dabei einen falschen Bad-Battery-Fehler auslösen
kann. [Timer- und Fehlerbeschreibung](https://www.analog.com/media/en/technical-documentation/data-sheets/409836f.pdf)

Das ist sicherheitstechnisch besser als ein regelmäßig zurückgesetzter Timer,
aber weniger streng als ein Gesamtzeitlimit. Der BQ25185 bleibt mit seinem festen
360-min-Gesamttimer für sehr große Packs zeitlich konservativer, unterstützt
deren Ladezeit bei 500 mA jedoch nicht vollständig.

### 3. Integration in quja'

Der LTC4098-3.6 arbeitet ohne I²C-Initialisierung und ist deshalb unabhängig
von ESP32, Reset, ausgeschalteter Tastatur und regulärer Firmware. Die
USB-Strombegrenzung wird über D0–D2 und `CLPROG` hardwareseitig gewählt:
100 mA, 500 mA oder 1 A; die Ladeschaltung reduziert den Akkustrom, wenn die
Systemlast die USB-Leistungsgrenze erreicht. Das deckt USB vor einer möglichen
Enumeration ab, ersetzt aber keine USB-C-PD-Verhandlung. Für quja' ist ein
konservativer 500-mA-Modus ohne Abhängigkeit von D+/D− oder Firmware der sichere
Default. [ADI-USB-Stromregelung](https://www.analog.com/media/en/technical-documentation/data-sheets/409836f.pdf)

Der spezifizierte VBUS-Bereich beginnt bei 4,35 V. Ein 5-V-USB-C-Kabel mit
realistischem Spannungsabfall muss deshalb so ausgelegt und geprüft werden,
dass am IC unter Last ausreichend Reserve verbleibt. Der LTC4098-3.6 bietet
Power Path und Instant-on bei tiefentladenem Akku; bei fehlendem Akku ist die
VOUT-Regelung grundsätzlich möglich, aber das Datenblatt verlangt zur Stabilität
bei entnommener Batterie zusätzliche BAT-Kapazität beziehungsweise die
empfohlene Stabilitätsbeschaltung. Das muss im Prototyp geprüft werden.

Die Temperaturüberwachung arbeitet mit einem externen NTC und Bias-Widerstand
und pausiert außerhalb etwa 0–60 °C; die Schwellen sind über die Widerstände
anpassbar. Zusätzliche unabhängige Schutzfunktionen sind Eingangs-OVP,
Unterspannungsabschaltung, thermische Stromregelung bei etwa 110 °C,
Kurzschluss-/Fehlerzustände und Power-Path-Rückstromsperre. [ADI-NTC- und Schutzbeschreibung](https://www.analog.com/media/en/technical-documentation/data-sheets/409836f.pdf)

Bei 500 mA ist gegenüber dem BQ25185 eine deutlich niedrigere Verlustleistung
zu erwarten. Als Planungswert sind beim Schaltregler etwa **0,15–0,35 W** für
den Ladepfad plausibel, abhängig von USB-Spannung, Induktor und Last; der
BQ25185 liegt im ungünstigen linearen CC-Betrieb bei etwa 0,9 W.

### 4. Vollständiger Aufwand und Kosten

| Merkmal | BQ25185 | LTC4098-3.6 |
|---|---:|---:|
| Lade-IC-Gehäuse | WSON-10, 2,2 × 2,0 mm | QFN-20, 3 × 4 mm |
| Typische passive/aktive Positionen | etwa 6–8 plus NTC/Stecker | etwa 14–18 plus NTC/Stecker; optional externer Idealdiode-FET |
| Unterschiedliche Bauteiltypen | etwa 5–7 | etwa 9–12 |
| Power Path | integriert, sehr kompakt | integriert, optional externer Idealdiode-FET |
| USB-Strombegrenzung | integriert, wenige Einstellungen | integriert über CLPROG und D0–D2 |
| Layout | thermisches Kupfer, geringe Komplexität | enger Hochfrequenz-Stromkreis, Induktor und Ground-Plane zwingend nahe am IC |
| EMV-Risiko | niedrig bis mittel | mittel bis hoch, 2,25-MHz-Schaltregler |
| grobe Gesamtkosten bestückt | ca. 3–6 EUR | ca. 7–13 EUR |

Der LTC4098-3.6 ist bei LCSC als C687318/C687319 gelistet. Die Verfügbarkeit
bei JLCPCB und die genaue Bestückbarkeit des 3×4-mm-QFN müssen vor dem Layout
bestätigt werden. ADI führt den Baustein als **“Recommended for New Designs”**;
gleichzeitig stammt das aktuelle Datenblatt aus der Linear-Technology-Zeit.
Das spricht für eine gegenwärtig zulässige Neuentwicklung, aber eine geringere
Langzeit-/Second-Source-Sicherheit als bei einer neueren Standardfamilie.
[ADI-Produktseite](https://www.analog.com/en/products/ltc4098-3.6.html) · [LCSC-Eintrag](https://www.lcsc.com/product-detail/C687318.html)

### 5. Abschließende Empfehlung

Die frühere Empfehlung **„BQ25185 als Standard und LTC4098-3.6 nur bei
Freigabe von 3,60 V“** ist hiermit **überholt**.

Der LTC4098-3.6 bietet gegenüber dem BQ25185 einen echten Mehrwert für
3.000–4.000-mAh-Packs: deutlich weniger Wärme, hardwareseitige USB-
Leistungsanpassung, Power Path und kein enger 360-min-Gesamttimer. Der Preis
dafür sind ein größeres und komplexeres Layout, höhere EMV-Anforderungen, mehr
Bauteile sowie die genaue Prüfung des 30-min-Bad-Battery-Verhaltens bei hoher
Systemlast.

**Empfehlung:** LTC4098-3.6 als bevorzugte Alternative für größere Packs und
firmwareunabhängigen Betrieb weiterverfolgen, aber nur für Akkupacks, deren
Hersteller 3,60 V ausdrücklich zulässt. BQ25185 bleibt als einfache Variante
für einen auf etwa 1.500 mAh begrenzten Pack sinnvoll; ein regelmäßiges
softwareseitiges Zurücksetzen seines Sicherheitstimers wird nicht vorgesehen.
Vor einer Bauteilentscheidung sind am Prototyp insbesondere Akkuentnahme ohne
Akku, 4,35-V-VBUS-Untergrenze mit USB-C-Kabel, 500-mA-Modus vor/nach
Enumeration, Bad-Battery-Erkennung unter Tastaturlast, NTC-Fehler und
LTC4098-Temperatur zu prüfen.
