# M05-Regelzelle-Test – Einzelzellenentwurf R6

Stand: 12.12.2026. Dieses Verzeichnis ist ein separat versionierter,
lesbarer Entwurf **einer** USB-Daten-Regelzelle. Es enthält weder PCB-Layout
noch Fertigungsdaten. Die direkte Addition aller Quellen, ein Zwischenbus und
die endgültige Architektur bleiben offen.

## Dateien

- `M05-REGELZELLE-SCHALTPLAN.svg`: schematische Netz- und Funktionsdarstellung,
  nicht als freigegebenes KiCad-/Produktionslayout.
- `NETLIST.md`: Pin-/Netzliste und konkrete Bestückungswerte.
- `MODEL-CHECK.md`: TI-Modellbeschaffung, Hashes, Pinmapping und Grenzen.
- `simulation/`: ausführbares ngspice-Funktionsmodell und die drei
  Einzelzellen-Grundtests. Es ist kein Hersteller-Makromodell und kein
  Hardware-Nachweis.

Die korrigierte Dimensionierung und die getrennte technische Bewertung stehen in
`../M05-REGELZELLE-ENTWURF-R6.md`.
