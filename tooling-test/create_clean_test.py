from pathlib import Path
import pcbnew

ROOT = Path(__file__).resolve().parent
LIB = Path(r"C:\Program Files\KiCad\10.0\share\kicad\footprints\Connector_PinHeader_2.54mm.pretty")
OUT = ROOT / "clean-router-test.kicad_pcb"

board = pcbnew.BOARD()
board.SetCopperLayerCount(2)

net1 = pcbnew.NETINFO_ITEM(board, "NET_A")
net2 = pcbnew.NETINFO_ITEM(board, "NET_B")
board.Add(net1)
board.Add(net2)

io = pcbnew.PCB_IO_KICAD_SEXPR()
for ref, pos in (("J1", (6, 10)), ("J2", (24, 10))):
    fp = io.FootprintLoad(str(LIB), "PinHeader_1x02_P2.54mm_Vertical")
    if fp is None:
        raise RuntimeError("Could not load pin-header footprint")
    fp.SetReference(ref)
    fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(pos[0]), pcbnew.FromMM(pos[1])))
    board.Add(fp)
    pads = list(fp.Pads())
    pads[0].SetNet(net1)
    pads[1].SetNet(net2)

def edge(a, b):
    shape = pcbnew.PCB_SHAPE(board)
    shape.SetShape(pcbnew.SHAPE_T_SEGMENT)
    shape.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(a[0]), pcbnew.FromMM(a[1])))
    shape.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(b[0]), pcbnew.FromMM(b[1])))
    shape.SetLayer(pcbnew.Edge_Cuts)
    shape.SetWidth(pcbnew.FromMM(0.05))
    board.Add(shape)

edge((1, 1), (29, 1))
edge((29, 1), (29, 19))
edge((29, 19), (1, 19))
edge((1, 19), (1, 1))

pcbnew.SaveBoard(str(OUT), board)
reloaded = pcbnew.LoadBoard(str(OUT))
if reloaded is None or reloaded.GetNetCount() < 3:
    raise RuntimeError("Clean test board reload failed")
dsn = ROOT / "clean-router-test.dsn"
if not pcbnew.ExportSpecctraDSN(reloaded, str(dsn)):
    raise RuntimeError("Clean test DSN export failed")
print(f"board={OUT}")
print(f"dsn={dsn}")
print(f"nets={reloaded.GetNetCount()}")
print(f"footprints={len(list(reloaded.GetFootprints()))}")
