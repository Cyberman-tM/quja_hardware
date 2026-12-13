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
| U2 | MAX77757HEFG360+ | LiFePO₄-1S PowerPath/Lader |
| U3 | MAX4906 oder geeigneter DP/DM-MUX | BC1.2/ESP32-Datenpfad |
| U4 | TPS63802DLAR | SYS→3V3 Buck-Boost |
| U5 | INA3221 | USB/BAT/3V3 Messung |
| J2 | Packanschluss, JST-PH nur Kandidat | geschützter 1S-Pack |
| F1 | Pack-Sicherung, Strom TBD | platinenseitige Absicherung offen |
| Q2 | bidirektionaler Verpol-/Packschutz, MPN TBD | Schutzblock ausdrücklich offen |
| J3 | NTC-Stecker, MPN TBD | externer 10-kΩ-NTC im Träger plus Rückleiter |
| U6 | Hardware-THM-Kill/NTC-Fenster, MPN TBD | fail-safe Ladesperre, zweiter NTC offen |
| L1 | 0.47 µH, `I_SAT ≥ 6 A` TBD | U4-Induktivität |
| L2 | 0.47 µH, `I_SAT ≥ 6 A` TBD | MAX77757-Induktivität |
| RFB1/RFB2 | 511 kΩ / 91 kΩ, 1 % | U4 nominal 3.31 V nach TI Table 10-5 |
| R_NTC_BIAS | 10 kΩ, Kennlinie/Toleranz TBD | PVL → THM/NTC-Sense |
| R_IFAST | 24.9 kΩ DNP/TBD | Pack-/Ladestrom erst qualifizieren |
| R_ENBST_LOW | 100 kΩ TBD | ENBST sicher Low |
| C1–C12 | Referenz- und U4-Kapazitäten | DC-Bias/ESR/Bestückung TBD |
| U7 | CC1/CC2-Hardwarekomparator, MPN TBD | Type-C-Rp-Stufe ohne Firmware auswerten |
| U8 | USB-Zustandslogik, MPN/Toleranzen TBD | Default/Konfiguriert/CC/Suspend hardwareseitig abbilden |
| R6/R7 | 100 kΩ / 150 kΩ, 1 % | VBUS_DET vor U1, 4,4–5,5 V → ca. 2,62–3,33 V |

## Netze

```text
J1.VBUS -> D1.VBUS -> U1.IN
U1.OUT -> RSH1 -> USB_SENSE_AFTER_SHUNT -> U2.CHGIN(23,24)
J1.CC1 -> U2.CC1(5)
J1.CC2 -> U2.CC2(4)
J1.D+ -> D1.D+ -> M01_USB_D+ (bevorzugter direkter Host-Datenpfad)
J1.D- -> D1.D- -> M01_USB_D- (bevorzugter direkter Host-Datenpfad)
U3 bleibt als alternative MUX-Variante sichtbar; U2.DP(6)/DN(7) bleiben
`MAX77757_DP_OPEN_TBD`/`MAX77757_DN_OPEN_TBD`, bis das EV-Kit den Betrieb mit
beschalteten CC-Pins und offenen DP/DN nachweist.
U2.INOKB(2) -> M01_USB_DET (pull-up on SYS/3V3 as qualified)
U1.ILIM/EN <- USB_ILIM_DEFAULT + USB_RUN_PERMIT (default safe; U8/TBD)
U7.CC1/CC2 -> USB_CC_1P5A_TBD / USB_CC_3A_TBD -> U8
USB_VBUS_RAW -> R6/R7 -> M01_VBUS_DET_TBD (vor U1, hochohmig)

U2.BST(1) -- C_BST 0.1uF -- U2.LX(20,21)
U2.LX(20,21) -- L_U2 0.47uH -- U2.SYS(15,16)
U2.BYP(22) -- C_BYP 10uF || 22uF -- GND
U2.SYS(15,16) -- C_SYS 2x10uF -- GND
J2.PACK+ -> F1 -> Q2 (bidirektionaler Verpol-/Packschutz TBD) -> RSH2 -> BAT_SENSE_SYS -> U2.BATT(13,14)
J2.PACK- -> Q2.PACK_GND; Rückführung/Verpolschutz nachzuweisen, nicht überbrückt
Q2.REV_FAULT_TBD -> offene Hardware-Fehlerauswertung
BAT_SENSE_SYS -- C_BATT 10uF -- GND
U2.VDD(10) -- 2.2uF -- GND
U2.PVL(17) -- 2.2uF -- GND
U2.IFAST(12) -- 24.9k reference/DNP until pack current is set -- GND
J3.NTC_SENSE -> NTC_SENSE -> U2.THM(11); J3.NTC_RETURN -> GND
U2.PVL -> R_NTC_BIAS -> NTC_SENSE
Q1/U6 open-drain CHG_KILL_L -> U2.THM(11)
U2.ENBST(8) -> R_ENBST_LOW -> GND
U2.STAT(3) -> M04/DEBUG_STAT (optional pull-up)

U2.SYS -> U4.VIN(10); U4.GND(8), AGND(3) -> GND
U4.EN(1) <- 3V3_EN; U4.MODE(2) -> GND (PFM working state)
U4.L1(9) -- L_U4 0.47uH -- U4.L2(7)
U4.VOUT(6) -> RSH3 -> 3V3; U4.FB(4) <- RFB1/RFB2; U4.PG(5) -> 3V3_PG

U5.IN1+/IN1- -> USB_IN_PROTECTED / USB_SENSE_AFTER_SHUNT (positive from source to load)
U5.IN2+/IN2- -> BAT_SHUNT_PACK+ / BAT_SENSE_SYS (working sign convention; polarity TBD)
U5.IN3+/IN3- -> 3V3 / 3V3_LOAD_SENSE+ (load-side sense; exact placement TBD)
U5.SDA/SCL -> M01_I2C; U5.VS -> 3V3; U5.GND -> GND
```

## KiCad-Abgleich

Der KiCad-Teilschaltplan enthält im AP2-Stand 38 Bauteile, 65 exportierte
Netze und 157 verbundene Pins. Die `TBD`-/Fehler-/NC-Netze bleiben sichtbar; die beiden
INA3221-NC15/NC16 sind als sichtbare NC-Labels dokumentiert; es gibt keine
pauschalen No-Connect-Marker. `M05-netlist.xml` ist der unveränderte KiCad-
  Netzlistenexport. ERC meldet derzeit ausschließlich 33 Warnungen
„Label connected to only one pin“ für externe/TBD-Schnittstellen; es wurden
keine ERC-Fehler unterdrückt. Die Warnungen sind bis zur Festlegung der
jeweiligen Gegenstelle erwartbar und kein Freigabenachweis.

## Default states

- `USB_RUN_PERMIT`: inactive until the USB state machine has a valid reason
  to leave the conservative input limit; exact hardware implementation TBD.
- `ENBST`: hard-pulled low; reverse boost is not a permitted normal state.
- `CHG_KILL_L`: asserted for missing/invalid NTC, missing pack, latch fault,
  reset-safe state, or unqualified pack. The exact window/latch is TBD and is
  the primary safety blocker.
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

1. Verify every U2 pin against the exact `MAX77757HEFG360+` datasheet and
   the manufacturer reference schematic.
2. Derive `IFAST`, NTC bias and THM thresholds from the selected pack and
   MAX77757H limits; do not populate reference values blindly.
3. Derive U1 ILIM/EN values for the allowed USB states, including reset,
   pre-enumeration and suspend; include eFuse and MAX77757 input current.
4. Check U4 inductor saturation, effective capacitance, UVLO and thermal
   margin at minimum operational pack voltage and 3.3 V/2 A target.
5. Choose shunts/Kelvin routing and INA3221 address/alert behavior; verify
   bidirectional battery sign convention.
6. Run KiCad ERC after conversion. No PCB placement or routing is implied.
