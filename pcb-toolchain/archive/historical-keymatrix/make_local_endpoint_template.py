"""Create a local-routing template with six open electrical handoff points."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pcbnew


def mm(v: int) -> float:
    return round(float(pcbnew.ToMM(v)), 4)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.source))
    j1 = next(fp for fp in board.GetFootprints() if fp.GetReference() == "J1")
    pad_positions = {p.GetNumber(): p.GetPosition() for p in j1.Pads()
                     if p.GetNumber() in {"1", "2", "3", "4", "5", "6"}}
    removed = []
    for item in list(board.GetTracks()):
        if type(item).__name__ != "PCB_TRACK":
            continue
        points = [item.GetStart(), item.GetEnd()]
        hit = None
        for number, position in pad_positions.items():
            if any(p == position for p in points):
                hit = (number, position)
                break
        if hit is None:
            continue
        number, pad_position = hit
        inner = item.GetEnd() if item.GetStart() == pad_position else item.GetStart()
        removed.append({
            "pad": number,
            "net": item.GetNetname(),
            "layer": item.GetLayerName(),
            "width_mm": mm(item.GetWidth()),
            "endpoint_mm": [mm(inner.x), mm(inner.y)],
            "handoff_kind": "via" if any(
                t.GetPosition() == inner and type(t).__name__ == "PCB_VIA"
                for t in board.GetTracks()
            ) else "track_endpoint",
        })
        board.Remove(item)
    board.Remove(j1)
    removed.sort(key=lambda x: int(x["pad"]))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)
    args.manifest.write_text(json.dumps({
        "source": str(args.source),
        "handoff_points": removed,
        "note": "Open local handoff endpoints; no physical P_LOCAL footprint.",
    }, indent=2), encoding="utf-8")
    print(f"removed_j1_tail_tracks={len(removed)}")
    print(f"handoff_points={len(removed)}")


if __name__ == "__main__":
    main()
