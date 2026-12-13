# M05 Akku-/PowerPath – vorläufige Netzliste

Textuelle Netzliste für die spätere KiCad-Übertragung. Alle Bauteile sind
Arbeitskandidaten; `TBD` bedeutet ausdrücklich nicht qualifiziert.

## Bauteile

| Ref | MPN/Kandidat | Funktion |
|---|---|---|
| J1 | USB-C receptacle, MPN TBD | gemeinsamer USB-Daten-/Eingang |
| D1 | USB-ESD/TVS, MPN TBD | VBUS/CC/D+/D−-Schutz |
| U1 | TPS25947, genaue Variante TBD | VBUS-eFuse, ILIM, Inrush, Default-USB-Stufe |
| U2 | MAX77757HEFG360+ | LiFePO₄-1S PowerPath/Lader |
| U3 | MAX4906 oder geeigneter DP/DM-MUX | BC1.2/ESP32-Datenpfad |
| U4 | TPS63802DLAR | SYS→3V3 Buck-Boost |
| U5 | INA3221 | USB/BAT/3V3 Messung |
| J2 | Packanschluss, JST-PH nur Kandidat | geschützter 1S-Pack |
| J3 | NTC-Stecker, MPN TBD | externer 10-kΩ-NTC im Träger |
| Q1/U6 | Hardware-THM-Kill/NTC-Fenster, MPN TBD | fail-safe Ladesperre |
| L1 | 0.47 µH, Sättigungsstrom TBD | U4-Induktivität |
| RFB1/RFB2 | 560 kΩ / 100 kΩ, 1 % | U4 nominal 3.30 V |

## Netze

```text
J1.VBUS -> D1.VBUS -> U1.IN
U1.OUT -> USB_IN_PROTECTED -> U2.CHGIN(23,24)
J1.CC1 -> U2.CC1(5)
J1.CC2 -> U2.CC2(4)
J1.D+ -> U3.COM_D+; U3.CHG_D+ -> U2.DP(6); U3.HOST_D+ -> M01_USB_D+
J1.D- -> U3.COM_D-; U3.CHG_D- -> U2.DN(7); U3.HOST_D- -> M01_USB_D-
U2.INOKB(2) -> M01_USB_DET (pull-up on SYS/3V3 as qualified)
U1.ILIM/EN <- USB_ILIM_DEFAULT + USB_RUN_PERMIT (default safe)

U2.BST(1) -- C_BST 0.1uF -- U2.LX(20,21)
U2.LX(20,21) -- L_U2 0.47uH -- U2.SYS(15,16)
U2.BYP(22) -- C_BYP 10uF || 22uF -- GND
U2.SYS(15,16) -- C_SYS 2x10uF -- GND
U2.BATT(13,14) -- C_BATT 10uF -- BAT_SENSE -- J2.PACK+
J2.PACK- -> GND
U2.VDD(10) -- 2.2uF -- GND
U2.PVL(17) -- 2.2uF -- GND
U2.IFAST(12) -- 24.9k reference/DNP until pack current is set -- GND
J3.NTC -> NTC_SENSE -> U2.THM(11); U2.PVL -> R_NTC_BIAS -> NTC_SENSE
Q1/U6 open-drain CHG_KILL_L -> U2.THM(11)
U2.ENBST(8) -> R_ENBST_LOW -> GND
U2.STAT(3) -> M04/DEBUG_STAT (optional pull-up)

U2.SYS -> U4.VIN(10); U4.GND(8), AGND(3) -> GND
U4.EN(1) <- 3V3_EN; U4.MODE(2) -> GND (PFM working state)
U4.L1(9) -- L_U4 0.47uH -- U4.L2(7)
U4.VOUT(6) -> 3V3; U4.FB(4) <- RFB1/RFB2; U4.PG(5) -> 3V3_PG

U5.IN1+/IN1- -> USB_IN_SENSE+/-
U5.IN2+/IN2- -> BAT_BIDIR_SENSE+/-
U5.IN3+/IN3- -> 3V3_LOAD_SENSE+/-
U5.SDA/SCL -> M01_I2C; U5.VS -> 3V3; U5.GND -> GND
```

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
