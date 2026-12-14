# M05 AP4 – Systemversorgung, UVLO und ON–OFF–RECOVERY R6

Status: **BLOCKIERT für Freigabe**. Dies ist eine dimensionierte Arbeitsvariante
auf Basis des AP3-Entwurfs, kein Produktionslayout, kein Sicherheitsnachweis
und keine Fertigungsfreigabe.

## Ergebnis

Die bisherige direkte Arbeitsverbindung `3V3_EN_TBD` wird als Hardwarepfad
konkretisiert:

`SYS → U9 TPS3840DL26DBVR → PWR_CLR_N → U10 SN74LVC1G74DCUR → 3V3_EN → U4 TPS63802DLAR`

U9 ist ein Arbeitskandidat für einen active-low, Open-Drain-SYS-UVLO. U10
ist ein asynchroner Hardware-Latch. `D` und `CLK` liegen fest auf GND;
`/CLR` löscht den Latch bei UVLO oder in OFF, `/PRE` setzt ihn nur als
kurzen Hardwareimpuls beim Eintritt in ON oder RECOVERY. Damit führt eine
Spannungserholung nach UVLO nicht automatisch zu einem Neustartpendeln.

Der TPS63802-EN-Teiler bleibt als Vergleichs- und Fallback-Variante erhalten:
150 kOhm oben / 100 kOhm unten, 1 %, nominal `V_EN = 0,4 · SYS`. Bei EN
rising 1,07–1,13 V ergibt das nominal 2,675–2,825 V SYS; mit 1-%-Widerständen
etwa 2,64–2,86 V. Bei EN falling 0,97–1,03 V sind es nominal 2,425–2,575 V
bzw. etwa 2,40–2,61 V mit Widerstandstoleranz. Der Teilerstrom beträgt bei
2,75 V etwa 11 µA. Das liegt unter der konservativen Arbeitsgrenze von
2,91 V, muss aber gegen Pack-/PCM-/Stecker- und Shuntabfall nachgewiesen
werden. Die interne EN-Hysterese von etwa 0,25 V ersetzt den Latch nicht.

## 3,3-V-Regler und Arbeitswerte

U4 `TPS63802DLAR` bleibt gesetzt. Die bestehenden 511 kOhm / 91 kOhm ergeben
mit der Datenblattreferenz 0,5 V nominal 3,31 V. `MODE` bleibt auf GND als
PFM-Arbeitsannahme; `PG` bleibt Open-Drain mit 100-kOhm-Pull-up. Die
2-A-Daueranforderung bleibt unverändert. Das Datenblatt begrenzt die
2-A-Arbeitsannahme auf ausreichend hohe Eingangsspannung; 2,3 V ist dabei
eine Reglergrenze, kein Nachweis für das Gesamtsystem.

Arbeits-BOM für AP4, Preisstatus bei 10 Stück:

| Ref. | Arbeitsbauteil | Wert/Funktion | Preisstatus |
|---|---|---|---|
| U4 | TPS63802DLAR | 3,3-V-Buck-Boost | bestehende MPN; 10er-Preis offen |
| L_U4 | Coilcraft XFL4015-471ME | 0,47 µH, Isat 5,4 A, DCR 7,6 mOhm; liegt unter dem bisherigen 6-A-Arbeitskriterium | Freigabe offen |
| C_IN | Murata GRM188R60J106ME84 | 10 µF, 6,3 V, X5R, 0603; DC-Bias prüfen | Preis offen |
| C_OUT | Murata GRM188R60J226MEA0 | 22 µF, 6,3 V, X5R, 0603; DC-Bias prüfen | Preis offen |
| U9 | TPS3840DL26DBVR | SYS-UVLO, 2,6-V-Kandidat, Open-Drain active-low | Preis offen; Pin-/Delayprüfung offen |
| U10 | SN74LVC1G74DCUR | asynchroner ON/OFF/RECOVERY-Latch | Preis offen |
| SW1 | G-Switch SK-23D07-Familie, C2848891 als Beschaffungsreferenz | DPDT ON–OFF–ON, nur Steuerstrom | exaktes MPN/Preis offen |
| RPRE/RCLR | 100 kOhm, 1 % | Pull-ups für `/PRE` und `/CLR` | Preis offen |
| CPRE | 100 nF, X7R, z. B. Murata GRM188R71H104KA93 | ON-/RECOVERY-Setzimpuls; etwa 10 ms | MPN/Impulsform verifizieren |

Die TI-Angaben zu EN, Mindest-VIN, Induktivität und Kondensatorauswahl sind
dem [TPS63802-Datenblatt](https://www.ti.com/lit/ds/symlink/tps63802.pdf)
entnommen. Typische Werte, Isat und Datenblatt-Empfehlungen sind keine
garantierte Systemthermik oder effektive Kapazität auf der Leiterplatte.

## ON–OFF–RECOVERY

SW1-Pole A steuert `/CLR`: ON und RECOVERY offen, OFF nach GND. U9 kann
`/CLR` bei SYS-UVLO ebenfalls low ziehen. SW1-Pole B speist über `CPRE` den
`/PRE`-Impuls: ON und RECOVERY nach GND, OFF offen; `RPRE` zieht danach high.
Die genaue Schalterkontaktfolge und Entprellung bleiben zu messen.

| Zustand | 3V3-Latch | Akku-/USB-Bedingung | Funk/Lasten |
|---|---|---|---|
| ON | Setzpuls, danach gehalten | AP3-PowerPath entscheidet zulässige Quelle/Supplement | normale Hardwarefreigabe |
| OFF | `/CLR=0`, U4 aus | Akku-Pfad über AP3 sperren; Restladung entladen/vermessen | WLAN/BT/Verbraucher aus |
| RECOVERY | Setzpuls nur bei gültigem SYS/USB | AP3-Back-to-back-Pfad muss Akku wirklich trennen; USB-only | WLAN/BT aus, Recovery-Straps aktiv |

`STBY`, `CHGENB` und eine reine VBUS-Erkennung werden nicht als Akkuisolation
behauptet. Die AP3-Q2-Schnittstelle erhält deshalb den offenen Steuerpunkt
`PACK_ISOLATE_RECOVERY_TBD`; Body-Dioden, Gate-Ansteuerung und Rückspeisung
sind noch kein nachgewiesener Pfad.

Für ESP32-S3 wird kein direkter U4-PG-Anschluss als Resetfreigabe behauptet.
Die Arbeits-Schnittstellen sind `3V3_PG` als Status und ein noch zu
dimensionierender Reset-Supervisor für `M01_CHIP_PU_TBD`. Die M01-GPIO-/Strap-
Zuordnung ist im Repository noch offen. Die [Espressif Hardware-Design-
Guidelines](https://documentation.espressif.com/esp-hardware-design-guidelines/en/latest/esp32s3/index.html)
fordern einen definierten CHIP_PU-Reset; Mindestzeit, Strap-Setup/Hold und
Restladung bleiben M01-Nachweise.

## Zustands- und Verlustschnittstellen

`M07_SUPPLY_FAIL_N` ist als active-low Warnschnittstelle vorgesehen, default
high, und darf nur bei echtem Verlust von USB **und** zulässiger Akkuquelle
assertiert werden. `SD_WRITE_INHIBIT_TBD` ist active-high, default low und
blockiert Schreibvorgänge bei erkannter Versorgungskrise. Beide sind
Schnittstellen, keine neue M07-/SD-Implementierung.

Die vorhandene Arbeitsannahme von 6,8 mF Restkapazität liefert zwischen 3,3 V
und 2,7 V ideal etwa `0,5·6,8 mF·(3,3²−2,7²)=12,2 mJ`. Bei 3 mA und 0,5 s
werden etwa 5,0 mJ benötigt; Verluste, ESR, Temperatur und tatsächliche
Warnlast müssen gemessen werden. Das ist eine Plausibilitätsgrenze, kein
Garantiewert.

AP4-Grenzfälle für den bestehenden Prüfplan: USB-only/Pack-only, leerer Pack
mit USB, schwache Quelle, Lade-/Supplementwechsel, SYS-Brownout, schnelle
OFF→RECOVERY→ON-Bewegung, geladene Ausgangskondensatoren, NTC-/Latchfehler,
fehlende MCU und echte Packisolation im Recovery-Zustand. Keine Lithium-
Fehlbestückung und keine Firmware-/Simulationsprüfung in diesem Arbeitspaket.

## Offene Blocker

1. MAX77787-SYS-Minimum, Supplement-/Power-up-/UVLO-Verhalten und zulässige
   Pack-/PCM-/Steckerabfälle sind am Originaldatenblatt und EVK zu verifizieren;
   AP3-Werte werden nicht automatisch übertragen.
2. U9-Pinout, Resetverzögerung, Hysterese und exakte `DL26`-Bestellvariante
   müssen gegen den vollständigen Herstellerdatensatz geprüft werden.
3. Q2-Back-to-back-FET-Pfad, Recovery-Gate-Steuerung und Schaltreihenfolge
   sind die zentrale ungeklärte Akkuisolation.
4. OFF-Laden bleibt Product-Owner-Frage. Initialer Lade-Sperrzustand und
   autonome Freigabe nur bei Hardware-validen Bedingungen sind getrennt zu
   entscheiden; der AP3-Latch wird nicht entfernt.
5. M01-CHIP_PU/Straps, M07-Warnung, SD-Schreibschutz und reale Zeit-/Thermik-
   grenzen benötigen konkrete Anschlussdaten bzw. Messungen.

Quellen/Arbeitsbasis: `REQUIREMENTS.md`, `POWER-BUDGET-R6.md`,
`SAFETY-TESTPLAN-R6.md`, `M05-MAX77787-AP3-LADESICHERHEIT-R6.md`,
`M05-AKKU-POWERPATH-ENTWURF-R6.md` und der unveränderte Claude-Review.
