[CmdletBinding(SupportsShouldProcess)]
param(
    [string[]]$Name,
    [switch]$MakisOnly,
    [switch]$Update
)
$ErrorActionPreference = 'Stop'
$source = Join-Path (Split-Path -Parent $PSScriptRoot) 'skills'
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$dest = Join-Path $codexHome 'skills'
$backup = Join-Path $codexHome ("skill-backups/" + [guid]::NewGuid())
$skills = @(Get-ChildItem -LiteralPath $source -Directory | Where-Object {
    (!$MakisOnly -or $_.Name -like 'makis-digital-*') -and (!$Name -or $_.Name -in $Name)
})
foreach ($item in $Name) {
    if ($item -notin $skills.Name) { throw "Unknown or excluded skill: $item" }
}
if (!$skills.Count) { throw 'No skills selected' }
foreach ($skill in $skills) {
    if (!(Test-Path -LiteralPath (Join-Path $skill.FullName 'SKILL.md') -PathType Leaf)) {
        throw "Missing SKILL.md in $skill"
    }
}
foreach ($skill in $skills) {
    $target = Join-Path $dest $skill.Name
    $exists = Test-Path -LiteralPath $target
    if ($exists -and !$Update) {
        Write-Output "Skipped existing: $target"
        continue
    }
    $action = if ($exists) { "Back up to $backup and update" } else { 'Install' }
    if (!$PSCmdlet.ShouldProcess($target, $action)) { continue }
    $stage = Join-Path $codexHome ("skill-stage-" + [guid]::NewGuid())
    New-Item -ItemType Directory -Path $dest -Force | Out-Null
    Copy-Item -LiteralPath $skill.FullName -Destination $stage -Recurse -Force
    if ($exists) {
        New-Item -ItemType Directory -Path $backup -Force | Out-Null
        $saved = Join-Path $backup $skill.Name
        [IO.Directory]::Move($target, $saved)
        Write-Output "Backup: $saved"
    }
    try {
        [IO.Directory]::Move($stage, $target)
    } catch {
        if ($exists -and !(Test-Path -LiteralPath $target)) { [IO.Directory]::Move($saved, $target) }
        throw
    }
    Write-Output "Installed: $target"
}
