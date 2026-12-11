param([string]$Ngspice = 'C:\Tools\ngspice\bin\ngspice_con.exe')
$root = Split-Path -Parent $PSScriptRoot
$results = Join-Path $root 'results'
New-Item -ItemType Directory -Force $results | Out-Null
if (-not (Test-Path $Ngspice)) { throw "ngspice nicht gefunden: $Ngspice" }

function Run-Static($load,$l1,$l2,$l3,$vnode,$tag) {
  $net = Join-Path $env:TEMP "m05_static_$tag.cir"; $log = Join-Path $results "static_$tag.log"
  $src = Get-Content (Join-Path $root 'netlists/static_variable_limits.cir') -Raw
  $src = $src -replace '\.param VLOAD=.*', ".param VLOAD=$load VNODE=$vnode L1=$l1 L2=$l2 L3=$l3 V1=4.6 V2=4.3 V3=4.0 R1=0.02 R2=0.02 R3=0.02"
  Set-Content -LiteralPath $net -Value $src -Encoding utf8
  & $Ngspice -b -o $log $net | Out-Null
  $txt = Get-Content $log -Raw
  $m = [regex]::Match($txt,'v\(bus\)\s*=\s*([-+0-9.eE]+).*?@g1\[i\]\s*=\s*([-+0-9.eE]+).*?@g2\[i\]\s*=\s*([-+0-9.eE]+).*?@g3\[i\]\s*=\s*([-+0-9.eE]+)',[Text.RegularExpressions.RegexOptions]::Singleline)
  if ($m.Success) { $status='ok'; $sum=[double]$l1+[double]$l2+[double]$l3; if ([double]$load -eq 0) {$status='zero_load'} elseif ([math]::Abs([double]$load-$sum) -lt 1e-8) {$status='ambiguous_limit'} elseif ([double]$load -gt $sum) {$status='undervoltage'}; return [pscustomobject]@{load_A=$load;limit1_A=$l1;limit2_A=$l2;limit3_A=$l3;bus_V=[double]$m.Groups[1].Value;source1_A=[double]$m.Groups[2].Value;source2_A=[double]$m.Groups[3].Value;source3_A=[double]$m.Groups[4].Value;status=$status;case=$tag} }
  return [pscustomobject]@{load_A=$load;limit1_A=$l1;limit2_A=$l2;limit3_A=$l3;bus_V='';source1_A='';source2_A='';source3_A='';status='undervoltage_or_solver';case=$tag}
}
$rows = @()
$cases = @(@('1','3','0.5','0','4.58'),@('1','0.5','0.5','0','4.3'),@('1','0.1','0.5','1.5','4.0'),@('1','3','0.5','0.5','4.58'),@('1','0.1','0.1','0.1','3.9'),@('0','3','0.5','0.5','4.6'))
foreach ($x in $cases) { $rows += Run-Static $x[0] $x[1] $x[2] $x[3] $x[4] ("L{0}p{1}p{2}-load{3}" -f $x[1].Replace('.','p'),$x[2].Replace('.','p'),$x[3].Replace('.','p'),$x[0]) }
$rows | Export-Csv (Join-Path $results 'static_variable_limits_ngspice.csv') -NoTypeInformation -Encoding utf8

function Run-Dynamic($tau,$cbus,$mode,$profile='step') {
  $tag = "tau_$($tau -replace '[^0-9]','')_C_$($cbus -replace '[^0-9]','')_$mode"
  $net=Join-Path $env:TEMP "m05_$tag.cir"; $log=Join-Path $results "dynamic_$tag.log"
  $src=Get-Content (Join-Path $root 'netlists/dynamic_parameterized.cir') -Raw
  $src=$src -replace '\.param TAU=.*', ".param TAU=$tau CBUS=$cbus VUV=3.0 V1=4.6 V2=4.3 V3=4.0 L1=0.5 L2=0.5 L3=1.5"
  $src=$src -replace 'wrdata dynamic.csv', "wrdata $tag.csv"
  if ($mode -eq 'CC') {
    $src=$src -replace 'Vpctrl pctrl 0 PWL.*', 'Iload bus 0 PWL(0 0.25 50m 0.25 50.01m 0.75 100m 0.75 100.01m 1.5 150m 1.5 150.01m 0.75 200m 0.75 200.01m 0.25 250m 0.25)' 
    $src=$src -replace 'BLOAD bus 0 I=.*', '* CP load disabled for CC'
    $src=$src -replace 'Cload bus 0 1p', 'Cload bus 0 1p'
  }
  Set-Content -LiteralPath $net -Value $src -Encoding utf8
  Push-Location $results; & $Ngspice -b -o $log $net | Out-Null; Pop-Location
  $txt=Get-Content $log -Raw
  $min=[regex]::Match($txt,'bus_min\s*=\s*([-+0-9.eE]+)').Groups[1].Value
  $max=[regex]::Match($txt,'bus_max\s*=\s*([-+0-9.eE]+)').Groups[1].Value
  [pscustomobject]@{tau=$tau;Cbus=$cbus;load_mode=$mode;bus_min_V=$min;bus_max_V=$max;source_log=$log;data_file=(Join-Path $results "$tag.csv")}
}
$dyn=@(); foreach($case in @(@('10u','470u'),@('100u','470u'),@('100u','1000u'),@('1m','470u'))) { foreach($mode in @('CC','CP')) { $dyn += Run-Dynamic $case[0] $case[1] $mode } }
$dyn | Export-Csv (Join-Path $results 'dynamic_parameter_sweep.csv') -NoTypeInformation -Encoding utf8

function Run-Recovery {
  $tag='source_recovery_100us_470u'; $net=Join-Path $env:TEMP "m05_$tag.cir"; $log=Join-Path $results "dynamic_$tag.log"
  $src=Get-Content (Join-Path $root 'netlists/dynamic_source_recovery.cir') -Raw
  $src=$src -replace '\.param TAU=.*', '.param TAU=100u CBUS=470u V1=4.6 V2=4.3 V3=4.0 L1=0.5 L2=0.5 L3=1.5'
  $src=$src -replace 'wrdata dynamic_source_recovery.csv', "wrdata $tag.csv"
  Set-Content -LiteralPath $net -Value $src -Encoding utf8
  Push-Location $results; & $Ngspice -b -o $log $net | Out-Null; Pop-Location
  [pscustomobject]@{test=$tag;log=$log;data_file=(Join-Path $results "$tag.csv")}
}
Run-Recovery | Export-Csv (Join-Path $results 'source_recovery_run.csv') -NoTypeInformation -Encoding utf8
Get-Date -Format o | Set-Content (Join-Path $results 'run_timestamp.txt')

