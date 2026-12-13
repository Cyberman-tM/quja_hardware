# M05 – Akku-/PowerPath-Machbarkeit R6

Stand: 13.12.2026  
Status: Untersuchungsbericht, keine Bauteil-, Akku-, Architektur- oder Fertigungsfreigabe.

## 1. Ergebnis in Kürze

Die Untersuchung bestätigt die technische Richtung „ein USB-C-Anschluss plus
1S-Akkupack und integrierter PowerPath“ als grundsätzlich machbar. Beide
Kandidaten implementieren einen autonomen USB-C-Lader mit integriertem
Systempfad, Akku-Trennschalter und Supplement Mode: Der Adapter versorgt das
System vorrangig, nicht benötigte Leistung lädt den Akku, und der Akku darf bei
Überlast des Adapters zusätzlich zum System beitragen.

Die H-Varianten mit 3,60 V sind jedoch ausdrücklich LiFePO₄-Varianten. Für das
referenzierte Keeppower-1S-Li-Ion-Pack wäre eine 4,20-V-J- oder H-Variante
erforderlich; diese ist nicht Bestandteil der beauftragten Primärkandidaten.
Damit gibt es aktuell keine gemeinsame Controller-/Akkuentscheidung für beide
Referenzpacks.

Vorläufige Empfehlung: zuerst den LiFePO₄-Pfad mit `MAX77757HEFG360+` auf
einem Hersteller-EV-Kit beziehungsweise einer nachgebauten Referenzschaltung
prüfen. Er ist gegenüber dem WLCSP des MAX77787 fertigungstechnisch günstiger
zu bewerten und bei LCSC als `C25108177` auffindbar. Die Entscheidung bleibt
offen, bis NTC-Fehlerfälle, USB-Datenkopplung, Suspend/Pre-Enumeration,
Supplement-Übergänge und Packstrom nachgewiesen sind. `MAX77787HEWX+` bleibt
als kompakte, aber WLCSP-kritische Vergleichsvariante erhalten.

## 2. Herstellerbefunde

Quellen sind Herstellerdatenblätter und Hersteller-EV-Kit-Unterlagen. Werte
aus Datenblättern sind keine Messnachweise für M14.

| Merkmal | MAX77787HEWX+ | MAX77757HEFG360+ |
|---|---|---|
| Hersteller-Variante | H, HOT/COLD-STOP | H, HOT/COLD-STOP |
| Akkuchemie / Terminierung | LiFePO₄, 3,60 V | LiFePO₄, 3,60 V |
| Gehäuse | 36-Ball WLCSP | 24-pin FC2QFN, 3 × 3 mm, 0,4-mm-Pitch |
| CHGIN | 4,5–13,7 V Betrieb, bis 3 A; 16 V Schutzangabe | 4,5–13,7 V Betrieb, bis 3 A; 16 V Schutzangabe |
| Fast-Charge | bis 3,15 A, Widerstandskonfiguration | bis 3,15 A, Widerstandskonfiguration |
| PowerPath | integrierter Smart Power Selector, Akku-Trennpfad, Supplement Mode | ebenso |
| USB-Erkennung | USB-C-CC, BC1.2, automatische Eingangsbegrenzung | ebenso |
| Akku-only / ohne Akku | Akku-only vorgesehen; Adapterbetrieb ohne Akku laut Smart-Power-Selector beschrieben | Adapter kann System ohne Akku versorgen; Akku-only ist im Systempfad vorgesehen |
| Ladesperre | `CHGENB` aktiv Low; interner Pulldown hält den Pin bei offenem/hochohmigem MCU-Ausgang auf Ladefreigabe; externe Sperrlogik erforderlich | `THM` unter `VCHGR_EN` sperrt Laden; externe Open-Drain-/Fehlerlogik erforderlich |
| Suspend | `STBY` High schaltet DCDC ab; MCU muss USB-Suspend auswerten | entsprechende STBY-/Systemlogik gemäß Datenblatt prüfen |
| Reverse-Boost/OTG | `ENBST` muss hardwareseitig sicher Low bleiben; BYP/CHGIN-Pfad sonst möglich | `ENBST` muss hardwareseitig sicher Low bleiben; Reverse Boost bis 5,1 V/1,5 A |
| Sicherheitstimer | Datenblatt nennt Timer; konkrete Zeit-/Zustandswerte sind gegen die H-Variante zu verifizieren | 6 h Charge Safety Timer; Timer fault schaltet Laden ab, Wiedereintritt durch Entfernen/erneutes Anlegen des Eingangs |

Die Herstellerseiten bestätigen die exakten H-Artikelnummern und die
Gehäuse-/Chemiezuordnung: [MAX77787 Produktseite](https://www.analog.com/en/products/max77787.html),
[MAX77787 Datenblatt Rev. 1](https://www.analog.com/media/en/technical-documentation/data-sheets/max77787.pdf),
[MAX77757 Produktseite](https://www.analog.com/en/products/MAX77757.html) und
[MAX77757 Datenblatt Rev. 2](https://www.analog.com/media/en/technical-documentation/data-sheets/max77757.pdf).

Das Datenblatt beschreibt beim MAX77757 ausdrücklich, dass der Systemverbrauch
Vorrang vor dem Ladestrom hat und der Akku im Supplement Mode zusätzliche
Systemleistung liefert. Das ist eine integrierte Leistungsaddition innerhalb
des PowerPath-ICs, aber kein Nachweis für die geforderte M14-Gesamtleistung.

## 3. Vereinfachte Funktionsarchitektur

```text
USB-C VBUS ── ESD/TVS + Sicherung ── CHGIN  MAX7775x
USB-C CC1/CC2 ───────────────────────┘       │
USB-C D+/D− ── Datenpfad/ggf. Schalter ──────┤ USB-Erkennung/BC1.2
externer 10-kΩ-NTC im Akkuträger ── THM ─────┤ Temperatur-/Ladefreigabe
Hardware-Fehler-Latch ── CHGENB bzw. THM ────┤ sichere Ladesperre
1S-Pack + PCM ───────────────────── BATT ────┤ Akku-/Reverse-Blocking-FET
                                             └─ SYS ── 3,3-V-Buck-Boost ── Last
```

Der Akku bleibt ein austauschbares, geschütztes 1S-Pack mit definiertem
Stecker. Der NTC ist ein separater, wiederverwendbarer Sensor im
akkuspezifischen Träger; daraus folgt zwingend eine mechanisch prüfbare
Sensorpositionierung. Ein offener oder kurzgeschlossener Sensor darf nicht als
„Temperatur unbekannt, weiterladen“ behandelt werden.

Die H-Controller decken keine automatische Chemieerkennung ab. Die Auswahl
des Packs muss daher mechanisch/codiert und elektrisch gegen inkompatible
Packs abgesichert werden; ein bloßer JST-PH-Stecker ist kein ausreichender
Verwechslungsschutz.

## 4. Technische Bewertung der Anforderungen

### PowerPath, Priorisierung und Leistung

Supplement Mode und Adapterpriorität sind nach Herstellerangabe vorhanden.
Damit sind Akku-only, Betrieb ohne Akku und eine automatische Reduzierung des
Ladestroms bei steigender Systemlast prinzipiell abgedeckt. Bei 5 V × 3 A
stehen 15 W Eingangsleistung nominal zur Verfügung. Für die zentrale
3,3-V-Anforderung gilt als reine Budgetrechnung:

* Lastziel: `3,3 V × 2 A = 6,6 W`.
* Bei angenommener 90-%-Effizienz des nachgeschalteten Buck-Boosts und 3,2 V
  Akku: `6,6 W / (0,90 × 3,2 V) ≈ 2,29 A` Akkustrom.
* Bei 2,5 V Akku: `≈ 2,93 A` Akkustrom.

Diese Werte sind Berechnungen mit einer ausdrücklich angenommenen Effizienz,
keine Pack- oder PCM-Freigabe. Kabel, JST-Kontakte, Pack-PCM, thermische
Verluste, Transienten und die tatsächliche 3,3-V-Lastreserve müssen mindestens
für diese Größenordnung qualifiziert werden. Ein TPS63802 ist nur ein
Untersuchungskandidat: TI garantiert 2 A bei 3,3 V ab 2,3 V Eingang nach dem
Start, nicht jedoch den vollständigen M05-Akkubetrieb mit allen Transienten.

### USB-Konformität und Daten

Die Charger-Erkennung ist kein Ersatz für die ESP32-USB-Konfigurations- und
Suspend-Logik. Vor Enumeration, nach Konfiguration, bei Suspend/Resume und
nach MCU-Reset muss der tatsächliche USB-Strom begrenzt bleiben. D+/D− dürfen
nicht durch eine parallele Charger-Erkennung belastet oder beim Reset
unzulässig zurückgespeist werden. Das MAX77757-EV-Kit verwendet für den
D+/D−-Pfad zusätzliche Schaltlogik; das ist ein Hinweis auf eine zu prüfende
Integration, keine fertige M14-Lösung.

Die 100-mA-Defaultversorgung bleibt ein Entwicklungsziel. Eine autonome
Ladecontroller-Erkennung darf keine pauschale 500-mA- oder 3-A-Freigabe für
den USB-Datenport erzeugen.

### Ladesperre, NTC und Reset

Beim MAX77787 ist `CHGENB` aktiv Low; der interne Pulldown führt bei
offenem/hochohmigem MCU-Pin zum Ladefreigabe-Zustand. Deshalb wird
für M14 ein unabhängiger Hardware-Grundzustand benötigt, der bei fehlendem
MCU, Reset, Sensorfehler oder Latch-Fehler sicher sperrt. Ein unbeschalteter
MCU-Ausgang ist ausdrücklich nicht ausreichend.

Beim MAX77757 kann `THM` unterhalb der Ladefreigabeschwelle das Laden sperren.
Diese Funktion ist für Sensorfehler und eine externe Ladelogik nutzbar, muss
aber mit Bias-Widerstand, NTC-Toleranz, Kabelbruch, Kurzschluss, Einsetzen des
Packs und Power-on-Reset als komplette Fehlerkette geprüft werden. Der
gewünschte Hardware-Latch darf dabei nicht durch Firmware ersetzt werden.

### Sicherheitstimer

Die bisherige 6-h-Annahme ist beim MAX77757 im Datenblatt explizit genannt.
Der Timer gilt zustandsbezogen (Precharge/Fast Charge/Top-off); bei ungültigem
Eingang oder Sperrzustand kann er pausieren beziehungsweise zurückgesetzt
werden. Ein Timer-Fault schaltet das Laden ab und wird laut Datenblatt durch
Entfernen und erneutes Anlegen des Eingangs verlassen. Ein zyklisches
Firmware-Reset darf nicht als Umgehung dienen. Für MAX77787 sind `tPQ`, `tFC`
und `tTO` der exakten H-Variante noch tabellarisch aus dem vollständigen
Datenblatt zu übernehmen; die gemeinsame pauschale „6 h“-Aussage ist bis
dahin nicht bestätigt.

## 5. Akku- und Chemievergleich

| Referenz | Chemie | Nennenergie | Passung zu H...360 | Hauptunsicherheit |
|---|---|---:|---|---|
| EREMIT 32700 | LiFePO₄, 3,2 V, 6000 mAh | 19,2 Wh | passend als technische Referenz | zulässiger Dauer-/Spitzenstrom, PCM- und NTC-Daten, Kabel/Stecker noch nicht bestätigt |
| Keeppower 1S1P 21700 | Li-Ion, 3,6–3,7 V, 5000 mAh | ca. 18 Wh | nicht passend zu 3,60-V-H-Variante | Packdaten, PCM-Grenzen, Kabel/Stecker und passender 4,20-V-Controller offen |

Die Packdaten stammen derzeit aus Händler-/Herstellerangaben und sind keine
Freigabe. Für jeden Pack sind mindestens maximale Lade-/Entladeströme,
PCM-Abschaltschwellen, zulässige Temperatur, Kabelquerschnitt,
Steckerbelastbarkeit, NTC-Ausführung und Verhalten bei offenem PCM zu
bestätigen. Der vollständige Packpreis wird in den tatsächlichen Kosten
geführt; für das 75-EUR-Ziel werden gemäß bestätigter Regel 50 % angerechnet.

## 6. Energiemessung

Der bevorzugte Dreipunkt-Ansatz bleibt umsetzbar:

1. USB-Eingang vor PowerPath-Abzweigung: Shunt plus Busspannung.
2. Akku bidirektional zwischen Pack und BATT/PowerPath: bidirektionaler
   Shunt plus Packspannung.
3. SYS beziehungsweise 3,3-V-Reglerausgang: Laststrom und Busspannung.

Der INA3221 ist mit drei High-Side-Kanälen, 26-V-Busbereich, bidirektionaler
Shuntmessung, 13 Bit und I²C grundsätzlich geeignet. Der Datenblattwert von
typisch 350 µA Versorgungsstrom (max. 450 µA laut TI-Datenblatt) ist für die
Messaufgabe plausibel, aber Shuntwert, Messbereich, Verlustleistung und
Messfehler bei kleinen Strömen müssen dimensioniert werden. Für den Akkuweg
ist die Polarität und die Auswertung von Laden/Entladen separat zu prüfen.

Quelle: [INA3221 Datenblatt](https://www.ti.com/lit/ds/symlink/ina3221.pdf).
Keine Firmwareimplementierung in diesem Arbeitspaket.

## 7. Vorläufige Teil-BOM und Kosten

Richtwerte, keine Angebote; USD/EUR-Umrechnung, Versand, Steuer und
Bestückungszuschläge sind noch nicht eingerechnet.

| Position | MAX77787H-Pfad | MAX77757H-Pfad | Status |
|---|---:|---:|---|
| Ladecontroller | Preis nicht belastbar aus LCSC gefunden; ADI/Mouser/DigiKey-Sonderbeschaffung | LCSC `C25108177`, Suchtreffer mit 10 Stück und ca. 7,69 USD | beobachteter Katalogwert, nicht verbindlich |
| USB-C-Schutz, CC/ESD, Sicherung | 1–3 EUR Schätzwert | 1–3 EUR Schätzwert | gemeinsame M05-Zusatzkosten, zu dimensionieren |
| D+/D−-Pfad bzw. Schalter | 0,5–2 EUR Schätzwert | 0,5–2 EUR Schätzwert | abhängig von USB-Integration |
| NTC, Steckverbinder, Hardware-Latch | 0,5–2 EUR Schätzwert | 0,5–2 EUR Schätzwert | zusätzlicher externer Sensorpfad |
| 3,3-V-Buck-Boost | TPS63802 nur Kandidat, ca. 1–3 EUR Schätzwert | ebenso | nicht ausgewählt |
| Energiemessung | INA3221 + 3 Shunts, ca. 1,5–4 EUR Schätzwert | ebenso | Messfehler/Bestückung offen |
| M14-Leiterplatten-/Bestückungsanteil | 3–8 EUR Schätzwert | 3–8 EUR Schätzwert | WLCSP-Fan-out kann MAX77787 verteuern |
| Referenz-Akkupack | 11,90 EUR Indikator; 5,95 EUR Zielanrechnung | 11,90 EUR Indikator; 5,95 EUR Zielanrechnung | Packdaten nicht bestätigt |

Indikative Summe der sichtbaren Zusatzpositionen ohne Versand/Steuer und ohne
vollständige M14-Kalkulation: etwa 18–33 EUR je Variante. Das ist keine neue
Gesamtkalkulation; gemeinsame Komponenten wurden nicht doppelt als vollständige
Module angesetzt. Beim MAX77787 ist die WLCSP-Fan-out-/Bestückungsfrage der
größte zusätzliche Fertigungsrisikotreiber. Beim MAX77757 ist FC2QFN nicht
automatisch kostenfrei, aber im Vergleich der plausiblere JLCPCB-Pfad.

Beschaffungsbefund am 13.12.2026: `MAX77757HEFG360+` ist bei LCSC als
`C25108177` gelistet und bei Mouser mit Lagerbestand/Staffelpreisen auffindbar;
`MAX77787HEWX+` ist bei ADI gelistet, aber für den LCSC/JLCPCB-Pfad kein
belastbarer C-Code/Lagerbestand nachgewiesen. Das MAX77787-EV-Kit ist bei
DigiKey bestellbar, mit langer Lieferzeit und hohem Entwicklungskitpreis. Die
Werte sind Momentaufnahmen und keine Bestellung oder Fertigungsfreigabe.

## 8. Offene Sicherheits- und Fertigungsfragen

- Echte M14-Schaltung für CHGENB/THM mit sicherem Zustand bei Reset,
  fehlender Firmware, NTC offen/kurz und Hardware-Latch.
- USB-C-D+/D−-Topologie mit ESP32-S3, BC1.2, CC-Erkennung,
  Pre-Enumeration, Suspend/Resume und Rückstrommessung.
- Exakte Timerwerte und Restartbedingungen des MAX77787H; keine pauschale
  Übertragung der MAX77757-6-h-Angabe.
- Nachweis von Supplement Mode mit definierter Last, Adapterstromlimit,
  Akkuentladung und Lastsprüngen.
- Pack-PCM-Strom, Kabel, JST-PH-Kontakte, NTC und Akkuwechselverhalten.
- 3,3-V-Buck-Boost bei minimaler Packspannung einschließlich Thermik,
  UVLO-Abstand zum PCM und hardwareseitiger Lastabschaltung.
- WLCSP-Fan-out beziehungsweise FC2QFN-Pad-/Stencil-/AOI-Fähigkeit und
  reale Bestückungskosten.
- Mechanische Sensoranpressung und Verpolungs-/Fehlsteckschutz; keine
  mechanische Detailkonstruktion in diesem Arbeitspaket.

## 9. Nächster Untersuchungsschritt

Kein Schaltplan und keine Hardwarefreigabe. Der nächste begrenzte Schritt soll
die `MAX77757HEFG360+`-Referenzschaltung für den EREMIT-LiFePO₄-Pfad in einer
manuell prüfbaren Testplatine oder am EV-Kit abgleichen: zuerst Akku ohne USB,
USB ohne Akku, Laden mit kleiner Last, Supplement mit Lastsprung,
CHGENB/THM-Sperre, NTC offen/kurz, Reverse-Boost hardwareseitig deaktiviert
und USB-Suspend/Resume. Erst bei plausiblen Ergebnissen ist die Integration in
M14 zu bewerten. Der Li-Ion-Pfad bleibt eine getrennte Variante und benötigt
einen passenden 4,20-V-Controller; `...H...360` darf dafür nicht umgewidmet
werden.

## 10. Quellen und Abgrenzung

- [MAX77787 Produktseite](https://www.analog.com/en/products/max77787.html),
  [MAX77787 Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/max77787.pdf)
- [MAX77757 Produktseite](https://www.analog.com/en/products/MAX77757.html),
  [MAX77757 Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/max77757.pdf)
- [MAX77757 EV-Kit-Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX77757HEVKIT360-MAX77757JEVKIT435.pdf)
- [TPS63802 Datenblatt](https://www.ti.com/lit/ds/symlink/tps63802.pdf)
- [INA3221 Datenblatt](https://www.ti.com/lit/ds/symlink/ina3221.pdf)
- [LCSC MAX77757HEFG360+ / C25108177](https://www.lcsc.com/product-detail/C25108177.html)
- [EREMIT 32700 LiFePO₄-Referenz](https://www.eremit.de/p/32700-3-2v-6000mah-lifepo4)
- [Keeppower Artikel 12086](https://www.akkuteile.de/en/keeppower-1s1p-21700-5000mah-3-6v-3-7v-li-ion-battery-pcb/bms-protected-with-cable-connector-and-jst-connector_12086_2867)

Nicht Bestandteil: Vollschaltplan, PCB-Layout, SPICE-Simulation, Firmware,
mechanische Detailkonstruktion, Bestellung, endgültige Chemie-/Bauteilauswahl,
Fertigungs- oder Sicherheitsfreigabe und GPT-Export.
