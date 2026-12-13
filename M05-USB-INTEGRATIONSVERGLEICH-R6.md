# M05 – AP2a: begrenzter Integrationsvergleich USB/Ladecontroller

Stand: 13.12.2026. Vergleich ausschließlich zweier USB-/Ladecontroller-
Integrationen. Keine Bauteil- oder Architekturfreigabe; der bestehende
KiCad-Entwurf bleibt unverändert.

## Ergebnis in Kürze

Variante B mit `MAX77787HEWX+` ist die plausiblere Integrationsbasis für eine
weitere gemeinsame Auswahl: CC, BC1.2, AICL, USB-Eingangsstrombegrenzung,
STBY, CHGENB, PowerPath und die 3,60-V-LiFePO₄-Option liegen in einem
Controller. Sie bleibt **BLOCKIERT**, weil der 500-mA-Default des MAX77787
keine hardwareseitige 100-mA-Grenze beweist und USB-/Suspend-/Ladesperren
noch praktisch nachzuweisen sind.

Variante A ist in der genannten Form nicht integrationsplausibel: Der
MAX77757 besitzt autonome CC-Sink-Erkennung und Rd; der TUSB320 im UFP-Modus
präsentiert seinerseits ständig Rd auf beiden CC-Leitungen. Beide dürfen
nicht ohne nachgewiesene Rollen-/Abschaltarchitektur parallel an CC1/CC2
angeschlossen werden. Ein TUSB320-Ausgang ersetzt außerdem weder die
USB-2.0-Datenzustände noch die MAX77757-BC1.2-/D+/D−-Umschaltung.

## Datenblattbasis

- [MAX77757 Datenblatt Rev. 2](https://www.analog.com/media/en/technical-documentation/data-sheets/max77757.pdf): `MAX77757HEFG360+` ist die LiFePO₄-/3,60-V-H-Variante; das IC integriert CC-/BC1.2-Erkennung, AICL, Reverse Blocking und bis zu 3 A CHGIN-Eingangslimit. CHGIN-UVLO liegt typisch bei 4,7 V, die AICL-Regelung typisch bei 4,5 V.
- [MAX77787 Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/max77787.pdf): `MAX77787HEWX+` ist die LiFePO₄-/3,60-V-H-Variante mit CC-/BC1.2-Erkennung, AICL, `STBY`, `CHGENB`, `INLIM`, PowerPath und True-Disconnect. Der Eingang ist mit 4,5–13,4 V und maximal 3,0 A spezifiziert.
- [TUSB320 Datenblatt Rev. F](https://www.ti.com/lit/ds/symlink/tusb320.pdf): Im UFP-Modus präsentiert der Baustein ständig Rd auf beiden CC-Pins; Rp-Stufen werden über OUT1/OUT2 oder I²C gemeldet. Dynamische Änderungen erfordern eine erneute Aktualisierung.
- [FUSB303B Datenblatt](https://www.onsemi.com/pdf/datasheet/fusb303b-d.pdf): bestätigt autonome Sink-/Source-/DRP-/Dead-Battery-CC-Logik, ist aber keine dritte AP2a-Variante.

## Variantenvergleich

| Merkmal | A: MAX77757 + TUSB320 + TPS25200 | B: MAX77787 + notwendige externe USB-Komponenten |
|---|---|---|
| Controller | `MAX77757HEFG360+`, 3,60-V-LiFePO₄ | `MAX77787HEWX+`, 3,60-V-LiFePO₄ |
| CC-/Rd-Eigentümer | Konflikt: MAX77757 integriert CC/Rd; TUSB320 UFP ebenfalls Rd | MAX77787 alleiniger CC-/Rd-Eigentümer |
| BC1.2/DCD/AICL | integriert, aber D+/D−-MUX-/Dateninteraktion bleibt | integriert; D+/D−-Datenpfad trotzdem qualifizieren |
| Default-Strom | MAX77757 intern mindestens 500 mA; TPS25200 könnte extern begrenzen | MAX77787 Default 500 mA; `RINLIM` ist für unbekannte Adapter, kein 100-mA-Nachweis |
| Rp 1,5/3 A | TUSB320 meldet, MAX77757 erwartet aber eigenen CC-/Datenpfad | MAX77787 erkennt 500 mA/1,5 A/3 A autonom |
| Suspend | TUSB320 liefert keine USB-2.0-Suspend-/Enumeration-Zustände | `STBY` schaltet DCDC CHGIN→SYS aus und reduziert CHGIN-Strom |
| Ladefreigabe | kein `STBY`/`CHGENB`/`INLIM` am MAX77757; THM/ENBST/INOKB reichen nicht für Zustandsbudget | `CHGENB` kann Laden sperren, `STBY` unterstützt Suspend; NTC-/Latch-Schutz bleibt nötig |
| Extra-Bauteile | TUSB320, TPS25200, ILIM-/EN-Logik, ESD und Daten-/MUX-Nachweis | ESD, VBUS_DET, NTC-Latch und Passivteile; TPS25200 nur bei zusätzlicher Default-Grenze |
| Bewertung | **nicht plausibel ohne neue CC-Rollenarchitektur** | **plausibler Arbeitskandidat, aber blockiert** |

### Variante A – Integrationsgrenze

Theoretisch könnte TUSB320 alleiniger CC-Sensor werden, während MAX77757-CC
offen bleiben und TUSB320-Ausgänge den TPS25200 steuern. Das umgeht jedoch die
MAX77757-CC-Automatik und benötigt einen separaten Nachweis für Legacy-DCP,
BC1.2, DCD-Timeout, AICL, USB-Datenpfad und Defaultverhalten. Der
MAX77757-Datenblattfall „USB-related pins offen“ beschreibt eine Nicht-USB-
Stromquelle und ist kein Nachweis für diese kombinierte USB-Architektur.
Variante A wird deshalb nicht in KiCad überführt.

### Variante B – Integrationsvorteil und Grenze

MAX77787 kann CC/BC1.2/AICL autonom auswerten und stellt mit `STBY` und
`CHGENB` die betrachteten externen Steuerschnittstellen bereit. `INLIM` ist
aber kein frei dynamischer allgemeiner Stromsteller: Bei unbekannten Adaptern
gilt der Widerstandswert, bei erkannten Quellen bestimmen D+/D−- und
CC-Erkennung das Limit. Die Tabelle beginnt beim unbekannten Adapter und beim
SDP mit 500 mA. Tatsächliche 100-mA-Aufnahme und unabhängige Schutzgrenze
bleiben daher getrennt zu behandeln. Ein externes TPS25200 ist nur bei
bestätigtem Bedarf an dieser zusätzlichen Grenze erforderlich.

## Zustandstabelle

| Zustand | Tatsächliche Entnahme | Controllergrenze | Schutz-/Freigabeprüfung | Status |
|---|---:|---|---|---|
| Reset/fehlende Firmware/USB-Default | Ziel ≤100 mA, Wunschziel | A/B intern 500 mA-Klasse | Hardware-Default, keine hohe Freigabe | offen |
| USB 2.0 konfiguriert | nach Hostfreigabe | SDP/CC-Erkennung | ESP32-USB-Zustand und Lastprofil | messen |
| dekonfiguriert/Suspend | porttypabhängig | B: `STBY`; A: externe Logik | VBUS_DET, sicher niedriger Zustand | messen |
| Rp default / 1,5 A / 3 A | höchstens angekündigte Reserve | B nativ; A Konflikt | externe Grenze darf niedriger sein | offen |
| Legacy-DCP / A-auf-C / Power-only | Quellenverhalten beachten | BC1.2/unknown | keine Freigabe aus fehlender Enumeration | messen |
| USB-only ohne Akku | nur zulässige Systemlast | wie oben | PowerPath/Systemstart, kein Pendeln | offen |
| Akku/Supplement | USB priorisiert, Akku ergänzt | AICL/Ladecontroller | Pack-/PCM-/NTC-Schutz unabhängig | messen |
| OFF/RECOVERY/VBUS-Verlust | Recovery nur USB; keine Rückspeisung | CHGIN-UVLO/AICL | VBUS_DET, STBY/ENBST, Reset | offen |

## Was entfällt beziehungsweise bleibt

Bei B kann U7 als separater CC-Komparator entfallen, sofern MAX77787 alleiniger
CC-Eigentümer wird. U8 darf dadurch nicht automatisch entfallen: Enumeration,
Suspend, Reset-safe Freigabe, VBUS-Verlust und eine mögliche TPS25200-
ILIM-Schaltung brauchen weiterhin eine nachgewiesene Hardware-Schnittstelle.

In beiden Varianten bleiben ESD/TVS, USB-Stecker, VBUS_DET, Inrush-/Kurzschluss-
/OVP-/Rückstromnachweis, `ENBST`-Low, CHG-KILL-/NTC-Latch, Packschutz,
Mess-Shunts und der USB-Datenpfad beziehungsweise dessen belastbarer Wegfall
offen. Keine Schutzfunktion wird gestrichen.

## Kosten bei zehn Stück

[LCSC-Produktseite MAX77757HEFG360+](https://www.lcsc.com/product-detail/C25108177.html)
weist als Momentaufnahme 7,5196 USD/Stück bei zehn
`MAX77757HEFG360+` aus. TUSB320, TPS25200, ESD, zusätzliche
Passiven, Montage, Gehäuse-/Bestückungsrisiko, Versand und Steuern fehlen.
Für Variante B liegt kein belastbarer Zehnerpreis für `MAX77787HEWX+` vor;
WLCSP-Bestückung, ESD, Passiven, optionale TPS25200-Stufe, Montage, Versand
und Steuern fehlen ebenfalls. Fehlende Positionen werden nicht als 0 EUR
angesetzt; eine belastbare Gesamtsumme ist daher noch nicht möglich.

Qualitativ ist A durch TUSB320, zusätzliche CC-/ILIM-Logik und die ungelöste
Rollenarchitektur voraussichtlich komplexer. B spart den CC-Controller und
voraussichtlich U7, kann wegen WLCSP-/Bestückungsrisiko und einer möglichen
externen Default-Begrenzung aber nicht ohne Angebot als günstiger behauptet
werden.

## Blocker und spätere Tests

1. MAX77787HEWX+ mit LiFePO₄-/3,60-V-Konfiguration, USB-C Default/Rp 1,5 A/
   Rp 3 A, BC1.2 DCP/CDP/SDP, A-auf-C, Powerbank und unknown adapter testen.
2. CHGIN am 4,4-V-Prüfpunkt mit Kabelabfall, AICL, Defaultlimit,
   Lastsprung, Supplement Mode und Ladebeginn messen; UVLO/AICL-Datenblatt-
   werte sind kein Messnachweis.
3. `STBY`, `CHGENB`, `ENBST`, NTC-/CHG-KILL und VBUS_DET in Reset, Suspend,
   Resume, OFF, RECOVERY und VBUS-Verlust messen.
4. Tatsächliche USB-Aufnahme vor/nach Enumeration und unabhängige
   Schutzgrenze getrennt erfassen; kein Startpendeln zulassen.
5. D+/D− ohne parallele aktive Charger-Treiber und ohne GPIO/ESD-Rückspeisung
   prüfen. Nur bei negativem B-Test TPS25200 als eigene Zusatzstufe vertiefen.

## Entscheidungslage

Technische Empfehlung für die nächste gemeinsame Auswahl: **Variante B als
Arbeitsbasis weiterprüfen**, ohne Freigabe. Variante A ist in der beschriebenen
Form wegen der CC/Rd-Doppelbelegung zurückzustellen. Vor einer Umsetzung in
KiCad oder einer Änderung der bestehenden AP2-Schaltung ist die Product-Owner-
Entscheidung für den MAX77787-EVK-Test einschließlich Default/Suspend/AICL
erforderlich. `REQUIREMENTS.md` und `DECISIONS.md` bleiben unverändert.
