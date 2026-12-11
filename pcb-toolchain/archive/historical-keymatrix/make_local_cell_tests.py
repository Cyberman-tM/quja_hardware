"""Create permanent and optional local-routing cell validation boards."""

from __future__ import annotations

import argparse
from pathlib import Path

import pcbnew


def mm(v: float) -> int:
    return pcbnew.FromMM(v)


def remove_graphics(fp) -> None:
    for item in list(fp.GraphicalItems()):
        fp.Remove(item)


def local_handoff(source, board, ref: str, y_shift: float):
    j1 = next(fp for fp in source.GetFootprints() if fp.GetReference() == "J1")
    fp = pcbnew.Cast_to_FOOTPRINT(j1.Duplicate(False))
    remove_graphics(fp)
    fp.SetReference(ref)
    fp.SetValue("LOCAL_TRANSFER_6")
    fp.SetFPIDAsString("quja-keymatrix-local:LOCAL_TRANSFER_6")
    fp.SetExcludedFromBOM(True)
    fp.SetExcludedFromPosFiles(True)
    fp.SetPosition(pcbnew.VECTOR2I(0, mm(y_shift)))
    board.Add(fp)
    return fp


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--permanent", type=Path, required=True)
    ap.add_argument("--optional", type=Path, required=True)
    ap.add_argument("--optional-without-edge-cuts", action="store_true")
    args = ap.parse_args()
    source = pcbnew.LoadBoard(str(args.source))

    permanent = pcbnew.LoadBoard(str(args.source))
    old = next(fp for fp in permanent.GetFootprints() if fp.GetReference() == "J1")
    permanent.Remove(old)
    local_handoff(source, permanent, "P_LOCAL", 0.0)
    pcbnew.SaveBoard(str(args.permanent), permanent)

    optional = pcbnew.LoadBoard(str(args.source))
    p = local_handoff(source, optional, "P_LOCAL", 3.0)
    j1 = next(fp for fp in optional.GetFootprints() if fp.GetReference() == "J1")
    j1.SetFPIDAsString("quja-keymatrix-local:LOCAL_TRANSFER_6")
    for p_pad in p.Pads():
        j_pad = next(x for x in j1.Pads() if x.GetNumber() == p_pad.GetNumber())
        track = pcbnew.PCB_TRACK(optional)
        track.SetStart(j_pad.GetPosition())
        track.SetEnd(p_pad.GetPosition())
        track.SetWidth(mm(0.3))
        track.SetLayer(pcbnew.B_Cu)
        track.SetNetCode(j_pad.GetNetCode())
        optional.Add(track)
    if args.optional_without_edge_cuts:
        optional.RemoveAllItemsOnLayer(pcbnew.Edge_Cuts)
    pcbnew.SaveBoard(str(args.optional), optional)
    print("permanent=local_handoff_only")
    print("optional=local_handoff_to_external_six_pads")


if __name__ == "__main__":
    main()
