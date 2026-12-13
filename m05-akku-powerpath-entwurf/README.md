# M05 Akku-/PowerPath-Entwurf

Dies ist der reviewfähige Entwurfsstand für den ersten zusammenhängenden
M05-Schaltungsentwurf. Die KiCad-Schaltplandatei wurde mit KiCad 10.0.8
erzeugt. Es gibt weiterhin kein PCB-Layout und keine Fertigungsfreigabe.

- `NETLIST.md`: vollständige vorläufige Netze, Pinmapping und Grundzustände.
- `M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch`: eigenständiger KiCad-Entwurf.
- `M05-netlist.xml`: echter KiCad-10.0.8-Netzlistenexport.
- `M05-AKKU-POWERPATH-ENTWURF-R6.pdf`: PDF-Reviewansicht.
- `M05-ERC.json`: KiCad-10.0.8-ERC-Bericht; keine Fehler, 29 offene
  Ein-Pin-Labelwarnungen an externen/TBD-Gegenstellen.
- Übergeordneter Bericht: `../M05-AKKU-POWERPATH-ENTWURF-R6.md`.

Status: BLOCKIERT für Freigabe. Die Schaltung enthält verbundene Arbeitsnetze
und bewusst offene Interface-Blöcke. Die INA3221-NC15/NC16-Pins sind als
sichtbare `NC15`/`NC16`-Labels dokumentiert; es gibt keine pauschalen
`no_connect`-Marker zur ERC-Beruhigung. Offene Gegenstellen bleiben im ERC
sichtbar. Keine Simulation, Bestellung oder Fertigungsfreigabe wurde
durchgeführt.
