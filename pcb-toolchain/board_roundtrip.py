from pathlib import Path
import argparse
import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("board", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("library", type=Path)
    ap.add_argument("footprint")
    ap.add_argument("--x", type=float, default=10.0)
    ap.add_argument("--y", type=float, default=10.0)
    ap.add_argument("--rotation", type=float, default=0.0)
    ap.add_argument("--bottom", action="store_true")
    args = ap.parse_args()

    board = pcbnew.LoadBoard(str(args.board))
    if board is None:
        raise RuntimeError(f"Cannot load board: {args.board}")

    io = pcbnew.PCB_IO_KICAD_SEXPR()
    fp = io.FootprintLoad(str(args.library), args.footprint)
    if fp is None:
        raise RuntimeError(f"Cannot load footprint {args.footprint} from {args.library}")

    fp.SetReference("TOOL_TEST")
    fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(args.x), pcbnew.FromMM(args.y)))
    fp.SetOrientationDegrees(args.rotation)
    board.Add(fp)
    if args.bottom:
        fp.SetLayerAndFlip(pcbnew.B_Cu)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pcbnew.SaveBoard(str(args.output), board)

    reloaded = pcbnew.LoadBoard(str(args.output))
    if reloaded is None or len(list(reloaded.GetFootprints())) == 0:
        raise RuntimeError("Reload verification failed")
    dsn = args.output.with_suffix(".dsn")
    if not pcbnew.ExportSpecctraDSN(reloaded, str(dsn)):
        raise RuntimeError("DSN export failed")
    print(f"saved={args.output}")
    print(f"reloaded_footprints={len(list(reloaded.GetFootprints()))}")
    print(f"dsn={dsn}")


if __name__ == "__main__":
    main()
