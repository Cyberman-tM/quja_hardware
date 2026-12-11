# R4 · Rechenprotokoll

## Kaltstart vor der Konfiguration

Alle Profile sind synthetisch. Je Paar Dauer in ms und Last an 3,3 V in mA. Frühes USB, synthetisch: [(30, 28), (3, 90), (15, 35), (4, 85), (25, 32)] / R3-Vergleichslast, synthetisch: [(80, 55), (15, 150), (8, 260), (45, 100), (10, 240), (200, 75)]

Der Puffer sitzt am Eingang des Buck-Boost hinter der rückstromgesperrten SYS-Zufuhr. Je Phase: Idef = I3V3 × 3,3 / (3,10 × 0,82) + 0,5 mA Leck − garantierter Zufluss. Positive Defizite integrieren, Nachladung höchstens bis 3,72 V. Nenn-C berücksichtigt 0,8 × 0,9 × 0,9 nutzbare Kapazität und den Spannungsstoß am kalten/gealterten Gesamt-ESR 0,10 Ω. Vorladung aus Null mit +20 % C und 38 mA brutto. Zeiten bis Profilende ohne weitere POR-/USB-Delays. Die 30/44/65 mA sind Varianten des laufenden Zuflusses bei eingeschaltetem ESP; die separate Vorladephase setzt 38 mA voraus.

| Profil | Zufluss mA | C nominal mF | Vorladung s | Vorladung + Profil s |
| --- | --- | --- | --- | --- |
| Frühes USB, synthetisch | 30 | 3.32 | 0.40 | 0.47 |
| Frühes USB, synthetisch | 44 | 1.30 | 0.15 | 0.23 |
| Frühes USB, synthetisch | 65 | 0.46 | 0.05 | 0.13 |
| R3-Vergleichslast, synthetisch | 30 | 73.49 | 8.75 | 9.11 |
| R3-Vergleichslast, synthetisch | 44 | 60.74 | 7.23 | 7.59 |
| R3-Vergleichslast, synthetisch | 65 | 41.72 | 4.97 | 5.32 |

Bei 44 mA Zufluss sind für beliebig langes Warten auf SET_CONFIGURATION höchstens 33.5 mA an 3,3 V garantiert. Für die Phase zwischen Attach und Hostantwort den gemessenen Mittelwert gesondert einsetzen. Ein endlicher Kondensator deckt kein dauerhaftes Defizit. Ohne Puffer gilt dieselbe Grenze auch im Puls.

## Leistungsbilanz

Planwerte typisch/Spitze; Kartenströme sind Anforderungen an eine zu qualifizierende Kartenliste. 3 mA USB-Hilfsreserve im Wachzustand, BQ SYS 4,5/3,8 V, η 90/82 %. Bei Akku 3,2/2,8 V am Regler, 0,08 mA Nebenstrom. Spitzen addieren sich als Testfall, nicht als gewährtes Profil.

| Fall | 3V3 mA | USB mA typ./Spitze | Pack mA typ./Spitze |
| --- | --- | --- | --- |
| BLE Standby | 2.4/7 | 5/10 | 3/10 |
| BLE Schreiben | 26.4/260 | 25/278 | 30/374 |
| HID sparsam | 45/161 | 40/174 | 52/231 |
| WLAN/Web ohne Karte | 142/370 | 119/395 | 163/532 |
| USB MSC, 1 aktiv + 3 idle | 123/395 | 103/421 | 141/568 |
| WLAN, 1 aktiv + 3 idle | 216/600 | 179/638 | 248/862 |
| HID + 4 Karten im internen Busy | 312/965 | 257/1025 | 358/1387 |
| WLAN + NFC + Licht + 4 Busy, Sperrfall | 512/1400 | 420/1486 | 587/2012 |
| HID + Laden | 45/161 | 390/559 | – |
| Aus + Laden | 0/0 | 353/388 | – |

## Lauf- und Ladezeit

1.500 mAh bei 3,2 V = 4,80 Wh. Nutzfenster 85 %, gealtert 80 % Rest. 8 h BLE-Schreiben + 16 h Standby, 2 %/Monat Selbstentladung: 288.9 mAh/Tag, 4.41 Tage neu und 3.53 Tage gealtert. Dauerhafter WLAN-Dateizugriff im typischen Einkartenfall: 5.15 h neu. Aus bei geschätzten 35 µA: ca. 55 mAh/Monat inkl. Selbstentladung.

Ladung aus leer: 1,2 × 1.500 mAh / Ieff ergibt 5,14 h bei 350 mA, 5,84 h bei 308 mA, 7,20 h bei 250 mA. Vorladung tiefentladener Packs separat. Endpunkt und Temperatur sind zu messen.

## Wärme und Kontaktverluste

Linear bei 5,0 V, Pack 3,2 V und 350 mA: 0,630 W. Zusätzlich (5,0−4,5) V × 0,15 A = 0,075 W SYS-Pfad. Heißer Eckfall (5,25−3,1) × 0,35 + (5,25−4,5) × 0,30 = 0,978 W. Mit JEDEC-θJA 68,3 K/W und 40 °C Umgebung ergeben sich rund 88 bzw. 107 °C. Gehäuse, Leiterplatte und Lack verändern diesen Wert. Bei 0,6 A an 3,3 V und 82 % Wirkungsgrad verliert der Buck-Boost 0,435 W. 0,8 A über 0,15 Ω komplette Dockschleife: 0,12 V und 96 mW. Ein einzelner schlechter Kontakt mit 0,25 Ω: 160 mW.
