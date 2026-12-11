from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "analysis.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)

limits = [0.100, 0.500, 0.900, 1.500, 3.000]
rows = []
for current in limits:
    r_ohm = 2650 * 0.198 / current - 14
    rows.append({"case": f"ILIM_{int(current*1000)}mA", "current_A": current,
                 "r_ilim_ohm": r_ohm, "status": "datasheet example" if current in (1.5, 3.0) else "formula-derived; verify"})

for vin in (5.25, 5.00, 4.75, 4.50, 4.25):
    for vset in (4.0, 4.3, 4.6):
        for iout in (0.25, 0.50, 0.90, 1.50, 3.00):
            rows.append({"case": "POWER", "vin_V": vin, "vset_V": vset,
                         "current_A": iout, "drop_V": vin-vset,
                         "ldo_loss_W_ideal": (vin-vset)*iout,
                         "status": "calculation; excludes GND current"})

fields = sorted({key for row in rows for key in row})
with OUT.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
print(f"wrote {OUT} ({len(rows)} rows)")
