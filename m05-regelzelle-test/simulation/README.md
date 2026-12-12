# Stufe-5-Simulation der Einzelzelle

Die Simulation ist ein ausdrücklich gekennzeichnetes Funktionsmodell. Die
TI-Makromodelle für TPS62933 und INA186A1 wurden auf Herkunft, Pinmapping und
Modelltyp geprüft, sind in der verfügbaren ngspice-Umgebung aber nicht
belastbar ausführbar (verschlüsselt bzw. TINA-designiert). Daher werden keine
Herstellerwerte aus ihnen simuliert.

Das Modell bildet den Energiepfad mit endlicher Quelle, endlichem Pfadverlust,
begrenztem Zellstrom, Last, Buskapazität und unabhängigem Reverse-/Enable-
Signal ab. `I_SENSE = 0,5 V/A · I_IN` ist die Herstellerformel aus INA186A1
und 20-mΩ-Shunt, kein INA-Makromodell. Die Stromregelung ist ein begrenzter
Funktionsblock mit positiver FB-Wirkung und nicht die geschlossene
TPS62933-Schleife.

Ausführung: `.\run_tests.ps1` und anschließend `.\check_results.ps1`.
Geprüft werden CV 250 mA, CC 500 mA an 5,733 Ω und externer Bus mit
Eingangsverlust. Die Prüfungen unterscheiden Anlauftransienten von
stationären Werten und prüfen Kapazitäts-/Leistungsbilanz sowie die
unabhängige Rückstromsperre.
