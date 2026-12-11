# Kosten und Beschaffung

Schätzstand 5. Dezember 2026 für Österreich. Eine Tastatur
benötigt **3 bestückte Tastenplatinen, 2 Erweiterungs-FFCs,
3 Controller-FFCs und 2 separate Status-LEDs**. Drei
universelle Platinen liefern zwei 5×5 und ein 5×4-Modul
mit dieser Kabelmenge. Aus dem 20er-Los bleiben zwei Platinen
als Ersatz. Preise für MX-Schalter, Tastenkappen, Gehäuse
und die zentrale Steuerplatine kommen separat hinzu.
Für die drei Gegenbuchsen der Steuerplatine kann bei
unverändertem 10-poligen XUNPU-Typ mit weiteren rund
0,33 USD Material je Tastatur gerechnet werden.

| Platinen | Tastaturen | PCBA und Zustellung brutto | FFC-Teile brutto | Statusset brutto | Gesamt brutto | Je Tastatur |
|---:|---:|---:|---:|---:|---:|---:|
| 15 | 5 | 156,41 € | 25,09 € | 30,00 € | **211,51 €** | **42,30 €** |
| 18 | 6 | 169,26 € | 30,11 € | 36,00 € | **235,37 €** | **39,23 €** |
| 20 | 6 | 177,42 € | 30,11 € | 36,00 € | **243,53 €** | **40,59 €** |

Die Tabelle setzt Sammelversand für die FFCs an. Bei separater
DigiKey-Bestellung unter 75 € kommen gemäß der öffentlichen
österreichischen Zustellseite 25 € netto bzw. 30 € brutto
pro Los dazu. Beim 15er-Los ergibt das rund **48 € je Tastatur**.
Die Preise für den fertigen LED-Kabelsatz und Endlängen der
Controller-FFCs bleiben Angebotspositionen. Die Modellrechnung
verwendet 6 € brutto je Tastatur für beide Anzeigen zusammen
als Mittelwert einer Spanne von 4–10 € inklusive
Konfektionierung und kleiner Montagekomponenten.
[DigiKey Lieferkosten](https://www.digikey.at/de/help-support/delivery-information/delivery-time-and-cost)
· [Kingbright WP937EGW bei Mouser](https://eu.mouser.com/en/ProductDetail/Kingbright/WP937EGW?qs=sGAEpiMZZMusoohG2hS%252B1%2FgL%252BSvkrs%252BYevtTd7wF7t4%3D).

## Bestückungsliste und Economic-Verfügbarkeit

| Ref. | Menge je Platine | Teil | JLC-Klasse | Ansatz je Teil in USD |
|---|---:|---|---|---:|
| SW1–SW25 | 25 | HanElectricity CPG151101S11-16, C41430893 | Economic / Extended | 0,045 |
| D1–D25 | 25 | ST(Semtech) 1N4148W, C81598 | Economic / Basic | 0,012 |
| J1 | 1 | XUNPU FPC-05F-10PH20, C2856798 | Economic / Extended | 0,110 |
| J2, J3 | 2 | XUNPU FPC-05F-6PH20, C2856796 | Economic / Extended | 0,110 |

Alle vier MPN sind öffentlich für Economic und Standard
gelistet. Die Preise sind Kalkulationsansätze. Beim 20er-Los
werden 500 Sockel, 500 Dioden, 20 Zehnpol-Buchsen und
40 Sechspol-Buchsen bestückt. Rechnerisch kommen 10 %
Bestückungsverlust hinzu. Der im Auftrag für dieses Los
verfügbare Bestand, Rollenzuschläge und die exakte
Economic-Freigabe bleiben zu bestätigen.
[JLCPCB C41430893](https://jlcpcb.com/partdetail/HanElectricity-CPG151101S1116/C41430893)
· [JLCPCB C81598](https://jlcpcb.com/partdetail/st_semtech-1N4148W/C81598)
· [JLCPCB C2856798](https://jlcpcb.com/partdetail/XUNPU-FPC_05F10PH20/C2856798)
· [JLCPCB C2856796](https://jlcpcb.com/partdetail/XUNPU-FPC_05F6PH20/C2856796).

## Öffentlich belegbare Preise und Rechenannahmen

- Die öffentliche JLC-Tabelle nennt 8,18 USD Economic-Setup,
  1,53 USD Schablone, 3,07 USD je regulärem Extended-Teil,
  0,0016 USD je SMT-Lötstelle und 8,21 USD Panelgebühr bei
  mehr als einem Design. Berechnet werden drei Extended-Typen
  und 128 Lötstellen pro Platine. Zwei abtrennbare elektrische
  Designs sind als zwei Layouts im gemeinsamen Nutzen
  kalkuliert. Die Summe von 14 € netto enthält die veröffentlichte
  Panelgebühr und einen zusätzlichen PCB-Designaufschlag als
  Planungsreserve. [JLCPCB Gebühren](https://jlcpcb.com/help/article/pcb-assembly-price)
  · [JLCPCB Designzählung](https://jlcpcb.com/help/article/different-design-in-your-pcb-files).
- Je Los netto 16 / 19 / 21 € FR4, 8 € für Ränder und
  DFM-Abstimmung, 35 / 37 / 38 € Fracht und 12 €
  kombinierter Abgaben- und Abfertigungspuffer zuzüglich
  Teile und SMT. Planungswechselkurs 0,89 EUR/USD, 20 %
  österreichischer Standardsatz in der Modellrechnung.
  Der Fertiger muss Rahmen, Lötprofil sowie Einhaltung der
  Preisstaffel bei einem Fertigungsnutzen mit Rändern prüfen.
  [JLCPCB PCBA-Fähigkeiten](https://jlcpcb.com/capabilities/pcb-assembly-capabilities)
  · [Österreichische Steuersätze](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html).
- Als verifizierbare Erweiterungskonfektion GCT
  `05-06-A-0076-A-4-06-4-T`, öffentlich 0,771 € netto ab
  zehn Stück. Für GCT `05-10-A-0076-A-4-06-4-T` rechnet das
  Modell mit 0,88 € netto je 76-mm-Kabel. Beide sind Typ A,
  0,50 mm Raster und 0,30 mm nominale Einsteckdicke.
  Standard-FFC spart eine kundenspezifische Leitungskonfektion.
  [GCT 6-polig](https://www.digikey.at/de/products/detail/gct/05-06-A-0076-A-4-06-4-T/21266265)
  · [GCT 10-polig](https://www.digikey.de/en/products/detail/gct/05-10-A-0076-A-4-06-4-T/21266947).
- Mouser listet die einzelne WP937EGW mit 0,277 € netto
  ab zehn Stück. In der Kalkulation kommen Kabelsatz,
  Verbindungsarbeit, Isolation, Gegenstück und Platzhalter
  für die spätere gedruckte Montage hinzu. Für den konkreten
  vorkonfektionierten Zweier-Kabelsatz liegt kein Anbieterangebot
  vor. [Mouser WP937EGW](https://eu.mouser.com/en/ProductDetail/Kingbright/WP937EGW?qs=sGAEpiMZZMusoohG2hS%252B1%2FgL%252BSvkrs%252BYevtTd7wF7t4%3D).

Die Gesamtkosten und Modellpuffer sind **keine bestätigten
Angebotspreise**. Die physischen Kabel und das Bestückungslos
benötigen bei einer späteren Bestellung die abschließende
Angebotsprüfung.
