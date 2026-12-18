# Fælles indgang fra begge projekter: opdatér nye artikler uden cloud-kald.
param(
    [switch]$Check,
    [switch]$IndexOnly,
    [int]$Limit = 10,
    [string]$Python = ''
)
$ErrorActionPreference = 'Stop'
if ($Check -and $IndexOnly) { throw 'Choose either -Check or -IndexOnly.' }
$archivePython = $Python
if (-not $archivePython) {
    $archivePython = Join-Path $env:USERPROFILE '.cache/t1d-literature/venv/Scripts/python.exe'
}
if (-not (Test-Path -LiteralPath $archivePython -PathType Leaf)) {
    throw 'Literature runtime is missing. See tools/literature/README.md; no automatic installation was attempted.'
}
$archiveMode = '--ensure'
if ($Check) { $archiveMode = '--check' }
if ($IndexOnly) { $archiveMode = '--index-only' }
& $archivePython -B (Join-Path $PSScriptRoot 'refresh.py') $archiveMode --limit $Limit
exit $LASTEXITCODE
