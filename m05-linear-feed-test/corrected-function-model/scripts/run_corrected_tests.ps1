[CmdletBinding()]
param([string]$Ngspice = 'C:\Tools\ngspice\bin\ngspice_con.exe')
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$netTemplate = Join-Path $root 'spice\m05_corrected_function_model.cir'
$results = Join-Path $root 'results'
New-Item -ItemType Directory -Force $results | Out-Null
if (-not (Test-Path -LiteralPath $Ngspice)) { throw "ngspice nicht gefunden: $Ngspice" }

function Invoke-Case([string]$Name,[string]$Params) {
    $src = Get-Content -LiteralPath $netTemplate -Raw
    $src = $src -replace '(?m)^\.param VIN=.*$', ".param VIN=5 VLOSS=5 VEXT=0 REXT=1G VSET=4.3 ILIM=0.5 Cbus=470u RLOADVAL=17.2 RPATH=0.25 GCV=2 GCC=2 $Params"
    $src = $src -replace 'wrdata m05_corrected\.csv', "wrdata $Name.csv"
    $temp = Join-Path ([IO.Path]::GetTempPath()) ("m05_corrected_$Name.cir")
    $log = Join-Path $results "$Name.log"
    Set-Content -LiteralPath $temp -Value $src -Encoding utf8
    Push-Location $results
    try { & $Ngspice -b -o $log $temp | Out-Null }
    finally { Pop-Location; Remove-Item -LiteralPath $temp -Force -ErrorAction SilentlyContinue }
    if ($LASTEXITCODE -ne 0) { throw "ngspice fehlgeschlagen: $Name (Exit $LASTEXITCODE)" }
    $dataPath = Join-Path $results "$Name.csv"
    (Get-Content -LiteralPath $dataPath | ForEach-Object { $_.TrimEnd() }) | Set-Content -LiteralPath $dataPath -Encoding ascii
    [pscustomobject]@{case=$Name;log=$log;data=(Join-Path $results "$Name.csv")}
}

$cases = @(
    Invoke-Case 'case_A_cv_250mA' 'RLOADVAL=17.2 VLOSS=5 VEXT=0 REXT=1G'
    Invoke-Case 'case_B_cc_500mA_limit' 'RLOADVAL=5.733 VLOSS=5 VEXT=0 REXT=1G'
    Invoke-Case 'case_C_reverse_source_loss' 'RLOADVAL=17.2 VLOSS=0 VEXT=4.8 REXT=0.10'
)
$cases | Export-Csv (Join-Path $results 'run_manifest.csv') -NoTypeInformation -Encoding utf8
Get-Date -Format o | Set-Content (Join-Path $results 'run_timestamp.txt')
Write-Output "K1/W2 korrigierte drei Grundprüfungen abgeschlossen: $results"
