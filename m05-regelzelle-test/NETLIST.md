# Netz-/Pinliste und Dimensionierung

## Leistungsweg

`USB_VBUS` → `U1 TPS259472ARPWR` (OUT=`VBUS_PROT`) → `RSH1 20 mΩ`
Kelvin-Sense (`SHUNT_IN`, `SHUNT_OUT`) → `U2 TPS62933` VIN → L1 →
`BUCK_OUT_PRE` → `U6 TPS259472ARPWR` (Ausgangssperre) → `CELL_BUS_OUT`.

Der primäre `U2 FB`-Abgriff liegt **vor** der Ausgangssperre an
`BUCK_OUT_PRE`; `CELL_BUS_OUT` ist ein zusätzlicher Diagnosesense. Dadurch
bleibt die Buck-Schleife bei gesperrtem Ausgangselement geschlossen. U6 und
die Rückstromfunktion bleiben separat zu qualifizieren.

## Messung und Sollwert

- `U3 INA186A1`: IN+ = `SHUNT_IN`, IN− = `SHUNT_OUT`, VS=`VA_3V3`, REF=0 V,
  EN=`EN_SAFE`, OUT=`I_SENSE`. A1 = 25 V/V.
- `RSH1=20 mΩ`, Kelvin. Damit `I_SENSE = 25·0,020·I = 0,5 V/A·I`.
- Sollwertteiler aus gepufferten 2,500 V: `RSET_BOT=10,0 kΩ` nach GND und
  eine bestückte Auswahl `RSET_TOP`: 615 kΩ (80 mA), 96,2 kΩ (470 mA),
  25,2 kΩ (1,420 A), 7,50 kΩ (2,850 A). Das sind Nominalwerte, keine
  USB-Freigaben.

## Äußerer Fehlerverstärker / FB-Injektion

`U4A TLV9002`: + = `I_SENSE`, − = `VSET`; `RERR=10,0 kΩ` von − nach VSET,
`RFB=100 kΩ` von OUT nach −, `CINT=100 nF` parallel zu RFB. `RINJ=22,0 kΩ`
und `D_FB=BAT54H` von `EA_OUT` nach `U2 FB` injizieren positiven Strom.
Der DC-Pfad ist damit definiert; die Schaltung ist ein begrenzter PI-/Lag-
Ansatz mit festem FB-Teiler (`R_FBT=31,6 kΩ`, `R_FBB=10,0 kΩ`), dessen
Schleifenstabilität noch nicht nachgewiesen ist.

`RCL=10 kΩ` liegt zwischen EA_OUT und dem Clamp-Knoten. `DCL_L` klemmt gegen
GND, `DCL_H` gegen `VA_3V3`; die Dioden begrenzen den Integrator praktisch,
ersetzen aber keine Regelungsqualifikation. Der bisherige `R_AW`-Parallelpfad
wird entfernt; der endliche Clamp begrenzt `EA_OUT` auf etwa 0,65…2,9 V und
wird bei `EN_SAFE=LOW` auf den unteren Zustand gezogen.

## Versorgung, Freigabe und OVP

- `U5 TLV70333DBVR`: `VBUS_PROT` → `VA_3V3`, je 1 µF an IN/OUT.
- `U4B` puffert die 2,5-V-Referenz `U7 LM4040D25IDBZT`.
- `U8 TLV3011BIDBVR` (Open-Drain) überwacht `CELL_BUS_OUT`: 191 kΩ oben /
  100 kΩ unten
  ergeben nominal `1,242·(1+191/100)=3,61 V`; 1 MΩ Rückkopplung ist eine
  kleine Hysterese. Open-Drain `OVP_KILL` zieht `EN_SAFE` und U2 EN über
  100 kΩ-Pull-ups auf LOW. Schwelle und Hysterese müssen mit Datenblatt-
  toleranzen qualifiziert werden.
- `EN_SAFE` ist die verdrahtete UND-Freigabe aus USB-Sink-Controller,
  Recovery/Reset und OVP-Kill. Kein Firmware-only-Schutz. U2 EN erhält 100 kΩ
  nach `VA_3V3` und 10 nF nach GND; U3 EN folgt `EN_SAFE`.

## Prüfanschlüsse

TP1 `USB_VBUS`, TP2 `VBUS_PROT`, TP3 beidseitig `RSH1`, TP4 `I_SENSE`,
TP5 `VSET`, TP6 `EA_OUT`, TP7 `U2 FB`, TP8 `BUCK_OUT_PRE`, TP9
`CELL_BUS_OUT`, TP10 `OVP_KILL`, TP11 `EN_SAFE`, TP12 `VA_3V3`.
