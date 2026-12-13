# M05 – MAX77787-Umstellung und AP3 Akkupfad/Ladesicherheit R6

Stand: 13.12.2026
Status: Arbeitsentwurf, **BLOCKIERT für Bauteil-, Sicherheits- und
Fertigungsfreigabe**.

## 1. Auftrag und Ergebnis

Die bisherige MAX77757-Arbeitsvariante wird für die weitere Untersuchung auf
`MAX77787HEWX+` umgestellt. Der Controller bleibt die bevorzugte
Arbeitsbasis, nicht aber eine freigegebene Bauteil- oder Chemieentscheidung.
Die H-Variante ist für LiFePO₄ mit 3,60 V Ladeendspannung vorgesehen; ein
Li-Ion-Pack darf damit nicht geladen werden. Der Li-Ion-Rückfallpfad benötigt
weiterhin einen separaten 4,20-V-Controller.

AP3 behandelt ausschließlich Akkuanschluss, Ladefreigabe, NTC-/Fehlerfälle,
PowerPath-Grundzustände und die dafür erforderlichen Prüfungen. USB-
Zustandsgrenzen aus AP2, der 3,3-V-Wandler und die Messshunts werden nicht
neu dimensioniert.

## 2. MAX77787-Arbeitsanschlüsse

Die folgende Zuordnung basiert auf dem MAX77787-Datenblatt Rev. 1 und der
Hersteller-EVK-Unterlage. Mehrfach vorhandene WLP-Bälle werden als gemeinsame
Netzgruppen geführt; daraus darf noch kein Produktions-Footprint abgeleitet
werden.

| WLP-Bälle | Signal | AP3-Arbeitsanschluss |
|---|---|---|
| A1 | BST | 100 nF nach LX |
| A2/B2/C2 | CHGIN | geschütztes USB-VBUS, 2,2 µF nach PGND |
| A3/B3/C3 | BYP | 22 µF nach PGND; kein Verbraucher an BYP |
| A4/A5/B4/B5 | LX | 0,47 µH nach SYS; Sättigungsstrom qualifizieren |
| A6/B6/C5 | PGND | Power-GND, kurze Schleife |
| B1 | INLIM | RINLIM nach GND; Defaultwert und dynamische Pulsfunktion prüfen |
| C1 | VSET | offen/24,9 kΩ für 3,60 V nach Datenblatt verifizieren |
| C4 | STAT | Open-Drain-Status zu Debug/M04, nur Beobachtung |
| C6 | PVL | 2,2 µF nach PGND; nur interne Bias-/THM-Referenz |
| D1 | IFAST | RIFAST nach GND; Pack-/PCM-/Kabelstrom vor Bestückung festlegen |
| D2 | INOKB | Open-Drain-Eingangsgültigkeit zu M01/Prüfpunkt |
| D3 | CHGENB | aktive Ladefreigabe; standardmäßig hardwareseitig HIGH = Laden aus |
| D4/D5/D6 | SYS | 2×10 µF nach PGND, anschließend TPS63802 |
| E1 | CC2 | USB-C CC2 |
| E2 | ENBST | harte LOW-Sperre, Reverse-Boost nicht freigegeben |
| E3 | STBY | Suspend-/PowerPath-Steuerung, Reset-Zustand TBD |
| E4/E5/E6 | BATT | geschützter Pack-Plus, 10 µF nach PGND |
| F1 | CC1 | USB-C CC1 |
| F2/F3 | DP/DN | direkter Hostdatenpfad bevorzugt; BC1.2-Interaktion prüfen |
| F4 | VDD | 2,2 µF nach GND |
| F5 | GND | Analog-GND |
| F6 | THM | externer 10-kΩ-NTC nach GND, Bias von PVL |

`CHGENB` ist laut Datenblatt aktiv-low: Low erlaubt Laden, High sperrt
Laden; ein interner Pulldown macht einen offenen Eingang sicherheitsseitig
nicht ausreichend. Die Arbeitsarchitektur verwendet deshalb einen externen
Pull-up auf der verfügbaren Logikversorgung und eine hardwareseitige
Freigabelogik, die nur bei gültigem Pack, gültigem NTC-Fenster, gültiger
Stecker-/Codierprüfung und gelöschtem Fehler-Latch nach Low zieht. MCU-Reset,
fehlende Firmware, NTC offen/kurz, Packabzug, Brownout und Latch-Fehler müssen
High beziehungsweise Ladeabschaltung ergeben. Die konkrete Logik und ihre
Versorgung sind noch TBD.

## 3. AP3-Sicherheitsarchitektur

Der MAX77787-interne THM-Überwachungsweg bleibt erhalten und wird nicht durch
Firmware ersetzt. Der externe NTC im austauschbaren Träger liegt thermisch
definiert am Pack; NTC-Rückleiter und Steckerkodierung werden separat geführt.
Das offene Konzept mit zwei bedrahteten 10-kΩ-NTCs bleibt erhalten: NTC-A
liegt am MAX77787-THM, NTC-B speist die unabhängige Hardware-Fenster-/Latch-
Überwachung. Die beiden Sensoren werden nicht einfach parallel geschaltet.
Ein Hardware-Fenster bewertet mindestens NTC offen, NTC kurz, fehlenden Träger,
falschen Pack und Spannungsversorgung des Fensters. Ein Fehler setzt den
Lade-Latch zurück und hält `CHGENB` high. Der Latch darf nach einem Fehler
nicht allein durch einen Firmware-Reset wieder freigeben.

Entlade-/Systemschutz und Ladesperre bleiben getrennt:

- Pack-PCM, platinenseitiger Verpolungs-/Fehlsteckschutz und eine definierte
  betriebliche UVLO bleiben erforderlich.
- Als Arbeitskonzept wird ein zweistufiger, back-to-back geschalteter
  N-Kanal-FET-Schutzblock mit deaktiviertem Gate-Grundzustand untersucht.
  Dadurch sollen Stromfluss und Rückspeisung in beiden Richtungen bei
  Verpolung, fehlendem Pack und aktivem USB getrennt bewertet werden. FET-
  Typ, Gate-Supervisor, Sicherung und Grenzwerte sind ausdrücklich TBD;
  ein einzelner P-FET oder eine Sicherung allein gilt nicht als Nachweis.
- `IFAST` wird nicht mit dem EVK-Referenzwert 24,9 kΩ bestückt, bevor Pack-,
  PCM-, Kabel- und Steckergrenzen einschließlich Supplement und USB-Verlust
  nachgewiesen sind.
- `ENBST` bleibt hardwareseitig Low; OTG/Reverse-Boost ist kein zulässiger
  Normalzustand.
- `STBY` darf Suspend unterstützen, aber seine Reset-/OFF-/RECOVERY-
  Zustände müssen gegen SYS-Restladung und Akku-Rückspeisung geprüft werden.
- Der interne 6-h-Ladesicherheitstimer wird als zusätzliche Schutzfunktion
  berücksichtigt; Firmware darf ihn nicht durch zyklische Resets umgehen.

## 4. Zustands- und Fehlerprüfung

| Fall | CHGENB | THM/NTC | Erwartung |
|---|---|---|---|
| kein MCU / Reset / Brownout | HIGH | beliebig | kein Laden, kein Reverse-Boost |
| Pack fehlt oder falsch codiert | HIGH | kein gültiger Pack | kein Laden, SYS-Verhalten separat prüfen |
| NTC nominal im Fenster | LOW nur nach Hardwarefreigabe | gültig | Laden gemäß MAX77787-H-Parametern |
| NTC offen oder kurz | HIGH | THM-Fehler | Laden gesperrt, kein automatisches Wiederanlaufen |
| Hardware-Latch ausgelöst | HIGH | unabhängig | Laden bleibt gesperrt bis definierter manueller/Quellen-Reset |
| USB-Abzug während Laden | HIGH bzw. IC-Zustand | gültig | kein Rückstrom zu USB, Akku-/SYS-Übergang messen |
| Lastsprung/Supplement | Hardwarefreigabe bleibt gültig | gültig | Ladeleistung sinkt; Pack-/PCM-Grenzen nicht überschreiten |
| OFF/RECOVERY | hardwareabhängig, ausdrücklich zu prüfen | beliebig | Recovery nur USB, keine unbeabsichtigte Akkuunterstützung |

## 5. Prüfplan AP3

1. MAX77787-WLP-Pin-/Ball- und Referenzschaltungsabgleich einschließlich
   `CHGIN`, `BYP`, `SYS`, `BATT`, `THM`, `CHGENB`, `STBY` und `ENBST`.
2. Ohne Lithium-Fehlbestückung: Widerstands-/Emulatorprüfung für NTC normal,
   offen, kurz, Grenztemperatur und verzögertes Einsetzen.
3. Reset-, Brownout-, fehlende-Firmware- und Latch-Tests mit Messung der
   tatsächlichen `CHGENB`-Pegel; ein offener MCU-Pin muss Laden sperren.
4. Akku-only, USB-only ohne Akku, Laden mit Grundlast, Supplement mit
   Lastsprung, USB-Abzug, VBUS-Verlust, Suspend/Resume und Quellenwiederkehr.
5. Verpolungs-/Fehlsteckschutz, PCM-Abschaltung, definierte UVLO,
   Stecker-/Kabelerwärmung sowie `IFAST`-Grenze mit Strombegrenzung prüfen.
6. `ENBST`-Low, 6-h-Timer, Ladefehler-/Restartverhalten und Restströme bei
   OFF/RECOVERY erfassen.

Keine dieser Prüfungen ist mit einer realen Lithium-Fehlbestückung oder einer
Fertigungsfreigabe gleichzusetzen. Der nächste konkrete Nachweis ist ein
MAX77787-EVK-/Referenzaufbau mit LiFePO₄-kompatibler Konfiguration und einem
separaten Hardware-Ladesperrtest.

## 6. Vorläufige AP3-Kosten und fehlende Positionen

| Position | Arbeitswert bei zehn Stück | Status |
|---|---:|---|
| MAX77787HEWX+ | Preis nicht belastbar nachgewiesen | WLP-/Beschaffungs- und Bestückungspreis offen |
| NTC-A/NTC-B, Trägerstecker und Rückleiter | 0,5–2 EUR Schätzwert | keine verbindliche Pack-/Trägerauswahl |
| Back-to-back-FET-Schutz, Gate-Supervisor, Sicherung | 1–4 EUR Schätzwert | MPN, SOA, Verpol-/Rückstromnachweis offen |
| `R_IFAST`, `R_VSET`, `R_INLIM`, Bias-/Latch-Passive | 0,3–1,5 EUR Schätzwert | Werte, Toleranzen und Bestückung offen |
| WLP-Fan-out, Leiterplatte und Bestückung | 3–8 EUR Schätzwert | Angebot/JLCPCB-Fähigkeit offen |
| Referenzpack EREMIT 32700 | vollständiger Preis separat; 50 % mit Sternchen | Packdaten und tatsächlicher Preis offen |

Die fehlende MAX77787-Preisposition wird nicht als null angesetzt. Die Tabelle
ist keine neue Gesamt-BOM; Versand, Steuer, Bestückung und Packvollkosten sind
erst nach belastbaren Quellen getrennt zuzuordnen.

## 7. Quellen und offene Punkte

- [MAX77787 Datenblatt Rev. 1](https://www.analog.com/media/en/technical-documentation/data-sheets/max77787.pdf)
- [MAX77787 Produktseite](https://www.analog.com/en/products/max77787.html)
- [MAX77787 Evaluation Kit](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX77787HEVKIT-MAX77787JEVKIT.pdf)
- `M05-USB-INTEGRATIONSVERGLEICH-R6.md`
- `M05-AKKU-POWERPATH-MACHBARKEIT-R6.md`
- `POWER-BUDGET-R6.md` und `SAFETY-TESTPLAN-R6.md`

Offen bleiben MAX77787-WLP-Footprint/Fan-out, exakte `RINLIM`-/`IFAST`-
Toleranzen, Pack-/PCM-/Kabelgrenzen, NTC-Kennlinie und Trägersitz,
CHGENB-Fenster/Latch ohne MCU, `STBY`-Resetverhalten, DP/DN-Integration,
TPS63802-Worst-Case sowie reale Kosten und Bestückbarkeit. Deshalb bleibt die
Umstellung ein **Arbeitsstand**.
