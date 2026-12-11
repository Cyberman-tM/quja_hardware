# Idealisiertes M05-Modell

Für Quelle *k* gilt am Zwischenkreis `V`:

`I_k(V) = clamp((Vset_k - V) / Rdroop_k, 0, Ilimit_k)`

Die Rückstromsperre ist die untere Klammer bei 0 A. Für die Ausgangswerte
werden `Vset = [4.6, 4.3, 4.0] V`, `Ilimit = 0.5 A` und
`Rdroop = [0.6, 0.6, 0.6] ohm` verwendet. Dadurch fällt jede Quelle bei
ihrem Stromlimit um 0,3 V ab; die nächste Quelle beginnt am vorgesehenen
gestaffelten Sollwert zu unterstützen. Der Bus wird durch Nullstellensuche
aus `sum(I_k(V)) = Iload(V)` bestimmt; der Strom wird nicht vorgegeben.

Für die Konstantleistungslast ist `Iload = P/V`. Eine negative oder nicht
konvergierende Busspannung gilt als Unterversorgung.
