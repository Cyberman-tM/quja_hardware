# Netlist- und Modellnotizen

**K1/W2-Hinweis:** Die ursprünglichen Logs dieses Modells sind wegen
unphysikalischer Ersatzmodellströme kein gültiger Funktionsnachweis. Diese
Notizen beschreiben den unveränderten historischen Kandidaten; die korrigierte
Funktionsmodell-Variante liegt unter `../corrected-function-model/`.

Die Netlist verwendet endliche Einpol-Regelverstärker und einen einfachen
P-MOSFET-Kanal als Entwicklungsersatz. Der Verstärker hat `A0=1e5` und eine
dominante Polstelle von etwa 100 Hz (`1 kΩ · 1,591 µF`), also ungefähr 10 MHz
GBW statt 100 GHz. Die Ausgangsklemmen beziehen sich auf die echte 5-V-Quelle
`VCC` und nicht auf einen Knotennamen.

Der Makroblock ist kein idealer CV/CC-Funktionsblock: Strommessung, serieller
Shunt, common-drain-PMOS-Pfad, getrennte Gate-Source-Pull-ups/-downs,
Gatekapazität, Last, Buskapazität und Rückstrompfad sind explizit modelliert.
Er ersetzt aber keinen Hersteller-Makromodelllauf.

Die Platzhalter `INA181` und `TLV9062` sind deshalb in der Netlist als lokal
dokumentierte Entwicklungsmodelle gehalten. Beim Einbinden realer Modelle
ist auf Pinreihenfolge, Common-Mode-Bereich, Ausgangssättigung und
Konvergenzparameter zu achten. Der Leistungstransistor muss insbesondere eine
DC-SOA-taugliche Herstellerbeschreibung erhalten.

