# Manueller LTspice-Lauf

## Voraussetzungen

- LTspice 26.x installiert.
- ADI-Modell lokal: `...\LTspice\lib\sub\LT3033.sub`.
- Keine Modelldatei in das Repository kopieren.

## Herstellerbeispiel

1. `C:\Users\chris\AppData\Local\LTspice\examples\Applications\LT3033.asc`
   öffnen und unverändert ausführen.
2. Log öffnen und LTspice-Version, geladene `LT3033.sub`, Solverstatus und
   Laufzeit sichern. Das Beispiel prüft nur den Hersteller-Operating-Point,
   nicht die M05-CV/CC-/Rückstromanforderungen.

## Eigene Tests

1. `spice/lt3033_native_tests.cir` in LTspice öffnen.
2. `__LT3033_SUB__` durch den lokalen absoluten Pfad ersetzen.
3. `TEST=0` ausführen: 5 V Eingang, 4,3 V Sollwert, ungefähr 250 mA CV.
4. `TEST=1` ausführen: 5,73 Ω Last, 1,04 kΩ ILIM, Übergang in CC.
5. `TEST=2` ausführen: SHDN=0, Eingang=0 V, externer Bus 4,8 V über 0,1 Ω.
6. Log, Raw-Zeitreihe und exportierte CSV sichern. Zu prüfen sind VOUT,
   IUSB, IEXT, Laststrom, PWRGD, Einschwingen und stationäre Bilanz; eine
   Endspannung allein ist kein Erfolgskriterium.

Die Netlist verwendet einen Widerstand vom Ausgang zum PWRGD-Pin statt einer
idealen 5-V-Quelle. Reverse Current wird ausschließlich über das LT3033-
Modell geprüft; keine zusätzliche ideale Sperre verdeckt das Verhalten.
