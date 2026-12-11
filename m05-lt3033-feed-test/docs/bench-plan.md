# Prüfstandsplan LT3033

## Aufbau

Ein einzelner LT3033-Pfad mit strombegrenzter 5-V-Quelle, Kelvin-Messung am
Eingang und Ausgang, 10 µF mindestens am Eingang und Ausgang sowie zunächst
470 µF zusätzlicher Buskapazität. ADJ wird auf 4,3 V eingestellt, zunächst
500 mA ILIM. Keine ideale externe Rückstromsperre in Serie.

## Messfolge

1. Leerlauf und 250 mA: 5,25/5,00/4,75/4,50/4,25 V Eingang, VOUT, IIN, IOUT,
   GND-Strom und Temperatur zeitaufgelöst erfassen.
2. 5,73 Ω Last bei 4,3 V: Übergang in CC und zurück mit 470 µF; IIN darf
   nicht nur aus IOUT abgeleitet werden.
3. ILIM 100/500/900/1500/3000 mA. 100/500/900 mA sind gegen die
   Herstellercharakterisierung gesondert zu prüfen; 3 A ist ein Grenzfall,
   keine Dauerbetriebsfreigabe.
4. Rückstrom: Bus extern oberhalb VSET, SHDN aus, Eingang nacheinander auf 0 V
   und hochohmig getrennt; Leckstrom und Spitzen aufzeichnen.
5. Eingangsverlust und Wiederkehr mit aktivem Laststrom; keine künstliche
   Eigenversorgung des ICs aufrechterhalten.

## Abbruchkriterien

Keine Erfolgsaussage bei fehlendem Modell, unklarer Pinreihenfolge,
Konvergenzproblemen, künstlich geklemmten Strömen oder fehlender
Leistungsbilanz. Eine thermische Freigabe erfordert Messung und Layout-
Bewertung, nicht nur eine SPICE-Kurve.
