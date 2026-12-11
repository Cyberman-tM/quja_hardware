# K1/W2 – korrigierte Funktionsmodell-Variante

Stand: 12.12.2026. Diese Variante ist separat vom ursprünglichen Testpfad
versioniert. Die Originalnetlist, Rohdaten und Logs unter dem Elternverzeichnis
bleiben unverändert und werden wegen K1 als ungültige Funktionsnachweise
markiert.

## Modellgrenze

Dies ist ein ausdrücklich gekennzeichnetes endliches Funktionsmodell, kein
Hersteller-SPICE-Modell und kein Nachweis eines realen Bauteils. `BREG` bildet
den gesamten regulierten Passpfad als kontrollierten Stromtransport vom
endlichen USB-Quellknoten `src` zum Bus ab. Der Strom ist durch Lastbedarf,
`ILIM` und positive Eingangsspannungsreserve begrenzt. Es gibt keine zweite
mathematische Energiequelle im Leistungspfad; Eingangs-, Bus-, Last- und
Kondensatorströme (`I(VUSB)`, `I(VLOAD)`, `I(VCBUS)`, `I(VCOUT)`) werden gemeinsam
als Zeitreihen erfasst. Der Unterschied
zwischen Eingangs- und Busleistung ist der modellierte Passverlust.

CV/CC-Diagnosesignale (`cvraw`, `ccraw`, `cv`, `cc`) sind getrennte endliche
Reglersignale und werden nicht als ideale Versorgung in den Leistungspfad
eingespeist. `revok` sperrt den Passpfad unabhängig, sobald die Eingangsseite
gegenüber dem Bus verloren ist; `enok` bleibt ein separates Enable-Signal.

## Ausführung und Tests

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_corrected_tests.ps1
```

Die drei gezielten Fälle sind CV bei 250 mA Last, CC bei 500 mA Limit mit
5,733 Ohm und Rückstrom/Quellenverlust mit externem 4,8-V-Bus. Jeder Lauf
erzeugt ein Log und eine vollständige `wrdata`-CSV in `results/`.

Die Plausibilitätsprüfung in `results/check_results.ps1` akzeptiert keine
Ergebnisse nur wegen einer Endspannung. Sie prüft stationäre Strombilanz,
Eingangs-/Busspannungsgrenzen, Reglerlimit, `revok`-Sperre und dass die
modellinternen Rohsignale nicht mit elektrischen Versorgungsknoten verwechselt
werden. Ein Transient darf den stationären Quellenstromgrenzwert überschreiten,
wenn der Zustand separat als Einschwingvorgang gekennzeichnet wird.

Der CV-Log meldet beim Start fehlgeschlagenes dynamisches und echtes GMIN-
Stepping; anschließend war das Source-Stepping erfolgreich und ngspice meldete
keinen Laufzeitfehler. Diese Konvergenzwarnung bleibt als Modellgrenze bestehen
und ist vor einer weiteren Verfeinerung beziehungsweise Hersteller-
Modellintegration zu untersuchen.
