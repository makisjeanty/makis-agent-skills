# Demo Plan — SDD Test
Global Constraints: PowerShell 5.1, no external network, keep AGENTS.md accurate.

## Task 1: Create SDD demo artifact
Run from the repository root. Write the demo artifact to a new temporary directory.

```powershell
$dir = New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid().ToString()))
$file = Join-Path $dir.FullName 'demo-output.txt'
Set-Content -LiteralPath $file -Value 'SDD Task 1 OK' -Encoding UTF8
if ((Get-Content -LiteralPath $file -ErrorAction Stop) -cne 'SDD Task 1 OK') { throw 'Invalid artifact' }
$file
```

## Task 2: Update AGENTS.md task count verification
Compare the documented count with the current directory inventory. Report any mismatch before editing.

```powershell
$skills = @(Get-ChildItem -LiteralPath skills -Directory)
$doc = Get-Content -LiteralPath AGENTS.md -Raw -Encoding UTF8
if ($doc -notmatch '(\d+) top-level skills') { throw 'Missing count in AGENTS.md' }
if ([int]$Matches[1] -ne $skills.Count) { throw "AGENTS.md=$($Matches[1]), skills=$($skills.Count)" }
"Verified $($skills.Count) skills"
```
