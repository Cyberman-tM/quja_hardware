$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$out = Join-Path $root 'results\analysis.csv'
$rows = [System.Collections.Generic.List[object]]::new()
foreach ($current in @(0.1,0.5,0.9,1.5,3.0)) {
  $r = 2650 * 0.198 / $current - 14
  $status = if ($current -in @(1.5,3.0)) { 'datasheet example' } else { 'formula-derived; verify' }
  $rows.Add([pscustomobject]@{ case="ILIM_$([int]($current*1000))mA"; current_A=$current; r_ilim_ohm=$r; status=$status })
}
foreach ($vin in @(5.25,5.0,4.75,4.5,4.25)) {
  foreach ($vset in @(4.0,4.3,4.6)) {
    foreach ($iout in @(0.25,0.5,0.9,1.5,3.0)) {
      $rows.Add([pscustomobject]@{ case='POWER'; vin_V=$vin; vset_V=$vset; current_A=$iout; drop_V=$vin-$vset; ldo_loss_W_ideal=(($vin-$vset)*$iout); status='calculation; excludes GND current' })
    }
  }
}
$rows | Export-Csv -LiteralPath $out -NoTypeInformation -Encoding utf8
Write-Output "wrote $out ($($rows.Count) rows)"
