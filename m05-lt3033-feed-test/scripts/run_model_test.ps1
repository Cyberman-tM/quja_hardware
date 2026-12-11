$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$ngspice = 'C:\Tools\ngspice\bin\ngspice_con.exe'
$model = $env:LT3033_MODEL_PATH
if ([string]::IsNullOrWhiteSpace($model)) { throw 'BLOCKED: set LT3033_MODEL_PATH to an authorized LTspice/ngspice-compatible LT3033 model; no model is redistributed by this project.' }
if (-not (Test-Path -LiteralPath $model)) { throw "BLOCKED: model not found: $model" }
if (-not (Test-Path -LiteralPath $ngspice)) { throw "ngspice not found: $ngspice" }
$net = Join-Path $root 'spice\lt3033_feed_template.cir'
& $ngspice -b $net -o (Join-Path $root 'results\ngspice.log')
if ($LASTEXITCODE -ne 0) { throw "ngspice failed with exit code $LASTEXITCODE" }
