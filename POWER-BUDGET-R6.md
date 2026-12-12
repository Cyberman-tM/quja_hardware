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
| microSD, je Karte | 3,3 V | 20–65 mA | ca. 200 mA vorläufig | zwei Karten, gemeinsamer SPI; nicht gleichzeitig starten |
| Audio/MAX98357A | bevorzugt 3,3 V | 2,4 mA idle plus Last | 150–350 mA bei kurzem Ton | Lautsprecher, Lautstärke und 3,3-V-Betrieb messen |
| Regler/Schutz/sonstige | 5/3,3 V | 10–40 mA | 60 mA | konkrete MPN fehlt |

Konservative Summen: Bluetooth/Matrix/Status etwa 0,25 A bei 3,3 V; WLAN
mit einer Karte und Audio etwa 0,75–1,0 A; zwei gleichzeitig aktivierende
Karten können kurzfristig weitere 0,4 A bei 3,3 V verlangen. Daraus folgt
für 3,3 V eine vorläufige Reglerauslegung von mindestens 1,5 A mit transienter
Reserve. Bei 90 % Wandlungswirkungsgrad entsprechen 1,5 A bei 3,3 V rund
1,0 A aus 5 V; USB-Eingänge werden deshalb einzeln strombegrenzt und Karten
nacheinander freigegeben.

M05-Arbeitswert: TPS63070 als 3,3-V-Buck-Boost-Kandidat, 2-A-Ziel mit
qualifizierter transienter Reserve. Variante A nutzt drei getrennte
5-V-eFuse-/Rückstromsperrpfade; eine Leistungsaddition ist erst nach
Stromteilungs- und Thermikmessung nachgewiesen.

M07-Arbeitswert: aktiver 3-V-Piezo ca. 3 mA, 0,5–1 s, vorläufig 6,8 mF
entkoppelter Puffer. Die 5-mF-Idealrechnung bei 3,3→2,7 V wird mit Toleranz,
ESR und Temperaturreserve angesetzt; Lautstärke und reale Kapazität bleiben
Messaufgaben.

## Batteriegrenzen – vorläufige 6S-Planungsbasis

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
2. Maximal zwei SD-Karten einzeln mit PGOOD/BUSY-Abstand initialisieren.
3. NFC, WLAN und Audio nur bei ausreichendem Quellenbudget aktivieren.
4. Bei Quellenverlust zuerst Audio/NFC/WLAN und danach Kartenfreigaben
   geordnet reduzieren; USB-/SD-Transaktionen nicht blind abbrechen.

Messaufgaben: ESP32-RF-Pulsprofil, SD-Kartenklasse, NFC-Modul, Verstärker-
Lautstärke, Reglerwirkungsgrad, 5-V-Kabelabfall, Batterie-Innenwiderstand,
Kondensatorpuffer und 24-V-Fehlbestückungstest.
## Ergänzende M05-Funktionsziele

Die funktionale Zielvorgabe ist die gleichzeitige Leistungsaddition aller drei Quellen mit Priorität USB-Daten > USB-Strom > Batterie; reine Umschaltung genügt nicht. Beide USB-Eingänge werden für 5 V/3 A ausgelegt, ohne USB-PD, aber mit Begrenzung auf die tatsächlich freigegebene USB-Leistung. Die Simulation verwendet 3,3 V/2 A als Dauerziel plus Transientenreserve. Quellenstrom und Quellenspannung sind für alle drei Pfade zu messen. Adaptive Batteriereduzierung, zwei bedrahtete 10-kΩ-NTCs (optional vier), Sensordefekterkennung und hardwareseitige Latch-Abschaltung bleiben zu qualifizieren. Der Batteriehalter zählt zum 75-EUR-Ziel; Batterien und Powerbank nicht.
