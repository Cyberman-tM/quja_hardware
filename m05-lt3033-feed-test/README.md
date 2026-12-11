# M05 – LT3033-Referenzpfad

Stand: 11.12.2026. Eigenständiges Prüfprojekt für genau einen USB-5-V-
Einspeisepfad. Keine Dreiquellen-Simulation, kein Batteriepfad, kein M07,
keine Integration in M14 und keine Fertigungsfreigabe.

## Ergebnis dieser Runde

Der LT3033 bleibt ein technischer Referenzkandidat. ADI weist ein LTspice-
Modell aus, aber auf dem Prüfhost ist weder LTspice installiert noch konnte
das offizielle DC2362A-Archiv zuverlässig abgerufen werden. Das Modell wird
nicht rekonstruiert, konvertiert oder als eigenes Ersatzmodell ausgegeben.
Die ngspice-Ausführung ist deshalb bis zur Bereitstellung des autorisierten
Modells blockiert. Es wurden keine simulierten Erfolgsergebnisse erzeugt.

## Projektdateien

- `spice/lt3033_feed_template.cir`: ngspice-47-Testgerüst mit externer
  `.include`-Stelle, Herstellerkonfiguration 5 V → 4,3 V und 500 mA.
- `scripts/run_model_test.ps1`: prüft Modellpfad und Simulator; startet erst
  bei explizit gesetztem `LT3033_MODEL_PATH`.
- `scripts/write_analysis.py`: erzeugt die reproduzierbare Rechen-CSV für
  ILIM-Widerstände und Bus-/Verlustannahmen.
- `docs/model-provenance.md`: Herkunft, Modellstatus und Weitergabestatus.
- `docs/bench-plan.md`: Prüfstandsplan für den Blocker-Fortschritt.
- `results/analysis.csv`: ausgeführte Berechnung, keine Simulation.

## Ausführung

```powershell
python scripts/write_analysis.py
./scripts/run_model_test.ps1
```

Der zweite Aufruf endet ohne Modell absichtlich mit einem erklärten Fehler.
Mit einem rechtmäßig verfügbaren LT3033-Modell kann dessen vollständiger Pfad
über `LT3033_MODEL_PATH` gesetzt werden. Das Modell wird nicht committed.
