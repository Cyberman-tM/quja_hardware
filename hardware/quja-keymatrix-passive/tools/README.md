# Reproduzieren und prüfen

Die KiCad-Dateien sind im ausgelieferten Zustand vollständig.
Für eine Wiederholung der Erzeugung sind KiCad 10.0.8 mit
der dateibasierten `pcbnew`-Python-API, `kicad-cli`,
die Standardbibliotheken, FreeRouting 2.6.0 und Java erforderlich.
`work/` ist lokaler Arbeitsraum. Die genannten CLI-Optionen gelten
für die verwendete Windows-Version.

1. Als Geometrie- und Schaltplanquellen dienen die mitgelieferten A1-Dateien
   im Projektverzeichnis. Die Quellen bleiben bei der Erzeugung erhalten.
2. Schaltplan je Region mit
   `schematic.py REGION ZIEL REFERENZ-SCH KICAD-SYMBOLORDNER`
   und die beiden FFC-Footprints bei Bedarf mit
   `board.py library libraries/quja-passive.pretty` erzeugen.
   Beide Module haben die gleiche Schaltplan-Wurzel-UUID wie
   das Vollprojekt. Die KiCad-Projektdateien im Lieferumfang
   verweisen bereits auf die jeweiligen Schaltpläne.
3. Für `full`, `main` und `strip` per
   `kicad-cli sch export netlist --format kicadxml -o ZIEL.xml QUELLE.kicad_sch`
   die XML-Netzliste ausgeben.
   `board.py build QUELL-PCB XML BIBLIOTHEKSORDNER PCB REGION` erzeugt
   je eine Basisplatine. Lege zur Kandidatendatei eine
   `.kicad_pro` mit demselben Basisnamen und den Produktionsregeln.
4. `board.py export BASIS_PCB REGION` für `main` und `strip`.
   Die DSN-Hülle liegt 0,22 mm innerhalb der rechteckigen
   Routingkonturen. Via-Keepouts liegen über SMD-Pastenflächen.
   FreeRouting je Region mit
   `java -jar freerouting-2.6.0.jar -de BASIS.dsn -do ROUTE.ses --router.fanout.enabled=false --router.autorouter.max_passes=40 --router.autorouter.allow_start_necking=false --router.optimizer.enabled=false -l en`
   ausführen. Beim verwendeten Durchlauf meldete FreeRouting
   am Ende null offene Verbindungen für beide Bereiche.
   Der Router meldete zusätzlich zwei interne Verstöße
   im Hauptbereich. Der nachgelagerte KiCad-DRC auf der
   importierten Geometrie ist für die Freigabe maßgeblich.
5. `board.py import BASIS_PCB ROUTE.ses ROUTED_PCB`,
   dann `board.py merge BASIS_FULL ROUTED_MAIN ROUTED_STRIP ZIEL_PCB`.
   Dabei verbleiben die ursprünglichen lokalen SW_D-Routen
   in der Vollplatine. Die Zusammenführung übernimmt nur
   Objekte, die vollständig innerhalb ihrer Region liegen.
6. `board.py detach FULL_PCB DETACHED_PCB REGION` erzeugt
   die beiden physischen Trennkopien. Die mitgelieferten
   `.kicad_pro` und `.kicad_sch` der Module daneben belassen.
7. ERC mit `kicad-cli sch erc --format json -o REPORT SCH`,
   DRC mit `kicad-cli pcb drc --schematic-parity --format json -o REPORT PCB`
   und separat `audit.py PCB XML REGION` ausführen.
8. Die Vollplatine über `pcb export gerbers` ausgeben. Die
   Lagen stehen in [fabrication/README.md](../fabrication/README.md).
   Die Excellon-Bohrdateien über
   `pcb export drill --format excellon --excellon-separate-th` ausgeben
   und die Platzierungsdaten mit
   `pcb export pos --format csv --side back --units mm --smd-only --exclude-dnp`.
   Anschließend `assembly.py PCB POSITIONS.csv` ausführen.
