# M05/M07 Energieversorgung und Ausfallwarnung R6

Stand: 11.12.2026. Recherche- und Arbeitsstand, kein Schaltplan und keine Fertigungsfreigabe. `REQUIREMENTS.md` hat Vorrang.

## Ergebnis

Variante A ist technisch machbar, aber nicht mit einem einzelnen Power-MUX:
TPS2120/TPS2121 wählen zwischen zwei Eingängen und sind kein Nachweis einer
Dreiquellen-Leistungsaddition. Der bevorzugte Arbeitsentwurf ist ein
gemeinsamer 5-V-Zwischenbus mit drei separat geschützten Pfaden:

```text
USB-Daten 5 V ── eFuse/UVOV/ILIM/RCB ─┐
USB-Power 5 V ── eFuse/UVOV/ILIM/RCB ──┼─ 5-V-Bus ── 3,3-V-Wandler ── Last
6×AA ── OV/UV/NTC/Latch ── Batterie-Wandler ──┘
```

Die USB-Pfade teilen den Bedarf durch Spannungs- und Strombegrenzungen; eine
Firmware-Priorität darf nur zulässige Stromlimits freigeben, nicht die
hardwareseitige Rückstrom- oder Überstromsicherheit ersetzen. Der Batterie-
Support bleibt eine Qualifikations- und Firmwareoption.

## Bauteilkandidaten

| Funktion | Kandidat | Daten / Bewertung |
|---|---|---|
| USB-/Bus-eFuse | TI TPS25947xx, LCSC-Referenz C3662789 für TPS259472ARPWR | 2,7–23 V, 5,5-A-Klasse, 28 mΩ, Strombegrenzung, UV/OV, Softstart, thermische Abschaltung, Verpolungs- und echte Rückstromsperre. Für 5-V-USB geeignet, Kosten/Bestückungsstatus prüfen. |
| Zentraler Wandler | TI TPS63070RNMR, LCSC C109322 | 2–16 V Eingang, 2-A-Ausgang in den spezifizierten Bedingungen, bis 95 %, typ. 50 µA Ruhestrom, Power-good und Lasttrennung. Geeignet für 4,0–6,4 V Batterie direkt auf 3,3 V; 2-A-Lastprofil qualifizieren. |
| 2-zu-1-Vergleich | TI TPS2121 | 2,8–22 V, interner FET, 1–4,5 A Stromlimit, Priorität und Rückstromsperre; nur zwei Eingänge, daher Variante B/C, nicht A. |
| Überwachung | TI TLV3012B | 1,65–5,5 V, integrierte 1,242-V-Referenz, max. 3,1 µA bei B-Version, Push-Pull. Für NTC-/Pack-UVLO-/Warnlogik geeignet; kein Zellmonitor. |
| M07-Signalgeber | INGHAi GSC1230YB-3V4000, LCSC C255333 | passiver Piezo, 3 V, 4 kHz, LCSC-Angabe 3 mA. FUET-1030-3V bleibt Alternative; Lautstärke und Strom praktisch verifizieren. |

## Variantenvergleich

| Variante | Architektur | Vorteil | Nachteil | Arbeitskosten je Gerät* |
|---|---|---|---|---:|
| A | 3× TPS25947-Pfad auf 5-V-Bus, Batterie über TPS63070, gemeinsamer 3,3-V-Wandler | echte gleichzeitige Leistungsaddition mit RCB/ILIM je Quelle | Stromaufteilung und Thermik müssen gemessen werden | ca. 8–13 EUR |
| B | 2× USB auf 5-V-Bus, Batterie nur als Alternative über TPS2121 | einfacher, USB-Leistung addierbar | Batterie unterstützt USB nicht | ca. 5–8 EUR |
| C | TPS2121 als priorisierte Einzelquelle | kleinste Topologie | keine Leistungsaddition, Umschalttransient | ca. 3–6 EUR |

\* Schätzung aus ICs, Passivteilen, Steckern und Bestückungsanteil; keine verifizierte Landed-Cost. Batteriehalter, Batterien und Pyramide bleiben außerhalb des 75-EUR-Ziels.

Variante A ist der technische Referenzentwurf, B die wirtschaftliche Rückfall-
architektur. C erfüllt die Priorität, aber nicht den Wunsch nach Addition.

## Batteriepfad und Messung

Sechs AA-Zellen in Reihe werden als vorläufige elektrische Planungsbasis
behandelt. 6,0–9,6 V aus 1,0–1,6 V je Zelle sind nur illustrative
Arbeitswerte; Pack- und Lastgrenzen, Chemie, Temperatur, Alterung und
Leitungsabfall sind offen. Pack-ADC, zwei isoliert montierte 10-kΩ-NTCs und
hardwareseitige UV/OV-/Übertemperaturabschaltung werden vorgesehen.

Die frühere 4S-Arbeitsgrenze 4,0–6,4 V bleibt als historischer Vergleich
erhalten und wird nicht als 6S-Nachweis verwendet. Sechs 4,2-V-Li-Ionen-Zellen
führen bei Fehlbestückung zu 25,2 V; Eingangsschutz, Wandler-SOA,
Spannungsreserve, Messpfade, Zellüberwachung und NTC-Abdeckung sind bis zu
diesem Fall zu prüfen. 24 V ist dafür kein ausreichender oberer Testwert.

Eine Einzelzellmessung aller sechs Zellen ist laut aktueller Anforderung
bevorzugt, aber noch nicht als Schaltung festgelegt; ADC-/Stecker-/Schutzaufwand
und mögliche Messpfad-Entladung sind offen. Umpolung und Mischbestückung sind
separate Sicherheitsprüfungen. Die Batterieabschaltung muss unabhängig vom ESP32 latchen
und erst nach OFF→ON zurücksetzen; periodisches Wiedereinschalten ist verboten.

Für jede Quelle werden Spannung, Strom und Power-good/Limit-Status erfasst.
Der Batteriepfad ergänzt Packspannung, NTCs, Latch-Grund und aktive
Batterieunterstützung. Eine Prozentanzeige wird daraus nicht abgeleitet.

## USB und Lastregelung

Jeder USB-C-Eingang erhält die qualifizierte Sink-Beschaltung für USB-Default-
Strom bzw. CC; USB-PD bleibt aus. Die 3-A-Angabe wird nicht als verfügbar
angenommen: CC-Angebot, Enumeration, Suspend, Hub, Kabelabfall und Powerbank-
Abschaltung begrenzen den zulässigen Strom. Firmware-Limits liegen unter dem
hardwareseitigen ILIM.

Der zentrale 3,3-V-Wandler wird vorläufig auf 2 A Entwicklungsziel mit
Transientenreserve ausgelegt. SD-Karten werden nacheinander freigegeben; bei
Quellenverlust werden zuerst WLAN/NFC/Audio und danach optionale Kartenlasten
reduziert.

## M07-Ausfallwarnung

Der Warnpfad wird aus der überwachten Gesamtversorgung gespeist, aber hinter
einer eigenen Sperrdiode beziehungsweise einem entkoppelten Ladeschalter. Ein
TLV3012B erkennt den Abfall; ein separates OFF-Signal unterdrückt den Warnton
bei bewusstem Ausschalten. Ein diskreter Transistor oder Logic-Level-MOSFET
schaltet den Signalgeber; ESP32, MAX98357A und Firmware werden nicht benötigt.

Rechenansatz für den aktiven 3-V-Piezo mit 3 mA:

```text
E ≈ V · I · t = 3 V · 3 mA · 1 s = 9 mJ
C ≥ I · t / ΔV
```

Bei zulässigem Abfall von 3,3 auf 2,7 V ergibt das 5 mF ideal. Mit 20 %
Kapazitätsreserve, ESR-/Temperaturreserve und Toleranz wird vorläufig 6,8 mF
angesetzt. Für 0,5 s halbiert sich der Idealwert ungefähr. Das ist eine
Auslegungshypothese: Lautstärke, Startspannung, Einschaltstrom, echte
Kapazität, Leckstrom und Ladezeit müssen gemessen werden. Ein gewöhnlicher
Kondensator wird gegenüber einem Superkondensator bevorzugt.

## Offene Nachweise

- 3-Pfad-Stromteilung mit 5-V-Kabelabfall, ILIM und allen sieben Quellenkombinationen; keine Rückspeisung.
- TPS63070-Thermik und Regelstabilität bei SD-, WLAN- und Audio-Lastspitzen.
- Batterie-OV/UV-SOA bei mindestens 25,2 V Fehlbestückung mit sechs 4,2-V-Zellen; 24 V ist kein ausreichender oberer Testwert; NTC-Kurzschluss/Unterbrechung; Latch ohne Firmware.
- USB-C-CC, Hub, Suspend und Powerbank-Abschaltung.
- M07-Warnschwelle, bewusster OFF, schneller Quellenwechsel, 0,5–1 s Hörbarkeit, Pufferleckstrom und Wiederaufladezeit.
- JLCPCB Basic/Extended, reale Staffelpreise, Versand und österreichische USt.

## Quellen

- [TI TPS25947 Produktseite und Datenblatt](https://www.ti.com/product/TPS25947)
- [TI TPS63070 Datenblatt](https://www.ti.com/lit/ds/symlink/tps63070.pdf)
- [TI TPS2121 Datenblatt](https://www.ti.com/lit/ds/symlink/tps2121.pdf)
- [TI TLV3012 Produktseite](https://www.ti.com/product/TLV3012)
- [LCSC GSC1230YB-3V4000 C255333](https://www.lcsc.com/product-detail/C255333.html)
- [LCSC TPS63070 C109322](https://www.lcsc.com/category/1029.html)
## Ergänzende bestätigte Arbeitsanforderungen

Die priorisierte Addition aller drei Quellen ist funktional verbindlich: USB-Daten vor USB-Strom vor Batterie; reine Umschaltung ist keine Erfüllung. Beide USB-Pfade werden für 5 V/3 A dimensioniert, tatsächlich aber nach USB-Freigabe und Hardware-ILIM betrieben. Die Batterieunterstützung soll abschaltbar und die Reduzierung adaptiv untersuchbar sein. Für den Batteriehalter sind zwei bedrahtete 10-kΩ-NTCs, optional vier, mit Abschaltung bei Übertemperatur und Sensordefekt vorgesehen. Einzelzellmessung aller sechs Zellen ist bevorzugt, manuelle Chemiewahl ausgeschlossen.

Der M07-Kostenpunkt unterscheidet aktiven und passiven Piezo; bei passiver Ausführung wird ein möglicher Oszillator separat gezählt.
