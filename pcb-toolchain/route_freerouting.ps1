param(
  [Parameter(Mandatory=$true)][string]$Jar,
  [Parameter(Mandatory=$true)][string]$Dsn,
  [Parameter(Mandatory=$true)][string]$Ses,
  [string]$Java = 'C:\Program Files\Android\Android Studio\jbr\bin\java.exe'
)
$ErrorActionPreference = 'Stop'
& $Java -jar $Jar -de $Dsn -do $Ses --router.autorouter.max_passes=20 -l en
if ($LASTEXITCODE -ne 0) { throw "FreeRouting failed with exit code $LASTEXITCODE" }
