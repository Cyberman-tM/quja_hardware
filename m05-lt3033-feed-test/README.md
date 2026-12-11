# M05 – LT3033-Referenzpfad

Stand: 11.12.2026. Eigenständiges Prüfprojekt für genau einen USB-5-V-
Einspeisepfad. Keine Dreiquellen-Simulation, kein Batteriepfad, kein M07,
keine Integration in M14 und keine Fertigungsfreigabe.

## Ergebnis dieser Runde

Der LT3033 bleibt ein technischer Referenzkandidat. Das offizielle ADI-Modell
und Symbol sind lokal in der LTspice-Installation vorhanden und wurden anhand
der Pinreihenfolge verifiziert. Der native Batch-Aufruf von LTspice beendet
sich auf diesem Host jedoch ohne `log`/`raw`; eine erneute Ausführung darf
deshalb nicht als Simulationsergebnis gewertet werden. Es wurden keine
simulierten Erfolgsergebnisse erzeugt.

## Projektdateien

- `spice/lt3033_feed_template.cir`: ngspice-47-Testgerüst mit externer
  `.include`-Stelle, Herstellerkonfiguration 5 V → 4,3 V und 500 mA.
- `scripts/run_model_test.ps1`: prüft Modellpfad und Simulator; startet erst
  bei explizit gesetztem `LT3033_MODEL_PATH`.
- `scripts/run_native_smoke.ps1`: bindet die lokale ADI-Datei ein und prüft
  den nativen LTspice-Batchpfad.
- `scripts/write_analysis.py`: erzeugt die reproduzierbare Rechen-CSV für
  ILIM-Widerstände und Bus-/Verlustannahmen.
- `docs/model-provenance.md`: Herkunft, Modellstatus und Weitergabestatus.
- `docs/bench-plan.md`: Prüfstandsplan für den Blocker-Fortschritt.
- `results/analysis.csv`: ausgeführte Berechnung, keine Simulation.

## Ausführung

```powershell
python scripts/write_analysis.py
./scripts/run_native_smoke.ps1
```

Der native Smoke-Test endet derzeit ohne Ergebnisdateien; das Modell wird
nicht committed. Die Ausführung muss anschließend interaktiv in LTspice oder
auf einem Host mit funktionierendem Batchpfad wiederholt werden.
