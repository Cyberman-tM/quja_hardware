"""R4-Planungs-BOM und R3-Abgleich. Python 3, keine Netzverbindung."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOTS = (6,10,20)
OLD = [(69.41,105.09),(55.02,87.38),(44.42,74.27)]

def unit(item, qty):
    prices = item["preise"]
    if isinstance(prices[0],list):
        value = max((tier for tier in prices if tier[0]<=qty), key=lambda x:x[0])[1]
        return value,value
    return tuple(prices)

def pair(lo,hi):
    return f"{lo:.2f}–{hi:.2f}" if lo!=hi else f"{lo:.2f}"

def tab(head,rows):
    return "\n".join("| "+" | ".join(map(str,r))+" |" for r in [head,["---"]*len(head),*rows])

def generate(items):
    kept = [i for i in items if i["neu"]]
    old = [i for i in items if i["alt"]]
    assert len(old)==80 and len({i["id"] for i in items})==len(items)
    count=len(kept)
    placements=sum(i["neu"] for i in kept)
    joints=sum(i["neu"]*i["stellen"] for i in kept)
    header=["# R4 · Controller-BOM und Kosten", "Stand 6. Dezember 2026. USD netto, einseitige Standard-PCBA "
            "mit selektivem Werkslack. Jeder Typ erscheint einmal. K = R3-Katalogstaffel zum selben Stichtag, "
            "S = vorläufige Spezifikation mit Preisreserve. Die R3-Bezeichnungen in der letzten Tabelle dienen der Rückverfolgung. "
            "Es liegen weder ein CAM-Angebot noch eine bestellreife Stückliste vor.",
            f"Planstand je Controller: **{count} Typen, {placements} Bestückungspositionen, {joints} Lötstellen**. "
            "R3 hatte 80 Typen, 260 Positionen, 1.046 Lötstellen. Ein SMT-Pad/Schirmanschluss zählt als eine geplante Stelle."]
    rows=[]
    for i in kept:
        desc=i["beschreibung"] if i["grund"] in ("Gleiche Funktion","Weiterverwendet / Stückzahl angepasst","Neu in R4; Preisrahmen") else i["grund"]
        identifier = i["id"]
        if i["id"].startswith("C") and " · " in i["beschreibung"]:
            identifier += " " + i["beschreibung"].split(" · ")[0]
        rows.append([identifier,desc,i["neu"],i["stellen"],
                     "K" if isinstance(i["preise"][0],list) else "S",
                     " / ".join(pair(*unit(i,i["neu"]*n)) for n in LOTS)])
    header.append(tab(["Typ / Beschaffungs-ID","Funktion oder Spezifikation","Anzahl","Stellen/Stk.","Quelle","Preis/Stk. bei 6 / 10 / 20"],rows))
    results={}
    def add(label,value):
        results.setdefault(label,[]).append(value)
    for idx,n in enumerate(LOTS):
        def material(group,col,bound):
            return sum(i[col]*unit(i,i[col]*n)[bound] for i in group if i[col])
        core=[i for i in items if isinstance(i["preise"][0],list)]
        core4=material(core,"neu",0)
        low,high=(material(items,"neu",j) for j in (0,1))
        raw=(.65+11/n,1.8+30/n)  # zweilagiger Modellpreis
        coating=6.42/n+.16+75*.0048
        feeder=count*1.53/n
        fixed=feeder+(25.56+8.21)/n+coating
        asm=joints*.0016
        xr=1.64 if n<=10 else .82
        other=xr+.50225
        lo=low+raw[0]+fixed+asm+other
        hi=high+raw[1]+fixed+asm+20*(.0164-.0016)+other+20/n
        add("Katalogteile",pair(core4,core4))
        add("Schätzteile",pair(low-core4,high-core4))
        add("Material gesamt",pair(low,high))
        add("Rohplatine 2 Lagen",pair(*raw))
        add("Einrichtung / Schablone",f"{25.56/n:.2f} / {8.21/n:.2f}")
        add("Feeder",f"{feeder:.2f}")
        add("Bestückung (SMT / ggf. 20 manuelle Stellen)",pair(asm,asm+20*(.0164-.0016)))
        add("Röntgen, Verpackung, ggf. Vorrichtung + Handrüsten",pair(other,other+20/n))
        add("Werkslack",f"{coating:.2f}")
        add("R4 je Controller",pair(lo,hi))
        add("R4 Los",pair(lo*n,hi*n))
        add("R4 inkl. modellierter Fracht/EUSt pro Controller",pair((lo+25/n)*1.2,(hi+55/n)*1.2))
        add("R3 je Controller",pair(*OLD[idx]))
        add("R3−R4, unteres / oberes Szenario",f"{OLD[idx][0]-lo:.2f} / {OLD[idx][1]-hi:.2f}")
        add("Davon gleich bepreister Katalogkern, vor neuen Schätzteilen",f"{material(core,'alt',0)-core4:.2f}")
        add("Davon Feederdifferenz",f"{(80-count)*1.53/n:.2f}")
        add("Davon angenommener Lagen-/Rohplatinenwechsel",pair(1+20/n-raw[0],3+50/n-raw[1]))
    header+=["## Fertigung und Vergleich",tab(["USD je Board außer Los",*LOTS],[[k,*v] for k,v in results.items()]),
             "Kernteildifferenz, entfallene Feeder und angenommene Rohplatinenänderung sind bereits im Gesamtvergleich enthalten. "
             "Neue Teile wie der TCA9535 und der Eingangslimiter stehen in den Schätzteilen. Der Katalogvergleich allein überschätzt deshalb "
             "den Materialgewinn. Gleiche R3-Ansätze für Lack (75 cm² als Rechengröße), Röntgen (ein Modul), Einrichtgebühr, Schablone, "
             "1,53 USD je Feeder und Los sowie Arbeit. Preisbasis 2-Lagen-Modell 11–30 USD je Los plus 0,65–1,80 USD/Board. "
             "Bei vier Lagen die ausgewiesene Rohplatinendifferenz wieder addieren. Für die zweite Kostengrenze sind 16,42 USD Vorrichtung "
             "und 3,58 USD Handrüsten pro Los enthalten. Die WLCSP-/QFN-Auswahl kann weitere Röntgenprüfungen auslösen. "
             "Fracht 25–55 USD/Los, Österreich-Modell 20 % auf Ware plus Fracht, Abwicklung/Zoll und reale Lieferkonditionen offen. "
             "Economic ist erst mit freigegebenen Bauteilen und Lackprozess sinnvoll vergleichbar. Standard rechnet Basic und Extended pro Feeder ab.",
             "Die hohe Kostengrenze enthält 12,13 USD je TPS259470L (LCSC-Kleinmengen-Referenz, 10+: 11,76 USD). Die günstige Variante mit 1,50 USD ist eine Beschaffungsannahme, kein bestätigter JLC-Preis. Bei 2 USD tatsächlichem Preis fällt die hohe Rechnung um 10,13 USD/Board. Die entfernte R3-Klemmvariante ist im Katalogkern enthalten, der neue OVLO-Typ zählt unter Schätzteilen. [LCSC-Referenz](https://www.lcsc.com/product-image/C3662793.html) · [JLC-Bestückbarkeit](https://jlcpcb.com/partdetail/TexasInstruments-TPS259470LRPWR/C3662793)",
             "## Austauschbare Baugruppen pro Gerät",
             tab(["Baugruppe","preisseitige Annahme","je 6 / 10 / 20 Stück (Los)"],[
             ["NFC PV532","12 USD + 0,50–2 USD Kabel","75–84 / 125–140 / 250–280 USD"],
             ["NFC BerryBase als Alternative","7,20 EUR inkl. USt. plus Kabel","43,20 / 72 / 144 EUR ohne Kabel"],
             ["geschützter LFP-Pack mit NTC/PCM und Kabel","12–25 EUR Schätzung","72–150 / 120–250 / 240–500 EUR"],
             ["Aufnahme samt Kabel und Führungen","14 Federkontakte × 0,18–0,45 USD + Träger, Gegenstecker, Kabel, Zusammenbau 2–6 USD","27,12–73,80 / 45,20–123,00 / 90,40–246,00 USD"],
             ["passive Pyramide ohne Karten","4 Sockel × 0,20–0,85 USD, Platinen/Passiva 1,50–4,50, Tag 0,30–1,50, Mechanik/Montage 1,50–5,00","24,60–86,40 / 41,00–144,00 / 82,00–288,00 USD"]]),
             "Aufnahme somit 4,52–12,30 USD, Cartridge 4,10–14,40 USD je Stück. Karten, Entwicklung, Gehäusewerkzeuge, "
             "externe Tastenkappen/A1-Baugruppen und ggf. Einfuhr auf getrennte Sendungen separat. "
             "R3 setzte für eine aktive Pyramide ohne Karten 8,30–26,50 USD an; R4 braucht dafür die Kontaktaufnahme. "
             "R3 weist deren Mechanik nicht gleichwertig aus. Daraus folgt kein verlässlicher Systempreisvorteil dieser Höhe.",
             "## Prüfung der 80 R3-Einkaufspositionen",
             tab(["R3-Typ / alte Funktion","R3 → R4 Stk.","Entscheidung"],[[i["id"]+" · "+i["beschreibung"],f'{i["alt"]} → {i["neu"]}',i["grund"]] for i in old]),
             "[JLCPCB Gebührentabelle](https://jlcpcb.com/help/article/pcb-assembly-price) · "
             "[Werkslack](https://jlcpcb.com/help/article/conformal-coating-spray-service) · "
             "[AT-Einfuhr](https://www.bmf.gv.at/themen/zoll/internethandel-fernverkauf/internet-shopping-versandhandel.html)"]
    return "\n\n".join(header)+"\n"

if __name__ == "__main__":
    items=json.loads((ROOT/"kalkulationsbasis.json").read_text("utf-8"))
    (ROOT/"BOM-KOSTEN.md").write_text(generate(items),encoding="utf-8")
