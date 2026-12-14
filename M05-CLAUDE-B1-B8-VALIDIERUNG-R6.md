# M05 – gezielte Validierung und Umsetzung der Claude-Blöcke B1–B8

Stand: 14.12.2026 · Status: **BLOCKIERT** · Claude-Originalbericht bleibt
unverändert unter `reviews/M05-ARCHITEKTUR-VEREINFACHUNG-CLAUDE-R6.md`.

## Ergebnis je Block

| Block | Validierter/umgesetzter Teil | Reststatus |
|---|---|---|
| B1 USB/Suspend | MAX77787-Datenblatt und EV-Kit als Quellen für CC, BC1.2, AICL, CHGENB/STBY und PowerPath bestätigt. U1/U3/U7/U8 bleiben im Schema, weil offene DP/DN, DCP/Powerbank, 100-mA-Start und Suspend-Zustände nicht allein durch Datenblattfunktionen bewiesen sind. | M1/M3/M4/M5/M6 erforderlich |
| B2 MAX77787 | Ballgruppen und sicherheitsrelevante Default-Signale bleiben sichtbar; `ENBST` low, `VSET`/`INLIM`/`IFAST` nicht blind bestückt. L2 erhielt den Cyntec-6,6-A-Arbeitskandidaten. | WLP-Fan-out, H-Variante und Packgrenzen offen |
| B3 Akkupfad | Q2/F1 bleiben als Schutzblock; keine Scheinfreigabe eines Einzel-FETs. | Q2/Q3–Q6, SOA, VGS, PCM/Stecker, M9/M13 offen |
| B4 Temperatur | Interner THM-Pfad bleibt aktiv; TLV7032-/NTC-B-Hardware wird wegen fehlender konkreter Schwellen-, Pin- und Toleranzprüfung nicht unbestätigt eingesetzt. | M11 sowie E4/E5 offen |
| B5 UVLO/Latch | Vorhandene U9/U10-SYS-UVLO/Latch-Schaltung bleibt real; Migration in die Pack-Domäne und Akkuabschaltung werden nicht behauptet. | M10/M15 und Pack-UV offen |
| B6 ON/OFF/RECOVERY | SW1 und getrennte Steuerlabels bleiben im Schaltplan; GPIO0, CHIP_PU, PG-Sink und kontaktloses OFF sind weiterhin TBD. | M12 offen |
| B7 3V3 | U4 bleibt TPS63802DLAR. L1 ist als `XFL4015-471ME`, Isat 5,4 A, dokumentiert; das liegt unter dem bisherigen 6-A-Arbeitskriterium und ist daher ausdrücklich keine stillschweigende Freigabe. | M8: Thermik/2-A-Reserve/effektive C offen |
| B8 Messung | U5-Kanäle: USB/BAT/SYS; U11 `INA219BIDR`: 3V3-Last. INA219-ALERT wird nicht verwendet; Adresse, Shunt, Kelvin und Back-Power offen. | Messqualifikation offen |

## Herstellerdaten und Einordnung

Der [MAX77787-Datensatz Rev. 1](https://www.analog.com/media/en/technical-documentation/data-sheets/max77787.pdf)
nennt integrierte USB-C-CC-Erkennung, BC1.2, AICL, PowerPath, True-Disconnect,
CHGENB, STBY und THM. Das [EV-Kit-Dokument](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX77787HEVKIT-MAX77787JEVKIT.pdf)
führt die praktischen Jumper-/Testzustände und die H-Variante mit 3,6-V-
LiFePO4-Konfiguration. Diese Herstellerangaben beweisen nicht die konkrete
Produktverdrahtung, den USB-Hostfall, die Packisolation im Recovery oder die
Schalter-/Resetsequenz.

Der [TPS3840-Datensatz](https://www.ti.com/lit/ds/symlink/tps3840.pdf) bestätigt
für `DL26` die Open-Drain-active-low-Variante und 2,6-V-Schwelle. Der
[SN74LVC1G74-Datensatz](https://www.ti.com/lit/ds/symlink/sn74lvc1g74.pdf)
bestätigt active-low PRE/CLR, 1,65–5,5-V-Versorgung und Ioff; er zeigt aber
auch, dass PRE und CLR gleichzeitig low ein nicht-stabiler Zustand ist. Die
RC-/Kontaktlogik bleibt deshalb zu prüfen.

Der [INA219-Datensatz](https://www.ti.com/product/INA219) bestätigt einen
bidirektionalen 26-V-I²C-Shuntmonitor mit programmierbaren Adressen und bis
1-mA-Versorgungsstrom. Er hat im vorgesehenen Arbeitsaufbau keinen ALERT-
Ausgang; das Signal wird nicht erfunden.

## Aktive Änderungen

- KiCad-Arbeitsschema und `NETLIST.md`: L1/L2-Kandidaten, B8-Kanalzuordnung
  und B1–B8-Status ergänzt bzw. korrigiert.
- `M05-INTEGRATION-KOSTEN-R6.md`: AP5-Integration bleibt die Artefaktbasis;
  dieses Dokument ergänzt die gezielte Claude-Validierung.
- `SAFETY-TESTPLAN-R6.md`: M1–M15 als konkrete M05-Nachweise und die
  B1–B8-Abhängigkeiten werden geführt; Messungen werden nicht behauptet.
- `OPEN_ISSUES.md` erhält den neuen Blockerstatus. `REQUIREMENTS.md` und
  `DECISIONS.md` bleiben unverändert.

## Freigabegrenze

Keine Entfernung von U1/U3/U6/U7/U8, keine Festlegung von E1–E8, keine
Bestellung/EVK-Beschaffung, kein PCB-Layout, keine Simulation, Firmware oder
Lithium-Fehltests. Die Architektur bleibt für unabhängige Review und
Product-Owner-Entscheidungen offen.
