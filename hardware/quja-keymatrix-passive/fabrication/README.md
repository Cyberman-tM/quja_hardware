# Fertigungs- und Bestückungsdaten

Dieser Ordner beschreibt die gemeinsame 95,25 × 98,95 mm
große Vollplatine A1 mit drei Sollbruchstegen. Zu einer
Fertigungsanfrage gehören die folgenden Dateien.

- `gerber/` mit Kupfer, Lötstoppmaske, Unterseitenpaste,
  Unterseiten-Silkscreen, Edge.Cuts und `.gbrjob`.
- `drill/` mit getrennten metrischen Excellon-Dateien
  für PTH und NPTH. Zwei Fräsfenster liegen in Edge.Cuts.
- `BOM-JLCPCB.csv` mit vier Artikelzeilen und
  `CPL-JLCPCB.csv` mit 53 Bestückungspositionen.
  `positions-bottom-kicad.csv` enthält den nativen Export.

Vorgesehen sind zweilagiges FR4, 1,60 mm, 1 oz, grüne
Lötstoppmaske, bleifreies HASL und einseitige SMT-Bestückung
auf der Unterseite. Der Dienstleister soll den gemeinsamen
Nutzen aus zwei abtrennbaren Designs mit seinen benötigten
Prozessrändern und Fiducials prüfen. Die angegebenen
Abmessungen gelten für die fertige, zusammenhängende
Platine ohne externe Prozessränder. Bestückungsdrehwinkel
im Vorschaufenster des Fertigers kontrollieren.

Kabel, separat einzusetzende Switches und die späteren
choH-/Num-Anzeigen werden in der Endmontage gesteckt.
Siehe [Montage](../MONTAGE.md) und [Prüfstand](../VERIFICATION.md).
