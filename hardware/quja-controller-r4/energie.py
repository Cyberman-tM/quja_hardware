"""R4-Planungsrechnungen. Python 3, Ströme in mA, Zeiten in ms, Spannungen in V."""
from pathlib import Path

BASE = Path(__file__).resolve().parent
# Die Mindestspannung im Nenner ergibt eine konservative obere Laststromgrenze.
VHIGH, VLOW, ETA, ESR, LEAK = 3.72, 3.10, 0.82, 0.10, 0.5
DERATING = 0.80 * 0.90 * 0.90
profiles = {
    "Frühes USB, synthetisch": [(30, 28), (3, 90), (15, 35), (4, 85), (25, 32)],
    "R3-Vergleichslast, synthetisch": [(80,55), (15,150), (8,260), (45,100), (10,240), (200,75)],
}

def boot(profile, feed):
    deficit_mc = required_mf = 0.0
    for duration, load in profile:
        net = load * 3.3 / (VLOW * ETA) + LEAK - feed
        end_mc = max(0.0, deficit_mc + net * duration / 1000)
        margin = VHIGH - VLOW - max(0, net) * ESR / 1000
        if margin <= 0:
            raise ValueError("Spannungsfenster durch ESR ausgeschöpft")
        required_mf = max(required_mf, max(end_mc, deficit_mc) / (DERATING * margin))
        deficit_mc = end_mc
    return required_mf

def table(headers, rows):
    return "\n".join("| " + " | ".join(map(str, row)) + " |" for row in [headers, ["---"] * len(headers), *rows])

def usb(load, charge=0, sys=3.8, eff=.82):
    # Linearer Power-Path: Strom hinein entspricht näherungsweise SYS-Strom plus Ladestrom.
    return 3 + load * 3.3 / (sys * eff) + charge

def battery(load, volts=3.2, eff=.90):
    return .08 + load * 3.3 / (volts * eff)

def report():
    rows = []
    for name, phases in profiles.items():
        for feed in (30, 44, 65):
            c = boot(phases, feed)
            pre = c * 1.2 * VHIGH / (38 - LEAK)
            rows.append([name, feed, f"{c:.2f}", f"{pre:.2f}", f"{pre+sum(t for t,_ in phases)/1000:.2f}"])
    parts = ["# R4 · Rechenprotokoll", "## Kaltstart vor der Konfiguration",
             "Alle Profile sind synthetisch. Je Paar Dauer in ms und Last an 3,3 V in mA. " +
             " / ".join(f"{k}: {v}" for k,v in profiles.items()),
             "Der Puffer sitzt am Eingang des Buck-Boost hinter der rückstromgesperrten SYS-Zufuhr. "
             "Je Phase: Idef = I3V3 × 3,3 / (3,10 × 0,82) + 0,5 mA Leck − garantierter Zufluss. "
             "Positive Defizite integrieren, Nachladung höchstens bis 3,72 V. Nenn-C berücksichtigt "
             "0,8 × 0,9 × 0,9 nutzbare Kapazität und den Spannungsstoß am kalten/gealterten Gesamt-ESR 0,10 Ω. "
             "Vorladung aus Null mit +20 % C und 38 mA brutto. Zeiten bis Profilende ohne weitere POR-/USB-Delays. "
             "Die 30/44/65 mA sind Varianten des laufenden Zuflusses bei eingeschaltetem ESP; die separate Vorladephase setzt 38 mA voraus.",
             table(["Profil","Zufluss mA","C nominal mF","Vorladung s","Vorladung + Profil s"],rows),
             "Bei 44 mA Zufluss sind für beliebig langes Warten auf SET_CONFIGURATION höchstens "
             f"{(44-LEAK)*VLOW*ETA/3.3:.1f} mA an 3,3 V garantiert. "
             "Für die Phase zwischen Attach und Hostantwort den gemessenen Mittelwert gesondert einsetzen. "
             "Ein endlicher Kondensator deckt kein dauerhaftes Defizit. Ohne Puffer gilt dieselbe Grenze auch im Puls."]
    # Jeweils Gesamtstrom an der 3V3-Schiene. Die Ladeangabe ist separater USB-Eingangsstrom.
    cases = [
        ("BLE Standby",2.4,7,0), ("BLE Schreiben",26.4,260,0),
        ("HID sparsam",45,161,0), ("WLAN/Web ohne Karte",142,370,0),
        ("USB MSC, 1 aktiv + 3 idle",52+65+3*2,165+200+3*10,0),
        ("WLAN, 1 aktiv + 3 idle",145+65+3*2,370+200+3*10,0),
        ("HID + 4 Karten im internen Busy",52+4*65,165+4*200,0),
        ("WLAN + NFC + Licht + 4 Busy, Sperrfall",140+102+10+4*65,360+180+55+5+4*200,0),
        ("HID + Laden",45,161,350), ("Aus + Laden",0,0,350)]
    rows = []
    for name,typ,peak,charge in cases:
        rows.append([name,f"{typ}/{peak}",f"{usb(typ,charge,4.5,.90):.0f}/{usb(peak,charge*1.10):.0f}",
                     "–" if charge else f"{battery(typ):.0f}/{battery(peak,2.8,.82):.0f}"])
    parts += ["## Leistungsbilanz",
              "Planwerte typisch/Spitze; Kartenströme sind Anforderungen an eine zu qualifizierende Kartenliste. "
              "3 mA USB-Hilfsreserve im Wachzustand, BQ SYS 4,5/3,8 V, η 90/82 %. "
              "Bei Akku 3,2/2,8 V am Regler, 0,08 mA Nebenstrom. Spitzen addieren sich als Testfall, nicht als gewährtes Profil.",
              table(["Fall","3V3 mA","USB mA typ./Spitze","Pack mA typ./Spitze"],rows)]
    day = 8*battery(26.4) + 16*battery(2.4) + 1500*.02/30
    parts += ["## Lauf- und Ladezeit",
              f"1.500 mAh bei 3,2 V = 4,80 Wh. Nutzfenster 85 %, gealtert 80 % Rest. "
              f"8 h BLE-Schreiben + 16 h Standby, 2 %/Monat Selbstentladung: {day:.1f} mAh/Tag, "
              f"{1275/day:.2f} Tage neu und {1020/day:.2f} Tage gealtert. Dauerhafter WLAN-Dateizugriff "
              f"im typischen Einkartenfall: {1275/battery(216):.2f} h neu. Aus bei geschätzten 35 µA: ca. 55 mAh/Monat inkl. Selbstentladung.",
              "Ladung aus leer: 1,2 × 1.500 mAh / Ieff ergibt 5,14 h bei 350 mA, 5,84 h bei 308 mA, "
              "7,20 h bei 250 mA. Vorladung tiefentladener Packs separat. Endpunkt und Temperatur sind zu messen.",
              "## Wärme und Kontaktverluste",
              "Linear bei 5,0 V, Pack 3,2 V und 350 mA: 0,630 W. Zusätzlich (5,0−4,5) V × 0,15 A = 0,075 W SYS-Pfad. "
              "Heißer Eckfall (5,25−3,1) × 0,35 + (5,25−4,5) × 0,30 = 0,978 W. Mit JEDEC-θJA 68,3 K/W "
              "und 40 °C Umgebung ergeben sich rund 88 bzw. 107 °C. Gehäuse, Leiterplatte und Lack verändern diesen Wert. "
              "Bei 0,6 A an 3,3 V und 82 % Wirkungsgrad verliert der Buck-Boost 0,435 W. "
              "0,8 A über 0,15 Ω komplette Dockschleife: 0,12 V und 96 mW. Ein einzelner schlechter Kontakt mit 0,25 Ω: 160 mW."]
    return "\n\n".join(parts) + "\n"

if __name__ == "__main__":
    (BASE/"RECHENWERTE.md").write_text(report(),encoding="utf-8")
