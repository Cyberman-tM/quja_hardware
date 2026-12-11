# GPT-Übergabe – M05-Simulation, 0,02-Ω-Variante

Die 0,6-Ω-Referenz wurde erhalten. Ergänzt wurde `m05-power-sharing-test/variant_0p02_continuous/` mit individuellen Limits, statischer Limitprüfung und 18 dynamischen ngspice-Läufen.

Wichtigstes Ergebnis: Bei 3 A USB-Datenlimit, 0,5 A USB-Stromlimit und 1 A Last ergibt die neue Variante 1,000/0/0 A statt 0,75/0,25 A. Damit ist Frage A im idealisierten Modell mit Ja beantwortet.

Frage B: Die Charakteristik reagiert deutlich auf τ und Cbus. 10 µs ist in diesem Modell am ruhigsten; 100 µF verstärkt Überschwingen. Bei 1 ms und 100 µF tritt im Konstantleistungsfall numerisches Weglaufen auf. 470 µF/1 ms bleibt überschwingend, aber ohne negatives Artefakt.

Ausgeführt: ngspice-47 über `scripts/run_investigation.ps1`, 100-ms-Zeitreihen. Python konnte lokal nicht gestartet werden; beide Windows-App-Aliase waren nicht ausführbar. Die korrigierte `scripts/simulate.py` liegt für unabhängige Ausführung bei.

Keine Hardware-, Firmware-, Komponenten- oder Produktionsänderung. Keine reale Reglerstabilität nachgewiesen.

