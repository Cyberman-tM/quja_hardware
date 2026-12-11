"""Create silk-trimmed project library variants of two KiCad footprints."""

import argparse
from pathlib import Path
import pcbnew as pcb

from build_quja_strip_regions import CONNECTOR


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stock", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    lib = pcb.PCB_IO_KICAD_SEXPR()
    for stock_library, name, local in (
        ("Connector_FFC-FPC", CONNECTOR, "FH12-14S-0.5SH_Edge"),
        ("Connector_JST", "JST_PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical", "JST_PH_B2B-PH-SM4-TB_Edge"),
    ):
        fp = lib.FootprintLoad(str(args.stock / (stock_library + ".pretty")), name)
        if fp is None:
            raise RuntimeError(f"Cannot load {name}")
        items = fp.GraphicalItems()
        for i in reversed(range(items.size())):
            it = items.begin()
            for _ in range(i):
                it.incr()
            if it.value().GetLayer() == pcb.F_SilkS:
                items.erase(it)
        fp.SetFPIDAsString("quja-strip:" + local)
        lib.FootprintSave(str(args.output), fp)
