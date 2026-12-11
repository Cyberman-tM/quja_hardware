param([string]$Results = (Join-Path (Split-Path -Parent $PSScriptRoot) 'results'))
$segments=@(@(0,.05,'initial'),@(.05001,.10,'rise_1'),@(.10001,.15,'rise_2'),@(.15001,.20,'fall_1'),@(.20001,.25,'fall_2'))
$targets=@{CC=@(.25,.75,1.5,.75,.25); CP=@(1,3,6,3,1)}
function Read-Wr($path,$n=5) {
  $out=[System.Collections.Generic.List[object]]::new(); foreach($line in Get-Content $path) { $v=[System.Collections.Generic.List[double]]::new(); foreach($x in ($line -split '\s+')) { $z=0.0; if([double]::TryParse($x,[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$z)) {$v.Add($z)} }; if($v.Count -ge 2*$n) { $row=[double[]]::new($n); for($i=0;$i -lt $n;$i++) {$row[$i]=$v[2*$i+1]}; $out.Add($row) } }; return $out.ToArray()
}
function Avg($a) { if($a.Count -eq 0){return 0}; return (($a | Measure-Object -Average).Average) }
$rows=[System.Collections.Generic.List[object]]::new(); $overview=@()
foreach($mode in @('CC','CP')) { foreach($file in @('tau_10_C_470','tau_100_C_470','tau_100_C_1000','tau_1_C_470')) {
  $data=Read-Wr (Join-Path $Results "$file`_$mode.csv"); $idx=0
  foreach($seg in $segments) { $p=@($data | Where-Object { $_[0] -ge $seg[0] -and $_[0] -le $seg[1] }); if($p.Count -gt 0) {
    $bus=@($p | ForEach-Object { $_[1] }); $sum=@($p | ForEach-Object { $_[2]+$_[3]+$_[4] }); $last=@($p | Where-Object { $_[0] -ge ($seg[1]-.005) });
    $target=$targets[$mode][$idx]; $tol=if($mode -eq 'CC'){[math]::Max(.005,.01*$target)}else{.01}; $stable=$null
    for($j=0;$j -lt $p.Count;$j+=100){ $tail=@($p | Select-Object -Skip $j | ForEach-Object { $_[2]+$_[3]+$_[4] }); if($tail.Count -gt 0 -and (@($tail | Where-Object {[math]::Abs($_-$target) -gt $tol}).Count -eq 0)){$stable=$p[$j][0]-$seg[0];break} }
    $rows.Add([pscustomobject]@{file="$file`_$mode.csv";mode=$mode;segment=$seg[2];target=$target;bus_min_V=($bus|Measure-Object -Minimum).Minimum;bus_max_V=($bus|Measure-Object -Maximum).Maximum;current_last_A=([math]::Round((Avg ($last|ForEach-Object {$_.Item(2)+$_.Item(3)+$_.Item(4)})),6));tolerance_A=$tol;settle_s=$stable;note=if($null -eq $stable){'kein ±1%-Einschwingen im Segment'}else{''}})
  }; $idx++ }
}}
$data=Read-Wr (Join-Path $Results 'source_recovery_100us_470u.csv') 6
foreach($seg in @(@(0,.1,'normal'),@(.10001,.2,'data_off'),@(.20001,.25,'data_return'))) { $p=@($data|Where-Object{$_.Item(0)-ge$seg[0]-and$_.Item(0)-le$seg[1]}); if($p.Count){$last=@($p|Where-Object{$_.Item(0)-ge($seg[1]-.005)});$rows.Add([pscustomobject]@{file='source_recovery_100us_470u.csv';mode='recovery';segment=$seg[2];target='0.75 A';bus_min_V=(($p|%{$_[1]}|Measure-Object -Minimum).Minimum);bus_max_V=(($p|%{$_[1]}|Measure-Object -Maximum).Maximum);current_last_A='';tolerance_A='';settle_s='';note="I1=$(Avg ($last|%{$_[2]})); I2=$(Avg ($last|%{$_[3]})); I3=$(Avg ($last|%{$_[4]}))"})}}
$rows | Export-Csv (Join-Path $Results 'dynamic_transition_analysis.csv') -NoTypeInformation -Encoding utf8
$rows | Where-Object {$_.mode -ne 'recovery'} | Format-Table | Out-String | Set-Content (Join-Path $Results 'dynamic_transition_analysis.txt')
$rows | ConvertTo-Csv -NoTypeInformation | Set-Content (Join-Path $Results 'dynamic_transition_analysis.csv') -Encoding utf8
@"
# M05 focused dynamic investigation – generated analysis

Profiles: constant current 0.25 → 0.75 → 1.5 → 0.75 → 0.25 A; constant power 1 → 3 → 6 → 3 → 1 W. Each segment is 50 ms. The active CP model applies the documented hypothetical limiter `I=P/max(Vbus,3.0 V)`; the original unbounded model remains in `dynamic_parameterized_reference.cir`.

See `dynamic_transition_analysis.csv` for minima/maxima per segment and the last-5-ms current values. A missing settling time means the ±1% criterion was not met over the segment.
"@ | Set-Content (Join-Path $Results 'dynamic_result_summary.md') -Encoding utf8
