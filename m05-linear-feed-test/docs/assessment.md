# Bewertung und Übergabestatus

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

## Ergebnis der ersten drei Prüfungen

Fall A erreicht 4,301 V bei 250,1 mA und bestätigt den CV-Arbeitspunkt.
Fall B erreicht 2,877 V bei 501,8 mA und bestätigt die CC-Begrenzung.
Fall C hält einen extern gespeisten 4,772-V-Bus bei etwa 4,7e-12 A
Eingangsstrom; die externe Quelle liefert 277,5 mA. Die Gate-Spannungen und
Rohdaten stehen in `results/first_function_checks.md` und den drei Logs.

Die Eingangsströme in Fall A zeigen im langen Transienten noch ein
Einschwing-/Modellartefakt und werden nicht als Effizienz- oder Thermiknachweis
verwendet. Die drei geforderten Grundfunktionen sind im Arbeitspunkt erreicht;
weitere Optimierung ist außerhalb dieser Korrekturrunde.

## Nächste konkrete Prüfung

1. Hersteller-Makromodelle für TLV9062, INA181 und den ausgewählten MOSFET
   einbinden und die `.include`-Zeilen in der Netlist aktivieren.
2. Statische Lastsweeps für 100/500/900/1500/3000 mA und Eingang 5,25/5,00/
   4,75/4,50/4,25 V ausführen.
3. Lastsprünge mit 470 µF, Abschalten/Entfernen der Quelle und externem Bus
   durchführen; Rückstromspitzen und Leckstrom separat auswerten.
4. Verlustleistung je MOSFET gegen die echte DC-SOA und den thermischen Aufbau
   bewerten.

