# M05 – Stufe 6c: isolierter PSpice-Syntaxkompatibilitätstest

Stand: 12.12.2026  
Status: **BLOCKIERT – Syntaxkompatibilität nachgewiesen, originaler TPS62933P-Transientenlauf nicht abgeschlossen**

## Umfang und Grenzen

Bearbeitet wurde ausschließlich der Auftrag Stufe 6c. TPS62933 bleibt verworfen;
TPS62933P ist hier nur ein eigenständiger Modellkandidat. Das TI-Modell wurde
nicht verändert, nicht umgeschrieben und nicht durch ein Ersatzmodell ersetzt.
Es wurde kein neuer Regelzellenschaltplan erstellt und keine PI-/CC-/USB- oder
Hardwarequalifikation durchgeführt.

## ngspice-Kompatibilitätsmodus

Verwendet wurde `C:\Tools\ngspice\bin\ngspice_con.exe`, ngspice 47,
Build 11.08.2026. Das bisherige `.options ngbehavior=ps` im Deck aktiviert den
Vorquellen-Modus nicht zuverlässig; das Log meldete zuvor folgerichtig
`No compatibility mode selected!`.

Für Stufe 6c wurde deshalb eine lokale Befehlsdatei ohne Änderung einer
globalen Benutzerkonfiguration verwendet:

```text
set ngbehavior=psa
source <testdeck>
```

Das Log weist nun explizit `Compatibility modes selected: ps a` aus. Damit ist
die tatsächliche Aktivierung vor dem Einlesen des Decks nachgewiesen. `psa`
wurde nicht stillschweigend mit `ps` gleichgesetzt; die Auswahl und ihre
Wirkung wurden separat protokolliert.

## Isolierter IF-Test

`m05-regelzelle-test/stufe6c/if_compat_direct.cir` prüft eine direkte und eine
verschachtelte PSpice-`if(condition,true,false)`-Funktion in B-Quellen. Der
Pulsstimulus erzeugt nach dem Schwellwert die erwarteten Werte −2/2 bzw. −2/2/3;
der Lauf endet ohne Fehler oder Kompatibilitätswarnung.

`if_compat_ternary.cir` prüft zusätzlich die externe Funktion
`.func pspice_if(a,b,c) {ternary_fcn(a,b,c)}` mit denselben direkten und
verschachtelten Fällen. Auch dieser Lauf endet ohne Fehler. Die Funktion wurde
nur im isolierten Test definiert; die TI-LIB wurde nicht angepasst.

## Originaler TPS62933P-Modellversuch

Das öffentliche TI-Archiv `SLUM818.ZIP` wurde nur temporär verwendet.

| Merkmal | Nachweis |
|---|---|
| Modell | `TPS62933P_TRANS.lib`, unverändert |
| Archiv-SHA-256 | `35B9B0D36FE5E08FF413230C1CFAE13E8741E7DCCFC2806619D57F059582ABEC` |
| Modellpinfolge | `BST EN FB GND PG RT SW VIN` aus `.SUBCKT` |
| Testbeschaltung | 5 V Eingang, 3,3-V-Teiler 31,6 kΩ/10 kΩ, 6,8 µH, 22 µF, 11 Ω Last, RT 22,2 kΩ, Bootstrap 100 nF, EN/PG-Pullups |
| Kompatibilität | Vor dem Include `set ngbehavior=psa` |

Die Testbeschaltung korrigiert nur die vorherigen Deckfehler: kein unverbundener
SS-Kondensator, kein zusätzlicher Widerstand zum Bootstrap-Kondensator und
korrekte Modellpinfolge. Das Modell selbst blieb unverändert.

1. Der erste Lauf (`tps62933p_ngspice_psa.cir`) passiert die frühere IF-
   Abbruchstelle, scheitert aber bei 26,2865 µs an `Timestep too small` am
   internen Modellknoten `xu1.isample`. Zuvor treten singuläre Matrixwarnungen
   in internen ABM-Knoten sowie fehlgeschlagenes gmin/source stepping auf.
2. Der zweite und letzte Lauf (`tps62933p_ngspice_psa_steady.cir`) verwendet
   den im TI-Modell dokumentierten Parameter `STEADY_STATE=1`, passende
   Anfangswerte und Gear-Integration. Die Initialisierung bleibt an den
   internen singulären ABM-Knoten hängen; der Prozess wurde nach mehr als
   90 Sekunden ohne abgeschlossenen Transientenlauf beendet.

Es gibt damit keinen gültigen Ausgangsverlauf, keinen stationären Wert und
keinen Leistungsnachweis. Die `i(R_LOAD)`-Ausgabe aus dem ersten Deck wurde
zusätzlich durch eine ngspice-kompatible Spannung/Last-Beziehung ersetzt; das
ändert nichts am eigentlichen Modellbefund.

## Ergebnis

Der Syntaxkompatibilitätstest ist erfolgreich, aber das originale
TPS62933P-Herstellermodell liefert in ngspice 47 innerhalb der erlaubten zwei
substanziellen Versuche keinen abgeschlossenen Transientenlauf. Die internen
singulären ABM-/`isample`-Probleme sind ein grundlegender Simulationsblocker;
es folgen keine weiteren Modellumschreibungen oder Versuche. Der temporäre
TI-Download wurde nach der Prüfung entfernt; Logs, Decks und Befehlsdateien
bleiben reproduzierbar im Repository.

## Artefakte

- `m05-regelzelle-test/stufe6c/if_compat_direct.cir` / `.log`
- `m05-regelzelle-test/stufe6c/if_compat_ternary.cir` / `.log`
- `m05-regelzelle-test/stufe6c/tps62933p_ngspice_psa.cir` / `.log`
- `m05-regelzelle-test/stufe6c/tps62933p_ngspice_psa_steady.cir` / `.log`

Reproduzierbare Form: jeweils die zugehörige `*_commands.cir` aus der
Repositorywurzel mit `ngspice_con.exe -n -p -o <log>` ausführen. Die
Kompatibilitätsbefehle setzen `psa` vor `source`.
