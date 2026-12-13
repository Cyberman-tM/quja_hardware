# M05 Akku-/PowerPath-Entwurf

Dies ist der reviewfähige Entwurfsstand für den ersten zusammenhängenden
M05-Schaltungsentwurf. Die KiCad-Schaltplandatei wurde mit KiCad 10.0.8
erzeugt. Es gibt weiterhin kein PCB-Layout und keine Fertigungsfreigabe.

- `NETLIST.md`: vollständige vorläufige Netze, Pinmapping und Grundzustände.
- `M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch`: eigenständiger KiCad-Entwurf.
- `M05-netlist.xml`: echter KiCad-10.0.8-Netzlistenexport.
- `M05-AKKU-POWERPATH-ENTWURF-R6.pdf`: PDF-Reviewansicht.
- `M05-ERC.json`: KiCad-10.0.8-ERC-Bericht; keine Fehler, im MAX77787-
  Arbeitsstand 39 Verstöße (35 Ein-Pin-Labelwarnungen, 3 bestehende
  Symbolabweichungen, 1 neue Symbolprüfung) – nichts davon unterdrückt.
- Übergeordneter Bericht: `../M05-AKKU-POWERPATH-ENTWURF-R6.md`.

Status: BLOCKIERT für Freigabe. Die Schaltung enthält verbundene Arbeitsnetze
und bewusst offene Interface-Blöcke. Die INA3221-NC15/NC16-Pins sind als
sichtbare `NC15`/`NC16`-Labels dokumentiert; es gibt keine pauschalen
`no_connect`-Marker zur ERC-Beruhigung. Offene Gegenstellen bleiben im ERC
sichtbar. AP2 ergänzt den USB-Arbeitsvergleich TPS25200/TPS2553, den
VBUS_DET-Teiler R6/R7 sowie die ausdrücklich offenen CC-/Zustandsblöcke U7/U8;
der MAX77757-DP/DN-Fall bleibt als AP2-Snapshot erhalten. Für die aktuelle
MAX77787-Umstellung ist `../M05-MAX77787-AP3-LADESICHERHEIT-R6.md` die
maßgebliche Pin-/Sicherheitsüberlagerung; die vorhandene KiCad-Datei ist noch
nicht auf den 36-Ball-WLP-Footprint umgestellt und daher kein
MAX77787-Fertigungsnachweis. Keine Simulation, Bestellung oder
Fertigungsfreigabe wurde durchgeführt.
