# M05 Variante B – separater vereinfachter Schaltungsentwurf

Stand: 14.12.2026 · Status: **Arbeitsentwurf, BLOCKIERT für Freigabe**

Dieser Ordner ist ein unabhängiger Gegenentwurf zu `m05-akku-powerpath-entwurf/` (Variante A). Die lokale Symbolbibliothek und alle KiCad-Exporte gehören ausschließlich zu B. A wurde nicht geändert.

## Artefakte

- `M05-VARIANTE-B.kicad_sch`: KiCad-10.0.8-Schaltplan
- `M05-B.kicad_sym`, `sym-lib-table`: lokale Arbeitsbibliothek
- `NETLIST.md`, `M05-VARIANTE-B.xml`: textuelle/maschinenlesbare Netzliste
- `M05-VARIANTE-B-bom.csv`: KiCad-BOM-Export; Kostenbewertung siehe `BOM.md`
- `M05-VARIANTE-B-ERC.json`, PDF und SVG: reproduzierbare Exporte

Die A-Blöcke U1/U3/U7/U8 sind in B als DNP-Arbeitsmarker sichtbar: B nimmt die integrierte MAX77787-CC/PowerPath-Hypothese und den direkten DP/DN-Pfad an, behauptet aber keine Gleichwertigkeit. Sicherheits- und Packblöcke bleiben sichtbar.
