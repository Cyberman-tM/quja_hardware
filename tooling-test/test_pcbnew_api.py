from pathlib import Path
import pcbnew

ROOT = Path(__file__).resolve().parent
board = pcbnew.BOARD()
board.SetCopperLayerCount(2)

lib_dir = ROOT.parent / "hardware" / "quja-keymatrix-passive" / "libraries" / "marbastlib-mx.pretty"
io = pcbnew.PCB_IO_KICAD_SEXPR()
fp = io.FootprintLoad(str(lib_dir), "SW_MX_HS_CPG151101S11_1u")
if fp is None:
    raise RuntimeError("FootprintLoad returned None")
fp.SetReference("C_TEST")
fp.SetValue("100nF_TEST")
fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(10), pcbnew.FromMM(10)))
board.Add(fp)

out = ROOT / "api-roundtrip.kicad_pcb"
pcbnew.SaveBoard(str(out), board)
dsn = ROOT / "api-roundtrip.dsn"
if not pcbnew.ExportSpecctraDSN(board, str(dsn)):
    raise RuntimeError("ExportSpecctraDSN failed")

loaded = pcbnew.LoadBoard(str(out))
if loaded is None:
    raise RuntimeError("LoadBoard returned None")
print("pcbnew_api=ok")
print(f"footprints={len(list(loaded.GetFootprints()))}")
print(f"saved={out}")
print(f"dsn={dsn}")
