# M05 Variante B – Netz- und Blockbeschreibung

Quelle: `M05-VARIANTE-B.kicad_sch`, Export mit KiCad 10.0.8 am 14.12.2026. Die XML-Netzliste ist maßgeblich für Pin- und Netznamen; dieses Dokument beschreibt die Absicht und die offenen Grenzen.

## B1/B2 – USB und MAX77787

`J1` führt VBUS, CC1/CC2 und den direkten Datenpfad `M01_USB_D+/M01_USB_D-`. `U2` ist `MAX77787HEWX+` als 3,60-V-LiFePO₄-Arbeitskandidat. `ENBST` bleibt low; VSET/INLIM/IFAST und CHGENB/STBY sind als offene Arbeitsgegenstellen geführt. B setzt voraus, dass CC/BC1.2/AICL/PowerPath des MAX den externen U1/U7/U8-Ersatz bilden. 100-mA-Pre-Enumeration, DCP/Powerbank, Suspend, Inrush, Back-Power und CHGENB/STBY-Zustände bleiben M1–M6.

## B3/B4 – Pack, NTC und Ladesperre

`J2`, `F1`, `Q2`, `J3`, `U6` und die NTC-Beschaltung bleiben als konservative Arbeitsblöcke erhalten. `Q2` ist kein nachgewiesener back-to-back-P-FET-Isolator. THM-Kill, NTC offen/kurz, Trägerkontakt und Recovery-Isolation sind offene Hardware-Nachweise; Firmware ist nicht als Sicherheitsfunktion angesetzt.

## B5/B6 – UVLO und ON–OFF–RECOVERY

`U9 TPS3840DL26DBVR`, `U10 SN74LVC1G74DCUR`, `SW1`, R8/R9/C13 bleiben aus AP4 als Arbeitskandidaten. `SYS_UVLO_N`, `PWR_PRE_N`, `PWR_CLR_N`, `3V3_EN`, `PACK_ISOLATE_RECOVERY_TBD` und `M01_CHIP_PU_TBD` sind getrennte Schnittstellen. PRE/CLR-Power-up, Restladung, echte kontaktlose OFF-Isolation und USB-only-RECOVERY sind nicht verifiziert.

## B7 – 3V3

`U4 TPS63802DLAR` versorgt `3V3` aus `SYS`; L1 ist der Kandidat `XFL4015-471ME` (5,4 A Isat, damit unter dem bisherigen 6-A-Arbeitskriterium). RFB 511 kΩ/91 kΩ, C_IN/C_OUT und 2-A-Dauer plus Transientenreserve bleiben zu qualifizieren.

## B8 – Messung

`U5 INA3221` misst USB/BAT/SYS; `U11 INA219BIDR` misst die 3V3-Last. Shunts, Kelvinführung, Adressen, Gleichtakt, OFF/Suspend und Back-Power sind offen. INA219-ALERT wird nicht verwendet; die Messung ist keine Sicherheitsabschaltung.

## ERC und Grenzen

KiCad meldet 86 nicht unterdrückte Verstöße im kopierten Arbeitsstand. DNP-Markierungen ersetzen keine Verbindungsprüfung; es wurden keine pauschalen No-Connects oder ERC-Unterdrückungen hinzugefügt. Beide Varianten bleiben BLOCKIERT.
