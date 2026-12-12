# M05 – konkreter Einzelzellen-Schaltungsentwurf R6

Stand: 12.12.2026, ergänzt um Stufe 5. Dieses Arbeitspaket entwirft genau **eine** USB-
Daten-Regelzelle. Es ist eine technische Vorprüfung mit dimensionierter
Schaltskizze und vorläufiger BOM, keine Architekturentscheidung, kein
Funktionsnachweis, keine Fertigungsfreigabe und keine Bestellung.

## Ergebnis in einem Satz

Ein korrigierter Arbeitsentwurf ist `TPS25947 → 20 mΩ Kelvin → TPS62933 PFM`
mit `INA186A1`-Eingangsstrommessung und einer begrenzten positiven FB-
Injektion. Die Stromregelung ist analytisch dimensioniert, aber wegen
USB-Handshake, PFM-Rückstrom/Prebias, äußerer Schleifenstabilität und der
Ausgangssperre noch nicht freigabefähig.

## Originale und getrennte Bewertung

Die beiden bereitgestellten Texte wurden byteweise unverändert archiviert:

| Original | Archiv | SHA-256 | Status |
|---|---|---|---|
| Claude: `M05-USB-SPEZIFIKATION-CLAUDE-R6.md` von `Z:` | [`reviews/M05-USB-SPEZIFIKATION-CLAUDE-R6.md`](reviews/M05-USB-SPEZIFIKATION-CLAUDE-R6.md) | `492B97C446D47D9AE667827FB54EDE0B3ED4A5EFE34E4B3F9A88BFE53CD9E162` | Original, nicht bewertet |
| Zenode: Recherchetext mit Einleitung „Ich starte …“ | [`reviews/M05-REGELZELLE-ZENODE-RECHERCHE-R6.md`](reviews/M05-REGELZELLE-ZENODE-RECHERCHE-R6.md) | `57F68BE9A189C9CC0057391C4B2FEB9DC997F106863A36B0B775987CFA26B571` | Original, nicht bewertet |

Die folgenden Korrekturen sind daher bewusst separat und überschreiben keine
Originalaussage stillschweigend.

## Konkreter Entwurf

Der vollständige Netz-/Pinplan steht in
[`m05-regelzelle-test/NETLIST.md`](m05-regelzelle-test/NETLIST.md), die
lesbare Schaltskizze in
[`m05-regelzelle-test/M05-REGELZELLE-SCHALTPLAN.svg`](m05-regelzelle-test/M05-REGELZELLE-SCHALTPLAN.svg).

### Leistungs- und Messpfad

`TPS25947` ist hier nur das USB-Eingangsfrontend für Strombegrenzung,
Inrush/UVOV und Schutz. Es ist kein CV/CC-Regler. Der 20-mΩ-Shunt liegt
danach; der `INA186A1` misst high-side mit 25 V/V. Für positive Last:

`V_ISENSE = 25 · 20 mΩ · I_IN = 0,5 V/A · I_IN`.

Damit ergeben sich für die als Arbeits-/USB-Prüffälle übernommenen Werte
80 mA, 470 mA, 1,420 A und 2,850 A nominell 40 mV, 235 mV, 710 mV und
1,425 V. Der 850-mA-Wert wird in diesem Entwurf nicht als eigener Punkt
verwendet. Der INA-Offset von maximal 50 µV entspricht bei 20 mΩ direkt
2,5 mA Eingangsstromfehler; er wird nicht nochmals durch den Gain geteilt.

### Sollwert und äußere Schleife

Aus einer gepufferten 2,500-V-Referenz erzeugt ein 10-kΩ-Unterwiderstand mit
615 kΩ, 96,2 kΩ, 25,2 kΩ oder 7,50 kΩ oben die vier nominalen Sollwerte.
Der Fehlerverstärker ist mit `RERR=10 kΩ`, `RFB=100 kΩ` und `CINT=100 nF`
als begrenzter PI-/Lag-Ansatz beschaltet. Seine Ausgangsspannung speist über
1 MΩ und `BAT54H` positives Feedbackstromsignal in den TPS62933-FB-Knoten.
Für die dortige Knotengleichung gilt:

`(V_BUS − V_FB)/R_TOP + I_INJ = V_FB/R_BOT` und damit
`V_BUS = V_FB·(1+R_TOP/R_BOT) − R_TOP·I_INJ`.

Positive Injektion senkt den Bus-Sollwert. Der 100-kΩ-Widerstand parallel zum
100-nF-Kondensator gibt dem Integrator einen DC-Pfad; Serienwiderstand und
Dioden begrenzen Ausgang/Integrator. Das ist eine dimensionierte
Arbeitsbeschaltung, noch kein Stabilitätsnachweis. Besonders bei 40 mV
Sollwert dominieren Referenz-, OPV-, INA- und Leckfehler; USB-Stufen werden
erst nach Mess-/Compliance-Qualifikation als zulässig betrachtet.

### Buck, Freigabe und Ausgangssperre

Der `TPS62933` ist die PFM-Variante, nicht TPS62933F. Herstellerdaten nennen
3,8–30 V Eingang, 0,8–22 V Ausgang, 3 A, 0,8-V-Referenz, 98-%-maximale
Duty-Cycle-Angabe, Prebias-Start und nicht latched OVP/UVP/OCP. Für den
USB-Entwurf wird ein nomineller 3,3-V-Bus angesetzt; L, Cin, Cout und
Schaltfrequenz müssen an einer konkreten EVM-/Datenblattbeschaltung final
bestimmt werden und sind hier bewusst kein Produktionslayout.

Der Feedback-Sense liegt hinter `LM74702-Q1` plus externem N-MOSFET am
Verbraucherbus. Das verhindert die Gleichsetzung von Wandlerausgang und
Verbraucherpin, löst aber nicht den offenen Fall, dass der externe Bus bei
fehlendem VIN oder deaktiviertem Regler gehalten wird. Genau dafür bleiben
Rückstrom, Prebias, FET-Ansteuerung und Startreihenfolge ein Blocker.

`TLV70333` speist die Analogschaltung aus `VBUS_PROT`; `TLV3012B` überwacht
den Bus mit 191 kΩ/100 kΩ nominal auf 3,61 V und zieht `EN_SAFE` über einen
Open-Drain hart niedrig. `EN_SAFE` ist eine verdrahtete UND-Freigabe aus
USB-Sink-Controller, Recovery/Reset und OVP-Kill. Der USB-C-Sink-Controller
ist absichtlich eine Schnittstelle: der Entwurf behauptet keine Freigabe von
100 mA, 500 mA oder 3 A durch bloße Hardwarebestückung.

## Fehler- und Toleranzsicht

- Hersteller garantiert: INA186A1 VS 1,7–5,5 V, G=25 V/V, VOS max. ±50 µV,
  Gainfehler max. ±1 % und Gleichtakt −0,2…40 V laut SBOS318B; TPS62933
  Grenzwerte wie oben laut SLUSEA4D. Typische IQ-/Effizienzwerte werden nicht
  als Garantie verwendet.
- Annahme/zu prüfen: TLV9002-Ausgangshub und Eingangsoffset bei 3,3 V,
  BAT54H-Leck-/Vorwärtsspannung bei etwa 1–2 µA, TLV431-/LM4040-
  Referenztoleranz, FB-Leckstrom und die reale Dioden-/FET-Sperre.
- Die INA-Messung umfasst nur den Eingang des Buckpfads. `VA_3V3`, TPS25947,
  OPV, OVP und USB-Sink-Controller addieren Eigenstrom; die erlaubte
  USB-Entnahme ist daher nicht gleich dem Shunt-Sollwert.
- Die 2,85-A-Stufe liegt nahe der 3-A-Klasse. Kabel-, eFuse-, Shunt-, FET-,
  Induktivitäts- und Temperaturverluste sowie USB-C-CC/Enumeration müssen
  getrennt geprüft werden.
- Ein 12-V-Zener vor einem 5,5-V-LDO bleibt unzulässig; ein Zener darf dort
  nicht als stillschweigende Überspannungsbegründung verwendet werden.
- `LM74502` ist keine aktive „ideale Diode“ für jede Systemlage. Für den
  Ausgangsbus wird gezielt `LM74702-Q1` mit externem FET untersucht; die
  nötige VIN-/Start-/Rückstromqualifikation fehlt.
- `MAX17615` ist mit 250 mA kein Ersatz für die hier geforderte 3-A-Klasse.
  `TPS62A02` kann 100-%-Duty-Cycle unterstützen, ist aber nicht Bestandteil
  dieser Zelle; die tatsächliche Dropoutreserve bleibt zu verifizieren.
- TPD3S014 ist keine gleichwertige allgemeine Eingangsschutz-/eFuse-
  Alternative zu TPS25947.

## Vorläufige BOM und Beschaffungslage

| Pos. | MPN / Funktion | Menge | Preis-/Verfügbarkeitsstatus |
|---|---|---:|---|
| U1 | TPS259472ARPWR, USB eFuse | 1 | Herstellerkandidat; aktuelle Distributor-/LCSC-Stückzahl im Arbeitslauf nicht belastbar belegt |
| U2 | TPS62933, PFM Buck | 1 | TI-Produktseite aktiv; konkrete LCSC/JLC-Preisstaffel nicht als bestätigt übernommen |
| U3 | INA186A1, Strommessung | 1 | TI-Produktseite aktiv; Package/MPN und Modell belegt, aktuelle LCSC/JLC-Stückzahl offen |
| U4 | TLV9002, Dual-OPV | 1 | Zenode nennt Preisindikator, keine aktuelle Bestandsbestätigung; zu qualifizieren |
| U5 | TLV70333DBVR, Analog-LDO | 1 | Kandidat aus Zenode; aktuelle Lager-/Preisbestätigung offen |
| U6/Q1 | LM74702-Q1 + 30-V-NFET | 1/1 | Funktionaler Kandidat; Systemstart ohne VIN und 6S-SOA außerhalb dieser USB-Zelle offen |
| U7/U8 | LM4040D25 + TLV3012B | 1/1 | Referenz/OVP-Kandidaten; Preis/Bestand nicht bestätigt |
| L1, C, R, D | Induktivität, Keramik, Präzisions-R und BAT54H | mehrere | Standardpassive, konkrete Werte/Spannungs-/RMS-Auswahl und Lospreise offen |

Die Zenode-Preise und die genannten etwaigen JLCPCB-Extended-Part-Gebühren
sind deshalb nur Preisindikatoren pro Bestellposition, nicht Stückkosten und
nicht bestätigt. Keine Losgebühr, Versand-, Steuer- oder Bestückungssumme wird
als null angesetzt. Eine belastbare LCSC/JLC-BOM benötigt eine spätere
stichtagsbezogene Warenkorbprüfung mit freigegebenen Footprints.

## Hersteller-Modelle

`m05-regelzelle-test/MODEL-CHECK.md` dokumentiert die tatsächlich beschafften
TI-Artefakte, ihre Datenblattprüfung und die Modellgrenzen. Die Modelle wurden
nicht als ngspice-Herstellerlauf ausgegeben: TPS62933 ist PSpice-verschlüsselt,
INA186A1 TI/TINA-designiert. Die Stufe-5-Grundtests verwenden deshalb ein
separates, endliches Funktionsmodell und sind kein Hersteller- oder
Hardware-Nachweis. Ergebnisse und Bilanzchecks stehen in
`m05-regelzelle-test/simulation/results/`.

## Offene Blocker und Abbruchpunkt

1. USB-C-Sink-Controller: CC, Default-/Rp-Erkennung, Attach/Detach, Suspend,
   bMaxPower, Inrush und Messbandbreite. Protokollaufgabe und Hardware-
   Sicherheitsabschaltung dürfen nicht vermischt werden.
2. Regelung: äußere Schleifenstabilität mit PFM-Bursts, Kabel-/Quellen-
   impedanz, Totzone bei 40 mV, OPV-Hub und Anti-Windup.
3. Rückstrom: der Arbeitskandidat `TPS25947` mit vorgeordnetem FB-Sense,
   Bus vorgehalten, VIN fehlend, EN aus, Prebias und abgetrennter Last.
4. OVP-/EN-Timing, Hiccup/Reset und kein endloses Wiederanlaufen.
5. USB-VBUS-Arbeitsbereich 4,0–5,5 V als Qualifikationsbereich; 3,67 V ist
   kein unbestätigt garantierter Full-Speed-Arbeitswert.

Die 6S-Batterieanpassung ist nur eine Schnittstellennotiz: ein möglicher
TPS7A16-Pfad, 25,2 V plus Transienten, NTC/Latch/Zellschutz und passende
FET-Spannung müssen separat untersucht werden. Keine zweite Zelle und keine
Gesamtarchitekturentscheidung wurden erstellt.

## Stufe 5 – Ergebnis der Reviewkorrekturen und Grundtests

Die Korrekturen K1–K6 sowie R1/R4/R5/R7–R13 wurden in der Netz-/Pinliste
eingearbeitet. Die drei Grundfälle CV 250 mA, CC 500 mA an 5,733 Ω und
extern gehaltener Bus mit Eingangsverlust liefen mit ngspice 47; die
automatischen Plausibilitätschecks für stationäre Spannung/Strom,
Kapazitätsstrom, Leistungsbilanz und unabhängige Rückstromsperre bestanden.
Das Modell bildet weder PFM-Schaltvorgänge noch die TI-Regelschleife,
Thermik, MOSFET-SOA, USB-C-Protokoll oder reale Prebias-/Inrush-Effekte ab.
Damit ist ein korrigierter Funktionsentwurf demonstriert, keine Freigabe.

## Verbindlicher Abschluss dieses Pakets

Keine Bestellung, kein Produktionslayout, keine Firmware-/A1-/Gehäuseänderung
und kein GPT-Export. Die Funktionssimulation bleibt auf die dokumentierten
Grundfälle und das gekennzeichnete Modell begrenzt; Erweiterungen benötigen
eine neue Bewertung.

Herstellerquellen: [TI TPS62933](https://www.ti.com/product/TPS62933),
[TI INA186](https://www.ti.com/product/INA186), Datenblätter SLUSEA4D Rev. D
(08/2022) und SBOS318B Rev. B (07/2021).
