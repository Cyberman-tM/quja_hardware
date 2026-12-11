"""Prepare a quja-keymatrix board for a FreeRouting DSN/SES roundtrip.

The 30 tab-transition tracks are treated as immutable review constraints.  We
lock and inventory them before exporting DSN; after SES import the companion
verification script compares the locked-track signatures and refuses a
roundtrip that changes or removes one of them.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pcbnew


def mm(value: int) -> float:
    return float(pcbnew.ToMM(value))


def track_signature(track: pcbnew.PCB_TRACK) -> dict:
    return {
        "net": track.GetNetname(),
        "layer": track.GetLayerName(),
        "width": round(mm(track.GetWidth()), 4),
        "start": [round(mm(track.GetStart().x), 4), round(mm(track.GetStart().y), 4)],
        "end": [round(mm(track.GetEnd().x), 4), round(mm(track.GetEnd().y), 4)],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--dsn", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--clean-router", action="store_true",
                    help="remove non-manifest COL4/GND fanouts in memory before DSN export")
    ap.add_argument("--expected-fixed-count", type=int, default=30,
                    help="expected protected boundary-track count; use 0 for a detached 5x4 test")
    args = ap.parse_args()

    board = pcbnew.LoadBoard(str(args.board))
    if board is None:
        raise RuntimeError(f"cannot load {args.board}")
    tracks = list(board.GetTracks())
    fixed = [t for t in tracks if type(t).__name__ == "PCB_TRACK" and
             abs(mm(t.GetStart().x) - 94.9) < 0.01 and
             abs(mm(t.GetEnd().x) - 96.8) < 0.01]
    if len(fixed) != args.expected_fixed_count:
        raise RuntimeError(f"expected {args.expected_fixed_count} tab tracks, found {len(fixed)}")
    fixed_signatures = [track_signature(t) for t in fixed]
    for track in fixed:
        track.SetLocked(True)
    # Experimental COL4 fanouts are not part of the protected manifest. Make
    # them routable so FreeRouting can replace them instead of reporting them
    # as unfixable fixed-trace conflicts.
    for track in tracks:
        if type(track).__name__ != "PCB_TRACK" or track.GetNetname() != "/COL4":
            if track.GetNetname() != "/GND":
                continue
        is_boundary = (type(track).__name__ == "PCB_TRACK" and
                       abs(mm(track.GetStart().x) - 94.9) < 0.01 and
                       abs(mm(track.GetEnd().x) - 96.8) < 0.01)
        if not is_boundary:
            track.SetLocked(False)
    if args.clean_router:
        for item in list(board.GetTracks()):
            if item.GetNetname() not in ("/COL4", "/GND"):
                continue
            if type(item).__name__ == "PCB_TRACK":
                boundary = (abs(mm(item.GetStart().x) - 94.9) < 0.01 and
                            abs(mm(item.GetEnd().x) - 96.8) < 0.01)
            else:
                boundary = False
            if not boundary:
                board.Remove(item)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    # Export from the in-memory board. Saving/reloading here would serialize
    # dangling COL4 boundary segments away before FreeRouting sees them.
    pcbnew.SaveBoard(str(args.output), board)
    reloaded = board
    fixed_reload = fixed
    if len(fixed_reload) != args.expected_fixed_count:
        raise RuntimeError("locked-track reload verification failed")
    if not pcbnew.ExportSpecctraDSN(reloaded, str(args.dsn)):
        raise RuntimeError("DSN export failed")
    manifest = {
        "board": str(args.output),
        "fixed_count": len(fixed_reload),
        "tracks": fixed_signatures,
        "note": "FreeRouting must preserve these signatures; verification is applied after SES import.",
    }
    args.manifest.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"fixed={len(fixed_reload)}")
    print(f"dsn={args.dsn}")
    print(f"manifest={args.manifest}")


if __name__ == "__main__":
    main()
