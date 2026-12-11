"""Reproducible R5 controller cost comparison.

All values are planning ranges in EUR net per controller for a ten-piece lot.
They use the same Standard-Assembly basis for variants A-C. Variant D includes
the purchased ESP32 board and its carrier assembly. This is not a quotation.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Variant:
    name: str
    types: str
    positions: str
    material: tuple[float, float]
    assembly: tuple[float, float]

    @property
    def pcba(self):
        return tuple(self.material[i] + self.assembly[i] for i in range(2))


VARIANTS = (
    Variant("A direct ESP32", "39–45", "108–122", (14, 22), (11, 18)),
    Variant("B TCA9535 + AW9523B", "46–52", "137–151", (22, 34), (20, 38)),
    Variant("C separate scan MCU", "43–49", "124–139", (17, 26), (15, 25)),
    Variant("D commercial board + carrier", "31–37 + board SKU", "78–96", (18, 28), (12, 21)),
)


# Corrected preliminary single-piece list for variant B. Quantities are
# placements, not electrical nets; repeated protection is deliberately not
# counted in another group.
BOM_B = (
    ("USB1/USB2 source protection and selection", 19, 9),
    ("5-V input to 3.3-V regulator and local bulk", 12, 6),
    ("ESP32, USB data, reset, boot and watchdog", 27, 9),
    ("Matrix TCA9535, three FFCs and scan passives", 27, 6),
    ("AW9523B, red emblem, choH/Num and status", 18, 7),
    ("NFC connector and switched supply", 7, 3),
    ("Pyramid contacts, interlock and card supply", 12, 5),
    ("Test, mounting and remaining signal connectors", 15, 6),
)


def main():
    print("R5 controller cost model: EUR net/controller, ten-piece lot")
    for variant in VARIANTS:
        low, high = variant.pcba
        print(f"{variant.name}: {low:.0f}–{high:.0f} EUR PCBA; "
              f"material {variant.material[0]:.0f}–{variant.material[1]:.0f}; "
              f"assembly {variant.assembly[0]:.0f}–{variant.assembly[1]:.0f}; "
              f"positions {variant.positions}; types {variant.types}")
    print("\nVariant B preliminary placement groups:")
    print(f"positions={sum(row[1] for row in BOM_B)}, "
          f"group-type entries={sum(row[2] for row in BOM_B)}")
    for name, positions, types in BOM_B:
        print(f"- {name}: {positions} positions, {types} type entries")


if __name__ == "__main__":
    main()
