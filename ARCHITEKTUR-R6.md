# quja' · Architektur R6 – modularer Arbeitsstand

Stand: 11.12.2026. Dieses Dokument übernimmt die konzeptionellen
Entscheidungen der Änderungsbeschreibung. Es ist kein Schaltplan, kein
Pinplan und keine Fertigungsfreigabe. A1 und PCB-Toolchain bleiben unverändert.

## Modulstatus und Modulstruktur

Die Statusbegriffe werden einheitlich verwendet: **Grundkonzept offen**,
**Grundkonzept festgelegt**, **Komponenten ausgewählt bzw. bevorzugte
Kandidaten vorhanden**, **Technisch ausgearbeitet** und **Praktisch
validiert**. Ein offener Schaltplan, eine offene Bestückungsfrage oder ein
ausstehender Test setzt ein festgelegtes Grundkonzept nicht automatisch
zurück.

| Modul | Status | Inhalt |
|---|---|---|
| M01 Hauptcontroller | ausgewählt | ESP32-S3-WROOM-1U-N16R8 bevorzugt; WROOM-1 als Rückfall; Carrier-/GPIO-/Antennendetails offen |
| M02 A1-Matrix | Grundkonzept festgelegt | drei passive A1-Platinen, Matrix 5×14, vorhandene Dioden; A1 unverändert |
| M03 Scan-MCU | bevorzugter Kandidat vorhanden | separater Scan-MCU; STM32G030K8T6 (C431631) bevorzugt, noch nicht endgültig qualifiziert |
| M04 Anzeigen | verbindlich festgelegt | sieben logische Kanäle; SN74LVC595A + OE-PWM bevorzugt, ein Ausgang frei; technische Qualifikation offen |
| M05 Energieversorgung | Grundkonzept festgelegt | gemeinsamer USB-C-Anschluss plus austauschbarer geschützter 1S-Pack; PowerPath-/Ladetopologie und Lastbudget offen |
| M06 Audio | Grundkonzept festgelegt | MAX98357AETE+T, 3,3 V, I²S ohne MCLK, Mono, 80-dB-Obergrenze und austauschbarer 8-Ω-Lautsprecher als bevorzugter Arbeitsstand |
| M07 Ausfallwarnung | Grundkonzept festgelegt | unabhängiges Warnsystem mit kleiner Kondensatorreserve; Umsetzung offen |
| M08 NFC | Grundkonzept festgelegt | Type 2/4, NDEF, UID/CC/APDU/Auth soweit Tag unterstützt; Modulqualifikation offen, RP2040-Testprojekt kompiliert |
| M09 Speicher | Grundkonzept festgelegt | drei direkt am ESP32-S3 betriebene microSD, gemeinsamer SPI mit drei CS |
| M10 Dock | Grundkonzept festgelegt | neun logische Netze einschließlich gemeinsamer LED-Steuerleitung; technische Qualifikation offen |
| M11 Pyramide | Grundkonzept festgelegt | passives, verschraubtes Hauben-/Sockelkonzept mit drei Karten; technische Qualifikation offen |
| M12 Bedienelemente | konzeptionell abgeschlossen | G-Switch SK-23D07/SK12D07 und Omron B3F-4055 bevorzugt; TE MHS22304/MHS12204 als Rückfall; Auswahl/Beschaltung/Qualifikation offen |
| M13 Erweiterung | Grundkonzept offen | optionaler interner Steckverbinder nur bei freien Ressourcen |
| M14 Carrier/Backplane | Grundkonzept offen | erst nach M01/M03/M04/M05/M08 und Ressourcenprüfung |

Konzeptionelle Arbeitsreihenfolge: **M12 → M05/M07 → M13 → M14**.
M03-Detailausarbeitung, M04-Qualifikation und M08-Hardwaretests bleiben
separate offene Arbeitspakete.

## Abgrenzung zur bisherigen R6-Arbeitsarchitektur

Die direkte ESP32-Matrix mit 74HC154 ist nicht mehr die verbindliche
Arbeitsarchitektur. Der separate Scan-MCU ist festgelegt. Ebenso ist die
Die frühere Vier-Karten- und Zwei-Karten-Fassung ist überholt; aktuell sind
drei unabhängig nutzbare microSD-Steckplätze in der passiven Pyramide vorgesehen.

Die frühere RGB-Pyramidenbeleuchtung und überholte Registervarianten sind
überholt. Der verbindliche M04-Stand führt sieben logische Kanäle: drei
rote Statuskanäle für USB/BLE/WLAN, zwei choH-Kanäle für Amber/Blau, einen
Num-Amber-Kanal und eine gemeinsame Pyramidenleitung. Die verbindliche
Kanalzahl beträgt sieben; ein Ausgang des 8-bit-Registers
bleibt frei.
Bevorzugt ist eine kostengünstige SN74LVC595A-Lösung mit Vorwiderständen und
OE-PWM. TLC59282 bleibt Alternative. Gemeinsame Helligkeitsregelung,
niedrige Standardhelligkeit, die Qualifikation blauer/weißer LEDs bei 3,3 V
und niedrigen Strömen sowie die hardwareseitige Sperre der Pyramidenleitung
bleiben erhalten. Optimierungen können in Revision 2 erfolgen.

## M01 und Scan-MCU

M01 ist als ESP32-S3-WROOM-1U-N16R8 mit innenliegender 2,4-GHz-Folienantenne
bevorzugt, extern bestückt und bevorzugt direkt auf M14. Das WROOM-1 mit
Leiterbahnantenne bleibt Rückfalloption; ein kompatibles N16R8-Entwicklungsboard ist
ausschließlich für Prototyping/Firmware vorgesehen. Der vorläufige
Kalkulationswert beträgt 6 EUR inklusive USt. je Modul, exklusive Versand und
Bestückung. M05 liefert die zentrale 3,3-V-Versorgung; ein separater M01-Regler
ist nicht vorgesehen, solange kein technischer Bedarf nachgewiesen wird.
Carrier, Pinbelegung, Grundbeschaltung und Antennenposition sind offen.

Der bevorzugte Scan-MCU ist STM32G030K8T6 (LCSC C431631, LQFP32), direkt auf
M14 bestückt; CH32V203C8T6 bleibt Alternative. Er erhält die 5+14
Matrixleitungen sowie I²C und IRQ zum M01, SWD-Serviceanschlüsse sind
vorzusehen. Pinbelegung, Wake-up, Schlafstrom, kurze Tastendrücke, Event-FIFO,
Update und Recovery bleiben offen. Der Scan-MCU führt keine Layout-, Makro-,
Profil- oder Übersetzungslogik aus.

## Energie und Hauptschalter

Die bestätigte M05-Planungsbasis ist ein gemeinsamer USB-C-Daten-/Energie-
anschluss plus ein austauschbarer, konfektionierter und geschützter 1S-Pack.
USB wird vor dem Akku priorisiert; ein integrierter PowerPath soll bei
zulässiger USB-Leistung echten Supplement Mode ermöglichen. Der separate
USB-Stromeingang und die frühere Dreiquellen-Architektur sind überholt; ihre
Berichte und Simulationen bleiben historische Referenzen.

LiFePO₄ ist die bevorzugte Planungschemie, Li-Ion bleibt Rückfalloption. Ein
akkuspezifischer 3D-gedruckter Träger mit externem NTC-Sitz ist vorgesehen,
aber nicht mechanisch ausgearbeitet. Pack, PCM, Kabel, Steckverbinder,
Fehlsteckschutz, Hardware-Ladesperre und der 3,3-V-Buck-Boost bleiben offen.
Das Lastbudget wird für Akku-only und Supplement getrennt von USB-Eingang,
SYS, 3,3-V-Last und Batteriestrom geführt. M07 verwendet vorläufig einen
entkoppelten 3-V-Piezo und etwa 6,8 mF Puffer; Details bleiben zu qualifizieren.

Der dreistufige Hauptschalter führt nicht den Laststrom. ON gibt den normalen
Pfad frei, OFF schaltet hardwareseitig ab, RECOVERY setzt als bewusste
Bedienhandlung eine gültige USB-Versorgung voraus und funktioniert auch ohne
funktionsfähigen Akku; ein angeschlossener Akku darf innerhalb der Grenzen
laden oder supplementieren. USB-Verlust beendet RECOVERY; Bluetooth und WLAN
bleiben dabei deaktiviert und der Start muss unabhängig von der
Anwendungsfirmware möglich sein. Eine vollständige Akku-Isolation allein für
RECOVERY ist nicht erforderlich. DPDT ist bevorzugt, geeignete DP3T-Schalter
mit unbeschaltetem Mittelkontakt sind zulässig. Kondensatorentladung, Reset
und Ausfallwarnung beim bewussten OFF bleiben zu entwerfen und zu testen.

## M12 Bedienelemente

Hauptschalter und WLAN-Schalter werden seitlich, der nicht rastende
Bluetooth-Taster oben montiert. Alle drei Elemente sind separat, kabelgebunden,
lösbar und einzeln austauschbar; eigene Druckhalter und dekorative Kappen sind
vorgesehen. WLAN bleibt im reinen Batteriebetrieb verfügbar, innerhalb des
qualifizierten Leistungsbudgets und mit maximal 15 dBm konfigurierter
HF-Sendeleistung. Der
Bluetooth-Taster wird nach exklusiven Zeitfenstern ausgewertet: kurz schaltet,
3 s startet Pairing, 10 s löscht Kopplungen. Die rote Bluetooth-LED ist aus bei
Deaktivierung, blinkt langsam bei aktivem/nicht verbundenem Bluetooth, schnell
im Pairing und leuchtet dauerhaft bei Verbindung. Bevorzugt sind G-Switch
SK-23D07-Familie (Hauptschalter, C2848891 als Referenz), SK12D07-Familie
(WLAN) und Omron B3F-4055 (C84931); TE MHS22304/MHS12204 bleiben Rückfall.
JST-PH ist das bevorzugte Stecksystem. Der Verwechslungsschutz umfasst auch
den M06-Lautsprecher.

## M06 Audio

Das Grundkonzept ist festgelegt, aber noch nicht praktisch validiert. Bevorzugt
ist `MAX98357AETE+T` (LCSC C910544) an 3,3 V mit I²S `BCLK/LRCLK/DIN`, ohne
MCLK, mono, und Abschaltung über `SD_MODE`. Ziel ist ein austauschbarer,
bevorzugt gekapselter 8-Ω-Lautsprecher mit etwa 1 W, separater verschraubter
Halterung und zweipoligem JST-PH-Steckverbinder. Die Ausgabe muss Sprache in
etwa 1 m verständlich machen; Musik ist kein Ziel. Signaltöne und
Sprachmeldungen bleiben getrennt konfigurierbar, Sprachpakete und eigene
Aufnahmen austauschbar.

MP3 im internen Flash wird zunächst mit Mono, 24 kHz und 32–64 kbit/s geprüft.
Audio bleibt auch im Batteriebetrieb verfügbar. Vorläufiger Kostenplanwert:
4 EUR; dies ist kein bestätigter Einkaufspreis. Die austauschbare
Lautsprechervariante kann laut Recherche teurer ausfallen. Konkrete
Lautsprecherwahl, Stecker-/Halterdetails, Beschaltung, Bestückbarkeit und
Praxistests bleiben offen.

## Dock und Pyramide

Die Pyramide wird nur durch Eigengewicht gehalten: ohne Magnete und ohne
mechanische Dockverriegelung. Vier um 90° gedrehte Aufsetzorientierungen sind
elektrisch identisch. Das Dock führt neun logische Netze: GND, 3,3 V, CLK,
MOSI, MISO, CS1, CS2, CS3 und eine gemeinsame Pyramiden-LED-Steuerung.
Bevorzugt sind neun isolierte Kontaktkörper mit rotationssymmetrischen Außenflächen und
neun leichte Phosphorbronze-Federstreifen; die angegebenen Federgeometrien
sind nur Rechenwerte.

M09 enthält drei unabhängig nutzbare, horizontal liegende microSD-Sockel
direkt am ESP32-S3. Es gibt keinen Pyramiden-MCU, keinen zusätzlichen
SD-Controller, USB-Kartenleser, USB-Stick oder eMMC. JBOD/RAID1 bleiben
optionale spätere Modi; unbekannte Karten werden nicht automatisch formatiert
oder destruktiv initialisiert. Eine passive NFC-Konfiguration kann die
Pyramiden- und Kartenidentität sowie den Speichermodus transportieren.

M11 hat einen horizontalen Sockel mit vier optionalen Seiten-LEDs, zwei
Kontakten für eine Spitzen-LED und passivem NFC-Tag. Die obere Haube ist
verschraubt, enthält Geheimfach und vier Gewichtskammern. Senkrechte
SD-Tochterplatinen sowie eine zwingende UND-Verriegelung sind nicht mehr
Bestandteil der Vorzugsarchitektur.

## Kostenstatus

Das 75-EUR-Ziel umfasst Kaufteile, Platinen, Bestückung, Kaufmechanik,
Versand und Steuern. Der vollständige Akkupackpreis wird in den tatsächlichen
Gesamtkosten geführt; 50 % werden mit Sternchen auf das 75-EUR-Ziel
angerechnet. Powerbank, herausnehmbare Pyramide, eigener Druck, Arbeitszeit
und Entwicklung sind ausgeschlossen. Die alte R6-BOM wird
nicht ungeprüft fortgeschrieben; die neue Modulwahl muss Kosten, GPIO, Energie
und Platz gemeinsam aktualisieren.

## Auswirkungen dieser Aktualisierung

- GPIO: M03 benötigt weiterhin 19 Matrixleitungen plus I²C/IRQ/SWD; M09
  benötigt sechs SPI-Signale: CLK, MOSI, MISO, CS1, CS2 und CS3; M10 ergänzt neun
  Docknetze einschließlich der gemeinsamen LED-Leitung. Konkrete ESP32-GPIOs bleiben
  wegen Strapping, USB, Flash/PSRAM und RF offen.
- Leistung: Drei SD-Karten bilden die relevante Lastspitze; die gemeinsame
  Pyramidenbeleuchtung wird als ein Lastkanal budgetiert, nicht als RGB-
  Mehrkanalbeleuchtung. Federkontakt- und Freigabelogik sind noch nicht
  vermessen.
- Platz: Drei liegende Sockel, neun Kontaktkörper und die Hauben-/Spitzen-
  Schnittstelle benötigen einen mechanischen Prototyp; zusätzliche
  Tochterplatinen entfallen aus der Vorzugsarchitektur.
- Kosten: Belastbar dokumentiert sind vorläufig 6 EUR für M01, 2 EUR für M03
  und 0,50 EUR für den Anwesenheitsschalter. Pyramide und Karten bleiben
  außerhalb des 75-EUR-Ziels; für Dockschutz, M04/M05/M08/M14 ist noch keine
  belastbare Summe vorhanden.
## Ergänzende bestätigte M05/M07-Funktionsanforderungen

Der folgende aktuelle Planungszusatz ersetzt die unmittelbar anschließenden
historischen Dreiquellen-/AA-Arbeitswerte: M05 untersucht einen gemeinsamen
USB-C-Daten-/Energieanschluss plus einen austauschbaren geschützten 1S-Pack.
LiFePO₄ ist bevorzugt, Li-Ion bleibt Rückfalloption. USB wird vor dem Akku
priorisiert; ein integrierter PowerPath soll echten Supplement Mode liefern.
Akku-only umfasst BLE, WLAN/Web, Matrix, Status, Audio und NFC; Pyramidenbetrieb
bleibt ein Untersuchungsziel. USB-Eingangsleistung, SYS, 3,3-V-Last und Batteriestrom werden
getrennt bewertet. 3,3 V/2 A plus Transientenreserve, NTC-/Ladesperre,
Fehlsteckschutz und Recovery-Anforderungen bleiben erhalten. Das 2-A-JST-PH-
Konzept ist nur ein zu prüfender Nachweis, keine Freigabe.

Die folgenden beiden Absätze dokumentieren ausschließlich den historischen
Dreiquellen-/AA-Stand und gelten nicht als aktuelle M05-Planungsbasis:

Die priorisierte Addition aller drei Quellen ist verbindlich; eine reine Quellenumschaltung erfüllt sie nicht. Die Priorität lautet USB-Daten vor USB-Strom vor Batterie, möglichst konfigurierbar und mit abschaltbarer Batterieunterstützung. Beide USB-Eingänge werden hardwareseitig für 5 V/3 A dimensioniert, die tatsächliche Entnahme bleibt durch USB-Freigabe und ILIM begrenzt. Für die zentrale Versorgung gelten 3,3 V/2 A Dauerstrom plus Transientenreserve. Spannungs- und Strommessung aller drei Quellen, adaptive Batteriereduzierung und hardwareverriegelte Sicherheitsabschaltung bleiben zu qualifizieren.

Es sind zwei bedrahtete 10-kΩ-NTCs (optional vier) mit hardwareseitiger Abschaltung und Sensordefekterkennung vorgesehen. Sechs AA-Zellen in Reihe sind die vorläufige elektrische Planungsbasis; Einzelzellüberwachung aller sechs Zellen ist bevorzugt, aber noch nicht als Schaltung festgelegt. Eine manuelle Chemiewahl bleibt ausgeschlossen. Mechanische Anordnung, Halteraufteilung und Position bleiben offen. Bluetooth bleibt im Batteriebetrieb verfügbar; die damalige Akku-only-Einschränkung und die damalige Recovery-Isolation sind historische Aussagen.
