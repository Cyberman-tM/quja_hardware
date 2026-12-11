param(
  [Parameter(Mandatory=$true)][string]$Board,
  [Parameter(Mandatory=$true)][string]$Report,
  [string]$KiCadCli = 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe'
)
$ErrorActionPreference = 'Stop'
& $KiCadCli pcb drc --severity-all --output $Report $Board
exit $LASTEXITCODE
