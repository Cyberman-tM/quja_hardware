# KiCad-10-Werkzeugtest

Dieser Ordner ist ein separater Wegwerf-Test. Das aktuelle A1-Projekt wird für
diesen Test nicht geöffnet oder verändert; der API-Test lädt nur den
eingecheckten lokalen MX-Footprint.

## Umgebung

- KiCad: 10.0.8
- KiCad-Python: CPython 3.11.5 aus `C:\Program Files\KiCad\10.0\bin\python.exe`
- `pcbnew`-Bindings: importierbar; `pcbnew.GetBuildVersion()` liefert 10.0.8
- `kicad-python`/`kipy`: 0.9.3 in `.tooltest-kicad-python`
- FreeRouting: 2.6.0, SHA-256 `A2929FE37767A71D119F52AC99A1615A9AA2B0538742FA514DDafd72A7785729`
- Java: Android-Studio-JBR 25.0.4

## Tatsächlich getestete Operationen

| Operation | Ergebnis |
|---|---|
| PCB mit `pcbnew.BOARD()` erzeugen | funktioniert |
| Footprint aus marbastlib laden | funktioniert mit `PCB_IO_KICAD_SEXPR().FootprintLoad()` |
| Footprint platzieren und speichern | funktioniert |
| Footprint-Rotation/Spiegelmethoden auffindbar | `SetOrientationDegrees`, `Rotate`, `Flip`, `Mirror`, `SetLayerAndFlip` vorhanden; sichere Spiegelung muss noch im laufenden PCB Editor/IPC validiert werden |
| PCB wieder laden | funktioniert |
| DSN aus PCB exportieren | funktioniert mit `pcbnew.ExportSpecctraDSN(board, path)` |
| FreeRouting CLI starten | funktioniert |
| DSN in FreeRouting laden und SES erzeugen | funktioniert |
| SES über `pcbnew.ImportSpecctraSES()` importieren | funktioniert |
| KiCad DRC/ERC über `kicad-cli` | funktioniert |
| `kipy` importieren | funktioniert |
| `kipy` mit laufendem KiCad verbinden | noch nicht getestet: API in KiCad-GUI muss aktiviert werden |

Die erzeugten Testartefakte sind `api-roundtrip.kicad_pcb`, `api-roundtrip.dsn`, `api-roundtrip.ses` und die zugehörigen DRC-Berichte.

## IPC-API

KiCad 10 stellt die offizielle IPC-API nur über einen laufenden GUI-Prozess bereit. `kicad-cli` kann in KiCad 10 nicht als IPC-Server verwendet werden. Für den nächsten Test ist einmalig erforderlich:

1. KiCad/PCB Editor öffnen.
2. `Preferences → Preferences… → Plugins` öffnen.
3. `Enable KiCad API` aktivieren.
4. Als Python-Interpreter nach Möglichkeit `C:\Program Files\KiCad\10.0\bin\python.exe` setzen.
5. PCB Editor geöffnet lassen.

Danach kann ein `kipy.KiCad()`-Client den laufenden Editor ansprechen. Die IPC-API ist in KiCad 10 noch experimentell und unterstützt weder headless-Betrieb noch alle Export-/Plot-Funktionen; dafür bleibt `kicad-cli` zuständig.

## FreeRouting-Prozess

Der robuste Produktionsweg ist:

1. KiCad/`pcbnew` exportiert DSN.
2. FreeRouting CLI verarbeitet DSN und erzeugt SES.
3. KiCad/`pcbnew` importiert SES.
4. `kicad-cli pcb drc` prüft das importierte Ergebnis.

FreeRouting weist darauf hin, dass DSN nicht alle KiCad-Regeln transportiert, insbesondere nicht zuverlässig Board-Edge- und bestimmte projektspezifische Regeln. Deshalb muss der finale DRC immer in KiCad erfolgen. Netclass-/Trackbreiten-/Hole-Regeln müssen für FreeRouting zusätzlich über Board/Rules/CLI geprüft werden.

## Schlussfolgerung

Der neue Automatisierungsprozess ist technisch realistisch. Für quja' soll künftig gelten:

- Bibliotheksübernahme, Platzierung, Rotation und Spiegelung über `pcbnew`/IPC bzw. reguläre KiCad-Operationen.
- Routing über FreeRouting DSN/SES, nicht durch manuell erzeugte Segment-Koordinaten.
- DRC/ERC und Netzlistenprüfung automatisiert über `kicad-cli` und strukturierte Berichtsauswertung.
- IPC zunächst für Board-Inspektion und kontrollierte Änderungen verwenden; DSN/SES bleibt der stabile Routing-Transport.
