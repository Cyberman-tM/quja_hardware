"""R6-Kostenrahmen ohne Scheinsumme.

Die Pyramide, microSD-Karten, Powerbank und Batterien sind ausgeschlossen.
Eine belastbare Tastatursumme wird erst nach M04/M05/M08/M14 und der
Bestückungsqualifikation des M03 erstellt.
"""

A1_PER_KEYBOARD = 115.03 / 20 * 3

KNOWN = {
    "m01_esp32_s3_module": 6.00,
    "m03_stm32g030k8t6_preliminary": 2.00,
    "m10_presence_switch_ese16j001": 0.50,
    "a1_three_boards_linear_orientation": A1_PER_KEYBOARD,
}

OPEN_BLOCKS = (
    "M04 LED-Treiber und LEDs (7-Kanal-Arbeitsstand, Bestätigung offen)",
    "M05 PowerPath und Schutz",
    "M06 Audio (vorläufiger Planwert 4 EUR, keine Einkaufssumme)",
    "M07 Ausfallwarnung",
    "M08 NFC-Subsystem",
    "M10 Dock-Federkontakte/Freigabelogik/SPI-Schutz",
    "M12 Bedienelemente",
    "M14 Carrier, Bestückung, Versand und Steuern",
)


if __name__ == "__main__":
    print(f"Known preliminary items: {sum(KNOWN.values()):.2f} EUR")
    for name, value in KNOWN.items():
        print(f"{name}: {value:.2f} EUR")
    print("Open blocks; no total is claimed:")
    for name in OPEN_BLOCKS:
        print(f"- {name}")
