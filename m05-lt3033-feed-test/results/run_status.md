# Laufstatus 11.12.2026

- `write_analysis.ps1`: erfolgreich, 82 Berechnungszeilen erzeugt.
- `write_analysis.py`: als portable Referenz vorhanden; der Python-Launcher
  des Hosts war nicht ausführbar.
- `run_native_smoke.ps1`: Modell und LTspice gefunden; Batch-Aufruf lieferte
  trotz Wartezeit weder `log` noch `raw` und wurde daher abgebrochen.
- Das unveränderte Herstellerbeispiel lief manuell erfolgreich; der
  zusammengefasste Log steht unter `manufacturer_example.log`.
- Die eigene CV/CC/Rückstromnetlist und manuelle Ausführung stehen in
  `../spice/lt3033_native_tests.cir` und `../docs/manual-run.md`.
- Keine eigenen Simulations-CSV, keine eigenen Zeitreihen und keine
  technische Freigabe.
