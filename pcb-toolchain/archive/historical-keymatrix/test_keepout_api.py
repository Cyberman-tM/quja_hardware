import pcbnew
b=pcbnew.LoadBoard('hardware/quja-keymatrix/quja-keymatrix-local-power-solution-v22.kicad_pcb')
z=pcbnew.ZONE(b); z.SetIsRuleArea(True); z.SetLayer(pcbnew.F_Cu); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(True); z.SetDoNotAllowZoneFills(True)
p=pcbnew.SHAPE_POLY_SET(); p.NewOutline()
for x,y in ((95.7,20.7),(96.9,20.7),(96.9,21.3),(95.7,21.3)): p.Append(pcbnew.VECTOR2I(pcbnew.FromMM(x),pcbnew.FromMM(y)),0)
z.SetOutline(p); b.Add(z); z2=pcbnew.ZONE(b); z2.SetIsRuleArea(True); z2.SetLayer(pcbnew.B_Cu); z2.SetDoNotAllowTracks(True); z2.SetDoNotAllowVias(True); z2.SetDoNotAllowPads(True); z2.SetDoNotAllowZoneFills(True); z2.SetOutline(p); b.Add(z2); print('added'); pcbnew.SaveBoard('hardware/quja-keymatrix/test-keepout-api.kicad_pcb',b); print('saved')
