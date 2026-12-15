# quja' Hardware – aktueller R6-Anforderungsstand

Stand: 11.12.2026. R6 ersetzt die aktiven R5-Anforderungen. R4/R5 bleiben technische Referenzen; A1-Dateien, Footprints und PCB-Toolchain bleiben unverändert. Bei Widersprüchen gilt dieses Dokument.

## Produkt und A1

- Physische klingonische Tastatur mit 63 Tasten, drei passiven A1-Platinen, Hot-Swap-Sockeln und vorhandenen Matrixdioden. A1 wird nicht geändert.
- M01 verwendet als bevorzugte Planungsbasis ESP32-S3-WROOM-1U-N16R8 mit separater innenliegender 2,4-GHz-Folienantenne für WLAN und BLE (Nutzerentscheidung 14.12.2026). Das Modul wird extern per SMD bestückt, bevorzugt direkt auf dem späteren Carrier M14, und aus der zentralen M05-3,3-V-Versorgung gespeist. Der bisherige Kalkulationswert von 6 EUR inkl. USt. bezog sich auf WROOM-1; Preis, Bestückbarkeit und Antennenkosten der 1U-Variante sind neu zu prüfen. WROOM-1 mit Leiterbahnantenne bleibt Rückfalloption; ein kompatibles N16R8-Entwicklungsboard dient dem Prototyping. Carrier-Ausführung, Pinbelegung, Grundbeschaltung und Antennenposition bleiben offen.
- Drei rote Emblemsegmente für USB/BLE/WLAN; choH-/Num-Anzeigen und Pyramidenstatus bleiben. Keine dekorative Beleuchtung.
- Selbst gedruckte Tastenkappen, Gehäuse, Träger und Halterungen zählen mit 0 EUR. Zugekaufte Mechanik zählt. Arbeitszeit, Entwicklung und eigener Druck sind vom 75-EUR-Ziel ausgeschlossen.

## Matrix und Anzeige

- Ein separater kleiner Scan-MCU scannt die 5×14-Matrix, entprellt und meldet Zustände/Änderungen an den ESP32-S3. Er übernimmt keine klingonische Übersetzung, Profile oder Makrologik. Bevorzugter, noch nicht endgültig freigegebener Kandidat ist STM32G030K8T6 (LCSC C431631, LQFP32, vorläufig 2 EUR), direkt extern auf M14 bestückt. CH32V203C8T6 bleibt kostengünstige Alternative.
- Für M03 sind I²C und eine Interruptleitung vorgesehen; SWD-Serviceanschlüsse sind vorzusehen. Pinbelegung, Wake-up aus beliebiger Taste, Schlafstrom, verlustfreie Erfassung kurzer Tastenbetätigungen, Event-FIFO sowie Update-/Recovery-Verfahren bleiben offen.
- Der Scan-MCU muss alle Matrixleitungen sicher beherrschen und bei Reset/Kommunikationsfehlern hochohmig beziehungsweise in einem nachgewiesenen sicheren Zustand bleiben. Die vorhandene A1-Diodenpolarität bleibt unverändert. Wake-up aus beliebiger Taste und Wiederanlauf werden untersucht.
- M04 ist verbindlich auf sieben logische LED-Kanäle festgelegt: 3× Rot für USB, Bluetooth und WLAN, 2× choH für Amber und Blau, 1× Num für Amber sowie 1× gemeinsame Pyramidenbeleuchtung. Widersprüchliche Altangaben sind überholt; RGB-Pyramidenbeleuchtung entfällt. SN74LVC595A bleibt als kostengünstige Lösung bevorzugt, ein Ausgang bleibt frei. Treiber, LED-Ausführung, OE/Reset, Strombegrenzung und Helligkeitsregelung bleiben technisch zu qualifizieren.

## NFC und Datenpyramide
- NFC-Reichweite auf zuverlässiges Lesen, Schreiben und Verifizieren direkt auf der vorgesehenen Lesefläche aufgelegter Datensteine und Pyramiden einschließlich realer Gehäuseabstände, Metallteile und aller vier Pyramidenorientierungen auslegen. Keine zusätzliche Fernreichweite gefordert. Möglichst geringe ausreichende HF-Leistung mit Betriebsreserve; softwareseitige Leistungsregelung bevorzugt, nicht zwingend. Allgemeine Type-2-/Type-4-Funktion unverändert.

- NFC muss NFC Forum Type 2 und Type 4 lesen/schreiben, NDEF verarbeiten, UID/Kapazität soweit verfügbar lesen, Rohdaten/Auth je Tag unterstützen und Schreibdaten verifizieren. ISO 14443-A allein ist kein Nachweis.
- Bevorzugt wird ein fertig zugekauftes, austauschbares Modul. PN532, ST25R3916/3916B und PN7160 sind lediglich Untersuchungskandidaten; Type-4-Reader, ISO-DEP/APDU, NDEF-Bibliothek, Modulrevision und Verfügbarkeit müssen vor einer Auswahl nachgewiesen werden.
- Die Pyramide bleibt passiv und enthält drei unabhängig nutzbare microSD-Steckplätze für Karten direkt am ESP32-S3. Es gibt keinen Pyramiden-MCU, keinen zusätzlichen SD-Controller, keinen USB-Kartenleser, keinen USB-Stick und kein eMMC. Der M09-SPI umfasst sechs Signale: CLK, MOSI, MISO, CS1, CS2 und CS3; 3,3 V ist gemeinsam. JBOD/RAID1 sind spätere Optionen. Unbekannte oder ausgetauschte Karten dürfen nicht automatisch formatiert, initialisiert oder destruktiv verändert werden. Eine passive NFC-Konfiguration kann Pyramiden-ID, Namen, Speichermodus, erwartete Kartenanzahl/-identitäten und Formatversion tragen. Eine unlesbare Konfiguration darf keinen Speichermodus erraten.

## Energiequellen

Es gibt zwei funktionale Energiequellen, ohne Rückspeisung in den USB-Port:

1. ein gemeinsamer USB-C-Daten- und Stromanschluss; er darf auch an einem
   USB-Power-only-Netzteil oder einer Powerbank ohne Datenverbindung betrieben
   werden;
2. ein intern verbauter, serviceweise austauschbarer, konfektionierter und geschützter wiederaufladbarer
   1S-Akkupack im Gehäuse.

Der separate USB-C-5-V-Versorgungseingang ist gestrichen. Die bisherige
sechs-AA-/6S-Planungsbasis und die AA-spezifische Detailentwicklung sind
überholt; historische AA- und Dreiquellenunterlagen bleiben als Referenz
erhalten. LiFePO₄ ist die bevorzugte Planungschemie. Li-Ion bleibt eine
Rückfalloption, wird in diesem Arbeitspaket aber nicht parallel detailliert
ausgelegt. Das Pack muss geschützt, konfektioniert und nach Öffnen des
verschraubten Gehäuses zerstörungsfrei austauschbar sein. Kein Schnellwechsel,
keine Akkufachklappe, kein Verkleben oder Verlöten des Packs. Ein definierter
Ersatzpack mit proprietärem, mechanisch codiertem Steckverbinder ist zulässig;
Herstellerunabhängigkeit ist kein Muss. Wechsel nur ausgeschaltet und ohne
USB-Verbindung; sichtbarer Hinweis im Akkubereich und Anleitung vorsehen. Eine
Nutzer-Parallelschaltung loser Lithiumzellen ist ausgeschlossen.

Mehrere Hersteller, unterschiedliche Kapazitäten und langfristige
Ersatzteilverfügbarkeit sind wünschenswerte Ziele, aber keine Ausschlusskriterien
für einen heute geeigneten Pack. Elektrische und mechanische Kompatibilität,
Fehlsteckschutz und Sicherheitsnachweise bleiben zwingend.

Der Pack erhält eine lösbare mechanische Halterung. Ein integrierter
Pack-NTC oder ein extern thermisch qualifizierter NTC ist zulässig; ein
Schnellwechselträger ist nicht erforderlich. Chemie, Packspannung, Kapazitätsbereich,
Lade-/Entladestrom, PCM, Kabel, Steckverbinder, Abmessungen und NTC müssen vor
einer Auswahl qualifiziert werden. Fehlsteckschutz, Verpolungsschutz, Kompatibilität und hardwareseitige
Ladesicherheit bleiben nachzuweisen. Eine qualifizierte mechanisch/elektrisch
eindeutige Pack-Schnittstelle darf separate elektronische Schutzfunktionen
ersetzen, soweit die Sicherheitsziele einschließlich vorhersehbarer Fehlanwendung
nachweislich erfüllt bleiben. Anleitung allein genügt nicht. Die Ladefunktion ist Bestandteil der neuen Planungsbasis,
aber noch nicht endgültig ausgelegt.

USB wird vor dem Akku priorisiert; der integrierte PowerPath soll bei zulässiger
USB-Leistung echten Supplement Mode ermöglichen. Bei unzureichender USB-
Leistung ergänzt der Akku. Eine reine Quellenumschaltung erfüllt die
Produkteigenschaft nicht. Eine höhere Stromfreigabe durch einen aktiv
versorgten Hub wird nicht automatisch angenommen; die zulässige USB-Freigabe
und die tatsächliche Entnahme bleiben getrennt zu behandeln.

Verbindlich beziehungsweise zu qualifizieren sind Strombegrenzung,
Kurzschluss-/Überlastschutz, Rückstromsperre, Überspannungs- und
Unterspannungsabschaltung, kontrollierter Inrush, geringer Abschaltreststrom,
NTC-/Temperaturüberwachung, Sensordefekterkennung und kein wiederholtes
Einschalten bei erschöpftem oder inkompatiblem Pack. Die konkrete
PowerPath-/Ladecontroller-Topologie bleibt offen.

Als abgegrenzte Machbarkeitsrichtung dürfen fertig zugekaufte Lade-/PowerPath-
Module untersucht werden. Ein Li-Ion-Modul ist dabei nur eine zulässige
Alternative zur bevorzugten LiFePO₄-Planungschemie. Die Untersuchung ersetzt
weder die USB-C-Sink-/Stromzustandslogik noch Packschutz, NTC-/Ladesperre,
Recovery, 3,3-V/2-A-Versorgung oder die Sicherheitsnachweise. Eine konkrete
Modulauswahl, Reglerzahl oder Chemiefreigabe ist damit nicht getroffen.

USB-C-Stromankündigung, Vor-/Nach-Enumeration, Suspend, Hubs, Kabelabfall, Powerbank-Abschaltung und Quellenverlust während SD-Schreibvorgängen werden berücksichtigt. USB-PD wird nicht verwendet.

Als gewünschtes Entwicklungsziel soll die Tastatur als reine USB-Tastatur mit
der vom USB-Host erlaubten 100-mA-Defaultversorgung kontinuierlich anlaufen
und arbeiten können, ohne eine zusätzliche Quelle vorauszusetzen. Dies ist
keine zwingende Produktanforderung und rechtfertigt keine unverhältnismäßige
Zusatzkomplexität. USB-konformer Start, Enumeration und Suspend bleiben
verbindlich; ein USB-Power-only-Eingang soll an üblichen Ladegeräten und
Powerbanks funktionieren. Eine pauschale 500-mA-Freigabe oder allgemeine
USB-PSD-Anwendbarkeit wird nicht behauptet und ist port-/gerätebezogen zu
klären.

Ein dreistufiger Hauptschalter ON–OFF–RECOVERY soll die Versorgung hardwareseitig freigeben/abschalten und den unabhängigen Recovery-Start wählen; er führt nicht den Laststrom. Schnelles OFF→RECOVERY muss auch bei geladenen Kondensatoren einen definierten Reset/Startmodus erzeugen. DPDT ist bevorzugt, geeignete DP3T-Schalter mit unbeschaltetem Mittelkontakt sind zulässig. Haupt- und WLAN-Schalter werden seitlich, der Bluetooth-Taster oben separat, kabelgebunden, lösbar und einzeln austauschbar montiert. Eigene 3D-gedruckte Halterungen und dekorative Kappen sind vorgesehen; zusätzliche Platinen sind nur bei technischem Bedarf zulässig. RECOVERY setzt als bewusste Bedienhandlung und für stabile Versorgung eine gültige USB-Versorgung hardwareseitig voraus und funktioniert unabhängig vom Vorhandensein eines funktionsfähigen Akkus. Ein angeschlossener Akku darf unter den üblichen Sicherheits- und USB-Stromgrenzen geladen werden oder Leistung ergänzen; eine vollständige elektrische Akku-Isolation allein für RECOVERY ist nicht erforderlich. Ohne gültige USB-Versorgung darf RECOVERY nicht starten bzw. weiterlaufen. Bluetooth und WLAN bleiben deaktiviert; der Start muss unabhängig von der Anwendungsfirmware möglich sein. WLAN ist auch im reinen Akkubetrieb über das vorgesehene Bedienelement verfügbar, innerhalb des qualifizierten Leistungsbudgets. Die maximale konfigurierte WLAN-HF-Sendeleistung beträgt 15 dBm (Nutzerentscheidung 14.12.2026); niedrigere Einstellungen sind zulässig. Die Begrenzung ist in AP- und STA-Betrieb einschließlich Initialisierung und Wiederverbindung zu qualifizieren. Der Bluetooth-Taster wird exklusiv nach Betätigungsdauer ausgewertet: kurz schaltet Bluetooth, 3 Sekunden startet Pairing, 10 Sekunden löscht Kopplungen. Die rote Bluetooth-LED zeigt deaktiviert durch Aus, aktiv/nicht verbunden durch langsames Blinken, Pairing durch schnelles Blinken und verbunden durch Dauerlicht. Bevorzugte Kandidaten sind G-Switch SK-23D07-Familie, C2848891 als Referenzkandidat mit längerem Betätiger, SK12D07-Familie und Omron B3F-4055 (LCSC C84931). TE MHS22304/MHS12204 bleiben Rückfalloptionen. JST-PH ist bevorzugt; der Verwechslungsschutz umfasst auch M06. Endgültige Bauteilauswahl, Beschaltung und Qualifikation bleiben offen.

## Leistungsmanagement und Audio

- Optionale Verbraucher sind durch den Nutzer softwareseitig unabhängig deaktivierbar, insbesondere normale Audioausgabe (Verstärker-Shutdown, Töne und Sprache getrennt konfigurierbar) und NFC (RF aus, stromsparender Zustand). Komponentenverwaltung und Einstellungen einschließlich einer gegebenenfalls vorhandenen Zwei-Akku-Ladepriorität verwenden eine gemeinsame Firmware-Logik und sind sowohl über WLAN/Webinterface als auch über das USB-Laufwerk-Interface zugänglich. Physische WLAN-/BLE-Bedienelemente bleiben erhalten. Hardware-Schutz, Dock-Anwesenheitsfreigabe, sichere SD-Schreibbeendigung und unabhängige M07-Ausfallwarnung dürfen nicht umgangen werden. NFC-Deaktivierung darf keine unbekannte Pyramidenkonfiguration freigeben. Konfigurationsformat, Validierung, Übernahmezeitpunkt, Persistenz und Vorrangregeln bleiben zu definieren.

- PC-Versorgung: vollständiger Betrieb innerhalb des nachgewiesenen Budgets.
- USB-Netzteil/Powerbank ohne PC: BLE, WLAN/Web, NFC, Pyramide, Status und Audio; USB-Datenfunktionen entfallen.
- Nur Akku: BLE, WLAN/Web, Matrix, erforderliche Statusanzeigen, Audio und NFC sind verfügbar; Pyramidenbetrieb ist ein angestrebtes, noch zu qualifizierendes Ziel. Zusatzverbraucher nur bei ausreichender Leistungs- und Energiereserve freigeben; sichere Beendigung von SD-Schreibvorgängen berücksichtigen.
- Eigenständige akustische Versorgungsausfallwarnung mit kleiner Kondensatorreserve, geringem Ruhestrom, ohne Abhängigkeit von der normalen Audioausgabe. Keine Warnung beim Verlust einer einzelnen Quelle, wenn die Restversorgung genügt.
- Allgemeine Audioausgabe über ESP32-S3-I²S und kleinen Class-D-Verstärker; abschaltbar, Ereignis-IDs und austauschbare Sprachpakete im Flash. Kritische Warnungen benötigen einen Fallback-Ton. Verstärker, Lautsprecher und Modul bleiben offen.
- M06-Arbeitsstand: `MAX98357AETE+T` (LCSC C910544) ist als bevorzugter Kandidat vorgesehen, 3,3 V, I²S ohne MCLK, mono, Abschaltung über `SD_MODE`, 8-Ohm-Lautsprecher mit etwa 1 W, austauschbar über bevorzugt JST-PH und separate verschraubte Halterung. Sprache soll in etwa 1 m verständlich sein; Musik ist kein Ziel. Die maximale Lautstärke der normalen Audioausgabe ist auf 80 dB begrenzt (Nutzerentscheidung 14.12.2026); Referenzabstand, Frequenzbewertung und Messverfahren sind noch festzulegen. 50 cm als typischer Bedienabstand sind ein Prüfkonzept, keine bestätigte Messvorgabe. Die bisherige 1-W-Angabe ist eine Lautsprecher-Arbeitsannahme, keine geforderte Ausgangsleistung. Signaltöne und Sprachmeldungen sind getrennt konfigurierbar, Sprachpakete und eigene Aufnahmen austauschbar. MP3 im internen Flash wird zunächst mit 24 kHz und 32–64 kbit/s geprüft. Audio bleibt im Batteriebetrieb verfügbar. Diese konzeptionellen Eckpunkte sind übernommen; konkrete Lautsprecherwahl, Stecker, Beschaltung, Bestückbarkeit und Praxistests bleiben offen.

## Kosten und Sicherheit

- Beschaffungskosten-Ziel: 75 EUR je Tastatur bei zehn Stück, einschließlich zugekaufter Komponenten, A1-/Controller-Platinen, Bestückung, Mechanik-Kaufteilen, Versand und Steuern. Der vollständige Akkupackpreis wird in den tatsächlichen Gesamtkosten geführt; 50 % werden mit Sternchen auf das 75-EUR-Ziel angerechnet. Powerbank, Datenstein-Pyramide, eigener 3D-Druck, Arbeitszeit und Entwicklung sind ausgeschlossen.
- Jede Überschreitung wird ausgewiesen; Anforderungen werden nicht zur Zielerreichung gestrichen.
- Keine Sicherheitsfunktion darf ausschließlich von Firmware abhängen. R6 benötigt einen nachvollziehbaren Prüfplan für Quellenverlust, Fehlbestückung, Überstrom, Überspannung, Unterspannung, Temperatur, Reset/Boot, SD-Entnahme, NFC-/Audio-Last und 24-V-Zusatztest.
- Kein Produktionslayout, keine Fertigungsfreigabe und keine Änderung der bestehenden A1-Hardware in dieser Revision.

## Dock und Pyramide – bestätigter Arbeitsstand

- Die Pyramide wird ausschließlich durch Eigengewicht auf dem Dock gehalten: keine Magnete und keine mechanische Dockverriegelung. Vier Aufsetzorientierungen um 90° sind elektrisch identisch.
- Das Dock benötigt neun logische Verbindungen einschließlich der gemeinsamen Pyramiden-LED-Steuerleitung: GND, 3,3 V, SPI CLK/MOSI/MISO, CS1, CS2, CS3 und LED-Steuerung. Keine Rotationserkennung und keine zusätzlichen RGB-Leitungen.
- Bevorzugt sind neun isolierte metallische Kontaktkörper in der Pyramide mit rotationssymmetrischen Außenflächen; als Ausgangskonzept entsprechen vier Außenpositionen je Netz insgesamt 36 physischen Positionen auf der Pyramidenseite. Zunächst sind neun leichte Federstreifen im Dock vorgesehen. Phosphorbronze-Streifen (0,10–0,15 mm, etwa 2 mm breit, etwa 10 mm frei, etwa 0,5 mm Arbeitsweg) sind nur Rechen-Ausgangswerte; Kraft, Kontaktwiderstand, Beschichtung, Alterung, Fertigung und NFC-Verträglichkeit müssen qualifiziert werden.
- Bevorzugte Anwesenheitserkennung ist Panasonic ESE16J001 (LCSC C79140, NO, 0,25 N max., 50.000 Zyklen, vorläufig 0,50 EUR). Die Hardwarefreigabe muss Versorgung und aktiv getriebene Dockleitungen sperren, bei Öffnen unmittelbar abschalten und nach Prellen eine neue ausdrückliche Freigabe verlangen. Schalter, Logik, Load-Switches und Treiber bleiben zu qualifizieren.
- Die Sollsequenz lautet beim Aufsetzen: GND, übrige Kontakte, Anwesenheitsschalter, Prüfung/Freigabe; beim Abheben: Schalteröffnung, hardwareseitige Sperre, übrige Kontakte, GND. Schräge Bewegungen, Prellen und die tatsächliche Sequenz bleiben zu prüfen.
- M11 bevorzugt einen horizontalen Sockel mit drei liegenden Korean-Hroparts-TF-01A-Sockeln (C91145, ca. 0,19 USD als Preisindikator), neun Kontaktkörpern, vier optionalen Seiten-LEDs, zwei Kontakten zur Spitzen-LED und passivem NFC-Tag. Die Haube ist separat verschraubt, enthält Geheimfach und vier Gewichtskammern; etwa 50–100 g Gesamtgewicht sind ein Zielbereich, nicht verbindlich. Senkrechte SD-Tochterplatinen und eine zwingende elektronische/mechanische UND-Verriegelung sind verworfen beziehungsweise nicht mehr festgelegt.
## Ergänzende bestätigte M05-Anforderungen

- Ein gemeinsamer USB-C-Anschluss führt Daten und Energie; ein separater
  USB-Stromeingang entfällt. USB-Daten werden vor Akku priorisiert, der Akku
  ergänzt bei zulässiger Leistungsreserve.
- Integrierter PowerPath mit echtem Supplement Mode und automatischer
  Ladeleistungsreduktion bei Systemlast wird untersucht; Fertigplatine,
  Herstellerreferenzschaltung und direkte M14-Integration sind gleichberechtigt.
- Die zentrale Versorgung bleibt 3,3 V/2 A Dauerstrom plus Transientenreserve.
- Kondensatorpufferung in der Tastatur für kurzzeitige Lastspitzen mehrerer Verbraucher einplanen; mehrere räumlich verteilte kleinere Kondensatoren sind bevorzugt. Lokale Abblockung und gemeinsame Energiereserve unterscheiden. Kapazität, ESR, Platz, Reglerstabilität, Lade-/Einschaltstrom, Entladung, OFF/RECOVERY und Dock-Sicherheit qualifizieren. Keine Reduktion der Dauerstromanforderung ohne Nachweis; unabhängige M07-Reserve bleibt.
- Bei OFF gespeicherte Energie der geschalteten Versorgung hardwaregesteuert über Entladewiderstände in Wärme umwandeln, ohne absichtliche Abschalteffekte oder Weiterbetrieb aus Restenergie. Versorgung zuerst trennen, Controller vor Unterschreiten der zulässigen Betriebsspannung definiert im Reset halten; Entladepfade müssen auch ohne Anwendungsfirmware wirksam sein. Alle relevanten Pufferdomänen einschließlich entkoppelter Reserven auf definierte Restspannung und Entladezeit für Service qualifizieren; M07 bei unbeabsichtigtem Versorgungsausfall erhalten. OFF ist keine galvanische Trennung von USB/Akku; vor Hardwarearbeiten beide Quellen trennen. Sichere Beendigung laufender Schreibvorgänge, begrenzte Abschaltsequenz, Rückspeisung, Impulsbelastbarkeit und Wiederanlauf bleiben zu qualifizieren.
  Akku-only muss BLE, WLAN/Web, Matrix, Status, Audio und NFC ermöglichen;
  Pyramidenbetrieb wird angestrebt, vorbehaltlich Leistungs- und Schreibsicherheitsnachweis. Nicht zulässige Zusatzlasten werden geordnet
  abgeworfen beziehungsweise gar nicht freigegeben.
- LiFePO₄ ist bevorzugte Planungschemie; Li-Ion ist Rückfalloption. Es gibt
  keine manuelle Chemiewahl und keine parallele Detailentwicklung beider
  Chemien.
- Zwei bedrahtete 10-kΩ-NTCs, optional vier, bleiben als Sicherheitskonzept
  offen; integrierte oder externe NTCs am Service-Pack müssen thermisch und
  elektrisch qualifiziert werden.
- USB-Eingangsleistung, SYS, 3,3-V-Last und Batteriestrom werden getrennt
  gemessen. Typische, garantierte und angenommene Werte sowie Lade-/Entlade-
  richtung, Packspannung, Wandler-/Pfadverluste und Transienten sind getrennt
  auszuweisen. Das vorhandene 2-A-JST-PH-Konzept ist kein Nachweis und muss
  gegen Pack-, PCM- und Kabelgrenzen qualifiziert werden.
- Der Batteriehalter zählt zum 75-EUR-Kostenrahmen; der vollständige
  Akkupackpreis wird in den tatsächlichen Gesamtkosten geführt, 50 % mit
  Sternchen auf das 75-EUR-Ziel angerechnet. Powerbank, Arbeitszeit,
  Entwicklung und eigener 3D-Druck bleiben ausgeschlossen. Bluetooth bleibt
  im Batteriebetrieb verfügbar; Recovery setzt USB voraus, erfordert aber keine Akku-Isolation (D-R6-018).

## Anforderungsmotivationen und Einordnung

Die folgenden Motive sind aus bestätigten Anforderungen und Nutzerentscheidungen
abgeleitet. Sie ergänzen die Anforderungen, ersetzen sie aber nicht. Nicht
aufgeführte Motive bleiben offen und werden nicht aus technischen Präferenzen
erschlossen.

| Einordnung | Bestätigte Anforderung oder Produkteigenschaft | Motivation und Abgrenzung |
|---|---|---|
| Gewünschte Produkteigenschaft / bevorzugte Implementierungsvariante | Flexible Nutzung mehrerer Energiequellen einschließlich angestrebter priorisierter Leistungsaddition | Die Flexibilität und Leistungsaddition sind eigenständige Produkteigenschaften, nicht nur Mittel zur Deckung des elektrischen Bedarfs. Die konkrete Topologie bleibt offen; eine ausreichende Einzelquelle allein verwirft das Ziel nicht. |
| Funktionale Anforderung | NFC Type 2 und Type 4, NDEF sowie Lesen/Schreiben im bestehenden Umfang | NFC dient neben Identifikation und Konfiguration der Datenpyramide als allgemeines NFC-Lese- und Schreibgerät. Eine Reduktion auf Type 2 allein wegen der Pyramide wäre eine Funktionsreduktion. |
| Kostenziel | 75 EUR Beschaffungskosten je Tastatur bei zehn Stück | Überschreitungen werden transparent ausgewiesen. Funktionen und Sicherheitsanforderungen werden nicht eigenmächtig gestrichen, um das Ziel rechnerisch einzuhalten. |

Die endgültige gemeinsame Durchsicht von Anforderungen und Motivationen ist ein
späteres Arbeitspaket mit dem Nutzer. Eine bevorzugte Implementierungsvariante
ist bis zu ihrer technischen Bestätigung weder eine Freigabe noch eine neue
verbindliche Architekturentscheidung.
