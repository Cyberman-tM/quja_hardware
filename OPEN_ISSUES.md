# Offene Punkte – R6 modular

Stand: 11.12.2026. R6 bleibt aktueller Arbeitsstand; R4/R5 sind Referenzen.
Die Änderungsbeschreibung vom 07.12.2026 legt Module fest, ersetzt aber noch
keine konkreten Bauteil-, Pin- oder Layoutentscheidungen.

## Zentrale Modulstatusübersicht

Die Statusangabe beschreibt den Bearbeitungsstand des Grundkonzepts. Offene
Schaltpläne, Bestückbarkeit oder Tests setzen ein festgelegtes Grundkonzept
nicht automatisch zurück.

| Modul | Status | Verbleibender Schwerpunkt |
|---|---|---|
| M01 | ausgewählt | Carrier-/GPIO-Details |
| M02 | Grundkonzept festgelegt | unverändert |
| M03 | bevorzugter Kandidat vorhanden | Detailausarbeitung und Qualifikation |
| M04 | verbindlich festgelegt | technische Qualifikation |
| M05 | Grundkonzept festgelegt | Versorgungstopologie |
| M06 | Grundkonzept festgelegt | Lautsprecher, Stecker, Beschaltung und Praxistest |
| M07 | Grundkonzept festgelegt | Umsetzung des unabhängigen Warnsystems |
| M08 | Grundkonzept festgelegt | Modulqualifikation und Hardwaretest |
| M09 | Grundkonzept festgelegt | Schnittstellen-/Fehlerfallqualifikation |
| M10/M11 | Grundkonzept festgelegt | Dock-/Pyramidenqualifikation |
| M12 | konzeptionell abgeschlossen | endgültige Bauteilauswahl, Beschaltung und Qualifikation |
| M13 | Grundkonzept offen | optionale Erweiterung ausarbeiten |
| M14 | Grundkonzept offen | bewusst erst nach den Vorarbeiten bearbeiten |

Konzeptionelle Arbeitsreihenfolge: **M12 → M05/M07 → M13 → M14**.

Administrativer Hinweis vom 13.12.2026: Die frühere Dreiquellen-/AA-Arbeitsbasis
ist durch D-R6-012 überholt. Die Punkte 18/19 und ihre Originalnachweise bleiben
als historische, nicht neu zu bewertende Referenz erhalten unter
`reviews/archive/R6-superseded/`; die Testprojekte und Rohdaten bleiben an ihren
ursprünglichen Pfaden. Die aktuelle M05-Arbeit ist in den Punkten 40–45 erfasst.

## Priorität 1 – M01/M03/M04

1. M01: ESP32-S3-WROOM-1U-N16R8 mit innenliegender 2,4-GHz-Folienantenne als bevorzugte Planungsbasis (D-R6-016). SMD-Bestückung bevorzugt auf M14. WROOM-1 bleibt Rückfalloption; dessen bisheriger Preis ist nicht auf 1U übertragbar. Carrier, GPIOs, Bootstraps, USB, PSRAM/Flash, Service, Grundbeschaltung, Antennenauswahl und Position, Beschaffung und Zulassung bleiben offen. N16R8-Entwicklungsboard dient dem Prototyping.
2. Der bevorzugte, noch nicht freigegebene Scan-MCU ist STM32G030K8T6,
   LCSC C431631, LQFP32, direkte SMD-Bestückung auf M14, vorläufig 2 EUR.
   CH32V203C8T6 bleibt Alternative. Offen bleiben vollständige Pinbelegung,
   I²C/IRQ-Protokoll, Wake-up aus beliebiger Taste, Schlafstrom, verlustfreie
   Erfassung kurzer Tastenbetätigungen, Event-FIFO, SWD-Service und
   Update-/Recovery-Verfahren.
3. M04 ist verbindlich auf sieben logische LED-Kanäle festgelegt: 3× Rot für
   USB/Bluetooth/WLAN, 2× choH Amber/Blau, 1× Num Amber und 1× gemeinsame
   Pyramidenbeleuchtung. SN74LVC595A + Vorwiderstände + OE-PWM bleibt bevorzugt;
   ein Ausgang bleibt frei, TLC59282DBQ bleibt Alternative. Gemeinsame
   Helligkeitsregelung, niedrige Standardhelligkeit, hardwareseitige Sperre und
   die Qualifikation blauer/weißer LEDs bei 3,3 V und 1–2 mA bleiben offen.
   Details:
   M04-LED-RECHERCHE-R6.md.

## Priorität 2 – Energie und Sicherheit

4. Quellenarchitektur A (priorisierte Addition), B (USB kombiniert, Batterie
   alternativ) und C (einfache Umschaltung) mit echter Stromteilung,
   Rückspeisesperre, OV/UV, Inrush, Thermik und Kabelabfall vergleichen.
5. AA-Gesamtspannungsgrenzen, NTC, Batterie-Wandler und Fehlerfälle prüfen:
   Mischchemie, ungleich entladen, einzelne Umpolung, 14500 sowie sechs
   4,2-V-Zellen/25,2 V. 24 V ist kein ausreichender oberer Testwert. Keine
   Einzelzellüberwachung als stillschweigende Zusage.
6. ON–OFF–RECOVERY-Hauptschalter, Kondensatorentladung, Recovery-Start,
   bewusstes Ausschalten und Warnsignalverhalten definieren.
7. Eigenständige Ausfallwarnung mit kleinem Signalgeber und Puffer auswählen;
   keine Fehlwarnung beim Verlust einer einzelnen ausreichenden Quelle.

18. M05/M07-Recherche 11.12.2026: Variante A ist als Arbeitsentwurf ein
    gemeinsamer 5-V-Bus mit drei separat geschützten TPS25947-Pfaden und einem
    Batterie-Buck-Boost; TPS2121/TPS2120 gelten nur als 2-zu-1-MUX und nicht
    als Dreiquellen-Leistungsaddition. Batterie-Einzelzellmessung wird nicht
    als Serienfunktion zugesagt; Packspannung, zwei NTCs und unabhängiges
    Hardware-Latch bleiben der konservative R6-Stand. M07-Arbeitskandidat ist
    ein 3-V-Piezo mit etwa 3 mA und vorläufig 6,8 mF Puffer. Details:
    `reviews/archive/R6-superseded/M05-M07-ENERGIE-RECHERCHE-R6.md`.

19. M05-Simulation 11.12.2026: Die 0,6-Ohm-Referenz blieb unverändert. Die
    ergänzte `m05-power-sharing-test/variant_0p02_continuous/`-Variante mit
    individuellen Limits bestätigt in ngspice den Fehlerfall 3 A/0,5 A bei
    1 A Last als 1,0/0/0 A; bei 0,1/0,5/1,5 A werden 0,1/0,5/0,4 A geteilt.
    Die 100-ms-Dynamikmatrix mit 10 us/100 us/1 ms und 100/470/1000 uF zeigt
    deutliche Empfindlichkeit; 1 ms/100 uF/CP läuft numerisch weg. Python-
    Grenzfallbehandlung und exakte Konstantleistungs-Maximumsuche wurden
    korrigiert. Das bleibt eine Modellhypothese, kein Nachweis realer
    Reglerstabilität, Dauerstromfähigkeit, Thermik oder Rückstromfestigkeit.
    Details: `reviews/archive/R6-superseded/M05-LEISTUNGSADDITION-SIMULATION-R6.md`.

## Priorität 3 – M08/M09/M10/M11

8. NFC-Modul aus MFRC522/kompatiblen RC522, WS1850S, FM17550, FM17580,
   ST25R3916/3916B und PN7160 auswählen; Type-2/Type-4A/Type-4B,
   ISO-DEP/APDU, NDEF, UID/CC, Auth, Readback, Strom und Dockantenne testen.
   Zwischenstand 2026-12-09: Der ELECHOUSE PN7160 NFC RFID Module-I2C ist als
   konkrete, fertig bestückte Option verfügbar (I2C, IRQ, VEN, integrierte
   Antenne, 42,83 x 40,53 mm, 3,3/5-V-VANT-Konfiguration). Der PN7160-IC
   verfügt über integrierte NCI-2.0-Firmware und dokumentierte Reader/Writer-
   Funktionen bis NFC Forum Type 1–5; die ESP32-Arduino-Unterstützung ist
   jedoch über eine produktbezogene Bibliothek zu verifizieren, insbesondere
   für Type-4-A/APDU, Rohdaten und Authentifizierung.
   Der ELECHOUSE ST25R3916B Mini V2 ist kompakter (27 x 20 mm plus 52 x 5,5
   mm FPC-Antenne mit Anti-Metall-Rückseite), unterstützt I2C/SPI und hat eine
   ESP32-Fork der ST-RFAL-Bibliothek. Deren aktuelle Beispiele belegen Type-4B-
   NDEF, nicht automatisch vollständige Type-4A/APDU-Abdeckung.
   Günstige RC522-/MFRC522-Module und die weiteren Frontends sind günstig bzw.
   verfügbar, aber Type-4/APDU muss als zusätzliche Implementierung und
   Testaufwand behandelt werden. Keine dieser Beobachtungen ersetzt den
   geplanten Test mit dem realen Pyramidentag und Dock-Metall.
   Als weitere Option ist der ELECHOUSE PN5180 mit einer aktuellen ESP-IDF-
   Komponente für ISO14443-4/Type-4, APDU und NDEF interessant; er ist jedoch
   SPI-only, benötigt eine 5-V-RF-Versorgung und ist deshalb für den
   vorgesehenen 3,3-V-/Niedrigverbrauchspfad nur bedingt attraktiv.
   M08-Erweiterung 09.12.2026: Die vorhandenen RC522-Module sind als
   kostengünstige NFC-A-/NTAG-Testbasis nutzbar, aber kein Type-4-/Type-B-
   Erfüllungsnachweis. MFRC522 ist laut Datenblatt Type-A/MIFARE/NTAG-only;
   `Arduino_MFRC522v2Extended` zeigt RATS-/Type-4-Lesegrundlagen, nicht den
   erforderlichen vollständigen Schreib-/Chaining-/Authentifizierungsworkflow.
   WS1850S wird von M5Stack als A/B-Reader mit Type-4-Tabellen genutzt; der
   geprüfte DFRobot-FM17550-Arduino-Code bleibt bei MIFARE-Classic-
   Register-/Blockoperationen. Das neue unabhängige Projekt
   `nfc-test-rp2040/` ist angelegt und am 09.12.2026 lokal erfolgreich
   kompiliert; Upload und Hardwaretest mit realem Testtag stehen noch aus.
9. Drei direkt vom ESP32-S3 betriebene, liegende microSD-Karten mit gemeinsamem
   SPI (CLK, MOSI, MISO, CS1, CS2, CS3) qualifizieren; keine Zusatzcontroller, USB-Leser, Sticks oder
   eMMC. JBOD/RAID1 bleiben spätere Optionen; unbekannte Karten nicht
   automatisch formatieren oder initialisieren.
10. Acht Docknetze einschließlich der gemeinsamen LED-Steuerleitung, vier rotationssymmetrische Orientierungen, Eigengewicht,
    Federstreifen, Kontaktkörper, Leitkleber, Anwesenheitsschalter und
    hardwareseitige Freigabe qualifizieren; Magnet-/Metall-/NFC-Abstände,
    schräges Aufsetzen und sichere Entnahme einbeziehen.
11. Neue Pyramidenhaube mit horizontalem Sockel, drei liegenden Sockeln,
    vier optionalen Seiten-LEDs, Spitzen-LED, Geheimfach und vier
    Gewichtskammern als 3D-Druck-Prototyp prüfen. Senkrechte Tochterplatinen
    und eine zwingende UND-Verriegelung sind keine Vorzugsarchitektur.
12. Zwei-Karten-USB-/WLAN-Dateisystemübergabe, Besitz, Cache/Unmount,
    Entnahme und Fehleranzeige definieren.

## Priorität 4 – Audio, Kosten, Carrier

13. M06-Konzept ist festgelegt: MAX98357AETE+T (LCSC C910544) bevorzugt,
    3,3 V, I²S ohne MCLK, mono, SD_MODE-Abschaltung, etwa 1 W an 8 Ω,
    austauschbarer bevorzugt gekapselter Lautsprecher, JST-PH und separate
    verschraubte Halterung. Sprache in etwa 1 m, getrennte Signaltöne/
    Sprachmeldungen, austauschbare Sprachpakete/eigene Aufnahmen, MP3 im
    Flash zunächst 24 kHz und 32–64 kbit/s, auch bei Batteriebetrieb.
    Offen bleiben konkrete Lautsprecherwahl, Stecker, Beschaltung,
    Bestückbarkeit und Praxistests. Vorläufiger Kostenplanwert 4 EUR ist
    keine bestätigte Einkaufssumme; die austauschbare Variante kann teurer
    sein. Sprachspeicher darf Recovery/Sicherheit nicht verdrängen.
14. Carrier/Backplane erst nach M01/M03/M04/M05/M08 auswählen; keine Module,
    Stecker oder Bauteile vorzeitig als festgelegt behandeln.
15. BOM aus realen Einzelpositionen neu aufbauen: 30 A1-Platinen mit realer
    Staffel/Fracht/USt., zwei Karten, Scan-MCU, acht LED-Kanäle, drei Energie-
    pfade, Audio, Warnung, Kaufmechanik und Dockschutz. Keine Doppelzählung.
16. Prüfplan für zwei aktive Karten, Scan-MCU, Hauptschalter/Recovery,
    Dateisystemübergabe und Geheimfach-Prototyp aktualisieren.

17. M12 ist konzeptionell abgeschlossen. Hauptschalter und WLAN-Schalter sind
    seitlich, der Bluetooth-Taster oben separat, kabelgebunden, lösbar und
    einzeln austauschbar zu montieren; eigene Druckhalter und Betätigungskappen
    sind vorgesehen. Hauptschalter: ON–OFF–RECOVERY, hardwareseitige
    Abschaltung, RECOVERY ausschließlich über USB ohne Bluetooth/WLAN. DPDT ist
    bevorzugt, geeignete DP3T-Schalter mit unbeschaltetem Mittelkontakt sind
    zulässig. Bevorzugt: G-Switch SK-23D07-Familie, C2848891 als Referenz mit
    längerem Betätiger; WLAN SK12D07-Familie; Bluetooth Omron B3F-4055,
    LCSC C84931. TE MHS22304/MHS12204 bleiben Rückfalloptionen. JST-PH ist
    bevorzugt; Verwechslungsschutz muss M06 einschließen. Vorläufige
    Kostenplanung: 0,30 + 0,30 + 0,70 + 1,20 + 0,50 = 3,00 EUR je Gerät.
    Planwerte, keine Einkaufspreise; höhere Recherchevarianten bleiben als
    Vergleich erhalten. Details: M12-BEDIENELEMENTE-RECHERCHE-R6.md.

Keine endgültige Scan-MCU-, NFC-, PowerPath- oder Carrier-Entscheidung. M04 ist
verbindlich siebenkanalig festgelegt; technische Qualifikation bleibt offen.
M06 ist konzeptionell abgeschlossen; bevorzugte 3,3-V-Versorgung, Lautsprecher,
Stecker, Beschaltung und Tests bleiben offen. M12 ist konzeptionell
abgeschlossen; endgültige Bauteilauswahl, Beschaltung und praktische
Qualifikation bleiben offen.
A1, PCB-Toolchain, KiCad-Layouts und Softwareprojekte bleiben unverändert.
20. M05 gezielte Dynamik 11.12.2026: Die Lastprofile wurden gezielt auf
    0,25/0,75/1,5/0,75/0,25 A beziehungsweise 1/3/6/3/1 W geändert. Untersucht
    wurden nur 10 µs/470 µF, 100 µs/470 µF, 100 µs/1000 µF und 1 ms/470 µF.
    100 µs/470 µF erreicht die erwartete Priorisierung; 1 ms/470 µF erfüllt bei
    der 6-W-Stufe das ±1-%-Kriterium nicht. Der Quellenverlusttest bestätigt
    0,5/0,25/0 A → 0/0,5/0,25 A → 0,5/0,25/0 A. CP verwendet eine
    dokumentierte hypothetische 3,0-V-Leistungsbegrenzung; das alte Modell
    bleibt als Referenz erhalten. Details: `reviews/archive/R6-superseded/M05-LEISTUNGSADDITION-SIMULATION-R6.md`.

21. Die funktionale M05-Anforderung ist explizit: gleichzeitige Addition aller
    drei Quellen, Priorität USB-Daten > USB-Strom > Batterie, möglichst
    konfigurierbar und mit abschaltbarer Batterieunterstützung. USB-Eingänge:
    5 V/3 A Hardwaredimensionierung ohne USB-PD; zentrale Versorgung 3,3 V/2 A
    plus Reserve. Zwei 10-kΩ-NTCs (optional vier), Sensorfehlerabschaltung,
    Quellenmessung und hardwareverriegelte Sicherheitsabschaltung bleiben offen.
    Batteriehalter zählt zur BOM, Batterien/Powerbank nicht; Bluetooth bleibt
    bei Batteriebetrieb verfügbar.

22. M05-Einspeisepfad-Recherche 11.12.2026: Der LT3033 ist der beste
    Ein-Chip-Arbeitskandidat für CV + programmierbares CC + Rückstromschutz.
    1,5 A und 3 A sind im Datenblatt direkt belegt; 100/500/900 mA sind nur
    aus der Herstellerformel für R_ILIM abgeleitet und müssen gemessen werden.
    Ein effizienterer TPS62133 + MAX17613A-Verbund deckt 0,15–3 A im
    kontinuierlichen Limitmodus ab, aber nicht 100 mA; 4,6 V am Bus bei 5 V
    Eingang bleibt wegen Spannungsabfall und Kabelreserve offen. Keine
    Bauteilauswahl oder Fertigungsfreigabe ist getroffen. Details:
    `M05-EINSPEISEPFAD-RECHERCHE-R6.md`.

23. M05 linearer USB-Testpfad 12.12.2026: Das eigenständige Projekt
    `m05-linear-feed-test/` untersucht einen konkreten diskreten Kandidaten
    mit zwei back-to-back-P-MOSFETs, 20-mΩ-Kelvin-Shunt, INA181, endlichen
    CV-/CC-Regelschleifen, Dioden-Zusammenführung und unabhängiger
    Rückstrom-/Enable-Abschaltung. Die ursprünglichen drei ngspice-Läufe sind
    reproduziert, aber wegen unphysikalischer Ersatzmodellströme als ungültiger
    Funktionsnachweis gekennzeichnet: Fall A enthält etwa 12,57 A
    Hilfsversorgungsstrom, Fall B etwa 19,42 A USB-Strom und einen etwa 142-kV-
    `ECV_RAW`-Ausgang; Fall C weist die unabhängige Abschaltung in den
    Originalmesspunkten nicht belastbar nach. Originalnetlist, Rohdaten und
    Logs bleiben unverändert. Eine separat versionierte, ausdrücklich als
    Funktionsmodell gekennzeichnete Korrekturvariante mit bestandenen CV-,
    CC-Limit- und Reverse-Plausibilitätschecks liegt unter
    `m05-linear-feed-test/corrected-function-model/`; sie ist kein
    Hersteller- oder Hardware-Nachweis. Hersteller-Makromodelle, MOSFET-DC-
    SOA, thermische Grenzen, echte Rückstrommessung, Livepreise und
    JLCPCB-Bestückbarkeit bleiben offen. Der Kandidat ist keine endgültige
    Auswahl und nicht in M14 integriert.

24. M05 LT3033-Referenztest 11.12.2026: `m05-lt3033-feed-test/` ist angelegt
    und enthält Herstellerkonfiguration, ausführbares ngspice-Testgerüst,
    Berechnungs-CSV und Prüfstandsplan. Das offizielle ADI-LTspice-Modell war
    auf dem Prüfhost zunächst nicht verfügbar; das Modell wurde wegen
    ungeklärter Weitergabebedingungen nicht committed. Keine Simulation wurde
    vorgetäuscht. Offen bleiben CV/CC-Messung, Rückstromtest, Spannungsreserve,
    Thermik und Kostenprüfung.

25. M05 LT3033-Fortsetzung 11.12.2026: Das offizielle ADI-Modell und Symbol
    sind nach installierter LTspice-Aktualisierung lokal vorhanden; die
    sichtbare Pinreihenfolge wurde verifiziert. Der native Batch-Smoke-Test
    beendet sich in der aktuellen Umgebung jedoch ohne LTspice-Log oder
    Raw-Zeitreihe. Interaktive Ausführung oder ein funktionierender Batchhost
    bleibt erforderlich. Die Berechnung wurde um Dropout-Kennzeichnung,
    typischen GND-Strom und explizite 85-%-Wandlerannahme ergänzt.

26. M05 LT3033 manueller Test 11.12.2026: Das unveränderte Herstellerbeispiel
    lief manuell mit LTspice 26.2.1 erfolgreich; Modell und Installation sind
    grundsätzlich funktionsfähig. Der korrekt quotierte Batchlauf bleibt in
    dieser Umgebung ohne auswertbare neue Log-/Raw-Datei. Deshalb wurden keine
    eigenen CV/CC-/Rückstromwerte behauptet. Die ausführbare interaktive
    Netlist und Anleitung liegen unter `m05-lt3033-feed-test/`; offen bleiben
    deren drei Messläufe, vollständige Zeitreihen und die technische Bewertung.

27. M05 Versorgungsspannungsbudget 12.12.2026: `M05-VERSORGUNGSSPANNUNGSBUDGET-R6.md`
    erfasst die vorgesehenen Verbraucher, Statusarten und Versorgungskandidaten
    und vergleicht zentrale 3,3-V-Regelung, illustrative direkte Addition
    3,45/3,30/3,15 V und eine Mischvariante mit lokaler Nachregelung. Die
    digitale IC-Schnittmenge ist nominell plausibel; der ESP32-S3 bleibt mit nur
    87 mV Unterspannungs- beziehungsweise 81 mV Überspannungsmarge bei ±2 % der
    kritische Grenzfall. microSD-Karten, M07, konkrete NFC-Module, M10-Schutz
    und M13/M14 sind nicht ausreichend festgelegt. Keine Architekturentscheidung,
    Simulation, Reglerauswahl oder BOM-Änderung.

28. M05 sechs AA als vorläufige Planungsbasis 12.12.2026: `REQUIREMENTS.md`
    verwendet sechs AA in Reihe für die elektrische Planung; mechanische
    Anordnung, Halteraufteilung und Position bleiben offen. 6,0–9,6 V aus
    1,0–1,6 V je Zelle sind nur illustrative Arbeitswerte. Sechs 4,2-V-Zellen
    ergeben bei Fehlbestückung 25,2 V; Eingangsschutz, Wandler-SOA,
    Spannungsreserve, Messpfade, bevorzugte Einzelzellüberwachung aller sechs
    Zellen und NTC-Abdeckung sind neu zu qualifizieren. Die frühere 4S-Annahme
    bleibt historisch und darf nicht als 6S-Nachweis fortgeschrieben werden.
    Keine Halter-, Gehäuse-, Architektur-, Layout- oder Schutzfunktionsfreigabe.

29. M05 CV/CC-Schaltregler Stufe 2 12.12.2026: `M05-CVCC-SCHALTREGLER-
    RECHERCHE-R6.md` vergleicht MP2110, TPS62133/MAX17613A, LTC3789 und
    Hochspannungs-Buck-Alternativen. MP2110 ist ein USB-Arbeitskandidat mit
    programmierbarer Eingangsstrombegrenzung ab etwa 0,3 A; der
    TPS62133/MAX17613A-Verbund bleibt ein CV/Continuous-CC-Kandidat ab
    0,15 A. 100 mA, Prebias, Rückstrom und dynamische USB-Freigabe sind nicht
    nachgewiesen. LTC3789 ist für den breiten 6S-Eingang technisch geeignet,
    aber komplex und nicht als Auswahl bestätigt. Keine Architektur-, MPN-,
    Staffelungs-, Layout- oder Fertigungsentscheidung.

30. M05 Regelzelle nach Claude, technische Vorprüfung 12.12.2026:
    `M05-REGELZELLE-VORPRUEFUNG-R6.md` und das unveränderte Original unter
    `reviews/M05-LEISTUNGSADDITION-KONZEPTE-CLAUDE-R6.md`. Die positive
    FB-Injektion ist analytisch polaritätskonsistent; INA186A1, TPS62933-PFM,
    20-mΩ-Shunt und eine Fehlerverstärkerstruktur mit DC-Pfad sind prinzipiell
    formulierbar. Nicht nachgewiesen bleiben PFM-Rückstrom bei fremdgehaltenem
    Bus, äußere Schleifenstabilität, Kaltstart/Inrush, Analogversorgung,
    USB-Freigabe/Suspend, Frontend-Rückstromschutz und 6S-SOA/Transienten.
    Keine Simulation, Bestellung, MPN-/Architekturfreigabe oder reale
    Lithium-Fehlbestückung.

31. M05 Einzelzellenentwurf Stufe 4 12.12.2026: Der konkrete Entwurf liegt in
    `M05-REGELZELLE-ENTWURF-R6.md` und `m05-regelzelle-test/`. Die Originale
    von Claude und Zenode sind unverändert unter `reviews/` archiviert.
    TPS62933/INA186A1-Herstellerartefakte wurden beschafft und klassifiziert,
    aber nicht ausgeführt. Offen bleiben USB-C-Sink-/Suspend-Nachweis,
    äußere PFM-Schleifenstabilität, 40-mV-Totzone, Rückstrom/Prebias der
    LM74702-Ausgangssperre, OVP-/EN-Timing, konkrete LCSC/JLC-Lagerpreise und
    alle Hardwaretests. Dies ist keine Funktions- oder Architekturfreigabe.

32. M05 Einzelzelle Stufe 5 12.12.2026: Die Reviewkorrekturen K1–K6 und
    R1/R4/R5/R7–R13 wurden in `m05-regelzelle-test/NETLIST.md` eingearbeitet.
    Die drei Grundtests unter `m05-regelzelle-test/simulation/` bestehen im
    separat gekennzeichneten ngspice-Funktionsmodell. Die Hersteller-
    Makromodelle sind geprüft, aber in ngspice nicht belastbar ausführbar;
    deshalb ist das Ergebnis kein Hersteller- oder Hardware-Nachweis.
    PFM-Schleifenstabilität, Prebias/Inrush, USB-C-Freigabe/Suspend,
    Ausgangssperre unter realen Toleranzen, Thermik/SOA, OVP-Latch und reale
    Messungen bleiben offen. Keine Architekturentscheidung oder Freigabe.

33. M05 Stufe 6a 12.12.2026: Der ausschließlich geforderte TPS62933-
    Herstellerlauf ist blockiert, weil PSpice for TI lokal nicht installiert
    ist und das verschlüsselte `SLUM790`-Modell nicht in ngspice ausgeführt
    werden darf. Keine Ersatzmodelle, kein TPS62933P und keine alternative
    Reglersimulation verwendet. Nutzer muss PSpice for TI über TI/myTI
    anfordern, installieren und einmal starten; danach kann der isolierte
    Herstellerlauf fortgesetzt werden. Details:
    `M05-REGELZELLE-STUFE6A-STATUS-R6.md`.

34. M05 Stufe 6b 12.12.2026: TPS62933P wurde als erster Ersatzkandidat mit
    frei zugänglichem unverschlüsseltem TI-Modell geprüft. ngspice 47 bricht
    im originalen TI-Modell an einer PSpice-`IF`-Funktion ab; die zulässige
    Kompatibilitätsoption ändert daran nichts. TPS62130 und TPS563300 wurden
    nur als weitere Kandidaten mit unverschlüsselten TI-Modellen identifiziert,
    aber wegen des globalen Limits von zwei substantiellen Modellversuchen
    nicht ausgeführt. Kein geeigneter Kandidat nachgewiesen; keine
    Reglerauswahl, kein Schaltplan und keine Architekturänderung.
    Details: `M05-REGELZELLE-STUFE6B-STATUS-R6.md`.

35. M05 Stufe 6c 12.12.2026: `ngbehavior=psa` ist bei Vorquellen-Setzung
    tatsächlich aktiv; direkte/verschachtelte PSpice-IF-Tests und die isolierte
    `ternary_fcn`-Schicht bestehen. Das originale unveränderte TPS62933P-Modell
    lädt danach, erreicht aber in zwei zulässigen Versuchen keinen vollständigen
    ngspice-Transientenlauf: zu kleiner Zeitschritt am internen `xu1.isample`
    bzw. singuläre ABM-Initialisierung bei `STEADY_STATE=1`. Keine weitere
    Modellumschreibung oder Modellvariante; Status BLOCKIERT. Details:
    `M05-REGELZELLE-STUFE6C-STATUS-R6.md`.

36. M05 Stufe 6d 12.12.2026: TPS62130 und TPS563300 wurden jeweils genau
    einmal mit ihren unveränderten TI-Modellen und `ngbehavior=psa` getestet.
    TPS62130 beendet formal die Transientenanalyse, liefert aber wegen eines
    fehlerhaften externen `VOS`-Messvektors keine auswertbare Rohdatei.
    TPS563300 bricht bei 102 µs am internen `xu1.isample` mit zu kleinem
    Zeitschritt ab. Kein Kandidat liefert damit einen vollständigen,
    plausiblen Hersteller-Referenznachweis; keine weiteren TI-Regler oder
    Wiederholungen. Details: `M05-REGELZELLE-STUFE6D-STATUS-R6.md`.

37. M05 Stufe 6e 13.12.2026: Das TPS62130-Testdeck wurde gegen die originale
    17-Pin-`.SUBCKT`-Definition korrigiert; genau ein Lauf mit `psa` beendet
    sich nach 500 µs mit plausibler CV-Regelspannung (3,32718 V), FB (0,799791 V),
    Laststrom (3,00640 A) und aktivem Schaltknoten. Der gemessene Eingangsstrom
    beträgt aber nur 20,538 µA gegenüber etwa 10 W Ausgangsleistung. Dieser
    physikalisch unplausible Energiefluss ist ein Modell-/Kompatibilitätslimit;
    kein Hersteller- oder Effizienznachweis. Keine weitere Simulation. Details:
    `M05-REGELZELLE-STUFE6E-STATUS-R6.md`.

38. M05 Stufe 6f 13.12.2026: Die vorhandenen Stufe‑6e-Rohdaten wurden ohne
    neue Simulation mit variablen Zeitschritten und Trapezintegration
    zeitgewichtet ausgewertet. Im Fenster 450–500 µs ergeben sich 0,93295 A
    Eingang, 3,00655 A Ausgang, 11,1954 W Eingang und 10,0039 W Ausgang
    (89,36 % Verhältnis); ein auf ganze Schaltperioden abgestimmtes Fenster
    ergibt 89,78 %. Der frühere 20,538-µA-Wert war ein Momentanwert und kein
    belastbarer Bilanzmittelwert. Die stationäre externe Bilanz ist damit für
    diesen Modellarbeitspunkt plausibel, bleibt aber wegen nicht exportierter
    interner Zweige und gespeicherter Energieänderungen kein vollständiger
    Hardware-/Effizienznachweis. Details:
    `M05-REGELZELLE-STUFE6F-STATUS-R6.md`.

39. M05 Stufe 7a 13.12.2026: Drei getrennte CV-Referenzläufe mit dem
    unveränderten originalen TPS62130-Transientenmodell wurden abgeschlossen:
    5 V/0,3 A, 5 V/3 A und 4 V/3 A. Alle drei regeln im Modell auf etwa
    3,327 V; die zeitgewichteten Pout/Pin-Verhältnisse liegen bei 98,36 %,
    89,80 % und 90,40 %. Bei 4 V steigt die Ausgangswelligkeit auf etwa
    3,38 mVpp und die erkannte Schaltperiode auf etwa 2,261 µs, ohne sichtbaren
    Regelverlust an diesem Punkt. Kein USB-, Kabelabfall-, Stromlimit-,
    Thermik- oder Hardware-Nachweis; keine externe Stromregelung oder
    Rückstromsperre untersucht. Details:
    `M05-REGELZELLE-STUFE7A-STATUS-R6.md`.

40. M05 Akku-/PowerPath-Neubewertung 13.12.2026: Die gemeinsame Richtung
    „ein USB-C-Anschluss plus geschütztes 1S-Pack und integrierter PowerPath“
    ist grundsätzlich machbar. `MAX77787HEWX+` und `MAX77757HEFG360+` besitzen
    Supplement Mode, USB-C/BC1.2-Erkennung, integrierten Systempfad und
    Akku-Trennpfad. Die exakten H...360-Varianten sind aber LiFePO₄-/3,60-V-
    Varianten; das referenzierte Keeppower-1S-Li-Ion-Pack darf damit nicht
    geladen werden. Ein passender 4,20-V-Li-Ion-Kandidat bleibt offen.
    MAX77787 hat WLCSP- und LCSC/JLCPCB-Risiken; MAX77757HEFG360+ ist als
    `C25108177` auffindbar. Offen bleiben insbesondere NTC-Fehlerkette,
    sichere CHGENB-/THM-Ladesperre bei Reset/fehlender Firmware,
    D+/D−-Kopplung mit ESP32-USB, Pre-Enumeration/Suspend, exakte MAX77787-
    Timerwerte, Pack-/PCM-/Kabelströme, 3,3-V-Buck-Boost-Thermik und reale
    Supplement-Übergänge. Keine Architektur-, Chemie-, Bauteil- oder
    Fertigungsfreigabe. Details: `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md`.

41. M05 neue Planungsbasis und Lastbudget 13.12.2026: LiFePO₄-Pack statt
    AA ist die bevorzugte Planungsbasis; Li-Ion bleibt Rückfalloption. Ein
    gemeinsamer USB-C-Daten-/Energieanschluss und integrierter PowerPath mit
    echtem Supplement Mode werden untersucht. Akku-only umfasst BLE, Matrix,
    Status und Audio; WLAN gemäß D-R6-021 ebenfalls verfügbar, NFC/Pyramide aus. Das 3,3-V-/2-A-Ziel plus
    Transientenreserve bleibt unverändert. Offen sind die betriebliche
    Minimalspannung, Pack-/PCM-/Kabelströme, Ladeparameter, NTC-Sitz und
    Fehlerkette, USB-/SYS-/Akku-Messung, Lastabwurf, PowerPath-Verhalten sowie
    der Nachweis, ob ein 2-A-JST-PH-Pfad tatsächlich genügt. Die früheren
    Dreiquellen-/AA-Tests bleiben historische Referenzen. Details:
    `POWER-BUDGET-R6.md`, `SAFETY-TESTPLAN-R6.md`.

42. M05 erster zusammenhängender Schaltungsentwurf 13.12.2026:
    `M05-AKKU-POWERPATH-ENTWURF-R6.md` und die textuelle Netzliste unter
    `m05-akku-powerpath-entwurf/NETLIST.md` verbinden USB-C, TPS25947-
    Eingangspfad, MAX77757HEFG360+, austauschbaren 1S-Pack, TPS63802 und
    INA3221. Der Entwurf ist **BLOCKIERT für Freigabe**. Kritische offene
    Punkte sind fail-safe THM-/NTC-Ladesperre ohne MCU, konkrete USB-ILIM-
    Zustände vor/nach Enumeration und Suspend, D+/D−-MUX, IFAST/Packgrenze,
    Verpolungs-/Fehlsteckschutz, 2-A-JST-PH-/PCM-/Kabelnachweis, TPS63802-
    Worst-Case-2-A, OFF/RECOVERY und Mess-Shunts. Eine eigenständige KiCad-
    Schaltplandatei liegt jetzt unter
    `m05-akku-powerpath-entwurf/M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch`;
    die offenen Gegenstellen sind als `TBD` markiert, nicht pauschal als
    `no_connect`. Der echte KiCad-Netzlistenexport umfasst 34 Bauteile, 58
    Netze und 140 verbundene Pins. ERC meldet keine Fehler, aber 29
    Ein-Pin-Labelwarnungen an externen/TBD-Gegenstellen; diese wurden nicht
    unterdrückt. Das beseitigt keine technischen Blocker; es gibt weiterhin
    kein PCB-Layout, keine Simulation, Bestellung oder Freigabe.

43. M05 Review-Nacharbeit Arbeitspaket 1 13.12.2026: Die 35 Claude-Befunde
    sind in `reviews/M05-AKKU-POWERPATH-CLAUDE-REVIEW-R6-STATUS.md` getrennt
    nach technischem Bearbeitungsstand und Nutzerbewertung erfasst. F8/F9 und
    Dokumentkonsistenz wurden bearbeitet: THM-Richtung/NTC-Rückleiter,
    BATT-Abblockung, Packschutz-/Shunt-TBDs, RFB 511/91 kΩ, L2 und historische
    TPS63070-Angabe. Das Originalreview bleibt unverändert. Sicherheits-,
    USB-, UVLO-, Latch-, Packstrom-, Thermik- und Recovery-Befunde bleiben
    **Noch nicht bewertet/BLOCKIERT** und sind den Folgepaketen 2–5 zugeordnet.

44. M05 Review-Nacharbeit Arbeitspaket 2 – USB-Eingang 13.12.2026:
    `M05-AKKU-POWERPATH-ENTWURF-R6.md`,
    `m05-akku-powerpath-entwurf/NETLIST.md` und der KiCad-Entwurf enthalten
    eine ausdrücklich vorläufige USB-Arbeitsvariante. TPS25947 wurde für die
    USB-Zustandsbegrenzung nicht übernommen; TPS25200 ist bevorzugter
    Arbeitskandidat, TPS2553 Vergleich, TPS2554 wegen der niedrigsten
    Stromstufe verworfen. Direkter D+/D−-Pfad zum Host ist bevorzugt, U3 bleibt
    Alternative, MAX77757-DP/DN bleiben offen. U7/U8 und R6/R7 markieren
    CC-/Zustandslogik und VBUS_DET als offene Blöcke. ERC: 0 Fehler, 33 nicht
    unterdrückte `isolated_pin_label`-Warnungen; Netlist: 38 Bauteile, 65 Netze,
    157 verbundene Pins. Offen sind EV-Kit-Nachweise für DP/DN/CC/BC1.2,
    Zustandslogik, ESP32-VIH/Back-Power, AICL/UVLO/Kabelabfall, exaktes MPN,
    Toleranzen, Thermik und Kosten. Keine REQUIREMENTS-/DECISIONS-Änderung,
    kein PCB-Layout und keine Freigabe.

45. M05 AP2a – begrenzter Integrationsvergleich USB/Ladecontroller 13.12.2026:
    `M05-USB-INTEGRATIONSVERGLEICH-R6.md` vergleicht ausschließlich A:
    MAX77757HEFG360+ + TUSB320 + TPS25200 und B: MAX77787HEWX+ mit nur
    erforderlichen externen USB-Komponenten. A ist wegen der doppelten
    CC/Rd-Eigentümerschaft von MAX77757 und TUSB320 in der genannten Form
    nicht plausibel und wird nicht in KiCad umgesetzt. B ist die plausiblere
    Arbeitsbasis, bleibt aber blockiert: MAX77787-Default/SDP liegen bei
    500 mA, `INLIM` ist für unbekannte Adapter und kein 100-mA-Nachweis;
    `STBY`/`CHGENB`, AICL/UVLO, D+/D−, VBUS_DET, NTC-/CHG-KILL und
    Rückspeisung müssen am EV-Kit/Testaufbau geprüft werden. Zehnerpreise für
    MAX77787 und Zusatzkomponenten fehlen; keine fehlenden Positionen als 0 EUR.
    Keine REQUIREMENTS-/DECISIONS-Änderung, kein KiCad-Update, kein PCB-Layout
    und keine Freigabe.

46. M05 MAX77787-Umstellung und AP3 Akkupfad/Ladesicherheit 13.12.2026:
    `MAX77787HEWX+` ist die neue Arbeitsbasis für den LiFePO₄-/3,60-V-Pfad;
    der bisherige MAX77757-Entwurf wird nicht als MAX77787-Pinout
    weiterverwendet. Der AP3-Arbeitsstand unter
    `M05-MAX77787-AP3-LADESICHERHEIT-R6.md` ordnet die 6×6-WLP-Ballgruppen
    zu und legt die Sicherheitsannahme fest: `CHGENB` muss wegen des internen
    Pulldowns bei Reset, fehlender Firmware, NTC-/Packfehler und Latchfehler
    hardwareseitig auf Ladeabschaltung gehalten werden. NTC-/THM-Überwachung,
    Hardware-Fenster/Latch, Packschutz, UVLO, IFAST, STBY/ENBST, Timer,
    WLP-Fan-out und EV-Kit-Nachweis bleiben offen. Keine
    Bauteil-/Chemie-/Architektur- oder Fertigungsfreigabe; kein Lithium-
    Fehlbestückungstest.

47. M05 AP4 Systemversorgung, UVLO und ON–OFF–RECOVERY 14.12.2026:
    Eine dimensionierte Arbeitsvariante für SYS-UVLO, Hardware-Latch und
    DPDT-Steuerung liegt in `M05-SYSTEMVERSORGUNG-RECOVERY-R6.md` vor. Die
    TPS63802-EN-Teilerrechnung, ein TPS3840DL26DBVR-Arbeitskandidat und ein
    SN74LVC1G74DCKR-Latch sind dokumentiert; die 2-A-Anforderung bleibt
    unverändert. Der AP3-Back-to-back-Akkupfad ist noch nicht als echte
    Recovery-Isolation nachgewiesen. MAX77787-SYS-/Supplement-Grenzen,
    U9-Pinout/Delay, M01-CHIP_PU/Straps, OFF-Laden, M07-Warnung und
    SD-Schreibschutz bleiben offen. Keine REQUIREMENTS-/DECISIONS-Änderung,
    kein PCB-Layout, keine Simulation, keine Lithium-Fehltests und keine
    Freigabe.

49. M05 gezielte Validierung und Umsetzung der Claude-Blöcke B1–B8 14.12.2026:
    Die Claude-Vereinfachung wurde gegen MAX77787-/EV-Kit-, TPS3840-,
    SN74LVC1G74- und INA219-Herstellerdaten eingegrenzt. B2/B7/B8 und
    belegbare Teile von B5/B6 sind im aktiven Schaltplan/NETLIST nachgezogen;
    U1/U3/U6/U7/U8, Q2/Q3–Q6 und die NTC-/Pack-/Reset-Gegenstellen wurden
    nicht ohne Gleichwertigkeitsnachweis entfernt. L1 liegt mit 5,4-A-Isat
    unter dem bisherigen 6-A-Arbeitskriterium und bleibt offen. U5 misst
    USB/BAT/SYS, U11 3V3; Messqualifikation und M1–M15 bleiben offen. Keine
    REQUIREMENTS-/DECISIONS-Änderung, keine Freigabe, Bestellung, Simulation,
    Firmware oder Lithium-Fehltests.

48. M05 AP5 Integration, Vervollständigung und Kosten 14.12.2026:
    Der tatsächliche KiCad-Arbeitsstand wurde um U9 TPS3840DL26DBVR, U10
    SN74LVC1G74DCUR, SW1, R8/R9/C13 und U11 INA219BIDR ergänzt. Exportstand:
    45 Bauteile, 82 Netze, 330 Pins; KiCad 10.0.8/ERC meldet 87 nicht
    unterdrückte Verstöße und damit noch keinen Freigabenachweis. U11 bildet
    die vierte Messstelle SYS neben USB/BAT/3V3 ab. AP3-USB-/MAX77787-,
    Back-to-back-Packschutz-, NTC-/CHGENB-, M01-Reset- und Schalterdetails
    bleiben offen. Die AP5-Kostenuntergrenze von ca. $2,42 umfasst nur vier
    belegte Preisindikatoren; fehlende MPNs/Preise werden nicht als null
    angesetzt. Keine REQUIREMENTS-/DECISIONS-Änderung, keine Bestellung,
    Simulation, Firmware, Lithium-Fehltests oder Freigabe.

50. M05 Variante B – separater vereinfachter Schaltungsentwurf 14.12.2026:
    Unter `m05-vereinfachter-entwurf/` liegt ein eigenständiger KiCad-
    Gegenentwurf mit lokaler Bibliothek, XML/Netzliste, BOM, PDF/SVG und
    ERC-JSON. Die integrierte MAX77787-CC/PowerPath-Hypothese sowie der
    direkte DP/DN-Pfad sind als DNP-Arbeitsmarker gegenüber A sichtbar;
    Packschutz, NTC, UVLO/Latch, Recovery, 3V3 und vier Messstellen bleiben
    enthalten. Die Artefakte sind auswertbar, aber B ist mit 86 nicht
    unterdrückten ERC-Verstößen, offenen M1–M15-Nachweisen, WLP-/MPN-/Kosten-
    lücken und fehlender Gleichwertigkeit weiterhin BLOCKIERT. A wurde nicht
    verändert; REQUIREMENTS.md und DECISIONS.md bleiben unverändert.

51. M05 Standardlösungen statt weiterer B3-Eigenentwicklung – 14.12.2026:
    Nach Nutzerzustimmung zunächst konkrete bestehende Lösungen für USB-C,
    1S-Akkupack, PowerPath/Supplement und bidirektionalen Verpolungsschutz
    recherchieren. Zenode: integrierte Schutz-/Lade-ICs und Hersteller-
    referenzschaltungen (u.a. ADI AN-171 und Reverse Battery Charger Protection);
    Gemini: beschaffbare Fertigmodule mit technischen Nachweisen, Abmessungen,
    Preisen bei 1/10 Stück und Restaufwand. MAX77787 ist keine Suchvorgabe;
    LiFePO₄ bevorzugt, Li-Ion Alternative. Anforderungen unverändert.
    A/B bleiben als blockierte Arbeitsentwürfe erhalten; keine weitere
    B3-Eigenentwicklung vor gemeinsamer Bewertung der Recherche.

52. Optionales Zubehör M05 – Polaritätstester im Akkufach – 14.12.2026 (durch D-R6-017 zurückgestellt, historische Option):
    Vom Nutzer als spätere Zusatzfunktion vorgemerkt: separate, von der
    Tastaturelektronik elektrisch isolierte Testbuchse mit akkubetriebener
    LED-Anzeige (optional grün/richtig und rot/verpolt), Strombegrenzung und
    geeignetem LED-Rückwärtsspannungsschutz. Kein Firmware-/USB-Bedarf.
    Keine Anzeige ist kein gültiger Polaritätsnachweis. Test prüft weder
    Chemie noch Ladegrenzen, ersetzt keinen automatischen Verpolungsschutz.
    Dimensionierung, Stecksystem, Mechanik und Kosten offen. Kein M05-Blocker,
    kein Implementierungsauftrag.

53. M05 getrennte Stromdimensionierung – 14.12.2026:
    Nutzer hat die Untersuchung eines kleineren Akkupfades vorgemerkt.
    Zentralziel 3,3 V/2 A Dauer plus Transientenreserve unverändert.
    Akku-only BLE/WLAN/Matrix/Status/Audio, ohne NFC/Pyramide (historischer
    Zwischenstand vor D-R6-022). Akkupfad
    1–1,5 A lediglich Untersuchungskandidat, nicht festgelegt. Bei Supplement
    zulässige Lastkombinationen, USB-Verlust, minimale Packspannung,
    Wirkungsgrad, Audio-Spitzen und sichere Lastbegrenzung nachweisen.
    Ladestrom separat aus konkreten Packdaten ableiten. Keine pauschale
    Ablehnung von Modulen mit kleinerem Akkustrom; keine Freigabe.

54. M06 Audio-Leistungsoptimierung – 14.12.2026:
    Nutzer legt 80 dB als Obergrenze der normalen Audioausgabe fest.
    Referenzabstand (50 cm vorgeschlagen), Messbewertung und Lautsprecher-
    empfindlichkeit im Gehäuse bestimmen; Verständlichkeit in etwa 1 m
    erhalten. Ausgangsleistung 50–250 mW als Untersuchungsbereich, keine
    zugesicherte Stromgrenze. Sprachspitzen, Verstärker-Ruhestrom und
    Hardware-/Firmware-Lautstärkebegrenzung prüfen. M07 unverändert;
    M05 2-A-Zentralziel und bisheriges Strombudget bis Nachweis unverändert.

55. M01 WLAN-Leistungsoptimierung – 14.12.2026:
    Nutzer bestätigt 15 dBm als maximale konfigurierte WLAN-HF-Sendeleistung.
    AP/STA, Initialisierung, Wiederverbindung, PHY-Modi, tatsächliche
    Sendeleistung, Reichweite und elektrische Lastspitzen qualifizieren.
    80/160 MHz CPU-Takt bleiben Untersuchungskandidaten; kein neues
    Strombudget ohne Nachweis. M05-Zentralziel 2 A unverändert.

56. M01 Folienantenne – 14.12.2026: 1U mit separater innenliegender
    2,4-GHz-Folienantenne bevorzugt. Konkrete Antenne, Anschluss, Kabel,
    Montageabstand zu Metall/Akku/NFC, RF-Koexistenz, Gewinn/EIRP,
    Zulassung, Kosten und Reichweite/Strommessung offen. 15 dBm unverändert.

57. M05 Service-Akku – 14.12.2026, D-R6-017:
    Definierten geschützten 1S-Pack samt kodiertem Steckverbinder (auch
    proprietär), Pinout, integrierter/externer NTC-Option und lösbarer
    Halterung auswählen. Sichtbaren Warnhinweis und Wechselanleitung vorsehen.
    B3 und Kompatibilitätsprüfung auf notwendige Restfunktionen reduzieren,
    erst nach nachgewiesener Sicherheit. Recovery gemäß D-R6-018 prüfen.
    Standardmodule neu bewerten; keine Freigabe, keine Schaltplanänderung.

58. M05 Recovery – 14.12.2026, D-R6-018:
    USB hardwareseitig zwingend, Recovery akkuunabhängig statt akkuisoliert.
    Start ohne Pack bzw. mit leerem/PCM-abgeschaltetem Pack, USB-Default,
    Reset/Boot, USB-Verlust bei aktivem Akku und stabile Versorgung bei
    reduzierter Last nachweisen. Akku darf laden/supplementieren, soweit
    zulässig. Keine separate BAT-Trennung allein für Recovery; anderweitig
    notwendige Schutzfunktionen bleiben. Alte Entwürfe unverändert.

59. Drei microSD-Steckplätze und Kondensatorpuffer – D-R6-019:
    M09/M10/M11 auf CS3, neun Netze und 36 Außenpositionen aktualisieren;
    GPIO, Sockel-/Entnahmefreiraum, Kontaktkraft/-strom, SPI und sichere
    Karteninitialisierung qualifizieren. Lastprofile einschließlich interner
    paralleler Schreibaktivität messen. Verteilte Puffer in Tastatur planen;
    Kapazität/ESR, Inrush, Reglerstabilität, OFF/Recovery-Reset, Dock-Abschaltung
    und Rückspeisung prüfen. 2 A unverändert, M07 unabhängig. Keine RAID-
    Erweiterung, keine Implementierungsfreigabe.

60. M05 aktive Entladung bei OFF – D-R6-020:
    Hardwaregesteuerte Widerstandsentladung aller relevanten Pufferdomänen,
    sichere Quellentrennung und Reset vor Brownout, auch bei defekter Firmware
    und schnellem OFF/ON/RECOVERY. Restspannungs-/Zeitgrenzen, ESR,
    Impulsleistung, Rückspeisung und Entladung nach Quellenabzug prüfen.
    M07 bei unbeabsichtigtem Versorgungsausfall erhalten; bewusstes OFF
    einschließlich separater Reserve untersuchen. Begrenzte geordnete
    SD-Schreibbeendigung prüfen. Keine Abschalteffekte, keine Freigabe.

61. WLAN im Akkubetrieb – D-R6-021:
    Akku-only-Lastbudget einschließlich WLAN (AP/STA, Verbindungsaufbau,
    Wiederverbindung, 15 dBm, BLE-Koexistenz, Audio) neu bestimmen. Pack- und
    PowerPath-Grenzen, Laufzeit, Puffer und Lastabwurf qualifizieren. Die frühere
    Aussage, NFC und Pyramide blieben am Akku aus, ist durch Punkt 62 überholt;
    Recovery bleibt unverändert. Keine Freigabe.

62. NFC und Pyramide am Akku – D-R6-022:
    NFC zugelassen, Pyramide Untersuchungsziel. Frühere Ausschlüsse in
    Punkten 53/61 und historischen Lastbudgets entsprechend überholt.
    Gesamtlast, Pack-/PowerPath-Grenzen, Schreibabschluss bei niedriger
    Restenergie, NFC-Bedarfsbetrieb und Versorgungstopologien prüfen.
    Recovery weiterhin USB-zwingend als bewusste Handlung. Keine Freigabe.

63. M05 alternative Versorgungskreise und wählbare Ladepriorität – 14.12.2026:
    Als Diskussionsvarianten einen Akku/einen PowerPath mit zwei Reglern
    sowie zwei unabhängige Packs/PowerPaths/Regler vergleichen. Keine
    Architekturentscheidung. Unterschiedliche Packkapazitäten zulässig als
    Untersuchungsoption; einseitige Reserveversorgung des Grundsystems nach
    geordnetem Abwurf der Zusatzlasten prüfen, keine gegenseitige Akkuladung
    oder direkte Parallelschaltung vorsehen. Nutzer bestätigt als bedingtes
    Auswahlkriterium für die Zwei-Akku-Variante eine softwareseitig wählbare
    Ladepriorität (Haupt-/Zusatzakku), unabhängig von Entladepriorität der
    Tastatur. Externe Ladefreigabe bevorzugt untersuchen, programmierbarer
    Ladestrom optional. Automatik/gleichmäßiges Laden als UI-Optionen prüfen.
    Gemeinsames USB-Budget einschließlich Systemlast hardwareseitig sichern;
    Schutz, Temperaturüberwachung und Ladegrenzen unabhängig von Firmware.
    Ladefreigabe darf nicht Systemversorgung unterbrechen. Fertigmodule,
    Gesamtkosten, Restkapazität, Rückspeisung und Abschaltkoordination prüfen.
    2-A-Zentralziel und Supplement unverändert. Keine Freigabe.

64. Softwareseitige Komponentenverwaltung – D-R6-024, bestätigt:
    Audio (global, Töne, Sprache) und NFC (RF aus/Low-Power) über beide
    Zugänge Webinterface und USB-Laufwerk konfigurierbar; gemeinsame
    Firmware-Logik einschließlich bedingter Ladepriorität D-R6-023.
    Physische WLAN-/BLE-Bedienung und Wiederaktivierung erhalten; Web-Abschaltung
    von WLAN mit Hinweis auf Verbindungsverlust als Option untersuchen.
    Dock-Anwesenheitsfreigabe und unabhängige M07-Warnung nicht umgehen.
    NFC-Abschaltung auf Pyramidenidentifikation und sichere SD-Freigabe
    abstimmen; keine unbekannte Konfiguration erraten. UI-Persistenz und
    Priorität physischer/Software-Bedienung, Konfigurationsformat,
    Validierung, Übernahmezeitpunkt und gleichzeitige Änderungen offen.
    Keine Implementierungsfreigabe.

65. M08 NFC-Nahbereich – D-R6-025:
    Reale aufgelegte Datensteine/Pyramiden einschließlich Type 2 und 4A/B,
    Gehäuseabstand, Metall, SD-Karten, Gewichte und vier Orientierungen
    für Lesen/Schreiben/Readback qualifizieren. Niedrigste zuverlässige
    HF-Leistung mit Reserve und Stromprofil ermitteln; softwareseitige
    Leistungsregelung bevorzugt prüfen, keine Pflicht. Keine feste
    Reichweite oder Stromeinsparung behauptet.

66. Cyberdeck-Architekturabgleich – 14.12.2026 (vom Nutzer zur Aufnahme
    bestätigt; spätere Arbeitspakete, keine Implementierungsfreigabe):
    Referenzen: https://www.schematik.io/projects/encrypted-keyboard-relay-955v
    und https://www.schematik.io/blog/what-is-a-cyberdeck sowie
    https://www.schematik.io/projects/portable-cyberdeck-console-dhsx .
    Externe Schaltungen/Firmware nicht unabhängig validiert.
    - D-R6-024 konkretisieren: gemeinsame Komponentenverwaltung mit
      getrenntem Nutzerwunsch, tatsächlichem Zustand, Sperrgrund,
      Abhängigkeiten und Leistungsbudget; beide Konfigurationszugänge.
    - Automatisches Energiemanagement: bedarfsgerechte Audio-/NFC-/SD-
      Aktivierung, LED-Dimmung, CPU-/Funk-Ruhezustände untersuchen.
      Matrix-Wakeup ohne Verlust des ersten Tastendrucks, USB/BLE/WLAN-
      Verbindungen und laufende Transfers erhalten bzw. geordnet beenden.
      Hardwarevoraussetzungen vor M14-Festlegung prüfen; keine feste
      Timeout-/Sleep-Strategie, kein reduziertes M05-Strombudget.
    - Integrierte Systemdiagnose als funktionale Ergänzung vormerken:
      nichtdestruktiver Starttest, manuelle Funktionstests, exportierbarer
      Diagnosebericht über vorhandene Schnittstellen. Tatsächlich messbare
      Rückmeldungen von bloßer Ansteuerung unterscheiden. Keine zusätzliche
      Diagnosehardware ohne separate Entscheidung.
    - Punkt 12 ergänzen: sichere Koordination USB-Massenspeicher/WLAN,
      Besitz/Cache/Unmount für drei Karten, temporäre Dienstfreigaben und
      Zugangsdaten, unvollständige Uploads, Abbruch/Neustart/Quellenverlust,
      Authentifizierung und Transportschutz prüfen. Keine unkoordinierten
      parallelen Schreibzugriffe; keine Übernahme unverschlüsselter HTTP-
      Passwortlösung ohne Sicherheitsbewertung.
    - M13: bereits vorgesehene Herausführung verbleibender geeigneter
      GPIOs auf Erweiterungsstecker beibehalten; Pinout, Versorgung und
      Schutz erst nach Ressourcenprüfung. Displays (OLED/E-Paper) sind
      ausdrücklich außerhalb des aktuellen Scopes; ESP-NOW und separate
      Funk-/Bedienmodule lediglich spätere Zubehöroptionen.
    M07, Dock-Hardwarefreigabe, Recovery und 3,3 V/2 A bleiben unverändert.
    Keine externe Schaltung als M05-Ersatz qualifiziert, keine neue BOM.

67. M05 Fertigmodul – USB-Integration Machbarkeit, 15.12.2026:
    Charger 6 Click mit BQ25601 ist als begrenzter Li-Ion-Arbeitskandidat
    dokumentiert; Charger 30 Click mit MP2731 bleibt Rückfall-/Vergleichs-
    kandidat. Zu prüfen sind USB-C-CC/Default/Suspend und der widersprüchlich
    dokumentierte D+/D−-Status der BQ25601-Variante, CE/PSEL/QON/NTC-Fail-safe,
    Supplement, USB-Verlust, leerer/fehlender Pack, 3,3-V-Wandler,
    Recovery, OFF-Entladung und Kosten. LiFePO₄ bleibt bevorzugt; keine
    Bauteil-, Chemie-, Architektur- oder Fertigungsfreigabe. Bericht:
    `M05-FERTIGMODUL-MACHBARKEIT-R6.md`. Keine parallele Charger-30-
    Entwicklung, Bestellung, Lithium-Fehltests oder Schaltplanänderung.
    Dieser abgegrenzte Folgeauftrag konkretisiert den früheren Recherchepunkt
    51; Punkt 51 bleibt als historische Vorgabe erhalten.
