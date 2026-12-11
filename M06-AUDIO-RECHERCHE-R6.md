# M06 Audioausgabe – Komponentenrecherche R6

Stand: 11.12.2026  
Status: M06-Grundkonzept festgelegt; Komponenten- und Qualifikationsrecherche, keine Fertigungsfreigabe

## 1. Kurzfazit

Für die erste Hardware ist ein direkt vom ESP32-S3 gespeister, monoer
I²S-Class-D-Verstärker mit BTL-Ausgang die sinnvollste Architektur. Eine
zusätzliche DAC-Stufe ist für Sprachwiedergabe unnötig und würde Kosten,
Fläche, Ruhestrom und Fehlerstellen erhöhen.

Empfohlener Prototyp: **MAX98357AETE+T, LCSC C910544**, 3,3-V-Versorgung,
8-Ohm-Lautsprecher, Filterless-BTL, `BCLK + LRCLK + DIN`, kein MCLK. Der
Verstärker kann über `SD_MODE` abgeschaltet werden; ein zusätzlicher
Lastschalter ist zunächst nicht erforderlich. Der MAX98360A ist elektrisch
ähnlich und beim Einschaltverhalten etwas attraktiver, war beim Recherche-
Stichtag bei LCSC aber deutlich teurer beziehungsweise nicht lagernd.

Empfohlener Lautsprecher für den Prototyp: ein 8-Ohm-, 1-W-Teil mit etwa
30–40 mm Fläche und höchstens 5–8 mm Tiefe. Als günstige Serienbasis kommen
JLC-Extended-Teile wie `FS20MS0820-H4.3` oder `GSPK3020035PN-8R0.8W-L100`
in Frage. Die mechanische Austauschbarkeit sollte über einen zweipoligen
JST-PH-Anschluss erfolgen; PH ist robuster und günstiger als GH, GH ist
kompakter.

Die absolute Lautstärke wird in dieser Anwendung nicht durch die nominelle
3,2-W-Verstärkerangabe bestimmt: Bei 3,3 V und 8 Ohm sind realistisch etwa
0,4–0,6 W Dauerleistung ohne relevante Übersteuerung zu erwarten. Das passt
zum Ziel „verständliche Sprache in einem Meter“, muss aber mit dem konkreten
Lautsprecher und der gedruckten Schallkammer gemessen werden.

## 2. Randbedingungen und Bewertungsmaßstab

- ESP32-S3-WROOM-1-N16R8, interne Sprachdateien im Flash, 8 MB PSRAM.
- MP3-Decodierung im ESP32-S3; Ausgang mono.
- Audio darf Matrix, USB-HID, BLE, WLAN und gegebenenfalls SD-Zugriff nicht
  blockieren.
- Standardlautstärke deutlich unter Zimmerlautstärke; Lautstärke und Stumm-
  schaltung softwareseitig, Abschalten zusätzlich hardwareseitig möglich.
- BTL-Ausgang: **OUTP und OUTN dürfen nicht mit GND verbunden werden.**
- Werte werden als `typisch`, `garantiert` oder `absolutes Maximum` bezeichnet.
  Datenblatt-Maxima sind keine geeigneten Betriebsziele.

## 3. Architekturvergleich

| Architektur | Vorteile | Nachteile | Bewertung |
|---|---|---|---|
| ESP32-S3-I²S → MAX98357A/60A → passiver Lautsprecher | Ein IC, kein MCLK, Filterless, geringe Fläche, direkte Lautstärkestellung im PCM-Datenstrom | BTL-Ausgang, Lautsprecher muss isoliert bleiben; 3,3-V-Leistung begrenzt | **Vorzugsarchitektur** |
| ESP32-S3-I²S → MAX98361A → Lautsprecher | Neuere Plug-and-play-Familie, 1-ms- oder 13-ms-Ramp-Varianten | WLP-9; LCSC/JLC-Fertigungsstatus und Preis weniger klar | gute Alternative, nur nach DFM-Bestätigung |
| ESP32-S3-I²S → TAS2560 → Lautsprecher | Smart-Amp, Boost, Schutz-/Überwachungsfunktionen, Leistungsreserve | zusätzliche 1,8-V-Versorgung, Boost-Induktivität und Kondensatoren, I²C-Konfiguration, deutlich über dem Bedarf | technisch interessant, wirtschaftlich ungeeignet für M06 |
| ESP32-S3-I²S → PCM5102A → analoger Class-D-Amp | sehr flexible analoge Verstärkerwahl | zusätzlicher DAC, mehr ICs, Ruhestrom und Layout; für Mono-Sprache überdimensioniert | verworfen, außer I²S-Amp scheitert im Test |
| ESP32-S3-I²S → SoundWire-Amp MAX98363 | moderne digitale Schnittstelle | ESP32-S3 benötigt SoundWire-Host/zusätzliche Logik; kein direkter I²S-Ersatz | verworfen |

## 4. Verstärkerkandidaten

### 4.1 Technischer Vergleich

| Kandidat | Versorgung | Digitalformat / Takt | Leistung | Strom / Abschaltung | Gehäuse / Zusatzteile | LCSC / JLC |
|---|---|---|---|---|---|---|
| **MAX98357A** | 2,5–5,5 V; I/O bis 5,5 V | I²S, Left-Justified, 8-Kanal-TDM; 8–96 kHz; 16/24/32 Bit; **kein MCLK** | 3,2 W an 4 Ω bei 5 V, Datenblattwert bei 10 % THD+N; bei 3,3 V/8 Ω praxisnah etwa 0,4–0,6 W, zu messen | 2,4 mA typisch bei 3,7 V; 0,6 µA typisch Shutdown, 2 µA max.; 7 ms typisch Einschalten | TQFN-16 3×3 mm oder WLP; Filterless; 1 Bypass-C plus Pull-/Gain-Beschaltung | **C910544**, JLC-Bauteilseite vorhanden; Basic/Extended im aktuellen Abruf nicht belastbar bestätigt |
| **MAX98360A** | 2,5–5,5 V | I²S und Left-Justified; 8–96 kHz; 16/24/32 Bit; kein MCLK | 3,2 W an 4 Ω bei 5 V; 92 % Wirkungsgrad bei 8 Ω/1 W und 10 % THD+N | 2,2 mA typisch; 1,5 µA Standby; etwa 1 ms Einschaltzeit bei A/B-Varianten; vollständiger Shutdown-Pin nicht gleichwertig zum MAX98357A | FCQFN/WLP; Filterless; wenige Bypass-/Konfigurationsbauteile | **C4988888**; LCSC-Katalogpreis beim Abruf ca. 6,43 USD/1, 5,59 USD/10, Lagerbestand 0; nicht als Serien-Budgetteil einplanen |
| **MAX98361A** | 2,5–5,5 V | I²S, Left-Justified, TDM; 8–96 kHz; 16/24/32 Bit; kein MCLK | 3,2 W an 4 Ω bei 5 V, 10 % THD+N; 92 % bei 8 Ω/1 W | 2,2 mA typisch, 1,5 µA Standby; A/B etwa 1 ms, C/D etwa 13 ms Rampen | WLCSP-9 ca. 1,5×1,5 mm; Filterless; sehr kleine Lösung, aber anspruchsvolle Bestückung | **C23421480**, WLP-9; Hersteller nennt ab 0,90 USD bei 1k, lokale JLC-Basic-Bestätigung offen |
| **TAS2560** | Boost-Eingang 2,9–5,5 V; Analog/Digital-Core etwa 1,8 V; I/O 1,62–3,6 V | I²S/LJ/RJ/DSP/TDM/PDM, I²C-Steuerung; kein einfacher „nur drei Pins“-Ersatz | bis 5,6 W an 4 Ω bzw. 3,7 W an 8 Ω bei 4,2 V, 1 % THD+N; nur mit Boost-/Smart-Amp-Konzept | Datenblatt nennt Schutz und AGC, aber Systemstrom hängt stark von Boost, Lautsprecher und Konfiguration ab | WQFN/BGA-ähnliche Bauform; Boost-Induktivität, Boost-/Entkopplungskondensatoren, I²C und 1,8-V-Rail | LCSC/JLC-Teilenummer, Preis und Bestückbarkeit in dieser Runde nicht verifiziert |
| **TPA2028D1** als Analog-Alternative | 2,7–5,5 V Endstufe; 2,5–5,5 V analog | **Analog-Eingang**, I²C-Steuerung; benötigt DAC davor | 3 W an 4 Ω bei 5 V; 0,88 W an 8 Ω bei 3,6 V, jeweils 10 % THD+N | 1,8 mA typisch; 0,2 µA Shutdown; 5 ms AGC-Start | DSBGA 1,63×1,63 mm; keine Ausgangsfilter; DAC und analoge Signalführung erforderlich | kein direkter M06-Ersatz; Kosten der zusätzlichen DAC-Stufe nicht enthalten |

**Einordnung:** Die 3,2-W-Angaben sind keine 3,3-V-/8-Ohm-Nennwerte für
den Tastaturbetrieb. Für die spätere Lautstärkereserve ist der MAX98357A
trotzdem ausreichend, weil 4-Ohm- und 8-Ohm-Lautsprecher austauschbar bleiben
können. Ein 4-Ohm-Lautsprecher erhöht bei gleichem Pegel den Versorgungs- und
Spitzenstrom und ist deshalb nicht die Standardbestückung.

### 4.2 I²S- und GPIO-Bedarf

Gemeinsam benötigt die bevorzugte Lösung:

- `BCLK`, `LRCLK`, `DIN` vom ESP32-S3;
- `SD_MODE` als optionaler GPIO für Hardware-Shutdown und Kanalwahl;
- `GAIN_SLOT` als statische Beschaltung oder optionaler GPIO;
- 3,3 V und GND;
- keine MCLK-Leitung und keine I²C-Leitung.

Die Lautstärke wird primär im digitalen Audiopfad geregelt. `SD_MODE` darf
beim Reset nicht undefiniert bleiben; ein Pull-down soll den Verstärker
stummgeschaltet halten, bis die Firmware die Audioausgabe bewusst freigibt.
Bei Reset-/Boot-Tests ist zu prüfen, ob der ESP32-S3 seine I²S-Pins kurzzeitig
als Ausgänge oder hochohmig betreibt und ob dadurch hörbare Impulse entstehen.

### 4.3 Filter, Schutz und Ein-/Ausschalten

MAX98357A/60A/61A sind für filterless BTL vorgesehen. Für die kurze interne
Lautsprecherleitung wird zunächst kein LC-Ausgangsfilter vorgesehen. Das ist
aber mit dem finalen Leitungsverlauf und EMV-Aufbau zu verifizieren.

Die Datenblätter nennen Kurzschluss- und Übertemperaturschutz sowie Click-/Pop-
Reduktion. Für den leiseren Tastaturbetrieb bleibt zusätzlich sinnvoll:

1. PCM-Rampe auf Null,
2. `SD_MODE` in Shutdown,
3. bei Bedarf erst danach Versorgung abschalten.

Ein Load-Switch ist nur erforderlich, wenn Messungen im Shutdown zeigen, dass
Leckstrom, Fehlzustände oder Rückspeisung über I²S-Leitungen nicht ausreichend
klein sind. Für den ersten Prototyp ist ein separater Verstärker-Load-Switch
deshalb **nicht** Bestandteil der Empfehlung.

## 5. Lautsprecherkandidaten

Die JLC-Werte sind Katalogwerte; Messabstand, Messleistung und Frequenzband
sind nicht für alle Kandidaten identisch. Schalldruckwerte werden deshalb
nicht direkt als Rangliste verwendet.

| Kandidat | Bauform / Abmessungen | Impedanz / Belastbarkeit | Schalldruck / Band | Anschluss | Preisindikator |
|---|---|---|---|---|---|
| **GSPK3020035PN-8R0.8W-L100**, LCSC C530555 | flach rechteckig, 30×20×3,5 mm | 8 Ω, 0,8 W | 93 dB laut Katalog, 630 Hz Start-/Resonanzangabe; Messbedingung vollständig im Abruf nicht reproduziert | 100-mm-Leitungen, Konfektionierung laut Teilenamen | JLC ca. 0,48 USD/1, 0,35 USD ab 200; Extended |
| **FS20MS0820-H4.3** | rund, 20 mm, 4,3 mm tief | 8 Ω, 1 W / 2 W Katalogangabe je Spalte prüfen | 87 dB, 900 Hz; 900 Hz–6 kHz angegeben | offene Lötanschlüsse; Leitung/Stecker separat | JLC ca. 0,57 USD/1; Extended |
| **FS40MS0810-H5.0** | rund, 40 mm, 5 mm tief | 8 Ω, 1 W | 92 dB, 600 Hz; Messbedingung vor Bestellung aus Herstellerblatt holen | Lötanschlüsse; Leitung separat | JLC ca. 0,96 USD/1; Extended |
| **FS40MS0820-H5.0** | rund, 40 mm, 5 mm tief | 8 Ω, 2 W | 92 dB, 600 Hz | Lötanschlüsse; Leitung separat | JLC ca. 0,92 USD/1; Extended |
| **Adafruit Mini Oval Speaker, Produkt 3923** | oval, 30×20×5 mm, 1,4 g | 8 Ω, 1 W | günstiger Referenz-/Prototyp-Lautsprecher; vollständige SPL-Bedingung vor direktem Vergleich prüfen | fertig mit Leitung, je nach Variante ohne Board-Stecker | ca. 4–6 USD je nach Bezugsquelle; nicht budgetoptimal |
| **Same Sky CMS-401305-18SP** | rechteckig, 40×13×5 mm | 8 Ω, 1 W | 93 dB bei 1 W/0,1 m laut Katalog; 400-Hz-Resonanz | Lötpads, kein Kabel | höherwertige Austauschoption, Distributorpreis verifizieren |

### Empfehlung Lautsprecher

- **Günstige Standardlösung:** `GSPK3020035PN-8R0.8W-L100`, sofern die
  konfektionierte Leitung mechanisch brauchbar ist und die 93-dB-Angabe im
  Datenblatt mit einem definierten Messaufbau bestätigt wird.
- **Prototyp ohne Spezialbeschaffung:** Adafruit 3923 oder ein vergleichbarer
  30×20×5-mm-8-Ohm-1-W-Lautsprecher mit bereits vorhandener Leitung.
- **Austausch-/Qualitätsoption:** Same Sky CMS-401305-18SP oder ein 40-mm-
  1-W-/2-W-Lautsprecher mit geprüftem Datenblatt. Die größere Membranfläche
  ist für Sprache meist hilfreicher als eine höhere nominelle Verstärkerleistung.

4 Ω wird mechanisch unterstützt, aber nicht als Standard empfohlen. Bei einem
BTL-Verstärker ist der 4-Ω-Lautsprecher elektrisch niemals gegen GND zu
verdrahten.

## 6. Steckverbinder und Austauschbarkeit

| System | Board-Stecker | Gegenstück / Leitung | Raster / Höhe | Bewertung |
|---|---|---|---|---|
| **JST-PH** | `B2B-PH-K-S`, 2-polig, THT, vertikal; `S2B-PH-K-S` als SMT-Variante prüfen | `P​​HR-2`, Crimpkontakte `SPH-002T-P0.5S`; fertig konfektionierte PH-2-Leitungen breit verfügbar | 2,0 mm; ca. 5,9–6 mm Gehäusehöhe beim vertikalen THT-Header | **Empfehlung**: robust, günstig, verpolungssicher, leicht manuell austauschbar; JLC führt B2B-PH-K-S und unterstützt PCBA |
| **JST-GH** | `BM02B-GHS-TBT`, SMT, top entry | `GHR-02V-S`, Kontakte `SSH-003T-P0.2H`; fertige Kabel verfügbar | 1,25 mm; ca. 5,75 mm Gehäusebreite/-länge, kompakter | platzsparender, aber teurer/empfindlicher und weniger angenehm für häufigen Lautsprecherwechsel |
| Molex PicoBlade | 2-polige SMT/THT-Varianten | passende PicoBlade-Crimpgehäuse | etwa 1,25 mm | technisch geeignet, aber zusätzliche Lieferanten-/Crimpvarianten; nur für konkrete fertig konfektionierte Lautsprecher sinnvoll |

Für M06 wird `B2B-PH-K-S` mit einem kurzen, verpolungssicheren PH-Kabelsatz
empfohlen. Der Stecker sitzt auf der Hauptplatine, die Buchse am separaten
3D-Druck-Halter. Für flache Gehäuse kann ein seitlicher PH-Header oder ein
Kabel mit 90°-Austritt verwendet werden; die endgültige Orientierung bleibt
eine mechanische Entscheidung.

## 7. Schallkammer und Mechanik

Eine einfache verschraubte Halterung sollte den Lautsprecher rundum abstützen,
die Membran nicht berühren und die Rückseite gegen die Frontseite trennen.
Für den ersten Prototyp:

- Kammerinnemaß etwa 1–3 cm³ für den 20–30-mm-Lautsprecher als Startpunkt;
- keine starre Klemmung des Membranrahmens, sondern elastische Auflage;
- umlaufende Dichtung aus TPU, Moosgummi oder dünnem geschlossenzelligem
  Schaum zwischen Lautsprecher und Schallwand;
- Schallaustritt vor der Membran, nicht direkt unter der Membran mit scharfen
  Kanten;
- keine langen dünnen Kanäle als „Bassreflex“-Ersatz, da sie bei Sprache eher
  Resonanzen erzeugen;
- Halterung von Gehäuseboden und Leiterplatte entkoppeln, um Körperschall und
  Klappern zu vermeiden.

Ein fertig gekapselter Lautsprecher liefert reproduzierbarere akustische
Bedingungen und ist mechanisch weniger empfindlich. Ein offener Lautsprecher
ist billiger und flacher, verlangt aber eine gut abgedichtete gedruckte
Schallwand. Bass ist hier nachrangig; Sprachverständlichkeit und geringe
Resonanzen sind wichtiger.

## 8. Energievergleich

| Zustand | MAX98357A als Richtwert | MAX98360A/61A | Bemerkung |
|---|---:|---:|---|
| Shutdown | 0,6 µA typisch, 2 µA max. | etwa 1,5 µA Standby, Variantenabhängigkeit beachten | Shutdown-Pin/EN und I²S-Rückspeisung prüfen |
| Leerlauf aktiv | ca. 2,4–2,8 mA typisch | ca. 2,2 mA typisch | ohne Lautsprechersignal |
| Sprache, 0,25 W an 8 Ω | grob 90–120 mA aus 3,3 V bei 85–92 % η | ähnliche Größenordnung | aus Datenblattwirkungsgrad und P=V²/R abgeleitete Schätzung |
| Sprache, 0,5 W an 8 Ω | grob 180–220 mA aus 3,3 V | ähnliche Größenordnung | abhängig von Crest-Faktor und Lautstärke |
| kurzzeitiger Spitzenbetrieb | bis einige 100 mA; 4 Ω deutlich höher | ähnlich | mit Stromshunt am 3,3-V-Audiopfad messen |

Die Stromwerte während Sprache sind **Schätzungen**, keine Datenblattgarantien.
Die Lautstärke soll digital deutlich unter Vollaussteuerung begrenzt werden.
Für AA-Betrieb ist das günstiger als ein 5-V-Boost nur für Audio. Ein Boost-
Verstärker wie TAS2560 bringt nur dann einen echten Vorteil, wenn Messungen
zeigen, dass 3,3 V/8 Ω die Sprachverständlichkeit nicht erreicht.

## 9. MP3-Decoder und Flash/RAM

| Option | Lizenz / Plattform | Ressourcen und Eignung |
|---|---|---|
| **ESP-ADF MP3 decoder / esp_audio_codec** | Espressif-Ökosystem; ADF dokumentiert MP3-Komponente; enthaltene MP3-Bibliothek mit Apache-2.0-Hinweis, aktuelle Codec-Schicht zusätzlich anhand Paketversion prüfen | beste ESP-IDF-Integration, Pipeline-/Ringbuffer-Unterstützung; für parallele HID/BLE/WLAN-Aufgaben geeignet, wenn Decoder in eigener FreeRTOS-Task läuft |
| **Helix MP3 (`esp-libhelix-mp3`-Ports)** | verbreitete Embedded-Ports; konkrete Port-Lizenz vor Übernahme im Repository prüfen | klein und schnell, mono/24 kHz für Sprachdateien gut geeignet; Speicherbedarf portabhängig; praktische Kandidatenlösung für IDF |
| **minimp3** | public-domain-/CC0-ähnliche upstream-Nutzung, Port- und Wrapper-Lizenz prüfen | sehr kleiner Single-Header-Decoder; wenig Abstraktion, eigener Streaming-/Frame-Puffer notwendig; gute Fallback-/Prototypoption |
| **Arduino AudioI2S / ähnliche Komplettbibliotheken** | meist MIT/GPL-Abhängigkeiten je Projekt prüfen | schneller Prototyp, aber zusätzliche Scheduler-/Pufferannahmen und weniger klare Integration in bestehende ESP-IDF-Firmware |

MP3-Dateien sollten für die erste Messreihe auf Mono, 24 kHz, 32–64 kbit/s,
konstante Bitrate und kurze Clips beschränkt werden. Das ist keine dauerhafte
Dateiformatvorgabe. Zu verifizieren sind insbesondere: variable Bitrate,
ID3-Tags, fehlerhafte Frames, niedrige Abtastraten, Stop/Start ohne Knacken,
Wiedergabe aus eingebettetem Flash und Flash-Lesezugriffe parallel zu BLE/WLAN.

Die Decoderdatenblätter liefern typischerweise keinen einheitlichen
„CPU-Prozent“-Wert für ESP32-S3. Dieser Wert muss mit der ausgewählten Version,
Compilerflags, Flash-/PSRAM-Placement und paralleler Firmware gemessen werden.
Ein 8-MB-PSRAM-Modul bietet ausreichend Reserve für Ringbuffer; Decoder-Code,
Eventtabellen und Sprachdateien müssen trotzdem in die 16-MB-Flash-Aufteilung
passen. Sicherheits-/Recovery-Code darf nicht durch Sprachpakete verdrängt
werden.

## 10. Kostenvarianten

Annahmen für die grobe Kleinserienrechnung: 1 USD ≈ 0,92 EUR als reine
Rechenannahme, 20 % österreichische USt., zehn Geräte, Versand und JLC-
Bestückung pauschalisiert. Preise sind keine Angebote; die Stufen 1/10/20
Stück und die Bauteilstatus müssen vor Bestellung live nachgeprüft werden.

| Variante | Inhalt je Gerät, netto vor USt. | Schätzung inkl. USt. |
|---|---|---:|
| **A – günstigste geeignete** | MAX98357A ca. 1,00–1,30 EUR; GSPK3020035PN ca. 0,35–0,50 EUR; PH-Stecker/Kabel ca. 0,35–0,70 EUR; passive Teile 0,10 EUR; externe Bestückung anteilig 0,30–0,70 EUR; Versandanteil 0,30–0,60 EUR | **ca. 3,0–4,0 EUR** |
| **B – bevorzugt, austauschbar** | MAX98357A ca. 1,00–1,30 EUR; 30×20×5-mm-1-W-Lautsprecher mit Leitung ca. 1,50–3,50 EUR; PH-Stecker/Kabel 0,50–0,90 EUR; passive Teile 0,10 EUR; Bestückung 0,30–0,70 EUR; Versand 0,50–1,00 EUR | **ca. 5,0–8,5 EUR** |
| **C – Leistungsreserve** | MAX98357A/61A weiterhin ausreichend, 4-Ω-/2-W-Lautsprecher ca. 1,0–2,0 EUR; PH-Stecker/Kabel 0,50–0,90 EUR; passive Teile/EMV-Option 0,30–0,70 EUR; Bestückung 0,40–0,90 EUR; Versand 0,50–1,00 EUR | **ca. 4,5–7,5 EUR** |

Variante C benötigt nicht zwingend einen stärkeren Verstärker. Der vorhandene
MAX98357A hat für 4 Ω bei ausreichender Versorgung bereits Reserve; bei reinem
3,3-V-Betrieb ist die tatsächliche Grenze der Versorgung und Thermik zu messen.
TAS2560 wäre wegen Boost, 1,8-V-Rail und Zusatzteilen voraussichtlich teurer
als der Lautsprecher selbst und wird nicht als Budgetvariante empfohlen.

## 11. Empfohlener Prototypaufbau

1. MAX98357AETE+T auf einem kleinen M06-Bereich oder Adapterboard.
2. `SD_MODE` mit Pull-down und einem ESP32-GPIO; `GAIN_SLOT` statisch auf
   eine moderate Verstärkung legen.
3. BCLK/LRCLK/DIN direkt vom ESP32-S3, kein MCLK.
4. BTL-Ausgang über PH-2 auf einen 8-Ohm-/1-W-Lautsprecher.
5. Zwei austauschbare Halter: offener 30×20×5-mm-Lautsprecher und 40-mm-
   Rundlautsprecher mit einfacher abgedichteter Kammer.
6. Digitale Lautstärkerampe und getrennte Mute-Flags für Ton und Sprache in
   einem Testprogramm simulieren; keine produktive Firmwareänderung.

## 12. Offene Fragen und notwendige Tests

- MAX98357A-Ausgangsleistung bei 3,3 V mit 8 Ω und 4 Ω bei 1 %, 5 % und
  10 % THD+N messen; Temperatur und Versorgungseinbruch erfassen.
- Sprachverständlichkeit in einem Meter bei drei Lautstärken und realistischem
  Tastatur-/Raumgeräusch bewerten.
- Lautsprecher-SPL nur mit identischer Leistung, gleichem Abstand und gleichem
  Testsignal vergleichen.
- Shutdown-Ruhestrom inklusive ESP32-I²S-Pins, Pull-ups und Steckverbinder
  messen; Rückspeisung bei abgeschaltetem Verstärker ausschließen.
- Reset, Brownout, Bootloader und schnelles Mute/Unmute auf Knackgeräusche
  prüfen.
- I²S-Betrieb mit 24 kHz/32–64 kbit/s MP3 sowie 16/24/32-Bit-PCM und ohne MCLK
  prüfen.
- Decoder in eigener Task gegen USB-HID, BLE, WLAN und parallele Flash-Lese-
  zugriffe profilieren; CPU-, SRAM-, PSRAM- und Startlatenz messen.
- Konkreten JLC-Basic-/Extended-Status, Footprint, Reel-/MOQ-Bedingungen,
  externe Bestückbarkeit und aktuelle 1/10/20-Stückpreise unmittelbar vor
  einer BOM-Freigabe erneut abfragen.
- Fertig konfektioniertes PH-Kabel mechanisch und elektrisch auf Verpolungs-
  sicherheit, Zugentlastung und mehrfachen Austausch prüfen.

## 13. Quellen

- [Analog Devices MAX98357A Produktseite](https://www.analog.com/en/products/max98357a.html)
- [MAX98357A/MAX98357B Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX98357A-MAX98357B.pdf)
- [Analog Devices MAX98360A Produktseite](https://www.analog.com/en/products/max98360a.html)
- [Analog Devices MAX98361 Produktseite](https://www.analog.com/en/products/max98361.html)
- [TI TPA2028D1 Produktseite](https://www.ti.com/product/TPA2028D1)
- [TI TAS2560 Datenblatt](https://www.ti.com/lit/ds/symlink/tas2560.pdf)
- [LCSC MAX98357A C910544](https://www.lcsc.com/product-detail/C910544.html)
- [LCSC MAX98360A C4988888](https://www.lcsc.com/product-detail/audio-amplifiers_analog-devices-inc-maxim-integrated-max98360aefb-t_C4988888.html)
- [JLCPCB Lautsprecherkatalog](https://jlcpcb.com/parts/2nd/Audio_Products__Vibration_Motors/Speakers_3044)
- [JLCPCB Lautsprecherkatalog mit GSPK-/FS-Kandidaten](https://jlcpcb.com/parts/2nd/Audio_Products__Vibration_Motors/Speakers_3044)
- [Adafruit Mini Oval Speaker 3923](https://www.adafruit.com/product/3923)
- [Same Sky Miniaturlautsprecher](https://www.sameskydevices.com/catalog/audio/speakers/miniature-%2810-mm~40-mm%29)
- [JST PH Datenblatt](https://www.jst.com/wp-content/uploads/2021/08/ePH-new.pdf)
- [JLCPCB B2B-PH-K-S](https://jlcpcb.com/partdetail/JST-B2B_PH_KS/C20504437)
- [JST GH Datenblatt](https://datasheet.ersaelectronics.com/static/datasheets/jst/jst-bm06b-ghs-gb-tbt-lf-sn-n.pdf)
- [Espressif ADF Copyright/MP3-Hinweise](https://espressif-docs.readthedocs-hosted.com/projects/esp-adf/en/latest/COPYRIGHT.html)
- [Espressif MP3-Decoder-Dokumentation](https://espressif-docs.readthedocs-hosted.com/projects/esp-adf/en/latest/api-reference/codecs/mp3_decoder.html)

Diese Datei ist eine Rechercheunterlage. Sie ändert keine Anforderungen,
keine A1-Projekte, keine Layouts und keine produktive Firmware.
