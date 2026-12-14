# M05 AP5 – Integration, Vervollständigung und Kosten R6

Status: **BLOCKIERT für Review/Freigabe**. Der bestehende M05-Review-
Schaltplan ist technisch erweitert und mit KiCad 10.0.8 exportiert. Die
Symbole bleiben Arbeits-/Review-Symbole; es gibt kein PCB und keine
Fertigungsfreigabe.

## Integrierter Schaltplanstand

Im tatsächlichen `M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch` ergänzt:

- U9 `TPS3840DL26DBVR` als SYS-UVLO-Arbeitskandidat mit `SYS_UVLO_N`;
- U10 `SN74LVC1G74DCUR` als ON/OFF/RECOVERY-Latch mit `PWR_PRE_N`,
  `PWR_CLR_N` und `3V3_EN`;
- SW1 `SK-23D07 DPDT ON-OFF-ON` mit getrennten A/B-Steuersignalen;
- R8/R9 100 kOhm und C13 100 nF für Pull-/Setzimpuls-Arbeitswerte;
- U11 `INA219BIDR` als vierte getrennte Strommessstelle für SYS, neben
  U5-Kanälen für USB, Batterie und 3V3-Last.

Die Vierkanal-Messarchitektur ist damit sichtbar: `USB_IN_PROTECTED`,
`BAT_SHUNT_PACK+`, `3V3_LOAD_SENSE+` und `SYS/SYS_SENSE`. U11 verwendet
`M01_I2C`; Adresse, Shuntwert, Kelvinführung und ALERT bleiben zu qualifizieren.
Der zusätzliche Monitor ist keine Sicherheitsabschaltung.

KiCad 10.0.8 wurde über
`C:\Program Files\KiCad\10.0\bin\kicad-cli.exe` ausgeführt. Der Exportstand
beträgt 45 Bauteile, 82 Netze und 330 Pins. ERC: 87 nicht unterdrückte
Verstöße, kategorisiert als 41 `isolated_pin_label`, 25
`unconnected_wire_endpoint`, 7 `endpoint_off_grid`, 5
`lib_symbol_issues`, 3 `lib_symbol_mismatch`, 3 `power_pin_not_driven`,
2 `pin_not_connected` und 1 `label_dangling`. Gegenüber AP3 (39) sind die
zusätzlichen AP4/AP5-Arbeitssymbole und ihre noch offenen Gegenstellen
sichtbar; kein `no_connect`-Pauschalmarker und keine ERC-Unterdrückung wurde
hinzugefügt.

## Kostenstand AP4/AP5

Preisdatum: 14.12.2026, USD, Einzel-/10er-Staffeln nur soweit die Quelle sie
anzeigt. Preise sind Momentaufnahmen und nicht inklusive Versand, Steuer,
Bestückung oder PCB-Anteil.

| Ref. | MPN | Menge | Preisindikator | Status/Quelle |
|---|---|---:|---:|---|
| U4 | TPS63802DLAR, LCSC C2845237 | 1 | 10+ $0,8506 | [LCSC](https://www.lcsc.com/product-detail/C2845237.html) |
| U9 | TPS3840DL26DBVR | 1 | offen | Orderbarkeit/10er-Preis verifizieren |
| U10 | SN74LVC1G74DCUR, LCSC C70285 | 1 | 10+ $0,4394 | [LCSC](https://www.lcsc.com/product-detail/C70285.html) |
| U11 | INA219BIDR, LCSC C2155799 | 1 | ca. $1,09 Indikator | [LCSC-Kategorietreffer](https://www.lcsc.com/category/1006.html) |
| C_OUT | GRM188R60J226MEA0D, LCSC C77042 | 2 | Referenz ab $0,0378/Stk. | [LCSC](https://www.lcsc.com/product-detail/Multilayer-Ceramic-Capacitors-MLCC-SMD-SMT_muRata_GRM188R60J226MEA0D_22uF-226-20-6-3V_C77042.html) |
| L_U4 | XFL4015-471ME | 1 | offen | [Herstellerdaten](https://www.coilcraft.com/en-us/products/power/shielded-inductors/molded-inductor/xfl/xfl4015/xfl4015-471/) |
| SW1 | SK-23D07-Familie | 1 | offen | exaktes MPN/Preis offen |
| R8/R9/C13 | 100 kOhm/100 nF | 3 | offen | Bestückungs-/DC-Bias-Prüfung offen |
| U2/Q2/F1/J2/J3/U6 | AP3-Sicherheits-/Packpfad | — | offen | Pack, WLP, FET, NTC und Schutz nicht als 0 angesetzt |

Die rechnerische Teiluntergrenze der vier belegten Preisindikatoren liegt bei
ca. **$2,42** pro Gerät, ist aber keine vollständige M05-BOM. MAX77787,
Akku/Träger, Q2-Back-to-back-FET, Sicherung, NTC, USB-Schutz, Mess-Shunts,
Induktivität, Passivteile, Schalter, PCB/Bestückung, Versand und Steuer sind
nicht vollständig bepreist. Die 75-EUR-Anforderung bleibt daher offen; der
vollständige Packpreis und die 50-%-Sternchenregel werden nicht in dieser
Teiluntergrenze versteckt.

## Vervollständigung und Blocker

1. Der AP3-USB-Block enthält weiterhin historische/ungeklärte U7/U8-/U3-
   Gegenstellen; MAX77787-CC-Eigentümerschaft, INLIM, AICL/UVLO, Back-Power,
   D+/D− und 100-mA-Start sind nicht durch ERC gelöst.
2. Der AP3-Q2-Block ist weiterhin kein nachgewiesener bidirektionaler
   Recovery-Isolator. Body-Dioden, Gate-Grundzustand, Packfehler und
   Schaltreihenfolge benötigen konkrete MPN-/Datenblattprüfung und Messung.
3. U9-Variante/Orderbarkeit, U10-Power-up-Verhalten, DPDT-Kontaktmatrix,
   Entprellung und Reset-/Strap-Schnittstelle müssen gegen Originaldaten und
   den M01-Anschluss nachgezogen werden.
4. U11-Shunt, INA219-Gleichtakt-/Messbereich, I²C-Adresse, kleine Ströme und
   Versorgung bei OFF/Suspend sind offen.
5. Die 87 ERC-Verstöße sind zu klassifizieren und schrittweise zu bereinigen;
   ein niedriger ERC-Zähler wäre erst nach korrekter Gegenstellen- und
   Symbolprüfung aussagekräftig.

REQUIREMENTS.md und DECISIONS.md wurden nicht inhaltlich geändert. Keine
Bestellung, EVK-Beschaffung, Simulation, Firmware, Lithium-Fehlertests,
PCB- oder Fertigungsfreigabe.
