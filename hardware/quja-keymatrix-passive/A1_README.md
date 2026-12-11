# quja-keymatrix-passive A1

Passive 5×5-Tastenmatrix aus einem 5×4-Hauptbereich und einem
abtrennbaren 5×1-Streifen. Ein gemeinsames Fertigungs- und
Bestückungslayout, 95,25 × 98,95 mm, 19,05 mm Tastenraster,
zwei Kupferlagen und SMD-Bestückung ausschließlich auf B.Cu.
Die Matrix enthält 25 MX-Hot-Swap-Sockel, 25 Dioden und drei
FFC-Buchsen. Ein sechspoliges FFC verbindet die beiden
Teilbereiche bei 5×5-Betrieb.

Das Projekt öffnet sich über [quja-keymatrix-passive.kicad_pro](quja-keymatrix-passive.kicad_pro).
Der vollständige Schaltplan unterscheidet die beiden physischen
Netzgruppen. Die Verbindung durch das abnehmbare FFC ist in
[Schnittstellen und Montage](MONTAGE.md) beschrieben und im
Konnektivitätsbericht als Betriebsvariante geprüft.

- [Prüfergebnisse](VERIFICATION.md) und [KiCad-Rohberichte](reports/).
- [Fertigungsdaten](fabrication/) für die gemeinsame Platine.
- [Steuerplatine und Statusanzeigen](CONTROLLER.md).
- [Kalkulation und Beschaffung](COSTS.md).
- [Getrennte CAD-Module](verification/) zur mechanischen und
  elektrischen Prüfung nach dem Abbrechen.
- [Erzeugung und Wiederholprüfung](tools/README.md).

Die drei historischen RGB-Archive und das Review-ZIP der
passiven Machbarkeitsstudie bleiben im übergeordneten
Hardware-Verzeichnis verfügbar. A1 ist das eigenständige
KiCad-Projekt für die beschlossene Variante A.

Der Datensatz ist für die technische Prüfung und eine spätere
Fertigungsanfrage vorbereitet. Die Abnahmepunkte für Fertiger
und erstes physisches Muster stehen im Montageplan.
