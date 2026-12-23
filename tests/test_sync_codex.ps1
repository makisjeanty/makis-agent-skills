$ErrorActionPreference = 'Stop'
$sync = Join-Path $PSScriptRoot '../scripts/sync-to-codex.ps1'
$old = $env:CODEX_HOME
$root = Join-Path $env:TEMP ("makis-test-" + [guid]::NewGuid())
try {
    $env:CODEX_HOME = $root
    & $sync -MakisOnly -WhatIf
    if (Test-Path -LiteralPath $root) { throw 'Preview wrote files' }
    $name = 'makis-digital-agent-central'
    $invalid = $false
    try { & $sync -Name $name,'../invalid' } catch { $invalid = $_.Exception.Message -like 'Unknown*' }
    if (!$invalid -or (Test-Path -LiteralPath $root)) { throw 'Selection not validated' }
    & $sync -Name $name
    $marker = Join-Path $root "skills/$name/local.txt"
    Set-Content -LiteralPath $marker -Value 'preserve'
    & $sync -MakisOnly | Out-Null
    if (!(Test-Path -LiteralPath $marker)) { throw 'Local file overwritten' }
    $expected = @(Get-ChildItem (Join-Path $PSScriptRoot '../skills') -Directory -Filter 'makis-digital-*')
    if (@(Get-ChildItem "$root/skills" -Directory).Count -ne $expected.Count) { throw 'Wrong count' }
    & $sync -Name $name -Update
    $copy = Get-ChildItem "$root/skill-backups" -Recurse -Filter local.txt
    if ((Test-Path -LiteralPath $marker) -or (Get-Content -LiteralPath $copy.FullName) -ne 'preserve') { throw 'Backup failed' }
    "PASS preview, selection, install, preservation, backup, update ($($expected.Count) skills)"
} finally {
    $env:CODEX_HOME = $old
    if ((Test-Path -LiteralPath $root) -and (Split-Path $root -Parent) -eq $env:TEMP.TrimEnd('\') -and (Split-Path $root -Leaf) -match '^makis-test-[a-f0-9-]{36}$') {
        Remove-Item -LiteralPath $root -Force -Recurse
    }
}
