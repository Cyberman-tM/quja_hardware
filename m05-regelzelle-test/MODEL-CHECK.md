# Hersteller-Modelle – gezielter Nutzbarkeitscheck

Geprüft am 12.12.2026. Die ZIP-Dateien wurden nur temporär unter
`Z:\Temp\quja-m05-model-check` entpackt und nicht als Projektquellen
übernommen.

| Bauteil | Herstellerquelle / Modell | Befund |
|---|---|---|
| TPS62933 | TI `SLUM790.ZIP`, `TPS62933_TRANS.LIB`, verschlüsselt | Vorhanden; PSpice transient, Pinfolge `BST EN FB GND RT SS SW VIN`, Model-Version 1.00. PSpice-verschlüsselt; ngspice-/KiCad-Kompatibilität nicht verifiziert. IQ und Temperaturabhängigkeiten laut Modellhinweis nicht modelliert. |
| TPS62933P | TI `SLUM818.ZIP`, `TPS62933P_TRANS.lib` | Vorhanden; unverschlüsseltes PSpice-Transientenmodell. Nicht als Ersatz für TPS62933 im Entwurf verwendet. |
| INA186A1 | TI `SBOMBE8.ZIP`, `ina186a1.lib` | Vorhanden; TI/TINA-designiertes All-in-One-Modell, Pinfolge `IN+ IN− OUT REF ENABLE VS GND`. Datei ist lesbar, aber Simulator-/Lizenzkompatibilität außerhalb TINA/PSpice nicht nachgewiesen; TI weist auf Grenzen bei VS < 5 V bzw. großen Ausgangshüben hin. |

Vorprüfung am 12.12.2026: Die Artefakte sind als Herstellerquellen
identifiziert, aber in der verfügbaren ngspice-Umgebung nicht als belastbare
Zellmodelle ausführbar. Das TPS62933-Modell ist PSpice-verschlüsselt; das
INA186A1-Modell ist TI/TINA-designiert. Für beide wurde daher kein
Hersteller-Funktionswert behauptet. Die Funktionssimulation verwendet eine
separat gekennzeichnete, endliche elektrische Modellierung mit Bilanzierung
(siehe `simulation/README.md`), nicht diese Makromodelle.

## Verifizierte Herstellerdaten

| Bauteil | Datenblattbefund | Konsequenz |
|---|---|---|
| TPS62933 | SLUSEA4D Rev. D, 3,8–30 V VIN, 3 A, 0,8 V FB, Prebias/UVLO/Hiccup beschrieben | 5-V-USB-Zelle grundsätzlich im Eingangsbereich; konkrete L/C/Loop-Qualifikation offen |
| TPS25947 | SLVSFC9C Rev. C, 2,7–23 V, 28 mΩ typisch, Open-Drain PG, echte Rückstromsperre | als Ein-/Ausgangskandidat plausibel; ILM, Inrush, OVC und thermische Grenzen separat prüfen |
| INA186A1IDDFR | SBOS318B Rev. B, VS 1,7–5,5 V, G=25, ±50 µV max. | DDF-Enable und Pull-down am Messknoten erforderlich |
| TLV3011BIDBVR | SBOS300C Rev. C, Open-Drain, 1,65–5,5 V | korrigiert TLV3012B-Push-Pull-Fehler |
| TLV70333DBVR | SBVS305, 2–5,5 V Eingang, 3,3 V, 300 mA | OVCSEL-/VBUS-Transienten dürfen 5,5 V nicht überschreiten |
| LM4040D25 | SLOS456Q Rev. Q, 2,5 V D-Grade, Mindeststrom laut Datenblatt | 6,8-kΩ-Vorwiderstand als Arbeitswert, Toleranzkette offen |

Quellen: TI [TPS62933](https://www.ti.com/lit/ds/symlink/tps62933.pdf),
[TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf),
[INA186](https://www.ti.com/product/INA186),
[TLV3011B](https://www.ti.com/product/TLV3011B),
[TLV703](https://www.ti.com/product/TLV703) und
[LM4040](https://www.ti.com/lit/ds/slos456q/slos456q.pdf).

Primärquellen: https://www.ti.com/product/TPS62933,
https://www.ti.com/product/INA186 und Datenblätter SLUSEA4D/SBOS318B.
