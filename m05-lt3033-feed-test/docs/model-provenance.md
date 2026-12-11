# Modell- und Quellenstatus

## Herstellerquellen

- ADI Produktseite: https://www.analog.com/en/products/LT3033.html
- ADI Datenblatt Rev. A: https://www.analog.com/media/en/technical-documentation/data-sheets/LT3033.pdf
- ADI DC2362A-Designdateien: https://www.analog.com/media/en/evaluation-documentation/evaluation-design-files/DC2362A.zip

Die Produktseite nennt ein verfügbares LTspice-Modell und die DC2362A-
Designdateien. Der Datenblattstand ist Rev. A vom 28.08.2018. Die dort
beschriebenen Eckwerte sind Herstellerdaten; die CSV dieses Projekts enthält
nur daraus abgeleitete Berechnungen.

## Modellstatus

- Simulator vorhanden: ngspice 47 (`C:\Tools\ngspice\bin\ngspice_con.exe`).
- LTspice auf dem Prüfhost: installiert unter
  `C:\Users\chris\AppData\Local\Programs\ADI\LTspice\LTspice.exe`.
- Offizielle Modelldatei: lokal vorhanden unter
  `C:\Users\chris\AppData\Local\LTspice\lib\sub\LT3033.sub`.
- Offizielles Symbol: lokal vorhanden unter
  `C:\Users\chris\AppData\Local\LTspice\lib\sym\PowerProducts\LT3033.asy`.
- ngspice-Kompatibilität: nicht nachgewiesen; das Modell ist eine native
  LTspice-Datei.
- Lizenz/Weitergabebedingungen des ADI-Modells: vor einer Übernahme zu
  bestätigen; deshalb wird keine Modelldatei committed.
- Ersatzmodell: bewusst nicht erstellt; ein Ersatz würde das zu prüfende
  IC-Verhalten verdecken.

## Abgrenzung

Die Datenblattwerte für ADJ-Referenz, Stromlimit, Dropout, Reverse Current,
Kondensatoren und GND-Strom sind Herstellerdaten. Die R_ILIM-Werte und
Verlust-/Busstromwerte in `results/analysis.csv` sind Berechnungen mit
ausgewiesenen Annahmen. Der native Batch-Smoke-Test wurde angesetzt, lieferte
aber auf diesem Host weder Log noch Raw-Datei; damit bleiben alle Regelungs-,
Rückstrom- und Zeitreihenergebnisse offen.
