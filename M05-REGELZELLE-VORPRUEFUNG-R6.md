# M05 – Regelzelle nach Claude: technische Vorprüfung R6

Stand: 12.12.2026. Begrenzte analytische Vorprüfung der in der Claude-
Konzeptstudie vorgeschlagenen universellen Regelzelle. Dies ist kein
Schaltungsfreigabestand, keine MPN-Auswahl und kein Nachweis durch Simulation,
Hardware oder Bestellung. Die unveränderte Originalstudie liegt unter
`reviews/M05-LEISTUNGSADDITION-KONZEPTE-CLAUDE-R6.md`.

## Quellen- und Statusabgrenzung

Die Claude-Datei wurde aus `C:\Users\chris\Desktop\M05-LEISTUNGSADDITION-
KONZEPTE-CLAUDE-R6.md` übernommen. Sie dokumentiert als älteren Basisstand
den Repo-ZIP-Stand vom 2026-12-11. SHA-256 Quelle und Archiv:
`ACBC782C1664DB64739848AED85657E9BD579607F8107D4FF8951692FC7225D3`.
Sie bleibt ein unverändertes Konzeptdokument; die nachfolgende Vorprüfung
übernimmt keine Schlussfolgerung als Entscheidung. USB-Primärspezifikationen
und Zusatzbauteile werden parallel von Claude beziehungsweise Zenode geprüft
und sind hier nicht vorweggenommen.

## 1. Geprüfte Einzelzelle

```text
Quelle ── Schutz / Freigabe ── 20 mΩ Shunt ── TPS62933 (PFM) ──┐
                                                               ├─ gemeinsamer Bus
Busspannung ── FB-Teiler ──────────────────────────────────────┘
Shunt ── INA186A1 (G=25) ── Fehlerverstärker / Integrator
                                └─ Diode + RINJ ── TPS62933 FB
```

Die Zelle soll den gemeinsamen Bus per CV regeln und bei Überschreitung eines
Eingangsstrom-Sollwerts den Buck-Sollwert absenken. Das ist eine gekoppelte
Eingangsregelung, keine automatische Gleichsetzung von Ausgangs-CC und
Eingangs-CC. Der Frontend-Schutz muss Strombegrenzung, Inrush, UV/OV,
Rückstromsperre und Freigabe unabhängig von dieser analogen Regelung erfüllen.

## 2. Herstellerdaten und MPN-Prüfung

### TPS62933 (PFM-Variante)

TI-Datenblatt `SLUSEA4D`, Juni 2021, revidiert August 2022:

- `TPS62933` ist die 3-A-Synchron-Buckvariante mit 3,8–30 V Betriebs-
  eingang, 0,8–22 V Ausgangsbereich und 0,8-V-Feedbackreferenz. Die
  `TPS62933F`-Variante ist nicht gleichwertig: FCCM/negativer Induktorstrom
  ist für diese Rückstromfrage nicht einfach übertragbar.
- Die PFM-Variante hat Nullstromabschaltung des Low-Side-Pfads, einen
  monotonen Prebias-Start, zyklusweise Überstrombegrenzung, OVP und bei
  Unterspannung durch Überstrom Hiccup. Das sind Schutz-/Startfunktionen,
  aber keine Spezifikation für einen extern fremdgehaltenen Ausgang oder
  eine garantierte Rückstromsperre im ausgeschalteten Pfad.
- Für den 6S-Fehlbestückungsfall liegen 25,2 V unter dem nominalen 30-V-
  Betriebsmaximum, aber Einstecktransienten, Frontend-SOA und die 32-V-
  Absolute-Maximum-Grenze sind separat zu beherrschen. Daraus folgt keine
  Freigabe des Bauteils für den Fehlbestückungsfall.
- TI stellt für TPS62933 beziehungsweise TPS62933P PSpice-Transientenmodelle
  (SLUM790 beziehungsweise SLUM818) auf der Produktseite bereit. Sie wurden
  in diesem Arbeitspaket nicht heruntergeladen, nicht konvertiert und nicht
  ausgeführt. Modellgrenzen für externe FB-Injektion, Rückstrom, Frontend,
  USB-Freigabe, Prebias-Interaktion und Inrush bleiben daher offen.

### INA186A1

TI-Datenblatt `SBOS318B`, April 2019, revidiert Juli 2021:

- `INA186A1` hat festen Gain `G = 25 V/V`, Versorgung `1,7–5,5 V`,
  Gleichtaktbereich `−0,2…40 V`, maximalen Offset `±50 µV` und maximalen
  Verstärkungsfehler `±1 %`. Die A1-Version ist deshalb nicht mit A2–A5 zu
  vertauschen.
- Der Gleichtaktbereich erlaubt die Messung eines 5-V-USB-Eingangspfads und
  ist auch bei 6S-Spannung nicht der erste Engpass. Die INA-Versorgung selbst
  darf 5,5 V nicht überschreiten; am 6S-Frontend ist deshalb eine separat
  qualifizierte Analogversorgung nötig.
- TI stellt ein INA186A1-PSpice-Modell (`SBOMBE8`) und ein TINA-TI-Modell
  bereit. Verfügbarkeit ist dokumentiert, Kompatibilität mit ngspice und
  Verhalten der Modellgrenzen wurden hier nicht geprüft.

## 3. Shunt- und Strommessrechnung

Für den vorgeschlagenen `R_S = 20 mΩ` und `G = 25` gilt ideal:

```text
V_SHUNT = I_IN · 0,020 Ω
V_INA   = 25 · V_SHUNT = 0,500 V/A · I_IN
```

| illustrativer Eingangssollwert | Shuntspannung | INA-Ausgang ideal | Shuntverlust |
|---:|---:|---:|---:|
| 90 mA | 1,8 mV | 45 mV | 0,162 mW |
| 470 mA | 9,4 mV | 235 mV | 4,42 mW |
| 850 mA | 17,0 mV | 425 mV | 14,45 mW |
| 1,420 A | 28,4 mV | 710 mV | 40,33 mW |
| 2,850 A | 57,0 mV | 1,425 V | 162,45 mW |

Der maximale INA186-Offset entspricht vor dem Gain einem zusätzlichen
Messfehler von höchstens 50 µV / (25 · 20 mΩ) = 2,5 mA, bevor Shunt-Toleranz,
Temperaturkoeffizient, Gain-Fehler, Leiterbahn-/Kelvinfehler und Referenz-
genauigkeit berücksichtigt werden. Der 20-mΩ-Shunt muss deshalb als
vierleiterige Messstelle vorgesehen werden; das ist noch kein Layout.

Die Tabelle beschreibt den **Eingangsstrom**. Für eine 3,3-V-Last gilt
näherungsweise `I_OUT ≈ η · V_IN · I_IN / 3,3 V`, zusätzlich begrenzt durch
den 3-A-Ausgang des TPS62933. Bei 5 V und angenommener, nicht garantierter
Effizienz von 90 % wären 2,85 A Eingang theoretisch etwa 3,88 A Ausgangs-
leistung entsprechend; der Regler bleibt trotzdem auf 3 A Ausgang begrenzt.
Diese Umrechnung ist nur eine Abgrenzungsrechnung, keine Effizienzannahme für
eine Freigabe.

## 4. FB-Knotengleichung und Polarität

Mit `R_TOP` vom Bus zu FB, `R_BOT` von FB nach Masse und einer positiven
Injektionsstromquelle `I_INJ` in den FB-Knoten lautet die stationäre
Knotengleichung bei `V_FB = 0,8 V`:

```text
V_BUS = V_FB · (1 + R_TOP/R_BOT) − R_TOP · I_INJ
```

Positive Strominjektion in FB senkt somit den geregelten Bus-Sollwert. Ohne
leitende Injektionsdiode bleibt der normale CV-Teiler wirksam. Die Diode muss
so orientiert sein, dass der Regelverstärkerausgang den FB-Knoten speisen kann;
eine Injektion nach Masse hätte die entgegengesetzte Wirkung.

Illustrativ ergeben `R_BOT = 100 kΩ` und `R_TOP = 312,5 kΩ` nominal 3,3 V.
Eine Absenkung um 150 mV benötigt dann nur `I_INJ = 150 mV / 312,5 kΩ =
0,48 µA`; 300 mV benötigen 0,96 µA. Diese sehr kleinen Ströme machen
Diodenleckstrom, OPV-Ausgangsfehler, FB-Leckstrom, Leiterplattenverschmutzung
und R-Toleranzen relevant. Die Werte sind Rechenbeispiele, keine
Widerstandsauswahl.

## 5. Realisierbarer Fehlerverstärker mit DC-Pfad

Ein idealer Integrator ohne DC-Rückweg ist für diese Zelle nicht ausreichend:
Er läuft bei Start, EN-Wechsel oder Quellenverlust in die Sättigung und kann
den FB-Knoten noch lange nach dem Fehler beeinflussen. Eine vorprüfbare
Struktur ist ein nichtinvertierender Fehlerverstärker mit begrenzter
Integratorwirkung:

```text
INA186 OUT ───────────────► OPV +
I_SET-Referenz ── R_G ────► OPV −
OPV OUT ── (R_F || C_I) ───► OPV −
OPV OUT ── Clamp/Diode ─ R_INJ ─► TPS62933 FB
```

Bei `I_IN > I_SET` steigt `V_INA`; der OPV-Ausgang muss steigen, die positive
FB-Injektion muss zunehmen und `V_BUS` muss sinken. `R_F` definiert den
endlichen DC-Gain und verhindert einen unbestimmten Integratorzustand; `C_I`
verlangsamt die Korrektur. Ein definierter Entladepfad über `R_F` bleibt bei
Fehlerumkehr aktiv. Zusätzlich sind Ausgangsklemmen gegen die Analogversor-
gung, ein definierter Reset-/Enable-Pull-down und eine Anti-Windup-Diode oder
ein begrenzter Feedbackpfad erforderlich. Die exakte OPV-MPN, Slew-Rate,
Ausgangsspannungsbereich, Kompensation und Clamp-Schwellen sind offen.

Der Fehlerverstärker darf nicht ausschließlich aus dem gemeinsamen Bus gespeist
werden: Bei Bus = 0 kann er weder die Kaltstartregelung noch den Inrush
begrenzen. Eine quellenseitig gespeiste Analogversorgung nach dem
Eingangsschutz oder ein separat qualifizierter Startpfad ist erforderlich.
Diese Hilfsversorgung, INA-Ruhestrom, OPV-Strom, Referenz, Pull-ups und
Inrush-Strom gehören in die Eingangsstrombilanz.

## 6. Betriebsfälle und Grenzen

| Fall | Analytische Vorprüfung | Noch offener Nachweis / Stopkriterium |
|---|---|---|
| CV, Eingang vorhanden | FB-Teiler regelt den Bus; Injektionsdiode muss sperren. TPS62933-PFM ist grundsätzlich passend für den CV-Arbeitspunkt. | VFB-/Teiler-/Offset-/Ripplebudget, tatsächlicher Lastsprung und gemeinsame Busregelung. Bei sichtbarer Oszillation, unzulässigem FB-Eingriff oder Überspannung abbrechen. |
| Eingangsstrom über Soll | INA-Ausgang steigt mit `0,5 V/A`; Fehlerverstärker erhöht FB-Injektion und senkt VBUS. | Schleifenstabilität, Integratorverzögerung, Bereich 90 mA bis 2,85 A und Eingang statt Ausgang messen. Keine CC-Aussage aus der Gleichung allein. |
| Kaltstart ohne Bus | Busgespeiste Analogregelung ist zunächst inaktiv; Softstart/Frontend begrenzen allein. | Quelle-/Analogversorgung, Inrush und `I_SOURCE`, `I_FRONTEND`, `I_BUCK`, `I_AUX` getrennt messen. Bei Überschreitung des extern gesetzten Laborspeiselimits stoppen. |
| Prebias, Bus extern über Soll | TPS62933 dokumentiert monotonen Start in Prebias, aber das ist kein Nachweis für extern gehaltenen Bus im laufenden Betrieb. | Bus- und Eingangsstrom getrennt messen; keine zulässige Rückstromgrenze aus PFM-Nullstromabschaltung ableiten. |
| EN aus, VIN vorhanden | EN soll den Buck deaktivieren; Analogregelung und Frontend müssen ebenfalls in definierten Zustand gehen. | Leckstrom aus Bus, Eingang und Hilfsversorgung getrennt; kein Aufrechterhalten der Eigenversorgung durch den Ausgang. |
| VIN fehlt, Bus extern gespeist | Ein Buck-Ausgang kann über parasitäre Pfade oder den Leistungspfad den VIN-Knoten beeinflussen. | Rückstromsperre auf Eingangs- und Ausgangsebene getrennt prüfen. TPS25947/LM74502 nicht als vollständigen Nachweis aller Fälle annehmen; LM74502 besitzt keine aktive Rückstromerkennung. |
| Überlast/Kurzschluss | TPS62933 bietet Zykluslimit, OVP/UVP und Hiccup; der externe Fehlerverstärker ist kein Kurzschlussschutz. | Hiccup-Zeit, Frontend-ILIM, OPV-Sättigung, Wiederanlauf und thermische Grenze. Bei wiederholtem Einschalten oder unkontrolliertem Strom stoppen. |
| 6S-Fehlbestückung | 25,2 V liegt unter TPS62933-VIN max., aber Transienten und Frontend-SOA sind nicht belegt. | 40/60-V-Eingangsschutz, OVLO, NTC, Latch, Teilfehlbestückung und sichere Abschaltung separat qualifizieren; keine realen Lithium-Fehlbestückungsversuche. |

## 7. Vorläufige Einzelzellen-Prüfsequenz

Noch keine Simulation und kein Hardwareaufbau in diesem Arbeitspaket. Für eine
spätere, strombegrenzte Laborprüfung ist folgende Reihenfolge erforderlich:

1. Verifizieren, dass die verwendete TPS62933-/INA186A1-MPN, Pinbelegung,
   Teiler- und Injektionspolarität mit den Herstellerunterlagen übereinstimmen.
2. Mit getrennten, strombegrenzten Laborspeisungen Bus und Quelle aufbauen;
   Eingangsbuchse/Frontend, Buck-VIN, Bus, Shunt, INA-Ausgang, Analogversorgung
   und OPV-Ausgang separat messen.
3. EN/VIN/Bus in der Sequenz `alle aus → VIN allein → Bus-Prebias → EN ein →
   VIN aus → EN aus` schalten. Jede Quelle und die Hilfsversorgung mit
   definiertem Vorzeichen erfassen.
4. CV bei kleiner Last, danach 90/470/850/1420/2850 mA Eingangssollwert,
   Übergang oberhalb/unterhalb des Limits und Quellenverlust prüfen. Keine
   Vollmatrix.
5. Rückstrom separat mit extern gehaltenem Bus prüfen: VIN vorhanden/fehlend,
   EN ein/aus und Eingang auf 0 V beziehungsweise hochohmig getrennt. Strom
   an Quelle und Buchse getrennt erfassen.
6. Abbruch bei Bauteilspannungsüberschreitung, unkontrolliertem Inrush,
   Oszillation/Grenzzyklus, Rückstrom außerhalb der vorab festgelegten
   Laborsicherheitsgrenze oder nicht erklärbarer Leistungsbilanz.

## 8. Vorläufiges Ergebnis und offene Punkte

Die positive FB-Injektion besitzt eine konsistente stationäre Polarität und
ist mit einer endlichen Fehlerverstärkerstruktur prinzipiell formulierbar.
Die Vorprüfung zeigt aber drei zentrale Blocker für eine Freigabe: erstens die
nicht spezifizierte Rückstromsituation des PFM-Bucks bei fremdgehaltenem Bus,
zweitens die Stabilität des äußeren Eingangsregelkreises mit Buck, Kabel,
Frontend und mehreren gekoppelten Zellen, drittens der Kaltstart/Inrush bei
quellenseitiger statt busseitiger Analogversorgung. Die Datenblätter und
Herstellermodelle ermöglichen eine spätere Prüfung, ersetzen sie aber nicht.

Offen bleiben insbesondere OPV-/Referenz-MPN, Analogversorgung, RINJ-/Dioden-
Leckstrombudget, Anti-Windup, Frontend-Rückstromschutz, USB-Freigabe und
Suspend, 6S-SOA/Transientenschutz, Teiler-/Shunt-Toleranzen sowie die
Bestätigung der Verbraucherfenster.

## Quellen

- [TI TPS62933 Datenblatt SLUSEA4D](https://www.ti.com/lit/ds/symlink/tps62933.pdf) – Rev. D, Aug. 2022, insbesondere S. 5–6, 16, 19, 22, 24–25.
- [TI TPS62933 Produktseite und Modelle](https://www.ti.com/product/TPS62933) – PSpice-Modelle SLUM790/SLUM818 und TPS62933EVM.
- [TI INA186 Datenblatt SBOS318B](https://www.ti.com/lit/ds/symlink/ina186.pdf) – Rev. B, Juli 2021, insbesondere S. 1, 4–5.
- [TI INA186 Produktseite und A1-PSpice-Modell](https://www.ti.com/product/INA186) – SBOMBE8 und TINA-TI-Modell.
- [TI TPS6213x Datenblatt Rev. F](https://www.ti.com/lit/ds/symlink/tps62133.pdf) – MPN-Abgleich für TPS62130/TPS62130A/TPS62132/TPS62133.
- [ADI MAX17613A/B/C Datenblatt](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17613A-MAX17613C.pdf) – bestehender Vergleichskandidat, keine neue Auswahl.
