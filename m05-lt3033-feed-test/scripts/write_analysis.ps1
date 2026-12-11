$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$out = Join-Path $root 'results\analysis.csv'
$rows = [System.Collections.Generic.List[object]]::new()
$blank = @{ vin_V=$null; vset_V=$null; drop_V=$null; gnd_current_typ_A=$null; ldo_loss_W_ideal=$null; load_3v3_A=$null; converter_efficiency=$null; bus_power_W=$null; bus_current_at_4p3V_A=$null }
foreach ($current in @(0.1,0.5,0.9,1.5,3.0)) {
  $r = 2650 * 0.198 / $current - 14
  $status = if ($current -in @(1.5,3.0)) { 'datasheet example' } else { 'formula-derived; verify' }
  $rows.Add([pscustomobject]@{ case="ILIM_$([int]($current*1000))mA"; current_A=$current; r_ilim_ohm=$r; status=$status; vin_V=$null; vset_V=$null; drop_V=$null; gnd_current_typ_A=$null; ldo_loss_W_ideal=$null; load_3v3_A=$null; converter_efficiency=$null; bus_power_W=$null; bus_current_at_4p3V_A=$null })
}
foreach ($vin in @(5.25,5.0,4.75,4.5,4.25)) {
  foreach ($vset in @(4.0,4.3,4.6)) {
    foreach ($iout in @(0.25,0.5,0.9,1.5,3.0)) {
      $drop = $vin-$vset
      $gnd = if ($iout -le 0.1) { 0.0032 } elseif ($iout -le 0.5) { 0.006 } elseif ($iout -le 1.5) { 0.013 } else { 0.027 }
      $reachable = $drop -ge 0.095
      $rows.Add([pscustomobject]@{ case='POWER'; current_A=$iout; r_ilim_ohm=$null; status=if ($reachable) { 'calculation; typical GND current included' } else { 'dropout/not reachable; no negative loss' }; vin_V=$vin; vset_V=$vset; drop_V=$drop; gnd_current_typ_A=$gnd; ldo_loss_W_ideal=if ($reachable) { $drop*$iout + $vin*$gnd } else { $null }; load_3v3_A=$null; converter_efficiency=$null; bus_power_W=$null; bus_current_at_4p3V_A=$null })
    }
  }
}
foreach ($eff in @(0.85)) {
  foreach ($load in @(1.42,2.0)) {
    $busPower = 3.3*$load/$eff
    $rows.Add([pscustomobject]@{ case='DOWNSTREAM_BUS'; current_A=$null; r_ilim_ohm=$null; status='calculation; explicit assumed efficiency'; vin_V=$null; vset_V=$null; drop_V=$null; gnd_current_typ_A=$null; ldo_loss_W_ideal=$null; load_3v3_A=$load; converter_efficiency=$eff; bus_power_W=$busPower; bus_current_at_4p3V_A=$busPower/4.3 })
  }
}
$rows | Export-Csv -LiteralPath $out -NoTypeInformation -Encoding utf8
Write-Output "wrote $out ($($rows.Count) rows)"
