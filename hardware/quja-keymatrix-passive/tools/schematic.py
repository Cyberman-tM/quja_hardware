"""Generate matching full, main and strip schematics from verified symbols."""

import argparse
import re
import uuid
from pathlib import Path


PROJECT = "quja-keymatrix-passive"
NS = uuid.UUID("70153b55-c5c8-441c-87f2-8f88d91a2d84")
ROOT = str(uuid.uuid5(NS, "root"))
SW = "marbastlib-mx:MX_SW_HS_CPG151101S11"
DIODE = "Device:D"


def uid(seed):
    return str(uuid.uuid5(NS, seed))


def block(text, start):
    end = re.finditer(r'"(?:\\.|[^"\\])*"|[()]', text[start:])
    depth = 0
    for token in end:
        if token[0] == "(":
            depth += 1
        elif token[0] == ")":
            depth -= 1
            if depth == 0:
                return text[start:start + token.end()]
    raise ValueError(f"Truncated S-expression at {start}")


def definition(text, symbol):
    marker = f'(symbol "{symbol}"'
    return block(text, text.index(marker))


def connector_id(count):
    return f"Connector_quja:XUNPU_FPC-05F-{count}PH20_1x{count:02d}_P0.50mm"


def project_name(region):
    return PROJECT if region == "full" else f"{PROJECT}-{region}"


def pin_function(row, col):
    return (f"X_ROW{row}", "X_COL4") if col == 4 else (f"ROW{row}", f"COL{col}")


def cell_number(row, col):
    if col == 4:
        return 21 + row
    return row * 4 + (col + 1 if row % 2 == 0 else 4 - col)


def label(name, x, y, angle=0):
    anchor = "right" if angle == 180 else "left"
    return f'''(label "{name}" (at {x:.2f} {y:.2f} {angle})
        (effects (font (size 1 1)) (justify {anchor} bottom))
        (uuid "{uid(f'label:{name}:{x:.2f}:{y:.2f}')}"))'''


def wire(x1, x2, y):
    return f'''(wire (pts (xy {x1:.2f} {y:.2f}) (xy {x2:.2f} {y:.2f}))
        (stroke (width 0) (type default)) (uuid "{uid(f'wire:{x1:.2f}:{x2:.2f}:{y:.2f}')}"))'''


def note(text, x, y):
    return f'''(text "{text}" (at {x:.2f} {y:.2f} 0)
        (effects (font (size 1.25 1.25)) (justify left))
        (uuid "{uid(f'note:{text}')}"))'''


def instance(ref, value, library, footprint, x, y, angle, count, project, text_above):
    value_y = text_above - 2.0
    pins = "\n".join(f'(pin "{pin}" (uuid "{uid(f"{ref}.{pin}")}"))'
                     for pin in range(1, count + 1))
    return f'''(symbol (lib_id "{library}") (at {x:.2f} {y:.2f} {angle})
        (unit 1) (exclude_from_sim no) (in_bom yes) (on_board yes)
        (in_pos_files yes) (dnp no) (uuid "{uid(ref)}")
        (property "Reference" "{ref}" (at {x:.2f} {value_y - 1.65:.2f} 0)
            (effects (font (size 1 1))))
        (property "Value" "{value}" (at {x:.2f} {value_y:.2f} 0)
            (effects (font (size .85 .85))))
        (property "Footprint" "{footprint}" (at {x:.2f} {y:.2f} 0)
            (effects (font (size 1 1)) (hide yes)))
        {pins}
        (instances (project "{project}" (path "/{ROOT}" (reference "{ref}") (unit 1)))))'''


def generate(region, out, archived, system):
    project = project_name(region)
    sw_lib = archived.parent / "libraries" / "marbastlib-local.kicad_sym"
    symbol = definition(sw_lib.read_text(encoding="utf-8"), SW.split(":")[1])
    out.joinpath("libraries").mkdir(parents=True, exist_ok=True)
    out.joinpath("libraries", "marbastlib-local.kicad_sym").write_text(
        f'(kicad_symbol_lib (version 20231120) (generator "kicad_symbol_editor")\n{symbol}\n)\n',
        encoding="utf-8",
    )
    reference = archived.read_text(encoding="utf-8")
    connector = system.joinpath("Connector_Generic.kicad_sym").read_text(encoding="utf-8")
    lib_ids = (6,) if region == "strip" else (6, 10)
    defs = [symbol.replace('(symbol "', '(symbol "marbastlib-mx:', 1),
            definition(reference, DIODE)]
    for count in lib_ids:
        defs.append(definition(connector, f"Conn_01x{count:02d}").replace(
            '(symbol "', '(symbol "Connector_Generic:', 1))
    title = {"full": "5x5 with detachable strip", "main": "Detached 5x4",
             "strip": "Detached 5x1"}[region]
    parts = [f'''(kicad_sch (version 20260306) (generator "eeschema")
        (generator_version "10.0") (uuid "{ROOT}") (paper "A3")
        (title_block (title "quja' Passive Matrix - {title}") (rev "A1")
        (comment 1 "ROW -> MX switch -> diode -> COL")
        (comment 2 "No power or ground pins on the passive matrix"))
        (lib_symbols {' '.join(defs)})''']
    for row in range(5):
        cols = range(5) if region == "full" else range(4) if region == "main" else (4,)
        for col in cols:
            number = cell_number(row, col)
            x = 33.02 + 55.88 * (col if region != "strip" else 0)
            y = 33.02 + 25.4 * row
            d = x + 20.32
            row_net, col_net = pin_function(row, col)
            parts += [
                instance(f"SW{number}", "CPG151101S11-16", SW,
                         "marbastlib-mx:SW_MX_HS_CPG151101S11_1u",
                         x, y, 0, 2, project, y - 3.30),
                instance(f"D{number}", "1N4148W", DIODE, "Diode_SMD:D_SOD-123",
                         d, y, 180, 2, project, y - 1.0),
                label(row_net, x - 7.62, y, 180), wire(x - 7.62, x - 5.08, y),
                label(f"SW_D{number}", x + 5.08, y), wire(x + 5.08, d - 3.81, y),
                wire(d + 3.81, d + 6.35, y), label(col_net, d + 6.35, y),
            ]
    row_nets = [f"ROW{i}" for i in range(5)]
    connectors = [
        ("J1", 10, 48.26, 180.34, row_nets + [f"COL{i}" for i in range(5)]),
        ("J2", 6, 104.14, 180.34, row_nets + ["COL4"]),
        ("J3", 6, 269.24 if region == "full" else 48.26, 180.34,
         ["X_COL4"] + [f"X_ROW{i}" for i in reversed(range(5))]),
    ]
    for ref, count, x, y, nets in connectors:
        if (region == "main" and ref == "J3") or (region == "strip" and ref != "J3"):
            continue
        first_y = y - (count // 2 - 1) * 2.54
        parts.append(instance(ref, f"FPC-05F-{count}PH20", f"Connector_Generic:Conn_01x{count:02d}",
                              connector_id(count), x, y, 0, count, project, first_y))
        for pin, net in enumerate(nets):
            py = first_y + pin * 2.54
            parts.extend((label(net, x - 10.16, py, 180), wire(x - 10.16, x - 5.08, py)))
    if region == "full":
        parts.append(note("5x5 with Type-A FFC: J2.1 to J3.6, J2.2 to J3.5, ... J2.6 to J3.1.", 38.1, 202.0))
        parts.append(note("5x4: remove the FFC and strip. J1.10 (COL4) then serves no key.", 38.1, 207.0))
    elif region == "main":
        parts.append(note("Detached mode: J1.10 (COL4) stays connected to J2.6.", 38.1, 202.0))
    else:
        parts.append(note("Standalone 5x1: J3 is the complete passive matrix interface.", 38.1, 202.0))
    parts.append(")")
    out.joinpath(project + ".kicad_sch").write_text("\n".join(parts) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region", choices=("full", "main", "strip"))
    for argument in ("output", "archived_schematic", "stock_symbols"):
        parser.add_argument(argument, type=Path)
    args = parser.parse_args()
    generate(args.region, args.output, args.archived_schematic, args.stock_symbols)
