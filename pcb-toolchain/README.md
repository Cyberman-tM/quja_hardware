# Reusable KiCad/FreeRouting Toolchain

This directory contains only project-independent helpers. The current A1
project-specific generators and audits live in
`hardware/quja-keymatrix-passive/tools`.

The supported file-based path is:

1. Use KiCad's `pcbnew` Python bindings for board/library operations.
2. Export Specctra DSN through KiCad's API.
3. Run FreeRouting headlessly to produce SES.
4. Import SES through KiCad's API.
5. Run KiCad DRC/ERC through `kicad-cli`.

The KiCad IPC API is optional. On Windows, KiCad exposes it as an NNG named pipe, not a filesystem socket. A client running under another Windows identity, such as the Codex sandbox, may receive `Connection refused` even when KiCad shows the API as enabled. The IPC client therefore remains a same-user/GUI-side option, not a prerequisite for this toolchain.

## Active scripts

- `board_roundtrip.py`: load a board, load a library footprint, place/rotate it, save, reload, and export DSN.
- `route_freerouting.ps1`: run a pinned FreeRouting JAR against a DSN and write SES.
- `import_ses.py`: import SES through `pcbnew` and save a new board.
- `add_freerouting_edge_keepouts.py`: add conservative edge keepouts to a DSN.
- `clean_routing_dangling.py`: remove isolated copper from a disposable copy.
- `run_drc.ps1`: execute KiCad DRC and preserve the report/exit code.

Scripts take input and output paths explicitly and do not edit project files in
place unless the caller chooses the same path.

## Current A1 project

Use the scripts in `hardware/quja-keymatrix-passive/tools` for A1 schematic,
board, assembly and audit operations. They use the checked-in local libraries
and the delivered project files. Do not regenerate or overwrite fabrication
outputs as part of a toolchain smoke test.

## Archived scripts

The former keycell/keymatrix candidate pipeline is in
`archive/historical-keymatrix`. It is retained for reference only and is not
part of the active path.
