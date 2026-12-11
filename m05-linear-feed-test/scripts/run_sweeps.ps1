[CmdletBinding()]
param([string]$Ngspice = 'C:\Tools\ngspice\bin\ngspice_con.exe',[switch]$KeepRaw)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$netTemplate = Join-Path $root 'spice\m05_linear_feed.cir'
$results = Join-Path $root 'results'
New-Item -ItemType Directory -Force $results | Out-Null
if (-not (Test-Path -LiteralPath $Ngspice)) { throw "ngspice nicht gefunden: $Ngspice" }
function Invoke-Case([string]$Name,[string]$Params) {
    $src = Get-Content -LiteralPath $netTemplate -Raw
    $src = $src -replace '(?m)^\.param VIN=.*$', ".param VIN=5 VLOSS=5 VSET=4.3 ILIM=0.5 Cbus=470u RLOADVAL=17.2 $Params"
    if ($KeepRaw) {
        $src = $src -replace 'wrdata m05_case\.csv', "wrdata $Name.csv"
    } else {
        $src = $src -replace 'wrdata m05_case\.csv.*', '* raw waveform disabled; measurements remain in the log'
    }
    $temp = Join-Path ([IO.Path]::GetTempPath()) ("m05_$Name.cir")
    $log = Join-Path $results "$Name.log"
    Set-Content -LiteralPath $temp -Value $src -Encoding utf8
    Push-Location $results
    try { & $Ngspice -b -o $log $temp | Out-Null }
    finally { Pop-Location; Remove-Item -LiteralPath $temp -Force -ErrorAction SilentlyContinue }
    if ($LASTEXITCODE -ne 0) { throw "ngspice fehlgeschlagen: $Name (Exit $LASTEXITCODE)" }
    [pscustomobject]@{case=$Name;log=$log;data=(Join-Path $results "$Name.csv")}
}
$cases = @(
    Invoke-Case 'case_A_cv_250mA' 'VLOSS=5 VEXT=0 REXT=1G RLOADVAL=17.2'
    Invoke-Case 'case_B_cc_750mA_load' 'VLOSS=5 VEXT=0 REXT=1G RLOADVAL=5.733'
    Invoke-Case 'case_C_reverse_source_loss' 'VLOSS=0 VEXT=4.8 REXT=0.10 RLOADVAL=17.2'
)
$cases | Export-Csv (Join-Path $results 'first_function_checks.csv') -NoTypeInformation -Encoding utf8
Get-Date -Format o | Set-Content (Join-Path $results 'run_timestamp.txt')
Write-Output "Drei M05-Grundprüfungen abgeschlossen: $results"

