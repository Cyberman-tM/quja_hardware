"""Create a standalone logical-routing template from the verified keycell."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.source))
    interface = next(fp for fp in board.GetFootprints() if fp.GetReference() == "J1")
    interface.SetReference("P_LOCAL")
    interface.SetValue("LOCAL_TRANSFER_6_LOGICAL")
    interface.SetFPIDAsString("quja-keymatrix-local:CELL_LOCAL_TRANSFER_6")
    interface.SetExcludedFromBOM(True)
    interface.SetExcludedFromPosFiles(True)
    library = args.output.parent / "quja-keymatrix.pretty"
    library.mkdir(parents=True, exist_ok=True)
    pcbnew.FootprintSave(str(library), interface)
    pcbnew.SaveBoard(str(args.output), board)
    print("template=local-routing")
    print("handoff_pads=6")
    print("source_tracks=45")


if __name__ == "__main__":
    main()
