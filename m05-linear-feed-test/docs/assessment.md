# Bewertung und Übergabestatus

## K1/W2-Korrekturstatus – 12.12.2026

Die ursprünglichen drei Funktionsprüfungen und ihre zusammengefasste Bewertung
sind wegen unphysikalischer Ersatzmodellströme **ungültig als Funktionsnachweis**.
Die Originalnetlist, Rohdaten und Logs bleiben unverändert erhalten. Eine
separate korrigierte, ausdrücklich als Funktionsmodell gekennzeichnete Variante
liegt unter `../corrected-function-model/`; deren Plausibilitätschecks bestanden
CV, CC-Limit und unabhängige Reverse-Sperre. Auch diese Variante ist kein
Hersteller- oder Hardware-Nachweis.

## Technischer Stand

Der Aufbau ist als gezielter Untersuchungskandidat plausibel: CV und CC
greifen an einem gemeinsamen Gate-Knoten ein, der Shunt liegt im High-Side-
Pfad, und die Rückstromsperre ist von den normalen CV/CC-Schleifen getrennt.
Damit werden die bekannten Fehler des alten diskreten Vorschlags explizit
behandelt. Das ist noch keine Freigabe.

## Wesentliche Risiken

1. QP1/QP2 arbeiten linear und können bei 3 A und niedriger BUS_OUT-Spannung
   mehrere Watt verlieren. Die angegebene MOSFET-Familie ist nur ein
   Arbeitskandidat; die konkrete DC-SOA-Kurve, Puls-/Dauergrenzen und
   Leiterplattenkühlung müssen vor Hardware geprüft werden.
2. Der 100-mA-Punkt erzeugt am 20-mΩ-Shunt nur 2 mV. INA181-Offset,
   Verstärkungsfehler, Temperatur und Referenzfehler können das Limit deutlich
   verschieben.
3. Die Schleifen sind gekoppelt: Gatekapazität, 470 µF, Dioden, passiver
   Ausgangswiderstand und die Sättigung der jeweils inaktiven Schleife müssen
   im Hersteller-Makromodell und anschließend am Prüfstand untersucht werden.
4. Die Rückstromerkennung braucht definierte Hysterese und eine sichere
   Wiederfreigabe. Ein kurzzeitiger Busüberschwinger darf keine unkontrollierte
   Gate-Ansteuerung erzeugen.

## Was noch nicht behauptet wird

- Die drei ersten Funktionsprüfungen sind mit ngspice 47 ausgeführt; die
  Rohzeitreihen und Logs liegen unter `results/`.
- Keine Hersteller-SPICE-Modelle im Repository; die Ausführung verwendet
  dokumentierte finite Ersatzmodelle.
- Keine verifizierten LCSC-/JLCPCB-Livepreise; die BOM-Werte sind
  Arbeitsindikatoren, keine Angebote.
- Keine Aussage, dass 4,6 V bei 3 A aus einer realen 5-V-USB-Quelle nach
  Kabelabfall erreichbar sind.
- Keine Produktionslayout-, Sicherheits- oder Fertigungsfreigabe.

## Ergebnis der ursprünglichen drei Prüfungen – nachträglich ungültig

Die Logs zeigen weiterhin Fall A mit 4,301 V/250,1 mA, Fall B mit 2,877 V und
501,8 mA sowie Fall C mit 4,772 V externem Bus. Diese Endwerte sind jedoch kein
Funktionsnachweis: Fall A enthält 12,57 A Hilfsversorgungsstrom und widersprüchliche
Quellstrommessungen; Fall B enthält 19,42 A USB-Strom, `ECV_RAW` von etwa 142 kV
und vollständig geöffnete/gesättigte Steuerzweige; Fall C prüft die unabhängige
Abschaltung in den Originalmesspunkten nicht belastbar. Die Rohdaten stehen in
`results/first_function_checks.md` und den drei Logs und bleiben zur
Nachvollziehbarkeit unverändert.

## Nächste konkrete Prüfung

1. Hersteller-Makromodelle für TLV9062, INA181 und den ausgewählten MOSFET
   einbinden und die `.include`-Zeilen in der Netlist aktivieren.
2. Statische Lastsweeps für 100/500/900/1500/3000 mA und Eingang 5,25/5,00/
   4,75/4,50/4,25 V ausführen.
3. Lastsprünge mit 470 µF, Abschalten/Entfernen der Quelle und externem Bus
   durchführen; Rückstromspitzen und Leckstrom separat auswerten.
4. Verlustleistung je MOSFET gegen die echte DC-SOA und den thermischen Aufbau
   bewerten.

