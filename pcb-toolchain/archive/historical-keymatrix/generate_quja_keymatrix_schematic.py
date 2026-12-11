"""Generate the modern quja-keymatrix schematic from the validated keycell.

The source is a modern KiCad 10 schematic. Symbol instances are duplicated
with fresh UUIDs, serpentined cell references, explicit net labels, and the
selected connector footprints. This is a schematic generator, not a PCB file
editor; the resulting schematic is checked by kicad-cli before use.
"""

from __future__ import annotations

import argparse
import re
import uuid
from pathlib import Path


def uid() -> str:
    return str(uuid.uuid4())


def balanced(text: str, start: int) -> str:
    depth = 0
    quoted = False
    escape = False
    for i in range(start, len(text)):
        ch = text[i]
        if quoted:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                quoted = False
            continue
        if ch == '"':
            quoted = True
        elif ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
    raise ValueError("unbalanced S-expression")


def find_block(text: str, marker: str) -> str:
    start = text.index(marker)
    return balanced(text, start)


def root_symbols(text: str) -> dict[str, str]:
    lib_end = text.index("\n\t(lib_symbols")
    lib_block = find_block(text, "\n\t(lib_symbols")
    tail = text[lib_end + len(lib_block):]
    found: dict[str, str] = {}
    pos = 0
    while True:
        rel = tail.find("\n\t(symbol\n", pos)
        if rel < 0:
            break
        start = rel + 1
        block = balanced(tail, start)
        match = re.search(r'\(property "Reference" "([^"]+)"', block)
        if match:
            found[match.group(1)] = block
        pos = rel + len(block)
    return found


def lib_symbol(text: str, name: str) -> str:
    marker = f'\n\t(symbol "{name.split(":")[-1]}"'
    return find_block(text, marker)


def transform(block: str, old_ref: str, new_ref: str, dx: float, dy: float,
              lib_id: str | None = None, footprint: str | None = None,
              value: str | None = None) -> str:
    def move(match: re.Match[str]) -> str:
        x, y = float(match.group(1)), float(match.group(2))
        rest = match.group(3) or ""
        return f"(at {x + dx:.4f} {y + dy:.4f}{rest})"

    block = re.sub(r'\(at\s+([-+0-9.]+)\s+([-+0-9.]+)([^)]*)\)', move, block)
    block = re.sub(r'\(uuid "[^"]+"\)', f'(uuid "{uid()}")', block)
    block = re.sub(rf'(?<=" ){re.escape(old_ref)}(?=")', new_ref, block)
    block = block.replace(f'"{old_ref}"', f'"{new_ref}"')
    block = block.replace('"quja-keycell"', '"quja-keymatrix"')
    if lib_id:
        block = re.sub(r'\(lib_id "[^"]+"\)', f'(lib_id "{lib_id}")', block, count=1)
    if footprint:
        block = re.sub(r'(\(property "Footprint" ")[^"]+("\s*\n)', rf'\g<1>{footprint}\g<2>', block, count=1)
    if value:
        block = re.sub(r'(\(property "Value" ")[^"]+("\s*\n)', rf'\g<1>{value}\g<2>', block, count=1)
    return block


def label(name: str, x: float, y: float, rotation: int = 0) -> str:
    justify = "right bottom" if rotation == 180 else "left bottom"
    return f'''\t(label "{name}"
\t\t(at {x:.4f} {y:.4f} {rotation})
\t\t(effects
\t\t\t(font
\t\t\t\t(size 1.27 1.27)
\t\t\t)
\t\t\t(justify {justify})
\t\t)
\t\t(uuid "{uid()}")
\t)'''


def connector_instance(ref: str, value: str, footprint: str, lib_id: str,
                       x: float, y: float, pins: int, project_uuid: str) -> str:
    lines = [
        "\t(symbol",
        f'\t\t(lib_id "{lib_id}")',
        f"\t\t(at {x:.4f} {y:.4f} 0)",
        "\t\t(unit 1)",
        "\t\t(body_style 1)",
        "\t\t(exclude_from_sim no)",
        "\t\t(in_bom yes)",
        "\t\t(on_board yes)",
        "\t\t(in_pos_files yes)",
        "\t\t(dnp no)",
        f'\t\t(uuid "{uid()}")',
        f'''\t\t(property "Reference" "{ref}"
\t\t\t(at {x + 2.54:.4f} {y - pins * 1.27 - 1.3:.4f} 0)
\t\t\t(show_name no)
\t\t\t(do_not_autoplace no)
\t\t\t(effects (font (size 1.27 1.27)))
\t\t)''',
        f'''\t\t(property "Value" "{value}"
\t\t\t(at {x + 2.54:.4f} {y + pins * 1.27 + 1.3:.4f} 0)
\t\t\t(show_name no)
\t\t\t(do_not_autoplace no)
\t\t\t(effects (font (size 1.27 1.27)))
\t\t)''',
        f'''\t\t(property "Footprint" "{footprint}"
\t\t\t(at {x:.4f} {y:.4f} 0)
\t\t\t(hide yes)
\t\t\t(show_name no)
\t\t\t(effects (font (size 1.27 1.27)))
\t\t)''',
        f'''\t\t(property "Datasheet" ""
\t\t\t(at {x:.4f} {y:.4f} 0)
\t\t\t(hide yes)
\t\t\t(show_name no)
\t\t\t(effects (font (size 1.27 1.27)))
\t\t)''',
        f'''\t\t(property "Description" ""
\t\t\t(at {x:.4f} {y:.4f} 0)
\t\t\t(hide yes)
\t\t\t(show_name no)
\t\t\t(effects (font (size 1.27 1.27)))
\t\t)''',
    ]
    for pin in range(1, pins + 1):
        lines += [f'\t\t(pin "{pin}"', f'\t\t\t(uuid "{uid()}")', "\t\t)"]
    lines += [
        "\t\t(instances",
        f'\t\t\t(project "quja-keymatrix"',
        f'\t\t\t\t(path "/{project_uuid}"',
        f'\t\t\t\t\t(reference "{ref}")',
        "\t\t\t\t\t(unit 1)",
        "\t\t\t\t)",
        "\t\t\t)",
        "\t\t)",
        "\t)",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--connector-lib", required=True)
    parser.add_argument("--power-lib", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--cabled-strip", action="store_true")
    args = parser.parse_args()

    source_path = Path(args.source)
    source = source_path.read_text(encoding="utf-8")
    source_uuid = uid()
    prefix = source[:source.index("\n\t(lib_symbols")].replace('"quja-keycell"', '"quja-keymatrix"')
    prefix = prefix.replace('(uuid "4539cbf7-b2e8-42e3-a79a-fcf31ccf9ae7")', f'(uuid "{source_uuid}")')
    lib_block = find_block(source, "\n\t(lib_symbols")
    conn_lib = Path(args.connector_lib).read_text(encoding="utf-8")
    power_lib = Path(args.power_lib).read_text(encoding="utf-8")
    # Use the standard passive Connector_Generic definitions for all generic
    # connectors. The earlier keycell schematic intentionally used a custom
    # six-pin symbol with power-output pins, which is not suitable here.
    standard_six = lib_symbol(conn_lib, "Conn_01x06")
    lib_block = lib_block.replace(
        find_block(lib_block, '\n\t\t(symbol "Connector_Generic:Conn_01x06"'),
        standard_six.replace('(symbol "Conn_01x06"', '(symbol "Connector_Generic:Conn_01x06"', 1),
    )
    for name in ["Connector_Generic:Conn_01x14", "Connector_Generic:Conn_01x02"]:
        short = name.split(":")[-1]
        definition = lib_symbol(conn_lib, short).replace(
            f'(symbol "{short}"', f'(symbol "{name}"', 1
        )
        lib_block = lib_block.rsplit("\n\t)", 1)[0] + "\n" + definition + "\n\t)"
    power_def = lib_symbol(power_lib, "PWR_FLAG")
    power_def = power_def.replace('(symbol "PWR_FLAG"', '(symbol "power:PWR_FLAG"', 1)
    lib_block = lib_block.rsplit("\n\t)", 1)[0] + "\n" + power_def + "\n\t)"
    # J_CTRL pin 11 is the external LED data source. Mark that single
    # interface pin as an output so ERC can model the external driver without
    # suppressing a rule or changing the LED symbol's real input type.
    ctrl_start = lib_block.index('(symbol "Connector_Generic:Conn_01x14"')
    ctrl_end = lib_block.index('\n\t\t(symbol "Conn_01x14_1_1"', ctrl_start)
    ctrl_def = lib_block[ctrl_start:ctrl_end]
    pin11 = ctrl_def.find('(number "11"')
    pin11_start = ctrl_def.rfind('(pin passive line', 0, pin11)
    if pin11_start >= 0:
        ctrl_def = ctrl_def[:pin11_start] + ctrl_def[pin11_start:].replace('(pin passive line', '(pin output line', 1)
    lib_block = lib_block[:ctrl_start] + ctrl_def + lib_block[ctrl_end:]

    roots = root_symbols(source)
    out: list[str] = [prefix, lib_block]
    labels: list[str] = []

    for row in range(5):
        for col in range(5):
            cell = 21 + row if col == 4 else (row * 4 + col + 1 if row % 2 == 0 else row * 4 + (4 - col))
            sx, sy = 50.8 + col * 25.4, 30.48 + row * 25.4
            out.append(transform(roots["SW1"], "SW1", f"SW{cell}", sx - 106.68, sy - 76.2))
            out.append(transform(roots["D1"], "D1", f"D{cell}", sx - 106.68, sy - 76.2))
            out.append(transform(roots["C1"], "C1", f"C{cell}", sx - 106.68, sy - 76.2))
            out.append(transform(roots["D2"], "D2", f"LED{cell}", sx - 106.68, sy - 76.2, value="SK6812MINI-E"))
            strip = args.cabled_strip and col == 4
            rail = "+5V_STRIP" if strip else "+5V_LED"
            ground = "GND_STRIP" if strip else "GND"
            labels += [
                label(f"X_ROW{row}" if strip else f"ROW{row}", sx - 5.08, sy, 180),
                label(f"SW_D{cell}", sx + 5.08, sy),
                label(f"SW_D{cell}", sx + 16.51, sy, 180),
                label("X_COL4" if strip else f"COL{col}", sx + 24.13, sy),
                label(rail, sx + 45.72, sy + 29.21, 90),
                label(ground, sx + 45.72, sy + 36.83, 270),
            ]
            data_in = "LED_IN" if cell == 1 else ("DOUT20" if cell == 21 else f"LED_D{cell - 1}")
            data_out = "DOUT20" if cell == 20 else ("DOUT25" if cell == 25 else f"LED_D{cell}")
            if strip:
                data_in = "X_LED_IN" if cell == 21 else data_in
                data_out = "X_LED_OUT" if cell == 25 else data_out
            labels += [
                label(rail, sx + 81.28, sy + 21.59, 180),
                label(data_out, sx + 81.28, sy + 24.13, 180),
                label(ground, sx + 81.28, sy + 26.67, 180),
                label(data_in, sx + 81.28, sy + 29.21, 180),
            ]
            if col == 4 and not strip:
                jx, jy = sx + 10.16, sy + 7.62
                pad_fp = "quja-keymatrix-local:CELL_EDGE_PADS_6_LAST" if row == 4 else "quja-keymatrix-local:CELL_EDGE_PADS_6"
                pad_value = "CELL_EDGE_PADS_6_LAST (future adapter interface)" if row == 4 else "CELL_EDGE_PADS_6 (future adapter interface)"
                pad_instance = transform(roots["J1"], "J1", f"J{row + 1}", jx - 63.5, jy - 101.6,
                                         lib_id="Connector_Generic:Conn_01x06",
                                         footprint=pad_fp,
                                         value=pad_value)
                pad_instance = pad_instance.replace("\t\t(in_bom yes)", "\t\t(in_bom no)", 1)
                pad_instance = pad_instance.replace("\t\t(in_pos_files yes)", "\t\t(in_pos_files no)", 1)
                out.append(pad_instance)
                names = [f"ROW{row}", "COL4", "+5V_LED", "GND", data_in, data_out]
                for pin, net in enumerate(names):
                    labels.append(label(net, jx + 5.08, jy - 5.08 + pin * 2.54))

    ctrl_x, ctrl_y = 210.82, 45.72
    out.append(connector_instance("J26", "J_CTRL / Hirose FH12 14P FPC, LCSC C5378715", "Connector_FFC-FPC:Hirose_FH12-14S-0.5SH_1x14-1MP_P0.50mm_Horizontal", "Connector_Generic:Conn_01x14", ctrl_x, ctrl_y, 14, source_uuid))
    ctrl_names = ["ROW0", "ROW1", "ROW2", "ROW3", "ROW4", "COL0", "COL1", "COL2", "COL3", "COL4", "LED_IN", "DOUT20", "DOUT25", "GND"]
    for i, net in enumerate(ctrl_names):
        labels.append(label(net, ctrl_x - 5.08, ctrl_y - 15.24 + i * 2.54))
    pwr_x, pwr_y = 210.82, 101.6
    out.append(connector_instance("J27", "J_PWR / JST B2B-PH-SM4-TB, LCSC C160352", "Connector_JST:JST_PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical", "Connector_Generic:Conn_01x02", pwr_x, pwr_y, 2, source_uuid))
    out.append(connector_instance("#FLG01", "PWR_FLAG", "", "power:PWR_FLAG", pwr_x - 5.08, pwr_y, 1, source_uuid))
    out.append(connector_instance("#FLG02", "PWR_FLAG", "", "power:PWR_FLAG", pwr_x - 5.08, pwr_y + 2.54, 1, source_uuid))
    labels += [label("+5V_LED", pwr_x - 5.08, pwr_y), label("GND", pwr_x - 5.08, pwr_y + 2.54)]
    if args.cabled_strip:
        # Both sockets face out of the same board edge. The untwisted,
        # same-contact-side FFC is dressed in a U, mating pin n to 15-n.
        main_pins = ["+5V_LED"] * 3 + [None, "DOUT20", "DOUT25", "GND", "COL4"] + [
            f"ROW{row}" for row in range(5)
        ] + ["GND"]
        strip_pins = ["+5V_STRIP"] * 3 + [
            None, "X_LED_IN", "X_LED_OUT", "GND_STRIP", "X_COL4"
        ] + [f"X_ROW{row}" for row in range(5)] + ["GND_STRIP"]
        footprint = "Connector_FFC-FPC:Hirose_FH12-14S-0.5SH_1x14-1MP_P0.50mm_Horizontal"
        for ref, x, pin_nets in [("J28", 247.65, main_pins), ("J29", 279.4, strip_pins[::-1])]:
            out.append(connector_instance(ref, "FH12-14S-0.5SH(55)", footprint,
                                          "Connector_Generic:Conn_01x14", x, 45.72, 14, source_uuid))
            for i, net in enumerate(pin_nets):
                y = 30.48 + i * 2.54
                if net is None:
                    out.append(f'\t(no_connect (at {x - 5.08:.4f} {y:.4f}) (uuid "{uid()}"))')
                else:
                    labels.append(label(net, x - 5.08, y))
        for number, net, y in [(3, "+5V_STRIP", 91.44), (4, "GND_STRIP", 101.6)]:
            x = 274.32
            out.append(connector_instance(f"#FLG{number:02}", "PWR_FLAG", "", "power:PWR_FLAG",
                                          x, y, 1, source_uuid))
            labels.append(label(net, x, y))
    out.extend(labels)
    out.append(f'''\t(sheet_instances
\t\t(path "/"
\t\t\t(page "1")
\t\t)
\t)\n\t(embedded_fonts no)\n)''')
    schematic = "\n".join(out) + "\n"
    if args.cabled_strip:
        schematic = schematic.replace('(paper "A4")', '(paper "A3")')
        schematic = schematic.replace('(project "quja-keymatrix"', '(project "quja-keymatrix-strip"')
        schematic = schematic.replace("Connector_FFC-FPC:Hirose_FH12-14S-0.5SH_1x14-1MP_P0.50mm_Horizontal",
                                      "quja-strip:FH12-14S-0.5SH_Edge")
        schematic = schematic.replace("Connector_JST:JST_PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical",
                                      "quja-strip:JST_PH_B2B-PH-SM4-TB_Edge")
    Path(args.output).write_text(schematic, encoding="utf-8")
    print(f"created {args.output}")


if __name__ == "__main__":
    main()
