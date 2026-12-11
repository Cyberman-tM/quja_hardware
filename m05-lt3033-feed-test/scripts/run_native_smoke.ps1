param(
  [string]$Ltspice = $env:LTSPICE_EXE,
  [string]$Model = $env:LT3033_MODEL_PATH
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$ltspice = $Ltspice
$model = $Model
$template = Join-Path $root 'spice\lt3033_native_smoke.cir'
$deck = Join-Path $root 'results\lt3033_native_smoke.cir'
$log = Join-Path $root 'results\lt3033_native_smoke.log'
if ([string]::IsNullOrWhiteSpace($ltspice)) {
  $ltspice = (Get-Command LTspice.exe -ErrorAction SilentlyContinue).Source
}
if ([string]::IsNullOrWhiteSpace($model)) {
  throw 'BLOCKED: set LT3033_MODEL_PATH to the authorized local ADI LT3033 model.'
}
if (-not (Test-Path -LiteralPath $ltspice)) { throw "LTspice not found: $ltspice" }
if (-not (Test-Path -LiteralPath $model)) { throw "ADI model not found: $model" }
(Get-Content -Raw -LiteralPath $template).Replace('__LT3033_SUB__', ('"' + $model + '"')) | Set-Content -LiteralPath $deck -Encoding ascii
Remove-Item -LiteralPath $log -Force -ErrorAction SilentlyContinue
$p = Start-Process -FilePath $ltspice -ArgumentList @('-b', $deck) -WorkingDirectory (Join-Path $root 'results') -Wait -PassThru
Start-Sleep -Milliseconds 500
if (Test-Path -LiteralPath $log) { Get-Content -LiteralPath $log }
Write-Output "LTspice exit code: $($p.ExitCode)"
Get-ChildItem -LiteralPath (Join-Path $root 'results') -File | Where-Object Name -match 'lt3033_native_smoke\.(log|raw)' | Select-Object Name,Length
