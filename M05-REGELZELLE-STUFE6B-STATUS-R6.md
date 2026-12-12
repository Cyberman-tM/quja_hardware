# M05 – Stufe 6b: Ersatzregler mit frei nutzbarem Herstellermodell

Stand: 12.12.2026. Ergebnis: **BLOCKIERT**. Es wurde kein neuer
Regelzellenschaltplan erstellt und keine Ersatzmodellierung verwendet.

## Kandidatenprüfung

| Kandidat | Herstellerbefund | ngspice-Ergebnis | Status |
|---|---|---|---|
| TPS62933P | TI: 3,8–30 V, 3 A, 0,8-V-FB, PFM; `SLUM818.ZIP` ausdrücklich unverschlüsseltes PSpice-Transientenmodell | Original-LIB wird geladen, bricht in ngspice 47 an originaler PSpice-`IF`-Funktion ab; `ngbehavior=ps` ändert den Befund nicht | verworfen |
| TPS62130 | TI: einstellbarer 3-A-Buck, 3–17 V; `SLVM436C.ZIP` unverschlüsseltes PSpice-Transientenmodell | nicht ausgeführt, weil das zulässige globale Versuchslimit von zwei substantiellen Modellläufen nach TPS62933P erreicht war | offen |
| TPS563300 | TI: 3,8–28 V, 3 A; `SLUM820.ZIP` unverschlüsseltes PSpice-Transientenmodell | nur als weiterer Kandidat identifiziert, nicht ausgeführt | offen |

Die beiden letzten Kandidaten sind keine Auswahl und kein Funktionsnachweis.
Der erste Kandidat wurde als eigenständiger Regler geprüft, nicht als Ersatz-
modell für TPS62933.

## Tatsächlicher Lauf

- Simulator: ngspice 47, KLU, Windows-Konsole.
- Originalmodell: TI `TPS62933P_TRANS.lib`, Modellversion Final 1.00,
  Quelle `SLUM818.ZIP`, SHA-256
  `35B9B0D36FE5E08FF413230C1CFAE13E8741E7DCCFC2806619D57F059582ABEC`.
- Testdeck: `m05-regelzelle-test/stufe6b/tps62933p_ngspice_smoke.cir`.
- Eingang/Last des vorgesehenen Smoke-Decks: 5 V, 31,6 kΩ/10 kΩ-FB-Teiler,
  11-Ω-Last, 6,8 µH, 22 µF. Das ist nur eine externe Referenzprüfung, kein
  neuer Regelzellenschaltplan.
- Ergebnis: kein Transientenlauf, keine Rohdaten, keine Messwerte. Log:
  `m05-regelzelle-test/stufe6b/tps62933p_ngspice_smoke.log`.
- Fehlermeldung im unveränderten TI-Modell: `no such function 'if'`.

## Schlussfolgerung

Keiner der geprüften Kandidaten liefert in diesem Arbeitspaket einen
erfolgreich ausgeführten Herstellermodell-Lauf mit ngspice. Der Auftrag wird
gemäß Versuchslimit als BLOCKIERT beendet. Die TPS62933-Verwerfung bleibt eine
Arbeitsentscheidung wegen der Simulationszugangsbeschränkung, keine Aussage
über elektrische Untauglichkeit. Es wurden keine persönlichen Daten,
Registrierungen oder proprietären Simulatoren verwendet.

Herstellerquellen: [TPS62933P](https://www.ti.com/product/TPS62933P),
[TPS62130](https://www.ti.com/product/TPS62130),
[TPS563300](https://www.ti.com/product/TPS563300).
