# M12 – Bedienelemente für quja' R6

Stand: 11.12.2026  
Bearbeitungsart: Herstellerdaten, Händlerangaben und Budgetschätzungen; keine
Bestell- oder Fertigungsfreigabe.

## Bestätigter Arbeitsstand

M12 ist konzeptionell abgeschlossen. Hauptschalter und WLAN-Schalter werden
seitlich, der Bluetooth-Taster oben separat montiert. Alle drei Elemente sind
kabelgebunden, lösbar und einzeln austauschbar; eigene Druckhalter und
dekorative Kappen sind vorgesehen. Zusätzliche Platinen sind nur bei
technischem Bedarf zulässig.

Der Hauptschalter hat ON–OFF–RECOVERY mit hardwareseitiger Abschaltung; die
RECOVERY-Funktion läuft ausschließlich über USB und deaktiviert Bluetooth und
WLAN. DPDT ist bevorzugt, geeignete DP3T-Schalter mit unbeschaltetem
Mittelkontakt sind zulässig. WLAN hat zwei Raststellungen und bleibt im reinen
Batteriebetrieb deaktiviert. Der Bluetooth-Taster wird exklusiv nach
Betätigungsdauer ausgewertet: kurz schaltet Bluetooth, 3 s startet Pairing,
10 s löscht Kopplungen. Die rote Bluetooth-LED ist aus bei Deaktivierung,
blinkt langsam bei aktivem/nicht verbundenem Bluetooth, schnell im Pairing und
leuchtet dauerhaft bei Verbindung. JST-PH ist bevorzugt; der Verwechslungsschutz muss
auch M06-Lautsprecher berücksichtigen.

Bevorzugte Kandidaten sind G-Switch SK-23D07-Familie, C2848891 als
Referenzkandidat mit längerem Betätiger, SK12D07-Familie für WLAN und Omron
B3F-4055, LCSC C84931, für Bluetooth. TE MHS22304/MHS12204 bleiben
Rückfalloptionen. Kontaktschema, Mindestlast, Beschaltung und praktische
Qualifikation bleiben offen.

Vorläufige Kostenplanung: Hauptschalter 0,30 EUR, WLAN 0,30 EUR,
Bluetooth 0,70 EUR, Kabel/Stecker 1,20 EUR, Bestückungs-/Versandreserve
0,50 EUR, insgesamt 3,00 EUR je Tastatur. Dies sind reine Planwerte.

## Ergebnis in Kürze

Für den Hauptschalter bleibt ein dreistufiger Schiebeschalter mit ON–OFF–ON
die maßgebliche Anforderung; DPDT ist bevorzugt, geeignete DP3T-Varianten mit
unbeschaltetem Mittelkontakt sind zulässig. Die günstigeren C&K-JS-/AS-Varianten
sind wegen SPDT, ON-ON, SMT oder fehlender belastbarer Preis-/Bestandsdaten nur
Kandidaten, nicht die Auswahl.

Als Rückfalloption bleibt die TE-MHS-Familie:
`MHS22304`/`1825289-5` für den Hauptschalter (DPDT, ON-OFF-ON) und
`MHS12204`/`1825255-1` für WLAN (SPDT, zwei Positionen, ON-ON). Die beiden
Varianten sind elektrisch unterschiedlich, aber mechanisch aus derselben
Familie. Für die spätere Signalbeschaltung genügt beim WLAN-Schalter ein
SPDT-ON-ON als logischer Selektor; der Schalter führt keinen Laststrom.

Für den Bluetooth-Taster ist ein nicht beleuchteter 6-mm-Taster mit
SPST-NO-Kontakt und etwa 100 gf sinnvoll. Der CUI `TS11-674-43-BK-100-RA-D`
ist dafür ein gut dokumentierter, extern montierbarer Kandidat.

Empfohlenes Steckersystem ist JST-PH, 2,0 mm, mit 2/3/6 Polen als
mechanischer Anschlusscodierung: 2-polig Bluetooth, 3-polig WLAN (ein Pin
Reserve/Schlüssel), 6-polig Hauptschalter. JST-XH ist preiswerter und leichter
zu konfektionieren, aber deutlich größer; GH/PicoBlade sparen Platz und kosten
mehr beziehungsweise erschweren die manuelle Konfektionierung.

## 1. Hauptschalter – DPDT, ON–OFF–ON

| Kandidat | MPN / Bezugsquelle | Daten aus Hersteller-/Händlerangaben | Eignung / Preisindikator |
|---|---|---|---|
| TE Connectivity MHS22304 | `1825289-5`, [TME](https://www.tme.com/us/en-us/details/1825289-5/slide-switches/te-connectivity/mhs22304/) / [Datenübersicht](https://www.tme.com/us/en-us/details/1825289-5/slide-switches/te-connectivity/mhs22304/) | DPDT, ON-OFF-ON, THT, 16 × 6,7 × 7,5 mm Gehäuseangabe; Kupferkontakt, Silberplattierung; max. Kontaktwiderstand 100 mΩ; 15.000 Zyklen; Betätigungskraft 5,88 N; Knopf ca. 4,5 mm | Beste Preis-/Baugrößen-Option der Recherche; Preis als Händler-/Lagerpreis prüfen, Budgetansatz ca. 1–3 EUR/St. vor Versand/USt. |
| C&K/Littelfuse 1000 Series | `1203M2S3ABE2` bzw. `1203M2S3V3BE2`, [Farnell-Reihe](https://ie.farnell.com/c/switches-relays/switches/slide-switches?brand=c-k-components&product-range=1000-series) / [Datenblatt](https://www.farnell.com/datasheets/2674786.pdf) | DPDT, ON-OFF-ON; 20 V/0,4 VA; THT; verschiedene horizontale/vertikale Geometrien; Goldkontakte bei BE2-Varianten; 1000-Series-Montage mit Panel-/PCB-Optionen | Mechanisch und elektrisch hochwertig, aber für 3-EUR-M12-Ziel zu teuer. Händlerpreisbeispiel der Reihe deutlich über TE; Budgetansatz ca. 8–18 EUR/St. |
| C&K AS-Serie | `AS23AH`/ähnliche Bestellvariante, [Littelfuse/LCSC-Datenblatt](https://datasheet.lcsc.com/datasheet/pdf/c5cd6c2d09b235af28c2757b5e4a56a3.pdf) | DPDT, ON-OFF-ON; Subminiatur; 2,5-mm langer Betätiger als Option; PC-Anschlüsse, auch mit Haltebügel; genaue Geometrie hängt vom Suffix ab | Sehr interessant für kleine Bauform, aber konkrete MPN, Lagerbestand und Preis müssen vor Auswahl verifiziert werden. Nicht als Kostenbasis verwenden. |
| E-Switch 200M | `200MDP3T1B1M7QE`, [Mouser-Reihe](https://www.mouser.fr/fr/c/electromechanical/switches/toggle-switches/?m=E-Switch&series=200M) | DPDT, ON-OFF-ON, typischerweise Panel-/Lötanschlüsse; nicht als Schiebeschalter ausgeführt | Nur mechanische Ausweichlösung, da Kippschalter die verbindliche Schiebeschalteranforderung verletzt. Nicht bevorzugen. |

### Technische Folgerung

Der G-Switch-SK-23D07-Kandidat ist für die spätere technische Ausarbeitung
vorzumerken, aber die konkrete Variante muss vor Bestellung nochmals auf
Kontaktschema, Mindestlast, Betätigerlänge,
Break-before-make und reale Verfügbarkeit geprüft werden. Der C&K-1000-
Kandidat ist die hochwertige Alternative. Der Hauptschalter führt weiterhin
nicht den Laststrom; Kontaktstromwerte sind daher nur für die
Überwachungssignale relevant.

## 2. WLAN-Schalter – zwei rastende Positionen

| Kandidat | MPN / Bezugsquelle | Daten / Bewertung |
|---|---|---|
| TE Connectivity MHS12204 | `1825255-1`, [TE-MHS-Auswahl](https://www.te.com/usa-en/product-1825255-1.html) / [TME-MHS-Daten](https://www.tme.com/us/en-us/details/1825255-1/slide-switches/te-connectivity/mhs12204/) | SPDT, zwei stabile Positionen, ON-ON; THT; gleiche MHS-Familie wie der vorgeschlagene Hauptschalter; für 3,3-V-Logik geeignet, wenn mit Pull-up/Pull-down ausgewertet | Bevorzugter WLAN-Kandidat wegen Familiengleichheit; ca. 0,5–2 EUR/St. als Budgetansatz, Händlerpreis prüfen. |
| C&K 1000 Series | `1101M2S3ABE2`, [TME](https://www.tme.com/us/en-us/details/1101m2s3abe2/slide-switches/c-k/) / [Datenblatt](https://datasheet.ersaelectronics.com/static/datasheets/c-k-switches/c-k-switches-1101m2s3cqe2.pdf) | SPDT, ON-ON, THT, ca. 12,7 × 6,6 × 6,35 mm; Goldkontakte; 100.000 Zyklen; 5,08-mm-Knopf; TME-Angabe ca. 6,65 USD ab 1 Stück | Sehr robuste, gleiche Grundmechanik wie C&K-Hauptschalterfamilie, aber teuer. |
| C&K 1000 Series mit Center-Off | `1103M2S3ABE2`, [Produktangabe](https://www.ibselectronics.com/part/ck-components/1103m2s3abe2/1569638/) | SPDT, ON-OFF-ON, THT; drei Raststellungen | Funktioniert nur, wenn die mittlere Stellung mechanisch ausgeschlossen oder die Firmware als dritte Stellung behandelt wird. Deshalb keine bevorzugte Lösung für die verbindliche Zwei-Stellungs-Anforderung. |
| C&K JS-Serie | `JS102011SCQN`, [LCSC-Datenblatt](https://datasheet.lcsc.com/datasheet/pdf/418f5deccdcf85a20b545dc49037ad89.pdf) | SPDT, sehr klein, ca. 8,5 × 3,5 mm Grundfläche, 2-mm Weg, 0,3 A/6 V bzw. 0,1 A/30 V, 5.000 Zyklen; die geprüfte Variante ist für PCB/SMT bzw. sehr kleine Anschlüsse gedacht | Preisgünstig, aber für externes Kabel und gedruckte Kappe mechanisch wenig attraktiv; nicht bevorzugt. |

Die WLAN-Auswertung braucht nur einen potentialfreien Kontakt. Ein SPDT-ON-ON
ist daher zulässig, sofern eine feste Logikbeschaltung eine Position als ON und
die andere als OFF interpretiert. Ein echter SPST-ON-OFF wäre elektrisch
einfacher, konnte in der gewählten, mechanisch ähnlichen Familie aber nicht
mit vergleichbar belastbaren Daten belegt werden.

## 3. Bluetooth-Taster – SPST-NO, nicht rastend

| Kandidat | MPN / Bezugsquelle | Daten / Bewertung |
|---|---|---|
| CUI Devices | `TS11-674-43-BK-100-RA-D`, [LCSC C7402553](https://www.lcsc.com/product-detail/C7402553.html) | SPST-NO, THT, 6 × 6 mm, Bauhöhe 4,3 mm, Gesamtlänge 7,4 mm, 1 N, 12 V/50 mA, 100.000 Zyklen, PC-Pins; LCSC nennt ca. 0,376 USD bei 1 Stück und 0,292 USD ab 10 | Preisgünstig und für eine eigene gedruckte Kappe geeignet; bevorzugter Budgetkandidat. Mindestlast ist nicht angegeben und muss durch Pull-up/Pull-down sowie Kontaktqualifikation berücksichtigt werden. |
| Omron B3F-1000-Serie | z. B. `B3F-1000`, [Datenblatt](https://datasheet.lcsc.com/datasheet/pdf/9be52e592702e0fadbb2cd2dc347ed83.pdf) | SPST-NO, THT, 6 × 6 mm; silberplattierte Kontakte; 0,98 N/100 gf Variante; verschiedene Betätigerhöhen; Omron-Datenblatt führt 10 µA bei 1 V als Referenz-Mindestlast und Varianten bis 1.000.000 Zyklen | Sehr gute Kontakt-/Lebensdauerbasis; exakte MPN für Betätigerhöhe und Lebensdauer festlegen, ca. 0,5–2 EUR/St. budgetieren. |
| E-Switch | `TL3301SPF100RG`, [LCSC C6284929](https://www.lcsc.com/product-detail/C6284929.html) | SPST-NO, SMD, 4,5 × 4,5 mm, 100 gf, ca. 0,55 mm Weg; keine direkte Kabelmontage, daher zusätzliche kleine Trägerplatine oder flexible Verdrahtung nötig | Elektrisch passend, aber widerspricht der Vorgabe „keine zusätzliche Platine, sofern nicht erforderlich“. Nur für sehr flache Bauform. |
| CUI Devices | `TS02-66-170-BK-100-LCR-D`, [LCSC C4364922](https://www.lcsc.com/product-detail/C4364922.html) | SPST-NO, THT, 6 × 6 mm, ca. 1,7 N, 100.000 Zyklen, 50 mA; Variante mit anderer Bauhöhe/Geometrie | Mechanisch robuster fühlbar, aber mit höherer Betätigungskraft; gute Alternative, wenn der Taster durch eine Kappe betätigt wird. |

Für den Taster sind keine hohen Ströme erforderlich. Die Firmware muss die
Zeitfenster für kurz/3 s/10 s entprellen und exklusiv auswerten; das ist eine
Firmwareanforderung und kein Grund für einen speziellen Mehrfachkontakt.

## 4. Steckverbinder und Kabel

| System | Beispielteile | Eigenschaften | Bewertung für M12 |
|---|---|---|---|
| JST-PH 2,0 mm | PCB: `B2B-PH-K-S(LF)(SN)` bzw. 3-/6-polige Varianten; Kabelgehäuse `P13.5`-Serie und `SPH-002T-P0.5S`; [PH-Datenblatt](https://www.mouser.com/catalog/specsheets/JST_B2B_PH_SM4_TB_LF_SN_ePH.pdf) | Verriegelnd/verpolungssicher, 2,0-mm Raster, THT-Header verfügbar; 2-poliger Header ca. 5,9 mm breit; vorkonfektionierte Leitungen im Zubehörmarkt verfügbar | Bevorzugt: klein genug, gut verfügbar, drei Polzahlen ermöglichen Kodierung 2/3/6. Für jede Bedieneinheit separate Leitungslänge und Zugentlastung vorsehen. |
| JST-XH 2,5 mm | PCB: `B2B-XH-A`/`B3B-XH-A`/`B6B-XH-A`; [Geometrieübersicht](https://xemstudio.com/objects/jst-connectors/) | Größer, sehr günstig, viele fertige Kabel/Kits, 2,5-mm-Raster; gut manuell steckbar | Günstigste Lösung und für gedruckte Halterungen bequem, aber mehr Bauraum. Kandidat für Variante A. |
| JST-GH 1,25 mm | PCB: `BM02B-GHS-TBT`, [DigiKey](https://www.digikey.com/en/products/detail/jst-sales-america-inc/BM02B-GHS-TBT/807800) | Sehr kompakt, verriegelnd, SMT/THT-Optionen; höhere Konfektionierungs- und Beschaffungskosten | Für enge Gehäuse gut, für Handkonfektionierung und Reparatur weniger komfortabel. |
| Molex PicoBlade 1,25 mm | Header `53047-0210` (2-polig), Kabelgehäuse `51021`; [Molex-Datenblatt](https://www.molex.com/content/dam/molex/molex-dot-com/en_us/pdf/datasheets/987651-3691.pdf) / [Mouser](https://www.mouser.com/en/ProductDetail/Molex/53047-0210) | Verriegelnd, 1,25 mm, 1 A bzw. 0,8 A bei 32 AWG; Mouser nennt für den 2-poligen Header 0,18 USD bei 1 und 0,155 USD bei 10 | Technisch gut, aber passende vorkonfektionierte Kabel und manuelle Crimpung sind aufwendiger; Alternative zu GH. |

### Anschlusscodierung

Ein gemeinsames System ist weiterhin sinnvoll. Für die Verwechslungssicherheit
wird nicht nur auf die Gehäusefarbe vertraut:

* Bluetooth: 2-polig, Signal und GND.
* WLAN: 3-polig, Signal, GND und unbestückte Reserve-/Kodierader.
* Hauptschalter: 6-polig, falls beide DPDT-Pole herausgeführt werden.

Die endgültige Polzahl des Hauptschalters hängt von der späteren Power-/Recovery-
Beschaltung ab. Die M12-Auswahl darf deshalb nicht behaupten, dass alle sechs
Leitungen zwingend benötigt werden.

## 5. Varianten und Kosten

Die folgenden Werte sind Budgetschätzungen pro Tastatur, in EUR, inklusive
anteiliger USt./Versand/Bestückungsreserve. Sie sind keine Händlerangebote.
Kabel, Gegenstecker und kleine Befestigungsteile sind enthalten; eigene
3D-Druckteile nicht. Für zehn Tastaturen ist der Materialwert näherungsweise
mit zehn zu multiplizieren; Versandstaffel und Mindestbestellmengen können
abweichen.

| Variante | Auswahl | Schätzung je Tastatur | Schätzung für 10 | Einordnung |
|---|---|---:|---:|---|
| A – günstigste geeignete | preisgünstiger DPDT-ON-OFF-ON-Import/TE-MHS, einfacher MHS-/XH-WLAN-Schalter, CUI-100-gf-Taster, JST-XH 2/3/6-polig, konfektionierte Leitungen | **ca. 3,5–5,0 EUR** | **ca. 35–50 EUR** | Ziel 3 EUR wird voraussichtlich knapp verfehlt; nicht durch Weglassen von Schutz- oder Steckerteilen erzwingen. |
| B – bevorzugt | TE MHS22304 + MHS12204, CUI TS11-674-43-BK-100-RA-D oder Omron B3F-1000, JST-PH 2/3/6-polig, kurze konfektionierte Leitungen, gedruckte Kappen/Halter | **ca. 5–8 EUR** | **ca. 50–80 EUR** | Beste Balance aus Austauschbarkeit, definierter Mechanik, Kodierung und Kosten. |
| C – hochwertiger | C&K 1203M2S3… + C&K 1101M2S3… oder gleichwertige Industrievarianten, Omron-Variante mit qualifizierter Lebensdauer, JST-GH/PicoBlade, bessere Zugentlastung und Befestigung | **ca. 12–25 EUR** | **ca. 120–250 EUR** | Mehrpreis nur sinnvoll, wenn Bediengefühl, Lebensdauer oder Platzbedarf im Prototyp nachgewiesen wichtig sind. |

Die erwartete Überschreitung des M12-Zielwerts ist gegenüber REQUIREMENTS.md
und der 75-EUR-Gesamtzielsetzung ausdrücklich auszuweisen. Das M12-Ziel darf
nicht durch unbestückte Gegenstecker, unkonfektionierte Leitungen oder fehlende
Versand-/USt.-Anteile schöngerechnet werden.

## 6. Offene Qualifikation vor Auswahl

1. G-Switch SK-23D07 und SK12D07 sowie die gewählte DP3T-/DPDT-Variante auf
   Kontaktschema, Mindestlast, tatsächliche
   Betätigerlänge, Break-before-make, Verfügbarkeit in Einzel-/10er-Mengen
   und vollständige Herstellerdatenblattangabe prüfen.
2. Mindestlast und Kontaktstabilität des Bluetooth-Tasters mit dem geplanten
   3,3-V-Eingang, Pull-up/Pull-down und ESD-Konzept testen.
3. Drei gedruckte Kappenvarianten auf ausreichenden Hub, Seitenkräfte und
   unbeabsichtigtes Verkanten prüfen.
4. Kabelzugentlastung, Steckzyklen im Gehäuse und Verwechslungsprüfung der
   2-/3-/6-poligen Anschlüsse mit realen Musterteilen qualifizieren.
5. Für den Hauptschalter den schnellen Weg ON→OFF→RECOVERY mit geladenen
   Kondensatoren erst in der späteren M05/M07-Ausarbeitung prüfen; M12 legt
   keine endgültige Schaltung fest.

## Quellenhinweise

Die verlinkten Hersteller-/Distributordatenblätter liefern die technischen
Werte. Händlerpreise und Lagerstände sind stichtagsabhängig; die im Dokument
genannten Preisbereiche sind deshalb als Schätzung markiert. Nicht belegte
Mindestlasten, genaue Lieferzeiten und JLCPCB-Basic-/Extended-Status wurden
nicht ergänzt.
