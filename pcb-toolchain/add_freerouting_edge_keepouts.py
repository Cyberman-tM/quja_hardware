"""Add conservative signal/via keepouts just inside the physical outline."""

from __future__ import annotations

import argparse
from pathlib import Path


def block(x1, y1, x2, y2):
    # DSN coordinates are exported in micrometres by pcbnew.
    a, b, c, d = [int(round(v * 1000)) for v in (x1, y1, x2, y2)]
    return f'  (keepout "" (polygon signal 0 {a} {-d} {c} {-d} {c} {-b} {a} {-b} {a} {-d}))'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dsn", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    text = args.dsn.read_text(encoding="utf-8")
    # 0.45 mm is deliberately above the 0.2 mm copper-edge rule plus a
    # 0.1-mm radius for the smallest signal track. Pads are not blocked.
    strips = [
        block(20.0, 20.0, 20.45, 118.95),
        block(114.80, 20.0, 115.25, 118.95),
        block(20.0, 20.0, 115.25, 20.45),
        block(20.0, 118.50, 115.25, 118.95),
    ]
    marker = "  (placement\n"
    if marker not in text:
        raise RuntimeError("DSN placement section not found")
    args.output.write_text(text.replace(marker, "\n".join(strips) + "\n" + marker, 1), encoding="utf-8")
    print(f"edge_keepouts_added={len(strips)}")


if __name__ == "__main__":
    main()
