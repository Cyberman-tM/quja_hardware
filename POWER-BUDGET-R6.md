# quja' · Strom- und Leistungsbudget R6

Stand: 12.12.2026. Arbeitsbudget für die Dimensionierung, keine Messwerte. Herstellerwerte und
realistische Spitzen werden getrennt geführt; die große Unsicherheit sind
gleichzeitige SD-Anläufe, WLAN und Audio.

| Verbraucher | Ebene | typisch/aktiv | Auslegungsspitze | Status |
|---|---:|---:|---:|---|
| ESP32-S3 + Flash/PSRAM | 3,3 V | 80–180 mA | WLAN-RF ca. 300–350 mA | Datenblatt-/Messprofil festlegen |
| BLE-Tastatur | 3,3 V | 20–80 mA gemittelt | ca. 130 mA RF-Nähe | profilabhängig |
| Scan-MCU + M04-LED-Treiber | 3,3 V | 5–25 mA zuzüglich LED-Last | ca. 40 mA zuzüglich LED-Last | STM32G030K8T6 bevorzugt; SN74LVC595A/OE-PWM bevorzugt, LED-Ströme offen |
| NFC-Modul | 3,3 V | 25–100 mA | bis ca. 180 mA Auslegungsreserve | Modultest erforderlich |
| microSD, je Karte | 3,3 V | 20–65 mA | ca. 200 mA vorläufig | drei Karten, gemeinsamer SPI; nicht gleichzeitig starten |
| Audio/MAX98357A | bevorzugt 3,3 V | 2,4 mA idle plus Last | 150–350 mA bei kurzem Ton | Lautsprecher, Lautstärke und 3,3-V-Betrieb messen |
| Regler/Schutz/sonstige | 5/3,3 V | 10–40 mA | 60 mA | konkrete MPN fehlt |

Konservative Summen: Bluetooth/Matrix/Status etwa 0,25 A bei 3,3 V; WLAN
mit einer Karte und Audio etwa 0,75–1,0 A; drei gleichzeitig aktivierende
Karten können kurzfristig bis zu etwa 0,6 A bei 3,3 V verlangen. Daraus folgt
für 3,3 V eine vorläufige Reglerauslegung von mindestens 1,5 A mit transienter
Reserve. Bei 90 % Wandlungswirkungsgrad entsprechen 1,5 A bei 3,3 V rund
1,0 A aus 5 V; USB-Eingänge werden deshalb einzeln strombegrenzt und Karten
nacheinander freigegeben.

Historischer M05-Arbeitswert (überholt): TPS63070 als 3,3-V-Buck-Boost-
Kandidat. Für die aktuelle Akku-Planungsbasis ist dieser Wert nicht
maßgeblich; der aktuelle Arbeitskandidat ist TPS63802DLAR. Variante A nutzt drei getrennte
5-V-eFuse-/Rückstromsperrpfade; eine Leistungsaddition ist erst nach
Stromteilungs- und Thermikmessung nachgewiesen.

M07-Arbeitswert: aktiver 3-V-Piezo ca. 3 mA, 0,5–1 s, vorläufig 6,8 mF
entkoppelter Puffer. Die 5-mF-Idealrechnung bei 3,3→2,7 V wird mit Toleranz,
ESR und Temperaturreserve angesetzt; Lautstärke und reale Kapazität bleiben
Messaufgaben.

## Historische Batteriegrenzen – vorläufige 6S-Planungsbasis

Sechs AA-Zellen in Reihe sind die vorläufige elektrische Planungsbasis. Als
Arbeitsbereich werden zunächst nur illustrativ 6,0–9,6 V aus 1,0–1,6 V je
Zelle verwendet; Zellchemie, Last, Temperatur, Alterung und Leitungsabfall
sind noch nicht qualifiziert. Diese Werte sind keine garantierten Last- oder
Abschaltgrenzen und ersetzen keine Zell-/Packmessung.

Die bisherige 4S-Annahme 4,0–6,4 V ist als historischer Arbeitsstand zu
behandeln und nicht auf 6S zu übertragen. Sechs vollständig geladene
4,2-V-Li-Ionen-Zellen ergäben 25,2 V. Eingangsschutz, Wandlergrenzwerte,
SOA, Messpfad, Zellüberwachung und NTC-Abdeckung müssen daher mindestens bis
zu diesem Fehlbestückungsfall neu qualifiziert werden; 24 V ist kein
ausreichender oberer Testwert mehr. 14500-/Lithium-Fehlbestückung darf nicht
allein durch Firmware behandelt werden.

## Lastmanagement

1. Grundversorgung und Matrix starten.
2. Drei SD-Karten einzeln mit PGOOD/BUSY-Abstand initialisieren.
3. NFC, WLAN und Audio nur bei ausreichendem Quellenbudget aktivieren.
4. Bei Quellenverlust zuerst Audio/NFC/WLAN und danach Kartenfreigaben
   geordnet reduzieren; USB-/SD-Transaktionen nicht blind abbrechen.

Messaufgaben: ESP32-RF-Pulsprofil, SD-Kartenklasse, NFC-Modul, Verstärker-
Lautstärke, Reglerwirkungsgrad, 5-V-Kabelabfall, Batterie-Innenwiderstand,
Kondensatorpuffer und 24-V-Fehlbestückungstest.
## Historische Ergänzende M05-Funktionsziele

Diese Dreiquellen-/AA-Angaben sind historisch. Sie werden nicht als aktueller
Planungsstand fortgeschrieben.

## M05 – aktuelles Akku-Lastbudget und Nachweisgrenzen

Die aktuelle Planungsbasis ist ein gemeinsamer USB-C-Daten-/Energieanschluss
plus austauschbarer geschützter 1S-Pack. LiFePO₄ ist bevorzugt, Li-Ion bleibt
Rückfalloption. Ein separater USB-Stromeingang, sechs AA-Zellen und die frühere
Dreiquellen-Addition sind historische Referenzen.

| Betriebsfall | Zulässige Verbraucher / Arbeitswert | Vorläufige Leistungsrechnung | Nachweisgrenze |
|---|---|---:|---|
| Akku-only Grundbetrieb | BLE, WLAN/Web, Matrix, Status, Audio und NFC verfügbar; Pyramidenbetrieb Untersuchungsziel | bisher ca. 0,25 A bei 3,3 V = 0,825 W ohne Zusatzlasten; Packstrom parametrisch `Ipack = 3,3 V × Iload /(η × Vpack)` | 15-dBm-WLAN, NFC, Audio, Laufzeit, Pack-Minimalspannung und η messen |
| USB-only/USB-Budget | USB-Datenbetrieb; Ladeleistung nur aus verbleibender zulässiger USB-Leistung | `PUSB = 5 V × IUSB`; Vor-Enumeration/100 mA, konfigurierte Stufe und Suspend getrennt | keine pauschale 500-mA-/3-A-Freigabe; bMaxPower, Messung und Portverhalten prüfen |
| Supplement | USB vor Akku, Akku ergänzt nur bei zulässigem SYS-/Packstrom | bei angenommener η=90 % benötigt 1 A bei 3,3 V etwa 0,73 A aus 5 V oder 1,22 A aus einem 3,0-V-Pack | PowerPath-Regelung, Lastsprung, USB-Verlust, Stromteilung und Thermik messen |
| Zentralziel | 3,3 V / 2 A Dauer plus Transientenreserve bleibt bestehen | 6,6 W Last; bei η=90 % und 3,0 V Pack etwa 2,44 A Packstrom | keine Reduktion der 2-A-Anforderung; Pack-/PCM-/Kabel-/Steckergrenzen nachweisen |

Die 0,25-A-/0,825-W-Angabe ist ein vorhandener vorläufiger Arbeitswert, kein
Messnachweis. Die Beispiele mit 90 % Wirkungsgrad und 3,0 V Packspannung sind
Annahmen zur Skalierung. Eine betriebliche minimale Packspannung, die
Wandler-/Pfadverluste, Transientenreserve und die PCM-Abschaltung einschließt,
ist noch offen.

Ladeanforderungen werden erst nach Packfestlegung abgeleitet: Kapazität,
zulässiger Ladestrom, Ladeschlussspannung, NTC-Fenster, Timer und Ladeverlust.
Der bisherige 2-A-JST-PH-Anschluss ist nicht als ausreichend angenommen. Zu
prüfen sind Kontakt-/Kabelstrom, Pack-PCM-Dauer- und Spitzenstrom,
Temperaturanstieg, Spannungsabfall und Verhalten bei USB-Verlust während
gleichzeitiger Last.

## Aktualisierung D-R6-019 – drei Karten und Puffer (14.12.2026)

Frühere Zwei-Karten-Rechnungen sind hinsichtlich Kartenanzahl überholt.
Je Karte weiterhin vorläufig 20–65 mA aktiv und 200 mA Spitze; drei Karten
60–195 mA aktiv bzw. 600 mA summierte Spitzenannahme. Sequenziell
initialisieren; interne Schreibaktivität kann sich überlappen. Akku-only
umfasst weiterhin NFC; Pyramidenbetrieb bleibt ein Untersuchungsziel.
Verteilte Kondensatorpuffer in der Tastatur
untersuchen, C = Delta-I * t / Delta-V als Idealrechnung; ESR, Toleranzen,
Nachladung, Inrush, Reglerstabilität und sichere Abschaltung nachweisen.
Keine Anrechnung als Dauerleistung; 3,3 V/2 A und unabhängiger M07-Puffer bleiben.

## D-R6-021 – WLAN im Akkubetrieb

WLAN/Web zusätzlich im reinen Akkubetrieb erlaubt, NFC/Pyramide weiterhin
 aus. Bisheriger Arbeitswert 250 mA gilt nur als ungemessener Grundbetrieb
 ohne WLAN, nicht als maximale Akku-only-Last. WLAN-Lastprofile bei maximal
15 dBm einschließlich BLE-Koexistenz und Audio messen; Akkupfad und Laufzeit
neu bewerten. CPU-Takt und Stromgrenzen bleiben offen, Zentralziel 2 A unverändert.

## D-R6-022 – erweiterter Akkubetrieb

NFC im Akkubetrieb zugelassen, Pyramide am Akku als noch zu qualifizierendes
Ziel. Frühere pauschale Ausschlüsse überholt. Grundbetriebswert 250 mA
bleibt lediglich ungemessener Wert ohne Zusatzlasten. Bei drei Karten
600 mA summierte vorläufige Spitzenannahme zusätzlich berücksichtigen;
NFC, WLAN, Audio und gemeinsame Lastprofile sowie Schreibreserve prüfen.
2-A-Zentralziel unverändert. Keine neue Packstromgrenze bestätigt.
