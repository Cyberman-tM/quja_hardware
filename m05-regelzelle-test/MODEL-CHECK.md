# Hersteller-Modelle – gezielter Nutzbarkeitscheck

Geprüft am 12.12.2026. Die ZIP-Dateien wurden nur temporär unter
`Z:\Temp\quja-m05-model-check` entpackt und nicht als Projektquellen
übernommen.

| Bauteil | Herstellerquelle / Modell | Befund |
|---|---|---|
| TPS62933 | TI `SLUM790.ZIP`, `TPS62933_TRANS.LIB`, verschlüsselt | Vorhanden; PSpice transient, Pinfolge `BST EN FB GND RT SS SW VIN`, Model-Version 1.00. PSpice-verschlüsselt; ngspice-/KiCad-Kompatibilität nicht verifiziert. IQ und Temperaturabhängigkeiten laut Modellhinweis nicht modelliert. |
| TPS62933P | TI `SLUM818.ZIP`, `TPS62933P_TRANS.lib` | Vorhanden; unverschlüsseltes PSpice-Transientenmodell. Nicht als Ersatz für TPS62933 im Entwurf verwendet. |
| INA186A1 | TI `SBOMBE8.ZIP`, `ina186a1.lib` | Vorhanden; TI/TINA-designiertes All-in-One-Modell, Pinfolge `IN+ IN− OUT REF ENABLE VS GND`. Datei ist lesbar, aber Simulator-/Lizenzkompatibilität außerhalb TINA/PSpice nicht nachgewiesen; TI weist auf Grenzen bei VS < 5 V bzw. großen Ausgangshüben hin. |

Kein Modell wurde ausgeführt. Damit ist nur die Verfügbarkeit des
Herstellerartefakts, nicht die Funktion der Regelzelle, geprüft.

Primärquellen: https://www.ti.com/product/TPS62933,
https://www.ti.com/product/INA186 und Datenblätter SLUSEA4D/SBOS318B.
