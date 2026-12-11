"""Report actual copper connectivity and a conservative LED-current estimate."""
from __future__ import annotations
import argparse
from pathlib import Path
import pcbnew

def refs_for_pad(conn, pad):
    refs=set()
    for item in conn.GetConnectedItems(pad):
        fp=item.GetParentFootprint() if hasattr(item,'GetParentFootprint') else None
        if fp: refs.add(fp.GetReference())
    return refs

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--board',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True); a=ap.parse_args()
    b=pcbnew.LoadBoard(str(a.board)); b.BuildConnectivity(); c=b.GetConnectivity()
    lines=['# LED power connectivity verification','']
    all_led={f'LED{i}' for i in range(1,26)}; all_c={f'C{i}' for i in range(1,26)}
    for net in ('/+5V_LED','/GND'):
        p=next(p for f in b.GetFootprints() for p in f.Pads()
               if f.GetReference()=='J27' and p.GetNetname()==net)
        refs=refs_for_pad(c,p); missing=sorted((all_led|all_c|{'J27'})-refs)
        lines.append(f'{net}: connected_footprints={len(refs)} missing={len(missing)}')
        if missing: lines.append('missing_refs=' + ','.join(missing))
    lines += ['',
              'selected_led_type=SK6812 MINI-E Reverse Mount Rev02',
              'selected_led_max_current_mA_per_led=60',
              'actual_matrix_max_current_A=1.50',
              'conservative_supply_reserve_percent=30',
              'conservative_supply_target_A=1.95',
              'rounded_supply_target_A=2.00',
              'supply_entry_and_main_plane=preliminary_only',
              'voltage_drop=preliminary; verify with final stackup, connector and cable resistance',
              'note=plane_effective_width_is_geometry-dependent; no fabrication release']
    a.output.write_text('\n'.join(lines)+'\n', encoding='utf-8')
    print('\n'.join(lines))

if __name__=='__main__': main()
