# Testschaltplan – M05 linearer USB-Pfad

## Netzlistebene

```text
USB_IN ─ F1/PTC ─ QP1 ──┐  QP2 ── SENSE+ RSHUNT SENSE− ── BUS_OUT
                         └─ common drain              470 µF
                         │
                    VCS = 20·I·RSHUNT

VSET 4.300 V ── CV: VFB = BUS_OUT (test-model target)
VILIM ───────── CC: VCS = VILIM
CV_OUT ──┐
         ├── QCV1/QCV2: Gates nach unten
CC_OUT ──┤   QCC1/QCC2: Gates nach lokalem Source oben
REV_TRIP ┘
                       └── QOFF1/QOFF2 ziehen Gates auf Source
ENABLE ── Hardware-AND ── QOFF; undefiniert/offen = AUS
```

`QP1` ist der lineare Leistungstransistor. `QP2` ist die separate
Rückstromsperre. Beide P-MOSFETs sind common-drain angeordnet; ihre Quellen
liegen an Eingangs- beziehungsweise Ausgangsseite und ihre Body-Dioden zeigen
vom gemeinsamen Drainknoten weg. Die Gates werden getrennt, aber von denselben
CV-/CC-Steuersignalen angesteuert, damit jedes Gate zu seinem eigenen
Source-Potential sicher abgeschaltet werden kann. `U_REV` vergleicht BUS_OUT
mit der geschützten Eingangsseite und schaltet beide Gates ab, sobald der
Ausgang um die Hysterese höher liegt oder die Eingangsversorgung fehlt.

## Regelung

`U_CV` regelt den geteilten BUS_OUT auf 4,0–4,6 V. `U_CC` vergleicht die
verstärkte Shuntspannung mit VILIM. CV steuert zwei NPN-Pull-downs für die
Gates. CC steuert zwei PNP-Pull-ups, jeweils gegen das lokale Source-
Potential. Erreicht der Strom das Limit, hebt CC beide Gates in Richtung
Source an und überstimmt damit die CV-Forderung. Gate-Pull-ups, QOFF1/QOFF2
und Gate-Source-Klammern ergeben bei fehlender Versorgung, Disable oder
undefiniertem Enable den sicheren AUS-Zustand.

## Sollwertbereiche

Bei 20 mΩ Shunt und INA181A2-Gain 50 gilt `VILIM = 1,0 V/A · I_LIMIT`:

| Limit | VILIM |
|---:|---:|
| 100 mA | 100 mV |
| 500 mA | 500 mV |
| 900 mA | 900 mV |
| 1,5 A | 1,500 V |
| 3,0 A | 3,000 V |

Der 100-mA-Punkt ist mit 2 mV Shuntspannung besonders offset- und driftkritisch.
Der reale Aufbau benötigt Kelvin-Anschlüsse und eine Fehlerbilanz aus Shunt,
INA181-Offset/Gain, Referenz und Sollwertnetz.

## Schutz und Grenzen

- F1/PTC, Eingangs- und Ausgangskondensatoren sowie eine thermisch geeignete
  Leiterplattenfläche sind erforderlich.
- Kurzschluss und Einschalten in einen ungeladenen 470-µF-Bus sind normale
  Prüfzustände der Simulation, aber keine Freigabe für Dauerbetrieb.
- Eine echte unabhängige Übertemperatur-/Latch-Abschaltung muss im späteren
  M05-Gesamtdesign ergänzt werden; dieser Testpfad bildet nur die lokale
  Enable-/Reverse-Sperre ab.
- Der lineare Pfad kann bei 5 V Eingang und niedriger Busspannung mehrere Watt
  in QP1/QP2 verlieren. DC-SOA und Kupfer-/Kühlbedingungen sind vor jedem
  Hardwaretest zu verifizieren.

