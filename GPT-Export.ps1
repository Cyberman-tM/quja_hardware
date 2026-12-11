[CmdletBinding()]
param(
    [string]$RepositoryRoot,
    [string]$ExportDirectory
)

$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($RepositoryRoot)) { $RepositoryRoot = (Get-Location).Path }
if ([string]::IsNullOrWhiteSpace($ExportDirectory)) { $ExportDirectory = Join-Path $RepositoryRoot 'GPT-Export' }

function Get-RelativePath([string]$BasePath, [string]$Path) {
    $baseUri = New-Object System.Uri(($BasePath.TrimEnd('\') + '\'))
    $pathUri = New-Object System.Uri($Path)
    return [System.Uri]::UnescapeDataString($baseUri.MakeRelativeUri($pathUri).ToString()).Replace('/', '\')
}

function Test-ExcludedPath([string]$RelativePath) {
    $normalized = $RelativePath.Replace('\', '/')
    return $normalized -match '(^|/)(\.git|GPT-Export|__pycache__|\.pio|\.platformio-core|build|dist|\.cache)(/|$)' -or
        $normalized -match '(^|/)\.DS_Store$' -or
        $normalized -match '\.(zip|jar|pyc|pyo|tmp|bak)$'
}

function Copy-TreeToStage([string]$SourcePath, [string]$StageRoot, [string]$RepositoryRoot) {
    $source = (Resolve-Path -LiteralPath $SourcePath).Path
    $files = Get-ChildItem -LiteralPath $source -File -Recurse | Where-Object {
        -not (Test-ExcludedPath (Get-RelativePath $RepositoryRoot $_.FullName))
    }
    foreach ($file in $files) {
        $relative = Get-RelativePath $RepositoryRoot $file.FullName
        $destination = Join-Path $StageRoot $relative
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $destination) | Out-Null
        Copy-Item -LiteralPath $file.FullName -Destination $destination -Force
    }
}

function Copy-FileToStage([string]$SourcePath, [string]$StageRoot, [string]$RepositoryRoot) {
    $file = Get-Item -LiteralPath $SourcePath
    if (Test-ExcludedPath (Get-RelativePath $RepositoryRoot $file.FullName)) { return }
    $relative = Get-RelativePath $RepositoryRoot $file.FullName
    $destination = Join-Path $StageRoot $relative
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $destination) | Out-Null
    Copy-Item -LiteralPath $file.FullName -Destination $destination -Force
}

function New-ProjectArchive([string]$ArchiveName, [string[]]$RelativeSources, [string]$Description) {
    $stage = Join-Path $stagingRoot ([IO.Path]::GetFileNameWithoutExtension($ArchiveName))
    New-Item -ItemType Directory -Force -Path $stage | Out-Null
    foreach ($relativeSource in $RelativeSources) {
        $source = Join-Path $RepositoryRoot $relativeSource
        if (-not (Test-Path -LiteralPath $source)) { continue }
        if ((Get-Item -LiteralPath $source).PSIsContainer) {
            Copy-TreeToStage -SourcePath $source -StageRoot $stage -RepositoryRoot $RepositoryRoot
        } else {
            Copy-FileToStage -SourcePath $source -StageRoot $stage -RepositoryRoot $RepositoryRoot
        }
    }
    $archivePath = Join-Path $ExportDirectory $ArchiveName
    Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $archivePath -CompressionLevel Optimal -Force
    $archiveDescriptions[$ArchiveName] = $Description
}

$RepositoryRoot = (Resolve-Path -LiteralPath $RepositoryRoot).Path
$ExportDirectory = [IO.Path]::GetFullPath($ExportDirectory)
if ($ExportDirectory -eq $RepositoryRoot -or -not $ExportDirectory.StartsWith($RepositoryRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'ExportDirectory muss innerhalb des RepositoryRoot liegen.'
}

if (Test-Path -LiteralPath $ExportDirectory) {
    Remove-Item -LiteralPath $ExportDirectory -Recurse -Force
}
New-Item -ItemType Directory -Force -Path $ExportDirectory | Out-Null
$stagingRoot = Join-Path ([IO.Path]::GetTempPath()) ('quja-gpt-export-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $stagingRoot | Out-Null
$archiveDescriptions = [ordered]@{}

try {
    # Alle aktuellen Dokumente im Repository-Wurzelverzeichnis werden dynamisch erkannt.
    $rootMarkdown = Get-ChildItem -LiteralPath $RepositoryRoot -File -Filter '*.md' | Sort-Object Name
    foreach ($document in $rootMarkdown) {
        Copy-FileToStage -SourcePath $document.FullName -StageRoot $ExportDirectory -RepositoryRoot $RepositoryRoot
    }

    # Das Skript wird mit exportiert, damit Uebergaben reproduzierbar bleiben.
    Copy-FileToStage -SourcePath (Join-Path $RepositoryRoot 'GPT-Export.ps1') -StageRoot $ExportDirectory -RepositoryRoot $RepositoryRoot

    New-ProjectArchive '01-Aktive-KiCad-Projekte.zip' @(
        'hardware/quja-keymatrix-passive'
    ) 'Aktives A1-KiCad-Projekt einschliesslich Projektdateien, Schaltplan, Layout, Bibliotheksreferenzen und projektbezogener Dokumentation.'

    New-ProjectArchive '02-Aktive-Software-und-Simulationen.zip' @(
        'm05-power-sharing-test',
        'm05-linear-feed-test',
        'nfc-test-rp2040',
        'tooling-test'
    ) 'Aktive Simulations-, NFC-Test- und technische Testprojekte. Cache-, Build- und temporaere Dateien sind ausgeschlossen.'

    New-ProjectArchive '03-PCB-Toolchain.zip' @(
        'pcb-toolchain'
    ) 'Aktuelle PCB-/KiCad-Toolchain ohne Python-Caches und generierte Builddaten.'

    New-ProjectArchive '04-R6-Rechenmodelle.zip' @(
        'cost-model-r6.py'
    ) 'Aktuelles R6-Kostenmodell und zugehoerige direkt im Repository vorhandene Rechenquellen.'

    New-ProjectArchive '05-Historische-Referenzen.zip' @(
        'hardware/quja-controller-r4',
        'reviews/archive'
    ) 'Ausschliesslich historische R4-/R5-Referenzen. Diese Dateien sind technische Vergleichsunterlagen und keine aktuellen Anforderungen.'

    # Neue, nicht bereits klassifizierte Top-Level-Projekte werden gesammelt, statt eine
    # starre Dateiliste zu pflegen. Bekannte Sonderbereiche werden separat behandelt.
    $knownDirectories = @('GPT-Export', '.git', 'hardware', 'reviews', 'm05-power-sharing-test', 'm05-linear-feed-test', 'nfc-test-rp2040', 'tooling-test', 'pcb-toolchain')
    $additional = Get-ChildItem -LiteralPath $RepositoryRoot -Directory | Where-Object { $knownDirectories -notcontains $_.Name }
    if ($additional) {
        New-ProjectArchive '06-Weitere-relevante-Projekte.zip' @($additional.Name) 'Zusaetzliche Top-Level-Projekte, die nicht zu den bekannten R6-/A1-/Toolchain-Bereichen gehoeren; dynamisch erkannt.'
    }

    $previousErrorActionPreference = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $gitCommit = ((& git -C $RepositoryRoot rev-parse --verify HEAD 2>$null) | Out-String).Trim()
    $gitExitCode = $LASTEXITCODE
    $ErrorActionPreference = $previousErrorActionPreference
    if ($gitExitCode -ne 0) { $gitCommit = $null }
    if (-not $gitCommit) { $gitCommit = 'kein Git-Commit vorhanden' }
    $gitShort = if ($gitCommit -match '^[0-9a-f]{40}$') { (& git -C $RepositoryRoot rev-parse --short HEAD).Trim() } else { 'n/a' }
    $gitStatus = @(& git -C $RepositoryRoot status --short 2>$null)
    $workingTree = if ($gitStatus.Count -gt 0) { 'Ja - uncommittete oder ungetrackte Aenderungen vorhanden.' } else { 'Nein.' }
    $revision = if ((Get-Content -Raw (Join-Path $RepositoryRoot 'REQUIREMENTS.md')) -match '\bR6\b') { 'R6' } else { 'nicht automatisch bestimmt' }

    $exportFiles = Get-ChildItem -LiteralPath $ExportDirectory -File | Sort-Object Name
    $fileLines = ((@('- `00-PROJEKTSTAND.md` (automatisch erzeugt)') + ($exportFiles | ForEach-Object { '- `' + $_.Name + '` (' + $_.Length + ' Bytes)' })) -join [Environment]::NewLine)
    $zipLines = ($archiveDescriptions.GetEnumerator() | ForEach-Object { '- `' + $_.Key + '` - ' + $_.Value }) -join [Environment]::NewLine
    $missing = (@(
        '- Kein Git-Commit vorhanden; der Export ist deshalb nicht auf einen Commit referenzierbar.',
        '- R6 enthaelt weiterhin offene technische Qualifikationen, insbesondere Carrier/GPIO, Scan-MCU-Details, NFC-Type-4-/APDU-Nachweis, PowerPath, Audio und Dock.',
        '- `REQUIREMENTS.md` und `OPEN_ISSUES.md` sind gemeinsam zu lesen: Anforderungen und Prioritaeten stehen in `REQUIREMENTS.md`; offene Bearbeitungspunkte und Detailstatus in `OPEN_ISSUES.md`.',
        '- Historische R4/R5-Unterlagen duerfen keine R6-Entscheidung ueberschreiben.'
    )) -join [Environment]::NewLine

    $status = @(
        '# 00-PROJEKTSTAND',
        '',
        'Automatisch erzeugter Uebergabestatus des quja''-Hardwareprojekts.',
        '',
        '## Exportmetadaten',
        '',
        ('- Exportzeitpunkt: ' + (Get-Date).ToString('yyyy-MM-dd HH:mm:ss zzz')),
        ('- Git-Commit: `' + $gitCommit + '` (Kurzform: `' + $gitShort + '`)'),
        ('- Uncommittete/ungetrackte Aenderungen: ' + $workingTree),
        ('- Aktuelle Projektrevision: **' + $revision + '**'),
        '- Datenquelle: Repository-Stand zum Exportzeitpunkt; `GPT-Export` ist nur Uebergabeprodukt.',
        '',
        '## Exportierte Dateien',
        '',
        $fileLines,
        '',
        '## ZIP-Inhalte',
        '',
        $zipLines,
        '',
        '## Verbindliche Dokumente und Prioritaet',
        '',
        '- `REQUIREMENTS.md`: verbindliche aktuelle Anforderungen; bei Widerspruechen hoechste Prioritaet.',
        '- `OPEN_ISSUES.md`: verbindlicher offener Arbeitsstand und Bearbeitungsprioritaeten, untergeordnet zu bestaetigten Anforderungen.',
        '- `ARCHITEKTUR-R6.md`, `GPIO-MATRIX-R6.md`, `POWER-BUDGET-R6.md`, `NFC-SELECTION-R6.md`, `BOM-KOSTEN-R6.md`, `SAFETY-TESTPLAN-R6.md`: aktuelle R6-Arbeitsdokumente.',
        '- `AGENTS.md`: Arbeitsregeln und Exportregeln.',
        '- R4/R5 in `05-Historische-Referenzen.zip`: technische Referenzen, nicht freigegebene aktuelle Anforderungen.',
        '',
        '## Fehlende oder widerspruechliche Informationen',
        '',
        $missing,
        '',
        '## Reproduzierbarkeit',
        '',
        'Diesen Export mit `powershell -ExecutionPolicy Bypass -File .\\GPT-Export.ps1` aus dem Repository-Wurzelverzeichnis erneut erzeugen. Das Zielverzeichnis wird dabei vollstaendig geloescht und neu aufgebaut.'
    )
    Set-Content -LiteralPath (Join-Path $ExportDirectory '00-PROJEKTSTAND.md') -Value ($status -join [Environment]::NewLine) -Encoding UTF8
} finally {
    if (Test-Path -LiteralPath $stagingRoot) { Remove-Item -LiteralPath $stagingRoot -Recurse -Force }
}

Write-Output ('GPT-Export erstellt: ' + $ExportDirectory)
Write-Output ('Dateien: ' + (Get-ChildItem -LiteralPath $ExportDirectory -File).Count)
