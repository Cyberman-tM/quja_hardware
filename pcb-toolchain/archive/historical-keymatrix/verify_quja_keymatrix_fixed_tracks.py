"""Verify that the 30 protected tab-transition tracks survived SES import."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pcbnew


def mm(value: int) -> float:
    return float(pcbnew.ToMM(value))


def sig(t: pcbnew.PCB_TRACK) -> tuple:
    a = (round(mm(t.GetStart().x), 4), round(mm(t.GetStart().y), 4))
    b = (round(mm(t.GetEnd().x), 4), round(mm(t.GetEnd().y), 4))
    return (t.GetNetname(), t.GetLayerName(), round(mm(t.GetWidth()), 4), a, b)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--boundary-x", type=float, default=None)
    ap.add_argument("--require-locked", action="store_true")
    args = ap.parse_args()
    expected = json.loads(args.manifest.read_text(encoding="utf-8"))["tracks"]
    expected_set = {(x["net"], x["layer"], x["width"], tuple(x["start"]), tuple(x["end"])) for x in expected}
    board = pcbnew.LoadBoard(str(args.board))
    actual = {sig(t) for t in board.GetTracks() if type(t).__name__ == "PCB_TRACK"}
    missing = expected_set - actual
    if missing:
        raise SystemExit(f"fixed_tracks=FAIL missing={len(missing)}")
    matched = [t for t in board.GetTracks() if type(t).__name__ == "PCB_TRACK" and sig(t) in expected_set]
    unlocked = sum(1 for t in matched if not t.IsLocked())
    if args.require_locked and unlocked:
        raise SystemExit(f"fixed_tracks=FAIL unlocked={unlocked}")
    if args.boundary_x is not None:
        x = pcbnew.FromMM(args.boundary_x)
        crossings = [t for t in board.GetTracks()
                     if type(t).__name__ == "PCB_TRACK"
                     and t.GetStart().x != t.GetEnd().x
                     and (t.GetStart().x - x) * (t.GetEnd().x - x) <= 0]
        zone_crossings = sum(1 for z in board.Zones()
                             if z.GetBoundingBox().GetLeft() <= x <= z.GetBoundingBox().GetRight())
        if len(crossings) != len(expected_set) or zone_crossings:
            raise SystemExit(f"fixed_tracks=FAIL crossings={len(crossings)} zones_crossing={zone_crossings}")
        print(f"boundary_crossings=ok count={len(crossings)} zones_crossing=0")
    print(f"fixed_tracks=ok count={len(expected_set)} locked={len(matched)-unlocked}")


if __name__ == "__main__":
    main()
