# Zentrale Entscheidungen – R6

Dieses Dokument protokolliert wesentliche technische und konzeptionelle
Entscheidungen. `REQUIREMENTS.md` bleibt die verbindliche Anforderungsquelle.
Statuswerte: Offen, Vorgeschlagen, Bestätigt, Verworfen, Überholt.

## D-R6-001 – R6-Anforderungen als verbindliche Quelle

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: gesamtes Projekt
- Zielsetzung und Motivation: Einen eindeutigen Vorrang aktueller Anforderungen vor R4/R5-Referenzen schaffen.
- Alternativen: historische Dokumente gleichrangig behandeln; Status je Modul separat ableiten.
- Nachweise: `REQUIREMENTS.md`, `OPEN_ISSUES.md`, `README.md`
- Einwände/Abweichungen: Offene technische Qualifikationen bleiben bestehen.
- Entscheidung und Begründung: **Bestätigt** – `REQUIREMENTS.md` hat bei Widersprüchen Vorrang; R4/R5 sind Referenzen.
- Erneute Betrachtung: nur bei bestätigter Nutzerentscheidung zur Revision.

## D-R6-002 – A1-Hardware unverändert

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: A1, M01–M14
- Zielsetzung und Motivation: Die vorhandenen passiven A1-Platinen und ihre Toolchain schützen.
- Alternativen: A1 für R6 ändern; Matrix neu auslegen.
- Nachweise: `REQUIREMENTS.md`, `README.md`
- Einwände/Abweichungen: Keine technische Änderung in diesem Arbeitspaket.
- Entscheidung und Begründung: **Bestätigt** – A1, Footprints und PCB-Toolchain bleiben unverändert.
- Erneute Betrachtung: nur durch ausdrücklichen neuen Auftrag.

## D-R6-003 – M01 ESP32-S3-WROOM-1-N16R8

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: M01, M14
- Zielsetzung und Motivation: Rechen-, Funk- und Speicherbasis der physischen Tastatur bereitstellen.
- Alternativen: WROOM-1U; kompatibles Entwicklungsboard nur fürs Prototyping.
- Nachweise: `REQUIREMENTS.md`, `OPEN_ISSUES.md`
- Einwände/Abweichungen: Carrier, GPIOs, Antenne und Grundbeschaltung sind offen.
- Entscheidung und Begründung: **Überholt hinsichtlich Antennenvariante** durch D-R6-016; ESP32-S3 und N16R8 bleiben bestehen.
- Erneute Betrachtung: bei mechanischen oder funktechnischen Problemen.

## D-R6-004 – M04 sieben logische LED-Kanäle

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: M04
- Zielsetzung und Motivation: Statusanzeigen für USB, Bluetooth, WLAN, choH, Num und Pyramide abbilden.
- Alternativen: RGB-/10-Kanal-Ansatz; TLC59282DBQ.
- Nachweise: `REQUIREMENTS.md`, `OPEN_ISSUES.md`, `M04-LED-RECHERCHE-R6.md`
- Einwände/Abweichungen: Treiber, Strombegrenzung und Helligkeitsregelung sind noch zu qualifizieren.
- Entscheidung und Begründung: **Bestätigt** – sieben Kanäle, SN74LVC595A bevorzugt, ein Ausgang frei.
- Erneute Betrachtung: nur bei nachgewiesenem technischem Problem.

## D-R6-005 – Priorisierte Leistungsaddition als Produkteigenschaft

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: M05, M07, M12
- Zielsetzung und Motivation: Flexible Energieversorgung und Leistungsaddition unabhängig vom Mindestbedarf der Tastatur ermöglichen.
- Alternativen: reine Quellenumschaltung; einzelne Quelle als ausreichende Begründung.
- Nachweise: `REQUIREMENTS.md`, `OPEN_ISSUES.md`, `reviews/archive/R6-superseded/M05-LEISTUNGSADDITION-SIMULATION-R6.md`
- Einwände/Abweichungen: Topologie, Stromteilung, Thermik und Hardware-Latch sind offen; Simulation ist kein Realnachweis.
- Entscheidung und Begründung: **Überholt** – die frühere Dreiquellen-
  Leistungsaddition und Priorität USB-Daten > USB-Strom > Batterie wurden durch
  die bestätigte Zweiquellen-/Akkubasis D-R6-012 ersetzt. Historische Nachweise
  bleiben erhalten; USB vor Akku und Supplement Mode bleiben im neuen Rahmen
  relevant.
- Erneute Betrachtung: nur durch Nutzerentscheidung zur Produkteigenschaft.

## D-R6-006 – Allgemeine NFC-Funktion Type 2 und Type 4

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: M08–M11
- Zielsetzung und Motivation: NFC soll neben der Pyramidenkonfiguration als allgemeines Lese-/Schreibgerät nutzbar sein.
- Alternativen: nur NFC Forum Type 2; ISO 14443-A als ausreichender Nachweis.
- Nachweise: `REQUIREMENTS.md`, `OPEN_ISSUES.md`, `NFC-SELECTION-R6.md`
- Einwände/Abweichungen: Reader, Type-4/APDU, Authentifizierung und reale Tests sind offen.
- Entscheidung und Begründung: **Bestätigt** – Type 2 und Type 4, NDEF und Verifikation bleiben Anforderungen.
- Erneute Betrachtung: keine Reduktion ohne ausdrückliche Nutzerentscheidung.

## D-R6-007 – Passive Pyramide mit zwei microSD-Karten

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: M09–M11
- Zielsetzung und Motivation: Austauschbaren Datenspeicher in der passiven Pyramide bereitstellen.
- Alternativen: Pyramiden-MCU, zusätzlicher SD-Controller, USB-Kartenleser, eMMC.
- Nachweise: `REQUIREMENTS.md`, `OPEN_ISSUES.md`
- Einwände/Abweichungen: JBOD/RAID1 und Fehlerfallqualifikation bleiben offen.
- Entscheidung und Begründung: **Bestätigt** – zwei direkt am ESP32-S3 angebundene Karten, fünf SPI-Signale, keine automatische destruktive Initialisierung.
- Erneute Betrachtung: nur bei bestätigtem neuen Speicherbedarf.

## D-R6-008 – M12-Bedienelemente konzeptionell abgeschlossen

- Datum/Stand: 2026-12-11, R6
- Betroffene Module: M12
- Zielsetzung und Motivation: Hardwareseitig eindeutige Betriebs-, Recovery- und Funkbedienung.
- Alternativen: andere Schalterfamilien und TE-Rückfalloptionen.
- Nachweise: `REQUIREMENTS.md`, `OPEN_ISSUES.md`, `M12-BEDIENELEMENTE-RECHERCHE-R6.md`
- Einwände/Abweichungen: endgültige Bauteilauswahl, Beschaltung und Qualifikation fehlen.
- Entscheidung und Begründung: **Bestätigt** – ON–OFF–RECOVERY, separate WLAN-/Bluetooth-Bedienung und die dokumentierten bevorzugten Kandidaten bilden den konzeptionellen Stand.
- Erneute Betrachtung: bei Bauteil-, Mechanik- oder Qualifikationsproblemen.

## Nicht bestätigte Reviewvorschläge

Claude- oder andere Reviewberichte werden hier nicht automatisch als
Entscheidungen übernommen. Solche Befunde stehen zunächst in der jeweiligen
Review-Statusdatei.

## D-R6-009 – Sechs AA als vorläufige elektrische Planungsbasis

- Datum/Stand: 2026-12-12, M05
- Betroffene Module: M05, M07, M12–M14
- Zielsetzung und Motivation: Mehr Energie- und Spannungsreserve im unveränderten AA-Format sowie eine mögliche Vereinfachung des Batterie-Wandlers untersuchen.
- Alternativen: vier AA als bisherige Arbeitsbasis; konkrete Zell- oder Gehäuseanordnung.
- Nachweise: `REQUIREMENTS.md`, `POWER-BUDGET-R6.md`, `reviews/archive/R6-superseded/M05-M07-ENERGIE-RECHERCHE-R6.md`
- Einwände/Abweichungen: Mechanische Anordnung, Halteraufteilung, Zellchemie, Wandler- und Schutzschaltung bleiben offen. 6,0–9,6 V sind nur illustrative Arbeitswerte; Fehlbestückung mit sechs 4,2-V-Zellen ergibt 25,2 V.
- Entscheidung und Begründung: **Überholt** – sechs AA in Reihe waren eine vorläufige elektrische Planungsbasis; die bestätigte Akku-Planungsbasis D-R6-012 ersetzt sie. Historische 6S-/AA-Unterlagen bleiben Referenz und werden nicht umgeschrieben.
- Erneute Betrachtung: nach Gehäuseentwurf, Batterie-/Schutzprüfung und Wandlerqualifikation.

## D-R6-012 – Wiederaufladbarer 1S-Akkupack und begrenztes M05-Lastbudget

- Datum/Stand: 2026-12-13, M05
- Betroffene Module: M05, M07, M12–M14
- Zielsetzung und Motivation: Ein gemeinsamer USB-C-Daten-/Energieanschluss
  soll mit einem austauschbaren, geschützten 1S-Akkupack ergänzt werden. Ein
  integrierter PowerPath soll USB priorisieren und bei zulässiger USB-Leistung
  echten Supplement Mode ermöglichen. Die Akkuvariante verbessert die
  Austauschbarkeit gegenüber einer AA-Sonderanordnung, ohne eine beliebige
  Packfreigabe zu behaupten.
- Alternativen: bisherige AA-/6S-Planungsbasis; nicht parallele Detailauslegung
  von LiFePO₄ und Li-Ion; fertige Ladeplatine, Herstellerreferenzschaltung oder
  direkte M14-Integration.
- Nachweise: `REQUIREMENTS.md`, `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md`,
  `POWER-BUDGET-R6.md`, Übergabeauftrag vom 13.12.2026.
- Entscheidung und Begründung: **Bestätigt als Planungsbasis** – LiFePO₄ ist
  bevorzugt, Li-Ion bleibt Rückfalloption. Ein separater USB-Stromeingang ist
  nicht vorgesehen. 3,3 V/2 A Dauerstrom plus Transientenreserve bleibt
  unverändert; Akku-only und Supplement werden nur mit den jeweils zulässigen
  Lastkombinationen bewertet. Der externe NTC im austauschbaren Träger,
  Fehlsteckschutz und hardwareseitige Ladesperre bleiben zu qualifizieren.
- Kosten: 50 % des Akkupackpreises werden mit Sternchen auf das 75-EUR-Ziel
  angerechnet; der volle Preis bleibt in den tatsächlichen Gesamtkosten.
- Einwände/Abweichungen: Chemie, Packspannung, Kapazität, PCM, Lade-/Entlade-
  strom, 2-A-JST-PH-Eignung, Kabel, NTC, PowerPath-IC und M14-Integration sind
  nicht freigegeben. Keine Nutzer-Parallelschaltung loser Lithiumzellen.
- Austauschbarkeit: Mehrere Hersteller, unterschiedliche Kapazitäten und
  langfristige Ersatzteilverfügbarkeit sind wünschenswert, aber keine
  Ausschlusskriterien für einen heute geeigneten Pack. Sicherheits- und
  Kompatibilitätsnachweise bleiben zwingend.
- Erneute Betrachtung: nach Lastbudget, Pack-/PCM-/Steckerqualifikation,
  NTC-/Ladesperrtests und gemeinsamer Architekturentscheidung.

## D-R6-010 – USB-100-mA-Betrieb als Entwicklungsziel

- Datum/Stand: 2026-12-12, M05 Stufe 4
- Betroffene Module: M05, M07, M14
- Status: **Vorgeschlagenes Entwicklungsziel**, keine zwingende
  Produktanforderung und keine Architekturfreigabe.
- Einordnung: Reiner USB-Tastaturbetrieb soll möglichst mit der erlaubten
  100-mA-Defaultversorgung ohne Zusatzquelle anlaufen und arbeiten. USB-
  konformer Start, Enumeration und Suspend bleiben verbindlich; USB-Power-only
  soll mit üblichen Ladegeräten/Powerbanks funktionieren. 500-mA-Berechtigung
  und PSD-Anwendbarkeit bleiben port-/gerätebezogene Prüfungen.
- Nachweis: `REQUIREMENTS.md`, `M05-REGELZELLE-ENTWURF-R6.md`.

## D-R6-011 – TPS62933 als M05-Arbeitskandidat verworfen

- Datum/Stand: 2026-12-12, M05 Stufe 6b
- Betroffene Module: M05
- Status: **Vorgeschlagen/Arbeitsentscheidung**, keine endgültige Reglerwahl.
- Begründung: Der erforderliche Modelllauf des TPS62933 ist an eine
  proprietäre PSpice-Umgebung gebunden. Die Nutzerentscheidung verwirft den
  bisherigen Arbeitskandidaten deshalb für den weiteren Untersuchungsweg.
- Nachweis: `M05-REGELZELLE-STUFE6A-STATUS-R6.md`,
  `M05-REGELZELLE-STUFE6B-STATUS-R6.md`.
- Einwände: Elektrische Untauglichkeit ist nicht festgestellt; ein Ersatz-
  regler mit tatsächlich ngspice-kompatiblem Herstellerartefakt bleibt offen.

## D-R6-013 – MAX77787 als M05-AP3-Arbeitsbasis

- Datum/Stand: 2026-12-13, M05 AP3
- Betroffene Module: M05, M07, M14
- Status: **Vorläufige Arbeitsentscheidung**, keine Bauteil-, Chemie-,
  Sicherheits- oder Fertigungsfreigabe.
- Zielsetzung: Den gemeinsamen USB-C-/1S-PowerPath mit integriertem
  Supplement Mode auf einer Controller-Variante weiter untersuchen, ohne die
  USB- und Akku-Sicherheitsanforderungen zu reduzieren.
- Entscheidung und Begründung: `MAX77787HEWX+` wird gegenüber dem bisherigen
  MAX77757-Arbeitsstand als weitere Entwicklungsbasis verwendet, weil CC,
  BC1.2, AICL, `INLIM`, `STBY`, `CHGENB`, THM, PowerPath und
  True-Disconnect in einem Controller zusammenliegen. Die H-Variante ist
  ausschließlich für LiFePO₄/3,60 V vorgesehen. `CHGENB` wird wegen des
  internen Pulldowns mit hardwareseitigem Default HIGH (Laden aus) geplant.
- Nachweise: `M05-USB-INTEGRATIONSVERGLEICH-R6.md`,
  `M05-MAX77787-AP3-LADESICHERHEIT-R6.md`,
  `M05-AKKU-POWERPATH-ENTWURF-R6.md`, MAX77787-Datenblatt und EVK-Unterlage.
- Einwände/Abweichungen: WLP-Fan-out, Bestückbarkeit, VSET-/IFAST-/INLIM-
  Toleranzen, Pack-/PCM-/Kabelgrenzen, NTC-/CHGENB-Fenster/Latch,
  Verpolungs-/Fehlsteckschutz, STBY/Recovery, DP/DN, USB-Default und reale
  Supplement-Übergänge sind offen. MAX77757 bleibt technische Referenz;
  Li-Ion benötigt weiterhin einen 4,20-V-Controller.
- Erneute Betrachtung: nach EVK-/Referenztest, Pack-/NTC-/Ladesperr-
  qualifikation und gemeinsamer Architekturentscheidung.

## D-R6-014 – M06 maximale Audio-Lautstärke

- Datum: 2026-12-14; Status: **Bestätigt** (80 dB Obergrenze).
- Motivation: Nutzer befindet sich typischerweise maximal eine Armlänge von der Tastatur entfernt; unnötige Lautstärke und Leistungsaufnahme vermeiden.
- Verständliche Sprache in etwa 1 m bleibt bestehendes Ziel. 1 W Ausgangsleistung ist nicht erforderlich festgelegt; Lautsprecher und Verstärkerbetrieb auf Verständlichkeit und niedrigen Verbrauch optimieren.
- Referenzabstand (50 cm vorgeschlagen), Frequenzbewertung, zeitliche Bewertung, Gehäuse und maximaler Versorgungsstrom offen. Unabhängige M07-Ausfallwarnung bleibt unverändert.

## D-R6-015 – WLAN-Sendeleistungsobergrenze

- Datum: 2026-12-14; Status: **Bestätigt** (maximal 15 dBm konfigurierte HF-Sendeleistung).
- Motivation: Strombedarf begrenzen, ohne die Reichweite durch eine 10-dBm-Obergrenze unnötig einzuschränken.
- Niedrigere Sendeleistung bleibt zulässig. Reichweite, elektrische Spitzenströme und Wirksamkeit der Begrenzung in allen WLAN-Betriebszuständen sind zu prüfen. CPU-Takt und neues Systemstrombudget bleiben offen.

## D-R6-016 – M01 separate innenliegende Folienantenne

- Datum: 2026-12-14; Status: **Bestätigt als Planungsbasis**.
- ESP32-S3-WROOM-1U-N16R8 mit separater 2,4-GHz-Folienantenne für WLAN/BLE bevorzugt; WROOM-1 bleibt Rückfalloption.
- Motivation: flexible Antennenposition unabhängig vom Controller, geringere Abschirmung und gute Reichweite bei begrenzter Sendeleistung (15 dBm nach D-R6-015).
- Konkrete Antenne, Kabel/Stecker, Modul-MPN/Bestückbarkeit, Kosten, Montage, Antennengewinn, Zulassung/EIRP und RF-Messung offen. Keine zugesicherte Stromeinsparung oder Layoutfreigabe.

## D-R6-017 – M05 Service-Akku statt Schnellwechselakku

- Datum: 2026-12-14; Status: **Bestätigt**. Präzisiert D-R6-012 hinsichtlich Austausch und Pack-Schnittstelle.
- Geschützter konfektionierter 1S-Pack intern, gesteckt, lösbar gehalten, hinter verschraubtem Gehäuse; kein Schnellwechsel und keine Verklebung. Definierter Ersatztyp und proprietärer codierter Stecker zulässig. Herstellerunabhängigkeit kein Muss.
- Motivation: selten benötigten Wechselkomfort zugunsten einfacherer Mechanik, Modulwahl und Schutzarchitektur aufgeben, Reparierbarkeit erhalten.
- Wechsel ausgeschaltet und USB getrennt; sichtbarer Hinweis im Akkubereich und Anleitung. Integrierter NTC als Option. Polaritätstester nicht mehr aktives Entwicklungsziel.
- B3-Vereinfachung erst nach Nachweis der mechanischen/elektrischen Schnittstelle, vorhersehbarer Fehler, Pack-/NTC-Sicherheit und der USB-zwingenden Recovery. Die frühere Forderung nach Akku-Isolation allein für Recovery ist durch D-R6-018 überholt. Keine pauschale Streichung von Schutzfunktionen. Supplement, Chemiepräferenz und 2-A-Zentralziel unverändert.

## D-R6-018 – USB-abhängiger, akkuunabhängiger Recovery-Modus

- Datum: 2026-12-14; Status: **Bestätigt**. Präzisiert die Recovery-Anforderung und D-R6-017.
- Motivation: stabile Versorgung für Firmware-Wiederherstellung durch zwingend angeschlossenes USB; elektrische Trennung des Akkus ist kein Selbstzweck.
- Recovery muss mit fehlendem, entladenem oder durch PCM abgeschaltetem Akku funktionieren. Ein angeschlossener Pack darf unter den regulären Sicherheits- und Stromgrenzen laden oder supplementieren. Ohne gültige USB-Versorgung kein Recovery-Start bzw. Weiterbetrieb. Hardwareseitige Freigabe und unabhängiger Bootpfad bleiben erforderlich; BLE/WLAN aus.
- Eine bidirektionale Akku-Trennstufe ist nicht allein für Recovery erforderlich. Andere Sicherheitsfunktionen bleiben nachzuweisen. USB-Default, Lastabwurf, Reset, Versorgungstransienten und Wiederherstellung nach USB-Verlust prüfen. Keine Bauteilfreigabe oder Änderung des 2-A-Zentralziels.

## D-R6-019 – Drei microSD-Steckplätze und verteilte Kondensatorpufferung

- Datum: 2026-12-14; Status: **Bestätigt als Planungsbasis**. Drei statt zwei unabhängig nutzbare microSD-Steckplätze in passiver Pyramide; Motivation klingonische Dreizahl. Gemeinsamer SPI mit CS3, neun logische Docknetze; bei bisherigem Rotationskonzept 36 Außenpositionen. Mechanik, freier GPIO, Signalqualität und Kontaktbelastbarkeit offen. Keine RAID-Erweiterung beschlossen.
- Kondensatorpuffer in der Tastatur für mehrere Verbraucher vorsehen, bevorzugt mehrere räumlich verteilte kleinere Bauteile. Lokale Abblockung und gemeinsame Energiereserve unterscheiden. Dimensionierung erst nach Lastprofilen, zulässigem Spannungsabfall, ESR, Regler-/Inrush-/Entladeprüfung. Kein Ersatz für Dauerleistung, M07 oder Dock-Abschaltung.
- Vorläufig 200 mA zusätzliche SD-Spitzenreserve (600 mA für drei Karten), keine garantierte Kartengrenze. 2-A-Zentralziel bleibt; kein Einfluss auf Akku-only, da Pyramide dort aus bleibt. Keine Layout- oder Bauteilfreigabe.

## D-R6-020 – Hardwaregesteuerte Entladung bei OFF

- Datum: 2026-12-14; Status: **Bestätigt**. Restenergie der Puffer bei bewusstem Ausschalten über Widerstände in Wärme umwandeln, keine Abschalteffekte. Motivation: Servicezugang ohne verbleibende relevante Pufferladung, definierte Controllerabschaltung statt unkontrolliertem Betrieb bei absinkender Spannung.
- Entladung unabhängig von Anwendungsfirmware; Quellen vom zu entladenden Netz trennen, Reset und Entladung sicher sequenzieren. Restspannung/Entladezeit, alle Pufferdomänen, Impulsbelastbarkeit und Rückspeisung qualifizieren. M07-Ausfallwarnung bei unbeabsichtigtem Quellenverlust bleibt; Entladung der separaten Reserve bei bewusstem OFF/Service prüfen.
- OFF ersetzt nicht das Abziehen von USB und Akku vor Hardwarearbeiten. Geordnete Schreibbeendigung mit zeitlich begrenztem Abschaltkonzept prüfen; kein garantierter Datenerhalt bei abruptem Abschalten behauptet. Keine Bauteilfreigabe.

## D-R6-021 – WLAN auch im Akkubetrieb

- Datum: 2026-12-14; Status: **Bestätigt**. WLAN/Web neben BLE auch ohne USB verfügbar, über vorhandene Bedienelemente steuerbar; bisheriges WLAN-Verbot im Akkubetrieb aufgehoben. Motivation: wiederaufladbarer Pack, Wahl zwischen Funktionalität und Laufzeit.
- 15 dBm Obergrenze bleibt; NFC ist nach D-R6-022 am Akku zugelassen, Pyramidenbetrieb dort Untersuchungsziel. Recovery bleibt USB-abhängig und ohne Funk. Akkupfad, Funk-Koexistenz, Lastspitzen, Laufzeit und geordnetes Lastmanagement neu qualifizieren. Keine neue Stromgrenze, kein konkreter Pack oder CPU-Takt festgelegt.

## D-R6-022 – NFC und angestrebter Pyramidenbetrieb auch am Akku

- Datum: 2026-12-14; NFC im Akkubetrieb zugelassen; Pyramidenbetrieb am Akku als Untersuchungsziel (Nutzer: eventuell), keine endgültige Freigabe. Bisherige pauschale USB-Bindung dieser Funktionen entsprechend überholt.
- Recovery weiterhin zwingend USB, auch als bewusste physische Bedienhandlung bei sonst kabelloser Verwendung; D-R6-018 unverändert.
- Gesamtlast, Pack-/PowerPath-Grenzen, Energiereserve für Schreibabschluss, Lastabwurf und Laufzeit neu bewerten. Rein USB-gespeiste Zusatzversorgung nicht mehr als alleinige Lösung für NFC geeignet; Pyramide ebenfalls bei entsprechender Freigabe. 2-A-Zentralziel unverändert; keine Architekturfreigabe.

## D-R6-023 – Wählbare Ladepriorität als bedingtes Auswahlkriterium

- Datum: 2026-12-14; Status: **Bestätigt als bedingtes Auswahlkriterium**, nicht als Architekturentscheidung. Falls zwei unabhängige Akkupfade gewählt werden, soll der Nutzer die Ladepriorität von Haupt- und Zusatzakku softwareseitig bestimmen können. Entladepriorität der Tastatur bleibt davon getrennt.
- Motivation: gezielte Vorbereitung auf Zusatzfunktionen bei ungleich geladenen Packs. Externe Ladefreigabe als einfache Möglichkeit, programmierbarer Ladestrom optional; gemeinsame USB-Stromgrenze und alle Lade-/Packschutzfunktionen hardwareseitig sicherstellen. Keine Unterbrechung der Systemversorgung durch Ladefreigabe.
- Ein-/Zwei-Akku-Architektur, Kapazitäten, Reserveumschaltung, UI-Details und Modulwahl bleiben offen; OPEN_ISSUES 63. REQUIREMENTS unverändert, keine Freigabe.

## D-R6-024 – Gemeinsame Komponentenverwaltung über Web und USB-Laufwerk

- Datum: 2026-12-14; Status: **Bestätigt**. Optionale Verbraucher unabhängig softwareseitig deaktivierbar, insbesondere Audio und NFC. Sowohl Webinterface als auch USB-Laufwerk-Interface nutzen dieselbe zentrale Firmware-Konfiguration und Komponentensteuerung; bedingte Ladepriorität D-R6-023 ebenfalls über beide Zugänge.
- Motivation: Nutzerautonomie, Energieeinsparung und Konfiguration auch ohne WLAN. Physische Bedienelemente bleiben; Sicherheitsfunktionen und Dock-Freigabe unverändert. NFC/Pyramiden-Abhängigkeit, sichere SD-Schreibbeendigung, Konfliktregeln, Dateiformat und Übernahmezeitpunkt qualifizieren. Keine konkreten UI-Modi oder Implementierung freigegeben.

## D-R6-025 – NFC-Nahbereich statt maximaler Reichweite

- Datum: 2026-12-14; Status: **Bestätigt**. Zuverlässiges Lesen/Schreiben/Verifizieren aufgelegter Datensteine und Pyramiden ist Reichweitenziel; keine zusätzliche Fernreichweite gefordert. Motivation: definierte Geometrie, geringerer Energiebedarf. Allgemeine NFC-Funktion Type 2/4 bleibt.
- Softwareseitige HF-Leistungsregelung bevorzugtes Auswahlkriterium, nicht zwingend; feste niedrige Leistung mit ausreichender Reserve zulässig. Keine feste Millimeter- oder Stromgrenze, kein Modul ausgewählt. Reale Abstände, Tagvarianten, Metall/SD-Karten/Gewichte, vier Orientierungen, Feldabschaltung und Lastprofil qualifizieren.

## D-R6-026 – M05-Fertigmodul als abgegrenzte Machbarkeitsrichtung

- Datum: 2026-12-15; Status: **Bestätigt als Untersuchungsrichtung**, keine Bauteil- oder Architekturfreigabe.
- Ein geschützter 1S-Pack, ein gemeinsamer PowerPath und getrennt steuerbare Verbraucherpfade bleiben die Planungsrichtung. Die Zwei-Akku-Variante ist zurückgestellt; D-R6-023 bleibt nur ein bedingtes Auswahlkriterium. Regleranzahl, Spannungen und Chemie bleiben offen; LiFePO₄ ist bevorzugt, Li-Ion zulässig.
- Charger 6 Click mit BQ25601 ist der wirtschaftliche Li-Ion-Arbeitskandidat für einen begrenzten Machbarkeitstest. Charger 30 Click mit MP2731 bleibt ausschließlich Rückfall-/Vergleichskandidat. Die Kandidaten liefern keinen Nachweis für USB-C-Konformität, Packschutz, 3,3 V/2 A, Recovery oder Fertigungsintegration.
- Die Bewertung erfolgt in `M05-FERTIGMODUL-MACHBARKEIT-R6.md`; OPEN_ISSUES 67 führt die offenen Nachweise. Keine parallele Charger-30-Entwicklung, keine Bestellung und keine Schaltplanänderung.
