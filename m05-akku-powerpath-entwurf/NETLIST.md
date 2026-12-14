# M05 Akku-/PowerPath – vorläufige Netzliste

Arbeitsnetzliste und Master für den KiCad-Review-Teilschaltplan
`M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch`. Alle Bauteile sind
Arbeitskandidaten; `TBD` bedeutet ausdrücklich nicht qualifiziert.

## Bauteile

| Ref | MPN/Kandidat | Funktion |
|---|---|---|
| J1 | USB-C receptacle, MPN TBD | gemeinsamer USB-Daten-/Eingang |
| D1 | USB-ESD/TVS, MPN TBD | VBUS/CC/D+/D−-Schutz, Vierfach-Interface |
| U1 | TPS25200 bevorzugt, TPS2553 Vergleich; genaue Variante TBD | VBUS-eFuse, ILIM, Inrush, Default-USB-Stufe |
| U2 | MAX77787HEWX+ | LiFePO₄-1S PowerPath/Lader, 3,60 V |
| U3 | MAX4906 oder geeigneter DP/DM-MUX | BC1.2/ESP32-Datenpfad |
| U4 | TPS63802DLAR | SYS→3V3 Buck-Boost |
| U5 | INA3221 | USB/BAT/3V3 Messung |
| J2 | Packanschluss, JST-PH nur Kandidat | geschützter 1S-Pack |
| F1 | Pack-Sicherung, Strom TBD | platinenseitige Absicherung offen |
| Q2 | bidirektionaler Verpol-/Packschutz, MPN TBD | Schutzblock ausdrücklich offen |
| J3 | NTC-Stecker, MPN TBD | externer 10-kΩ-NTC im Träger plus Rückleiter |
| U6 | Hardware-THM-/CHGENB-Fenster, MPN TBD | fail-safe Ladesperre, zweiter NTC offen |
| L1 | Coilcraft XFL4015-471ME, 0.47 µH, Isat 5.4 A | U4-Arbeitskandidat; unter bisherigem 6-A-Kriterium, Freigabe offen |
| L2 | Cyntec HTGH25201T-R47MSR-68, 0.47 µH, Isat 6.6 A | MAX77787-Arbeitskandidat; Hersteller-/Layoutprüfung offen |
| RFB1/RFB2 | 511 kΩ / 91 kΩ, 1 % | U4 nominal 3.31 V nach TI Table 10-5 |
| R_NTC_BIAS | 10 kΩ, Kennlinie/Toleranz TBD | PVL → THM/NTC-Sense |
| R_IFAST | 24.9 kΩ DNP/TBD | Pack-/Ladestrom erst qualifizieren |
| R_VSET | 24.9 kΩ DNP/TBD | 3,60-V-Terminierung; H-Variante und Toleranzen prüfen |
| R_INLIM | 24.9 kΩ DNP/TBD | unbekannter Adapter; nicht als 100-mA-Nachweis verwenden |
| R_ENBST_LOW | 100 kΩ TBD | ENBST sicher Low |
| C1–C12 | Referenz- und U4-Kapazitäten | DC-Bias/ESR/Bestückung TBD |
| U7 | CC1/CC2-Hardwarekomparator, MPN TBD | Type-C-Rp-Stufe ohne Firmware auswerten |
| U8 | USB-Zustandslogik, MPN/Toleranzen TBD | Default/Konfiguriert/CC/Suspend hardwareseitig abbilden |
| R6/R7 | 100 kΩ / 150 kΩ, 1 % | VBUS_DET vor U1, 4,4–5,5 V → ca. 2,62–3,33 V |
| U9 | TPS3840DL26DBVR | SYS-UVLO-Arbeitskandidat, `SYS_UVLO_N` |
| U10 | SN74LVC1G74DCUR | ON/OFF/RECOVERY-Hardware-Latch, `PWR_PRE_N`/`PWR_CLR_N`/`3V3_EN` |
| SW1 | SK-23D07 DPDT ON-OFF-ON | getrennte A/B-Steuersignale, Laststrom nicht über Schalter |
| R8/R9/C13 | 100 kΩ / 100 kΩ / 100 nF | PWR_PRE/PWR_CLR-Pulls und Setzimpuls-Arbeitswerte |
| U11 | INA219BIDR | vierte Messstelle 3V3/3V3_LOAD_SENSE+; U5 bleibt USB/BAT/SYS |

## Netze

```text
J1.VBUS -> D1.VBUS -> U1.IN
U1.OUT -> RSH1 -> USB_SENSE_AFTER_SHUNT -> U2.CHGIN(A2,B2,C2)
J1.CC1 -> U2.CC1(5)
J1.CC2 -> U2.CC2(4)
J1.D+ -> D1.D+ -> M01_USB_D+ (bevorzugter direkter Host-Datenpfad)
J1.D- -> D1.D- -> M01_USB_D- (bevorzugter direkter Host-Datenpfad)
U3 bleibt als alternative MUX-Variante sichtbar; U2.DP(F2)/DN(F3) bleiben
`MAX77787_DP_OPEN_TBD`/`MAX77787_DN_OPEN_TBD`, bis das EV-Kit den Betrieb mit
beschalteten CC-Pins und dem bevorzugten direkten Hostdatenpfad nachweist.
U2.INOKB(D2) -> M01_USB_DET (pull-up on SYS/3V3 as qualified)
U2.CHGENB(D3) <- CHG_ENABLE_SAFE (HIGH = Laden aus; Hardware-Freigabe erforderlich)
U2.STBY(E3) <- USB_SUSPEND_SAFE (Default/Reset und CHGIN-STBY-Eigenstrom TBD)
U2.INLIM(B1) <- R_INLIM nach GND (gilt nur bei unbekanntem Adapter)
U2.VSET(C1) <- R_VSET nach GND (3,60-V-H-Konfiguration TBD)
U1.ILIM/EN <- USB_ILIM_DEFAULT + USB_RUN_PERMIT (default safe; U8/TBD)
U7.CC1/CC2 -> USB_CC_1P5A_TBD / USB_CC_3A_TBD -> U8
USB_VBUS_RAW -> R6/R7 -> M01_VBUS_DET_TBD (vor U1, hochohmig)

U2.BST(A1) -- C_BST 0.1uF -- U2.LX(A4,A5,B4,B5)
U2.LX(A4,A5,B4,B5) -- L_U2 0.47uH -- U2.SYS(D4,D5,D6)
U2.BYP(A3,B3,C3) -- C_BYP 10uF || 22uF -- PGND
U2.SYS(D4,D5,D6) -- C_SYS 2x10uF -- PGND
J2.PACK+ -> F1 -> Q2 (bidirektionaler Verpol-/Packschutz TBD) -> RSH2 -> BAT_SENSE_SYS -> U2.BATT(E4,E5,E6)
J2.PACK- -> Q2.PACK_GND; Rückführung/Verpolschutz nachzuweisen, nicht überbrückt
Q2.REV_FAULT_TBD -> offene Hardware-Fehlerauswertung
BAT_SENSE_SYS -- C_BATT 10uF -- GND
U2.VDD(F4) -- 2.2uF -- GND
U2.PVL(C6) -- 2.2uF -- PGND
U2.IFAST(D1) -- 24.9k reference/DNP until pack current is set -- GND
J3.NTC_SENSE -> NTC_SENSE -> U2.THM(F6); J3.NTC_RETURN -> GND
U2.PVL -> R_NTC_BIAS -> NTC_SENSE
Q1/U6 hardware CHG_ENABLE_SAFE -> U2.CHGENB(D3); U2.THM(F6) remains active
U2.ENBST(E2) -> R_ENBST_LOW -> GND
U2.STAT(C4) -> M04/DEBUG_STAT (optional pull-up)

U2.SYS -> U4.VIN(10); U4.GND(8), AGND(3) -> GND
U4.EN(1) <- 3V3_EN; U4.MODE(2) -> GND (PFM working state)
U4.L1(9) -- L_U4 0.47uH -- U4.L2(7)
U4.VOUT(6) -> RSH3 -> 3V3; U4.FB(4) <- RFB1/RFB2; U4.PG(5) -> 3V3_PG

U5.IN1+/IN1- -> USB_IN_PROTECTED / USB_SENSE_AFTER_SHUNT (positive from source to load)
U5.IN2+/IN2- -> BAT_SHUNT_PACK+ / BAT_SENSE_SYS (working sign convention; polarity TBD)
U5.IN3+/IN3- -> SYS / SYS_SENSE (system-bus sense; exact shunt placement TBD)
U5.SDA/SCL -> M01_I2C; U5.VS -> 3V3; U5.GND -> GND
U11.IN+/IN- -> 3V3 / 3V3_LOAD_SENSE+; U11.SDA/SCL -> M01_I2C; U11.VS -> 3V3;
U11.GND -> GND; U11-Shuntwert, Adresse, ALERT und Kelvinführung TBD
```

## KiCad-Abgleich

### AP4-Arbeitsoverlay

Die AP4-Steuerlogik ist als verbindliche Arbeits-Netzdefinition ergänzt:

| Bauteil/Signal | Verbindung | Grundzustand |
|---|---|---|
| U9 `TPS3840DL26DBVR` | SYS überwacht; Open-Drain `SYS_UVLO_N` nach `PWR_CLR_N` | low bei SYS-UVLO |
| U10 `SN74LVC1G74DCUR` | VCC=SYS, D=GND, CLK=GND, `/CLR=PWR_CLR_N`, `/PRE=PWR_PRE_N`, Q=`3V3_EN` | Q=0 bei OFF/UVLO |
| SW1 Pole A | ON/RECOVERY offen, OFF nach GND auf `/CLR` | OFF erzwingt Q=0 |
| SW1 Pole B + C_PRE | ON/RECOVERY nach GND über 100 nF auf `/PRE`; OFF offen | kurzer Setzpuls |
| RPRE/RCLR | 100 kOhm, 1 %, nach SYS | definiert high außerhalb der Lösch-/Setzimpulse |
| Q2 AP3-Schnittstelle | `PACK_ISOLATE_RECOVERY_TBD` | Akkuisolation unbewiesen |
| M01/M07/SD | `M01_CHIP_PU_TBD`, `M07_SUPPLY_FAIL_N`, `SD_WRITE_INHIBIT_TBD` | Schnittstellen, keine Freigabe |

U9/U10/SW1/U11 sind im tatsächlichen KiCad-Schema als Arbeits-/Review-
Symbole vorhanden; `M05-netlist.xml`, `M05-ERC.json` und die PDF wurden mit
KiCad 10.0.8 neu erzeugt. Der Export enthält 45 Bauteile, 82 Netze und 330
Pins. ERC meldet 86 nicht unterdrückte Verstöße; 41 isolated-pin-label,
25 unconnected-wire-endpoint, 7 off-grid, 5 Symbolprobleme, 3
Symbolabweichungen, 3 nicht versorgte Power-Pins und 2 nicht verbundene Pins.
Diese Befunde bleiben bis zur echten Gegenstellen- und
Herstellerprüfung offen.

## Claude-B1–B8: gezielte Validierung und Umsetzung

| Block | Ergebnis im aktiven Entwurf | Status |
|---|---|---|
| B1 USB/Suspend | MAX77787-integrierte CC/BC1.2/AICL-Funktionen als Prüfbasis dokumentiert; U1/U3/U7/U8 bleiben bis M1–M6 und USB-Konformitätsprüfung sichtbar. `CHGENB`/`STBY` werden nicht durch Firmware als Sicherheitsnachweis ersetzt. | teilweise umgesetzt, Messpunkte M1/M3/M4/M5/M6 offen |
| B2 MAX77787 | Ballgruppen bleiben vollständig sichtbar; `ENBST` low, `STAT` Beobachtung, `INLIM`/`VSET`/`IFAST` nicht blind bestückt. L2 ist als 6,6-A-Kandidat konkretisiert. | umgesetzt als Arbeitsbeschaltung, WLP/MPN/Packgrenzen offen |
| B3 Akkupfad | Q2/F1 bleiben als Schutzblock sichtbar; kein einzelner FET und keine Sicherung wird als bidirektionale Isolation behauptet. | blockiert: Q2/Q3–Q6, SOA, VGS, PCM/Stecker und M9/M13 offen |
| B4 Temperatur | MAX-interner THM-Pfad bleibt aktiv; NTC-B/TLV7032-/THM-Kette wird nicht ohne Datenblatt- und Toleranznachweis freigegeben. | blockiert, M11/E4/E5 offen |
| B5 UVLO/Latch | U9/U10 bleiben als SYS-UVLO/Latch real im Schema; Pack-Domänen-Latch und echte Akkuabschaltung sind nicht vorgetäuscht. | teilweise umgesetzt; Pack-UV, Power-up und M10/M15 offen |
| B6 ON/OFF/RECOVERY | SW1, getrennte Steuerlabels, `3V3_EN` und Reset-Schnittstelle sind real im Schema; GPIO0/CHIP_PU, PG-Sink und kontaktloses OFF bleiben TBD. | teilweise umgesetzt, M12 offen |
| B7 3V3 | U4 bleibt TPS63802DLAR; L1 ist XFL4015-471ME als 5,4-A-Kandidat und damit ausdrücklich unter dem bisherigen 6-A-Kriterium dokumentiert. | Arbeitskandidat, Thermik/2-A-Reserve/M8 offen |
| B8 Messung | U5: USB/BAT/SYS; U11 INA219BIDR: 3V3-Last. INA219-ALERT wird nicht verwendet; Adresse, Shunt, Kelvin und Back-Power bleiben offen. | umgesetzt als Messarchitektur, Qualifikation offen |

Die MAX77787-Datenblattprüfung bestätigt integrierte USB-C-CC-, BC1.2-,
AICL-, PowerPath- und True-Disconnect-Funktionen, aber nicht automatisch die
projektspezifischen Zustände bei CHGENB/STBY, offenen DP/DN, Packwechsel oder
Suspend. Der [MAX77787-Originaldatensatz](https://www.analog.com/media/en/technical-documentation/data-sheets/max77787.pdf)
und das [EV-Kit-Dokument](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX77787HEVKIT-MAX77787JEVKIT.pdf)
bleiben deshalb Prüfgrundlage, kein Freigabenachweis.

Der KiCad-Teilschaltplan enthält im AP3-Export 38 Bauteile, 65 exportierte
Netze und 157 verbundene Pins. Die `TBD`-/Fehler-/NC-Netze bleiben sichtbar; die beiden
INA3221-NC15/NC16 sind als sichtbare NC-Labels dokumentiert; es gibt keine
pauschalen No-Connect-Marker. `M05-netlist.xml` ist der unveränderte KiCad-
  Netzlistenexport. Der AP3-ERC meldete 0 Fehler und 39 nicht unterdrückte
Warnungen/Verstöße
„Label connected to only one pin“ für externe/TBD-Schnittstellen; es wurden
keine ERC-Fehler unterdrückt. Der aktuelle AP4/AP5-Export ist erzeugt; die
zusätzlichen AP4-/B1–B8-Gegenstellen erhöhen den offenen Reviewumfang. Die
Warnungen sind bis zur Festlegung der jeweiligen Gegenstelle erwartbar und
kein Freigabenachweis.

## Default states

- `USB_RUN_PERMIT`: inactive until the USB state machine has a valid reason
  to leave the conservative input limit; exact hardware implementation TBD.
- `ENBST`: hard-pulled low; reverse boost is not a permitted normal state.
- `CHGENB`: hardware-default high (charging disabled) because MAX77787 has an
  internal pulldown; only a validated pack/NTC/latch window may pull it low.
  MCU reset or an open MCU pin must not enable charging.
- `THM`: MAX77787-H NTC monitoring remains active; NTC open/short and the
  external hardware window must both result in charging disabled.
- `3V3_EN`: hardware-controlled; no firmware-only safety cutoff.
- D+/D−: charger path active during detection, ESP32 path only after the
  detection handover is valid; never connect both active drivers in parallel.

## USB-Eingang AP2 – Arbeitszustände und Grenzen

| Zustand | Hardwarebedingung | U1-Arbeitslimit | Status |
|---|---|---:|---|
| Reset/fehlende Firmware/OFF | Default-Pull/EN sicher aus oder niedrigste Stufe | Ziel ≤100 mA | mit U1-Kandidaten noch nicht garantiert |
| USB 2.0 konfiguriert | `USB_CONFIGURED_TBD` von M01, kein Suspend | Ziel ≤500 mA | U8/ILIM-Schaltung TBD |
| Type-C Rp 1,5 A | CC-Komparator bestätigt Stufe | Ziel ≤1,5 A | Schwellen-/Toleranznachweis TBD |
| Type-C Rp 3 A | CC-Komparator bestätigt Stufe | Kandidat begrenzt konservativ unter 3 A | TPS25200/TPS2553 kein 3-A-Nachweis |
| Suspend | `USB_SUSPEND_TBD` | U1 vollständig aus; USB-Eingang ≤2,5 mA | VBUS_DET vor U1 erforderlich |
| USB-Abzug | `M01_VBUS_DET_TBD` low | U1 aus, kein D+-Pull-up ohne VBUS | ESP32-Verhalten/Reset testen |
| Power-only/Legacy-DCP | keine belastbare Datenfreigabe | Defaultlimit | keine pauschale 500-mA-Freigabe |

`VBUS_DET` verwendet vorläufig R6 = 100 kΩ und R7 = 150 kΩ, 1 %: nominal
0,60 × VBUS, also etwa 2,62–3,33 V bei 4,4–5,5 V. Das ist eine
Arbeitsrechnung, kein VIH-/Back-Power-Nachweis für den konkreten ESP32-Pin.

## USB-Strombegrenzer – Kandidatenvergleich

| Kandidat | Datenblattbereich | Arbeitswerte/Limit | AP2-Bewertung |
|---|---|---|---|
| TPS25200 | 2,5–6,5 V; 85 mA–2,9 A; 60 mΩ; Reverse Blocking off; Soft-Start; OVP-Clamp | R_ILIM nominal aus TI-Gleichungen: ca. 196 kΩ für 0,5 A, ca. 65,6 kΩ für 1,5 A; 1,10 MΩ liefert laut Tabelle 40–130 mA | bevorzugter Arbeitskandidat; ≤100 mA nicht garantiert, 3-A-Zustand nicht abgedeckt, R_ILIM/Toleranzen nachzuweisen |
| TPS2553 | 2,5–6,5 V; 75 mA–1,7 A typisch; 85/100 mΩ; Reverse-Voltage-Schutz; Soft-Start | 210 kΩ: 110–150 mA; 49,9 kΩ: 475–565 mA; beide Werte überschreiten die jeweiligen strengen Maximalziele | Vergleichskandidat, für Default ≤100 mA und ≤500 mA nicht ausreichend nachgewiesen |
| TPS2554 | 4,5–5,5 V; 0,5–2,5 A typisch; zwei ILIM-Stufen | niedrigste Stufe bereits ab etwa 0,5 A | für AP2-Default ungeeignet; nicht weiterverfolgt |
| TPS25947 | 2,7–23 V; 0,5–6 A; 28 mΩ; Reverse Blocking/OVP/Inrush | kleinster spezifizierter Bereich liegt über Defaultziel | für USB-Zustandslimitierung verworfen, als bestehender Platzhalter dokumentiert |

Keiner der beiden weiter betrachteten Kandidaten beweist allein die gesamte
Zustandsmatrix einschließlich garantiert ≤100 mA, ≤500 mA und bis zu 3 A.
Die Hardware-Strombegrenzung, CC-Auswertung und Zustandslogik bleiben deshalb
ein AP2-Blocker; die U1/U7/U8-Struktur ist eine Arbeitsvariante, keine Auswahl.

## Required pre-layout checks

1. Verify every U2 ball group against the exact `MAX77787HEWX+` datasheet and
   the manufacturer reference schematic.
2. Derive `IFAST`, `VSET`, `INLIM`, NTC bias and THM thresholds from the
   selected pack and MAX77787H limits; do not populate reference values blindly.
3. Derive U1 ILIM/EN values for the allowed USB states, including reset,
   pre-enumeration and suspend; include eFuse and MAX77757 input current.
4. Check U4 inductor saturation, effective capacitance, UVLO and thermal
   margin at minimum operational pack voltage and 3.3 V/2 A target.
5. Choose shunts/Kelvin routing and INA3221 address/alert behavior; verify
   bidirectional battery sign convention.
6. Run KiCad ERC after conversion. No PCB placement or routing is implied.
