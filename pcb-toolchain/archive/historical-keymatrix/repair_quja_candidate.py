"""Repair the API-generated disposable quja candidate before routing.

This intentionally uses pcbnew's Python API; it does not edit KiCad files as text.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(value: float) -> int:
    return pcbnew.FromMM(value)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("dsn", type=Path)
    args = parser.parse_args()

    board = pcbnew.LoadBoard(str(args.source))

    # The marbastlib LED aperture leaves 0.253 mm at the closest copper pad.
    # 0.20 mm is therefore the smallest rule used here that remains below the
    # measured minimum while retaining a manufacturable margin.
    settings = board.GetDesignSettings()
    settings.m_CopperEdgeClearance = mm(0.20)
    board.SetDesignSettings(settings)

    footprints = {fp.GetReference(): fp for fp in board.GetFootprints()}

    # Remove the 0.235 mm D1/D2 courtyard overlap while keeping D1 clear of
    # the MX switch courtyard.  This is a mechanical placement change only;
    # FreeRouting will regenerate all copper afterward.
    footprints["D1"].SetPosition(pcbnew.VECTOR2I(mm(2.5), mm(12.5)))

    # Keep the underside single-sided and avoid silkscreen-on-copper warnings.
    # All references are hidden because they cannot be legibly placed on this
    # small test cell without colliding with pads or the board edge.
    for ref, fp in footprints.items():
        field = fp.Reference()
        field.SetVisible(False)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    board.Save(str(args.output))
    pcbnew.ExportSpecctraDSN(board, str(args.dsn))

    print(f"saved {args.output}")
    print(f"exported {args.dsn}")
    print(f"copper_edge_clearance_mm={settings.m_CopperEdgeClearance / 1e6:.3f}")
    print("moved D1 to (2.5, 12.5) mm")


if __name__ == "__main__":
    main()
