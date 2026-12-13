# M05 – erster zusammenhängender Schaltungsentwurf R6

Stand: 13.12.2026  
Status: reviewfähiger Entwurfsstand, **BLOCKIERT für Freigabe**. Kein
Produktionslayout, keine Sicherheits- oder Fertigungsfreigabe.

## 1. Entwurfsumfang und Entscheidungslage

Dieser Entwurf verbindet erstmals die USB-C-Eingangsseite, den
`MAX77787HEWX+`-PowerPath/Lader, den austauschbaren LiFePO₄-1S-Pack, den
`TPS63802DLAR`-3,3-V-Buck-Boost und die dreikanalige Energiemessung. Der
`MAX77757HEFG360+` bleibt als historische Rückfallreferenz erhalten.
`ISL91127IRNZ-T7A` bleibt Alternative zum TPS63802.

Die textuelle Netzliste unter `m05-akku-powerpath-entwurf/NETLIST.md` bleibt
die verbindliche Arbeitsbeschreibung für Pinmapping, Grundzustände und offene
Sicherheitsannahmen. Zusätzlich liegt dort jetzt der eigenständige KiCad-
Schaltplan `M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch`; ein PCB-Layout gibt es
nicht.

## KiCad- und ERC-Ergebnis

Der Schaltplan wurde mit der vorhandenen Installation KiCad 10.0.8 unter
`C:\Program Files\KiCad\10.0\bin` erzeugt. `kicad-cli.exe` ist nicht im
PATH, der absolute Aufruf funktioniert. Die Sandbox kann den KiCad-HKCU-
Registry-Schlüssel nicht schreiben; für die endgültige Prüfung wurde deshalb
der vorhandene CLI-Aufruf mit zusätzlichen Berechtigungen wiederholt.

Der überarbeitete AP2-Teilschaltplan enthält 38 Bauteile, 65 exportierte Netze
und 157 verbundene Pins. Der echte KiCad-Netzlistenexport liegt in
`m05-akku-powerpath-entwurf/M05-netlist.xml`; zusätzlich wurde ein PDF für
die Reviewgrundlage erzeugt. Die ERC-Prüfung in
`m05-akku-powerpath-entwurf/M05-ERC.json` enthält **keine ERC-Fehler**, aber
33 Warnungen „Label connected to only one pin“. Diese betreffen ausschließlich
externe beziehungsweise noch als `TBD` markierte Gegenstellen und werden nicht
unterdrückt. Die beiden INA3221-NC15/NC16-Pins bleiben als sichtbare
`NC15`/`NC16`-Labels dokumentiert; es gibt keine pauschalen
`no_connect`-Marker zur ERC-Beruhigung.
Das ERC-Ergebnis ist damit ein Nachweis der verbundenen Entwurfsnetze, nicht
eine Sicherheits- oder Fertigungsfreigabe. USB-Stromfreigabe/D+/D−,
fail-safe NTC/THM-Latch, Pack-/PCM-/JST-PH-Grenzen, TPS63802-2-A-Nachweis und
OFF/RECOVERY bleiben BLOCKIERT/TBD.

## 2. Vereinfachtes Schaltbild

```text
J_USB-C
  VBUS ── ESD/TVS ── U1 TPS25200/TPS2553 TBD ── CHGIN  U2 MAX77787HEWX+
  CC1/CC2 ──────────────────────────────── CC1/CC2
  D+/D− ── ESD ─────────────────────────── ESP32-S3 USB D+/D−
       └── U3 MUX alternative only ─────── MAX77787 DP/DN OPEN/TBD

J_PACK (+) ── Verpol-/Packschutz ── BAT_SENSE ── BATT U2
J_PACK (−) ────────────────────────────────────── GND
J_NTC ── 10 kΩ NTC + Bias ── THM U2
FAULT_LATCH / NTC_WINDOW ── Open-Drain THM-KILL ── THM

U2 SYS ── VIN U4 TPS63802DLAR ── L1 ── 3V3
U4 FB: RFB1/RFB2 = 511 kΩ / 91 kΩ; PG ── M01 PG input

U5 INA3221:
  CH1 = USB_IN_SENSE, CH2 = BAT_BIDIR_SENSE, CH3 = 3V3_LOAD_SENSE
```

## 3. Verbindliche beziehungsweise vorläufige Netze

| Netz | Quelle/Ziel | Funktion und Grundzustand |
|---|---|---|
| `USB_VBUS_RAW` | J_USB-C VBUS → ESD/TVS | 5 V nominal, kein USB-PD; TVS/ESD und Leitungskapazität noch zu qualifizieren |
| `USB_IN_PROTECTED` | U1 OUT → U2 CHGIN | hardwareseitig strombegrenzter Eingang; Default vor Enumeration niedrig |
| `USB_CC1`, `USB_CC2` | J_USB-C → U2 CC1/CC2 | USB-C-Sink-Erkennung gemäß Herstellerreferenz |
| `USB_DP_HOST`, `USB_DN_HOST` | J_USB-C → U3 → ESP32 USB | Datenpfad; bei Charger-Erkennung zunächst nicht parallel treiben |
| `USB_DP_CHG`, `USB_DN_CHG` | U3 → U2 DP/DN | BC1.2-Erkennung; nach Erkennung hochohmig vom Hostdatenpfad trennen |
| `USB_ILIM_DEFAULT` | U1 ILIM/EN-Logik | Reset-/fehlende-Firmware-Zustand: konservative niedrige Stromstufe |
| `USB_RUN_PERMIT` | M01/Hardware-Qualifikationslogik → U1 | darf erst nach gültigem USB-Zustand erhöhen; genaue Logik offen |
| `CHGIN` | U2 pins 23,24 | 2,2 µF/16 V nach Referenz; Reverse-Boost wird nicht über diesen Eingang zugelassen |
| `SYS` | U2 pins 15,16 → U4 VIN | PowerPath-Systemausgang; 2×10 µF/10 V nach U2-Referenz |
| `BATT` | U2 pins 13,14 ← BAT_SENSE_SYS ← RSH2 ← Packschutz/Pack | LiFePO₄-1S; C_BATT 10 µF nach GND; Pack-/PCM-Strom und Verpolschutz offen |
| `THM` | U2 pin 11 | NTC von THM nach GND; R_NTC_BIAS von PVL nach NTC_SENSE; Hardware-Kill zieht bei Fehler low |
| `CHG_KILL_L` | NTC-Fenster, Pack-Präsenz, Latch → THM | fail-safe zu qualifizieren; MCU allein darf nicht freigeben |
| `ENBST` | U2 pin 8 → definierter Low-Pull-down | Reverse Boost/OTG dauerhaft deaktiviert; kein Firmware-only-Zustand |
| `VDD`/`PVL` | U2 pins 10/17 → je 2,2 µF | lokale Bypasskondensatoren nach Referenz |
| `3V3` | U4 VOUT → M01/M03/M04/M06/M08/M09 | zentrale 3,3-V-Schiene; 2 A Dauer plus Transientenreserve bleibt Systemziel |
| `3V3_EN` | Hardware-Enable → U4 pin 1 | definierter Aus-Zustand für OFF/Recovery; konkrete Schalterlogik offen |
| `3V3_PG` | U4 pin 5 open drain → M01 | Pull-up erst auf gültigem 3,3-V-Netz; kein Power-Good-Nachweis für Packschutz |
| `USB_IN_SENSE` | U5 channel 1 | RSH1 zwischen `USB_IN_PROTECTED` und `USB_SENSE_AFTER_SHUNT`; positive Arbeitsrichtung zur Last |
| `BAT_BIDIR_SENSE` | U5 channel 2 | RSH2 zwischen Packschutz und BATT; Arbeitsvorzeichen dokumentiert, Polarität/Position vor Layout offen |
| `3V3_LOAD_SENSE` | U5 channel 3 | RSH3 zwischen 3V3-Reglerausgang und Last; Regelungs-/Messbeeinflussung offen |

## 4. Pin- und Referenzbeschaltung

### U2 MAX77787HEWX+

Pinmapping aus dem MAX77787-Datenblatt Rev. 1; Mehrfachbälle sind als
gemeinsame Funktionsgruppen dargestellt:

| Pins | Name | Entwurfsanschluss |
|---|---|---|
| A1 | BST | 0,1 µF nach LX |
| D2 | INOKB | Open-drain zu M01 über Pull-up; Eingangsgültigkeit |
| C4 | STAT | Open-drain Status, optional M04/Debug |
| E1/F1 | CC2/CC1 | direkt zu USB-C CC2/CC1 |
| F2/F3 | DP/DN | direkter Hostpfad bevorzugt; BC1.2-Interaktion TBD |
| E2 | ENBST | definierter Low-Grundzustand, Reverse Boost gesperrt |
| F5/F4 | GND/VDD | Analogmasse; VDD 2,2 µF nach GND |
| F6 | THM | NTC-Bias und hardwareseitige Ladesperre |
| D1 | IFAST | RIFAST erst nach Pack-/PCM-/Kabelnachweis |
| E4/E5/E6 | BATT | Pack-Plus über BAT_SENSE; 10 µF nach PGND |
| D4/D5/D6 | SYS | gemeinsamer SYS-Ausgang; 2×10 µF nach PGND |
| C6 | PVL | 2,2 µF nach PGND; THM-Biasreferenz |
| A6/B6/C5 | PGND | Power-GND, kurze Stromschleife |
| A4/A5/B4/B5 | LX | gemeinsamer Schaltknoten, 0,47 µH nach SYS |
| A3/B3/C3 | BYP | 10 µF + 22 µF nach PGND |
| A2/B2/C2 | CHGIN | `USB_IN_PROTECTED`, 2,2 µF/16 V nach GND |
| D3/E3/B1/C1 | CHGENB/STBY/INLIM/VSET | Hardware-Ladefreigabe, Suspend, unbekannter Adapter und 3,60-V-Terminierung; TBD |

`MAX77787HEWX+` ist die H-/LiFePO₄-/3,60-V-Variante. Der 24,9-kΩ-
`IFAST`-Wert ist aus der Herstellerreferenz bekannt, aber für den
konkreten Pack **nicht freigegeben**. Ein nicht nachgewiesener Pack- oder
JST-PH-Strom darf nicht durch diesen Referenzwert erzwungen werden.

### U4 TPS63802DLAR

| Pin | Name | Entwurfsanschluss |
|---:|---|---|
| 1 | EN | `3V3_EN`, nicht floating; Hardware-Aus-Zustand |
| 2 | MODE | LOW für PFM/Power-Save als Arbeitsannahme; PWM-Vergleich offen |
| 3 | AGND | Analogmasse, sternnah an U4 |
| 4 | FB | Teiler `R_TOP=511 kΩ` von 3V3, `R_BOT=91 kΩ` nach AGND; nominal 3,31 V nach TI Table 10-5 |
| 5 | PG | Open-drain `3V3_PG`, Pull-up auf 3V3 |
| 6 | VOUT | 3V3; Ausgangskondensatoren gemäß TI-Referenz |
| 7 | L2 | eine Seite der 0,47-µH-Induktivität |
| 8 | GND | Power-GND |
| 9 | L1 | andere Seite der 0,47-µH-Induktivität |
| 10 | VIN | `SYS`; Eingangsabblockung nahe U4 |

Die Feedbackrechnung lautet `VOUT = 0,5 V × (1 + 511 kΩ/91 kΩ) = 3,31 V`
nominal. TI nennt 2 A bei 3,3 V ab 2,3 V Eingang nach dem Start unter einer
spezifischen Bedingung; daraus folgt keine garantierte M05-Worst-Case-Freigabe.
Induktorsättigung, wirksame Kapazität, Thermik, UVLO und Lastsprung bleiben zu
prüfen.

### U5 INA3221

U5 wird als High-Side-Dreikanalmonitor mit I²C eingesetzt. `IN1+/IN1−` liegen
am USB-Shunt, `IN2+/IN2−` am bidirektionalen Akku-Shunt und `IN3+/IN3−` am
3V3-Lastshunt. Die Arbeitsvorzeichen und Shuntseiten sind im Netzlistenfile
explizit markiert, aber noch nicht freigegeben. Die
I²C-Adresse, Shuntwerte, Kelvinführung, ALERT-Leitungen und die Grenzwerte
für kleine Ruheströme bleiben vor dem Layout zu qualifizieren. Der INA3221
misst Laden und Entladen nur dann sinnvoll getrennt, wenn Vorzeichen,
Shuntposition und Offset geprüft sind.

## 5. Sicherheitslogik und bewusste Blocker

1. `CHGENB` wird mit Hardware-Default HIGH geführt. Eine externe
   NTC-/Pack-/Stecker-/Latch-Fensterlogik darf ihn erst bei gültigen
   Bedingungen nach LOW ziehen; der interne MAX77787-Pulldown darf bei
   Reset, fehlender Firmware oder offenem MCU-Pin keine Ladefreigabe erzeugen.
2. Der exakte NTC-Bias und die Fenstergrenzen müssen zur MAX77787H-
   `VCHGR_EN`-Kennlinie, zum verwendeten NTC und zur Kabeltoleranz gerechnet
   werden. Bis dahin ist der Entwurf **BLOCKIERT** für Laden.
3. U1 muss vor Enumeration/Suspend eine sichere niedrige USB-Stromstufe
   erzwingen. `USB_RUN_PERMIT` darf nicht als alleinige Sicherheitsfunktion
   gelten; Default-Pull-down, Timeout und Rückfall auf die niedrige Stufe sind
   auszuarbeiten.
4. `ENBST` bleibt hardwareseitig Low. Die BYP-/OTG-Funktion darf weder durch
   Reset noch durch Firmwarefehler versehentlich aktiviert werden.
5. Packschutz außerhalb und innerhalb des Packs werden getrennt betrachtet.
   Der MAX77787-PowerPath ersetzt weder PCM noch Verpolungs-/Fehlsteckschutz.
6. OFF, Recovery und USB-only müssen mit geladenen SYS-Kondensatoren getestet
   werden. Der PowerPath allein beweist keine vollständige Akkuabtrennung.

## 6. Vorläufige Teil-BOM

| Ref | Bauteil | Status/Kosten |
|---|---|---|
| U1 | TPS25200 bevorzugt / TPS2553 Vergleich; TPS25947 historischer Platzhalter | ILIM-Werte, Variante und Preis offen |
| U7/U8 | CC-Komparator und USB-Zustandslogik | MPN, Schwellen, Toleranzen und Hardware-Implementierung offen |
| R6/R7 | 100 kΩ / 150 kΩ, 1 % für VBUS_DET | Arbeitswerte; ESP32-VIH/Back-Power noch zu prüfen |
| U2 | MAX77787HEWX+ / WLP; Preis/Bestückbarkeit offen | Arbeitsbasis, keine Freigabe |
| U3 | MAX4906 oder funktional geeigneter D+/D−-Schalter | Referenzhinweis aus EV-Kit; MPN/Bestückbarkeit offen |
| U4 | TPS63802DLAR / LCSC C2845237 | Primärkandidat, keine 2-A-Worst-Case-Zusage |
| U5 | INA3221 | Messkandidat; Shunts/Kelvin/Adresse offen |
| L1 | 0,47 µH, `I_SAT ≥ 6 A`, niedriger DCR bevorzugt | noch nicht ausgewählt |
| L2 | 0,47 µH am MAX77787, `I_SAT ≥ 6 A` | noch nicht ausgewählt |
| C_SYS | 2×10 µF am U2 SYS plus lokale U4-Kapazität | DC-Bias/ESR qualifizieren |
| C_BATT | 10 µF am U2 BATT | Pack-/Transientenfall qualifizieren |
| R_FB | 511 kΩ / 91 kΩ, 1 % nach TI Table 10-5 | nominal 3,31 V, Toleranz/Ripple offen |
| NTC | bedrahteter 10-kΩ-NTC im Träger | Kennlinie/Toleranz/Sitz offen |
| R_IFAST | 24,9 kΩ Referenz/DNP | MAX77787-H-Referenz, Pack-/PCM-/Kabelgrenze offen |
| R_VSET | 24,9 kΩ Referenz/DNP | 3,60-V-H-Konfiguration und Toleranz prüfen |
| R_INLIM | 24,9 kΩ Referenz/DNP | nur unbekannter Adapter; kein 100-mA-Nachweis |
| U6 | NTC-/Pack-Fenster und CHGENB-Latch, MPN TBD | fail-safe Hardwareblock offen |
| J_PACK | verpolungs-/codierter zweipoliger Packanschluss | JST-PH nur Kandidat; 2-A-Eignung offen |

Kostenbandbreiten werden erst nach U1/U3/NTC/Pack-/Steckerauswahl belastbarer.
Der vollständige Packpreis und die 50-%-Zielanrechnung bleiben gemäß
`REQUIREMENTS.md` getrennt. Keine neue Gesamt-BOM.

## 7. Zustände für Review und spätere Tests

| Zustand | USB | Akku | Laden | 3V3 | Erwartete Schutzaktion |
|---|---|---|---|---|---|
| Reset/kein MCU | unbekannt | vorhanden/fehlend | `CHGENB` HIGH, gesperrt | aus oder sicherer Hardwarestart | keine hohe USB-Freigabe, kein Reverse Boost |
| USB-only | gültig | fehlt | nicht relevant | nach USB-Freigabe | tatsächliche USB-Stufe messen |
| USB + Akku, geringe Last | gültig | vorhanden | erlaubt nur bei gültigem NTC/Pack | an | Restleistung darf laden |
| USB + Lastsprung | gültig | vorhanden | Ladestrom muss sinken | an | Supplement innerhalb Pack-/PCM-Grenzen |
| Akku-only | fehlt | vorhanden | aus | BLE/Matrix/Status/Audio | WLAN/NFC/Pyramide gesperrt |
| NTC offen/kurz | beliebig | vorhanden | `CHGENB` HIGH, gesperrt | Entladeverhalten separat | THM plus Hardware-Fenster, kein Firmwarevertrauen |
| USB-Abzug bei Last | fällt ab | vorhanden | aus | Akku übernimmt oder Lastabwurf | SYS/3V3/Packstrom und Reset messen |
| OFF/RECOVERY | USB ggf. vorhanden | isoliert gemäß Schalterlogik | entsprechend gesperrt/freigegeben | Recovery nur USB | definierter Reset trotz Kondensatorladung |

## 8. Prüfplan für die nächste Stufe

Vor einer Bauteilfreigabe: statische Netz-/Pinprüfung, ERC nach KiCad-
Übertragung, NTC-Fensterrechnung, U1-ILIM-/USB-Zustandsprüfung, U4-
Induktor-/Kondensator-/Thermikrechnung und INA3221-Shuntfehlerrechnung.

Danach ausschließlich nichtdestruktive Prüfungen am EV-Kit/Testaufbau:
USB-only ohne Akku, Akku-only, Laden mit kleiner Last, Supplement mit
Lastsprung, NTC offen/kurz, falscher Pack/Verpolung, USB-Abzug, Suspend/Resume,
OFF/RECOVERY und Messung der drei Energiekanäle. Keine Lithium-Fehlbestückung
und keine Fertigungsfreigabe in dieser Stufe.

## 9. Review-Nacharbeit AP2 – USB-Eingang (13.12.2026)

AP2 bearbeitet ausschließlich den USB-Eingang (F1–F3, A1, A9, V1/V2 sowie
die USB-Anteile von N4/N5). Der frühere TPS25947-Arbeitsplatz wird für die
USB-Zustandsbegrenzung nicht übernommen: sein ILIM-Bereich beginnt laut
Hersteller bei etwa 0,5 A und deckt damit weder das Ziel eines sicheren
USB-Defaults bis 100 mA noch die enge 500-mA-Stufe ab. U1 ist daher als
`TPS25200 preferred / TPS2553 alternative` mit offenem MPN und offenem
Toleranz-/ILIM-Nachweis eingetragen.

Die Arbeitsvariante führt J1/D1 mit D+/D− direkt als `M01_USB_D+/-` zum Host.
U3 bleibt nur eine dokumentierte MUX-Alternative; `MAX77787_DP/DN` sind als
`MAX77787_*_OPEN_TBD` offen. Der offene DP/DN-Fall bei angeschlossenem CC ist
vor einer Auswahl auf einem EV-Kit zu messen. U7 ist ein noch nicht
ausgewählter CC-Schwellenkomparator, U8 eine ausdrücklich offene
USB-Zustandslogik. R6 = 100 kΩ und R7 = 150 kΩ, jeweils 1 %, bilden vor U1
vorläufig `VBUS_DET` (nominal 0,6 · VBUS; etwa 2,62–3,33 V bei 4,4–5,5 V).
ESP32-VIH, Leck-/Back-Power und konkrete Schwellen bleiben zu prüfen.

| Kandidat | Herstellerdaten / Arbeitswert | AP2-Bewertung |
|---|---|---|
| TPS25200 | 2,5–6,5 V; 85 mA–2,9 A; 60 mΩ; OVP/Soft-Start; vorläufig ca. 196 kΩ für 0,5 A bzw. 65,6 kΩ für 1,5 A | bevorzugter Arbeitskandidat; ≤100 mA nicht garantiert, 3-A-Stufe und Toleranzen offen |
| TPS2553 | 2,5–6,5 V; 75 mA–1,7 A typisch; z. B. 210 kΩ = 110/130/150 mA und 49,9 kΩ = 475/520/565 mA | Vergleichsoption, Default und alle Type-C-Zustände offen |
| TPS2554 | 4,5–5,5 V; niedrigste programmierbare Stufe etwa 0,5 A | für sicheren Default ungeeignet, verworfen |
| TPS25947 | ILIM etwa 0,5–6 A | für USB-Zustandsbudget ungeeignet, historische AP1-Referenz |

Default/Reset, Power-only und unbekannter Host bleiben hardwareseitig niedrig
begrenzt; Suspend schaltet U1 vollständig ab; eine höhere Freigabe erfordert
die noch offene Zustandslogik. USB-Verbrauch und Hardware-Limit werden
getrennt gemessen. Zu prüfen bleiben MAX77757-CC/BC1.2/DCD/AICL/UVLO,
Kabelabfall bis 4,4 V, Inrush/Reverse/Kurzschluss/OVP/Thermik, VBUS-Verlust,
USB-only ohne Pack, Akku/OFF/RECOVERY, Powerbank/A-to-C/Legacy-DCP sowie
Back-Power über GPIO/ESD.

Der aktualisierte MAX77787-KiCad-Stand meldet 0 ERC-Fehler und 39 nicht
unterdrückte Verstöße: 35 `isolated_pin_label`-Warnungen, 3 bestehende
Symbolabweichungen und 1 neue Symbolprüfung. Die XML-Netzliste enthält den
MAX77787-Arbeitscontroller mit den zusätzlichen `CHGENB`/`STBY`/`INLIM`/`VSET`-
Schnittstellen. Die USB-Blöcke sind ausdrücklich offen und
keine erfundene Beschaltung. AP2 bleibt BLOCKIERT, bis EV-Kit-/Testaufbau-,
MPN-, Kosten- und Toleranznachweise vorliegen. Kein PCB-Layout und keine
Fertigungsfreigabe.

## 10. Quellen

- [TPS25200 Produktseite](https://www.ti.com/product/TPS25200)
- [TPS2553 Produktseite](https://www.ti.com/product/TPS2553)
- [TPS2554 Datenblatt](https://www.ti.com/lit/ds/symlink/tps2554.pdf)
- [TPS25947 Produktseite](https://www.ti.com/product/TPS25947)

- [MAX77757 Datenblatt Rev. 2](https://www.analog.com/media/en/technical-documentation/data-sheets/max77757.pdf), Pinbelegung und Referenzwerte
- [MAX77757HEVKIT360-Unterlage](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX77757HEVKIT360-MAX77757JEVKIT435.pdf)
- [TPS63802 Datenblatt Rev. D](https://www.ti.com/lit/ds/symlink/tps63802.pdf), Pins, Feedback und Lastbedingung
- [INA3221 Datenblatt Rev. C](https://www.ti.com/lit/ds/symlink/ina3221.pdf)
- `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md`, `POWER-BUDGET-R6.md`, `REQUIREMENTS.md`

## 11. AP3-Überlagerung: MAX77787 und Akkupfad/Ladesicherheit

Die bisherige KiCad-Datei und die dazugehörige NETLIST sind ein unveränderter
AP2-Arbeitsstand mit dem MAX77757-Funktionssymbol. Für die aktuelle
Arbeitsrichtung darf daraus kein MAX77787-Pinout abgeleitet werden. Die
MAX77787-Umstellung und AP3-Sicherheitslogik sind separat und vollständig in
`M05-MAX77787-AP3-LADESICHERHEIT-R6.md` dokumentiert. Sie löst den bisherigen
MAX77757 nicht stillschweigend im KiCad-File ab, weil der 6×6-WLP-Fan-out,
Footprint und die fail-safe CHGENB-Fensterlogik noch nicht qualifiziert sind.

Damit bleibt der Gesamtentwurf **BLOCKIERT für Freigabe**. Insbesondere ist
`CHGENB` wegen seines internen Pulldowns nicht mit einem offenen MCU-Ausgang
sicher sperrbar. Die AP3-Arbeitsannahme ist ein hardwareseitig standardmäßig
gesperrter Ladepfad, der erst bei gültigem Pack, gültigem NTC-Fenster,
Stecker-/Codierprüfung und gelöschtem Fehler-Latch freigegeben wird.

