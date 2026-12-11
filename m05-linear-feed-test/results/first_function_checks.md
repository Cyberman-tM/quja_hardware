# M05 – erste Funktionsprüfungen

> **K1/W2-Status:** Diese ursprünglichen Ergebnisse sind wegen unphysikalischer
> Ersatzmodellströme ungültig als CV/CC-/Rückstrom-Funktionsnachweis. Die Werte
> und Logs bleiben unverändert als Rohbefund erhalten. Die korrigierte Variante
> liegt unter `../corrected-function-model/`.

Ausgeführt am 11.12.2026 mit ngspice 47 über
`C:\Tools\ngspice\bin\ngspice_con.exe`.

| Prüfung | Messpunkt | Ergebnis |
|---|---|---:|
| A, 250-mA-Last | VBUS bei 40 ms | 4,30145 V |
| A, 250-mA-Last | Laststrom | 250,084 mA |
| A, 250-mA-Last | Gate1 / Gate2 | 4,31624 V / 4,09784 V |
| B, 750-mA-Last | VBUS bei 40 ms | 2,87668 V |
| B, 750-mA-Last | Last-/Einspeisestrom | 501,776 mA / 501,776 mA |
| B, 750-mA-Last | Gate1 / Gate2 | 21,687 mV / 18,181 mV |
| C, externer 4,8-V-Bus | VBUS bei 40 ms | 4,77225 V |
| C, externer 4,8-V-Bus | Eingangsstrom | 4,746e-12 A |
| C, externer 4,8-V-Bus | externer Busstrom | 277,457 mA |
| C, externer 4,8-V-Bus | Gate1 / Gate2 | 5,000 V / 4,772 V |

Fall A und B verwenden 5 V Eingang, 4,3 V Sollwert, 500 mA Limit und 470 µF
Buskapazität. Fall C speist den Bus extern mit 4,8 V und entfernt den
USB-Eingang nach 50 ms.

## Grenzen

Das Modell verwendet keinen Hersteller-MOSFET- oder INA181-Makromodelllauf.
VCC ist eine ideale 5-V-Modellversorgung für die lokalen Analogklemmen. Die
Ergebnisse belegen die drei Funktionshypothesen, nicht DC-SOA, Thermik,
Bauteiltoleranzen, reale Opamp-Sättigung oder Layoutstabilität.
