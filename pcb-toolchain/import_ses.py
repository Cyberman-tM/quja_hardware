from pathlib import Path
import argparse
import pcbnew


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("board", type=Path)
    ap.add_argument("ses", type=Path)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    board = pcbnew.LoadBoard(str(args.board))
    if board is None:
        raise RuntimeError(f"Cannot load board: {args.board}")
    if not pcbnew.ImportSpecctraSES(board, str(args.ses)):
        raise RuntimeError(f"SES import failed: {args.ses}")
    pcbnew.SaveBoard(str(args.output), board)
    print(f"saved={args.output}")


if __name__ == "__main__":
    main()
