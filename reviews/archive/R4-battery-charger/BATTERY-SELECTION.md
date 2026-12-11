# LiFePO₄-Akkupacks für quja'

Stand: 07.12.2026. Recherche auf wenige 1S-Kandidaten mit dokumentierter
Schutzschaltung, NTC und Kleinserienbezug begrenzt. Preise und Lagerstände sind
Momentaufnahmen. Ein Kandidat gilt erst nach Vorlage der Originalnachweise für
das konkrete Pack als freigegeben.

## Ergebnis

Ein vollständig öffentlich belegter Kandidat mit allen geforderten Nachweisen
wurde nicht gefunden. Technisch am interessantesten sind:

1. **HIMAX 18650 1S2P, 3.2 V / 3000 mAh** als größerer Akku.
2. **BatterySpace CU-JAS232-V4, 18650, 3.2 V / 1500 mAh** als Standardakku.
3. **Liteplan LP38/S/TE, 3.2 V / 3.8 Ah** als flacher/stabförmiger Nachrüstkandidat.

Bei allen drei müssen vor Bestellung insbesondere IEC 62133-2, der konkrete
UN-38.3-Testbericht und der NTC-Wert/B-Wert des gelieferten Packs bestätigt
werden.

## Kandidaten

| Kandidat / Bezug | Mechanik, Kapazität, Gewicht | Laden / Temperatur | Schutz, NTC, Nachweise | Preis / Status |
|---|---|---|---|---|
| **HIMAX 18650 1S2P**; [Herstellerseite](https://www.himaxbatt.com/product/himax-3-2v-3000mah-18650-lifepo4-battery-pack-for-rfid-based-tracking-systems/) | 70 × 40 × 25 mm, ca. 3000 mAh, Gewicht öffentlich nicht angegeben | 3.65 V CC/CV; Standard 600 mA, max. 1500 mA; Entladung −20…+70 °C | Überladung, Tiefentladung, Überstrom, Kurzschluss und NTC-Temperaturschutz; JST-PH 2.0 mit verpolungssicherer Ausführung; UN 38.3, MSDS und Transportberichte angegeben; IEC 62133-2 nicht angegeben | Kein öffentlicher Preis; Hersteller-/Kleinserienanfrage. **Bester 1S2P-Kandidat, Nachweise offen.** |
| **BatterySpace CU-JAS232-V4 18650**; [Produkt](https://www.batteryspace.com/lifepo4-18650-battery-3-2v-1500mah-4-8a-rate-4-wh-with-thermister.aspx) | 68 × 23 mm inklusive PCB, 1500 mAh, 48 g; Molex 4-polig, getrennte NTC-Leitungen | 3.65 V; Standard 750 mA, max. 1500 mA; Laden 0…45 °C, Entladen −10…+60 °C | 4-A-PCB, Vishay NTCLE400E3103H; UN 38.3 passed angegeben; IEC 62133-2 für dieses Pack nicht angegeben | 21,79 USD, build-to-order, 5–10 Werktage; US-Bezug. **Guter Standardkandidat, IEC-/PCM-Funktionsnachweis offen.** |
| **Liteplan LP38/S/TE**; [Datenblatt](https://www.liteplan.com/wp-content/uploads/2025/10/1-LP38-S-TE.pdf) | 90 × 27 × 28 mm, 3.8 Ah, 110 g; TE-Stecker | Abschaltung/Wiederanlauf 3.65/3.45 V; 950 mA 3-h-Nennstrom; 5…55 °C | PCM und NTC, NTC-Leitung angegeben; UN3480/UN3481-Versandhinweise; IEC 62133-2 und vollständige Überstrom-/Kurzschlussdaten nicht angegeben | Preis auf Datenblatt nicht angegeben; UK-Bezug. **Mechanisch interessant, Sicherheitsdokumente nachfordern.** |
| **iBorn 18650-1500-1S1P mit PCM**; [Produkt](https://ibornbattery.com/products/32v-1500mah-18650-lifepo4-battery-with-pcm) | max. 18.5 × 69.5 mm, 1500 mAh; Gewicht nicht angegeben | 3.65 V; Standard 0.2C, max. 1C; Laden 0…45 °C, Entladen −20…+60 °C | PCM; CE, RoHS, UN 38.3, IEC 62133 und MSDS werden genannt; NTC-Spezifikation und Steckverbinder nicht dokumentiert | Nur Anfrage/Quote; kein öffentlicher Preis. **Nur mit explizitem 10-kΩ-NTC und Pack-Zertifikaten weiterverfolgen.** |

## Bauformen ohne geeigneten Nachweis

- **Einzelne 18650-Zellen:** EU-Angebote wie Powersonic/AccuShop sind
  ungeschützt und ohne NTC; sie erfüllen die Pack-Anforderung nicht.
- **21700:** Kein belastbarer 1S-LiFePO₄-Pack mit PCM, NTC und den geforderten
  Nachweisen in Kleinserie gefunden.
- **26650:** 3.2-V-/3.3-Ah-Zellen sind in Österreich/EU erhältlich, aber meist
  ungeschützt. Ein 26650-Pack mit 10-kΩ-NTC ist bei BatterySpace verfügbar, ist
  dort jedoch ausdrücklich noch nicht UN-38.3-geprüft und daher kein freigegebener
  Kandidat.

## Austauschbarkeit und BQ25185-Referenz

Mehrere Packs mit 3.2 V nominal und 3.65 V Ladeschluss können grundsätzlich
dieselbe Ladeelektronik verwenden, sofern Ladestrom, NTC-Kennlinie, Steckbelegung
und Schutzschwellen für jedes Pack dokumentiert und geprüft sind. Der Akku darf
nicht nur über den Stecker kompatibel sein.

Der [BQ25185](https://www.ti.com/lit/ds/symlink/bq25185.pdf) unterstützt LiFePO₄
und eine Ladeschlussspannung von 3.65 V. Sein Lade-Sicherheitstimer beträgt in
der aktuellen Revision **360 Minuten**, der Vorlade-Timer 25 % davon. Der
BQ25185 erwartet für die Standard-NTC-Auswertung 10 kΩ bei 25 °C und β(25/85) =
3435 K. Ein 1500-mAh-Pack bei 0.2C oder ein 3000-mAh-Pack bei deutlich unter
0.5C kann deshalb am Timer scheitern; der gewählte Ladestrom muss zusammen mit
CV-Abschaltung, Lastanteil und NTC geprüft werden.

## Vor einer Auswahlentscheidung nachfordern

- Pack-spezifisches Datenblatt mit PCM-Schwellwerten für Überladung,
  Tiefentladung, Lade-/Entladeüberstrom und Kurzschluss.
- IEC-62133-2-Zertifikat/Testbericht und UN-38.3-Test Summary für genaues
  Modell, Zellcharge und Packkonfiguration.
- NTC-Widerstand und B-Wert bei 25 °C, Steckerbelegung und Polarität.
- Maßzeichnung inklusive PCM, Kabel und Stecker, Gewicht, MOQ, Lieferzeit und
  EU-/Österreich-Bezug.
- Bestätigung, dass der Pack mit einem 3.65-V-LiFePO₄-Ladeprofil und dem
  360-min-Sicherheitstimer des BQ25185 betrieben werden darf.
