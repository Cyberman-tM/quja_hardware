# M05-Variante: 0,02 Ω und kontinuierliche Strombegrenzung

Diese Variante ergänzt die unveränderte Referenz unter `../`. Sie ist ein
idealisiertes Funktionsmodell, kein Hersteller- oder Transistormodell.

Parameterhypothese: `Vset = 4,6/4,3/4,0 V`, `Rdroop = 0,02 Ω`, individuelle
kontinuierliche Stromlimits je Quelle, Rückstromsperre bei 0 A. Die
Referenzdynamik ist `tau = 1 ms` und `Cbus = 470 µF`.

`scripts/run_investigation.ps1` führt ngspice für die statische Limitmatrix,
die fokussierte Dynamikfolge (0,25/0,75/1,5 A beziehungsweise 1/3/6 W) und
den Quellenverlust-/Wiederkehrtest aus. `scripts/analyze_dynamic.js` erzeugt
die tabellarische Übergangsauswertung und SVG-Diagramme. `scripts/simulate.py` ist die
korrekturierte Python-Auswertung; sie erkennt Konstantleistungs-Maxima auch
ohne Vorzeichenwechsel, behandelt Null-Last und kennzeichnet Grenzfälle.

Das aktive Konstantleistungsmodell verwendet nur für diese Untersuchung die
dokumentierte hypothetische Begrenzung `I=P/max(Vbus,3,0 V)`. Das bisherige
unbegrenzte Modell bleibt in `netlists/dynamic_parameterized_reference.cir`
als Referenz erhalten. Beide sind idealisierte Funktionsmodelle und kein
Nachweis realer Reglerstabilität, Thermik oder Rückstromfestigkeit.

