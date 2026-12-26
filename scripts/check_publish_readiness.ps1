param([switch]$RequireGithub)
$ErrorActionPreference = 'Stop'
Push-Location (Split-Path -Parent $PSScriptRoot)
try {
  $py = (Get-Command python3 -ErrorAction SilentlyContinue)
  if (-not $py -or $IsWindows) { $py = Get-Command python }
  $py = $py.Source
  & $py scripts/validate_rme.py
  if ($LASTEXITCODE -ne 0) { throw 'Resource gate failed.' }
  & $py scripts/release.py check
  if ($LASTEXITCODE -ne 0) { throw 'Bundle gate failed.' }
  if ($RequireGithub) {
    & gh --version
    if ($LASTEXITCODE -ne 0) { throw 'GitHub CLI required.' }
    & gh auth status --hostname github.com
    if ($LASTEXITCODE -ne 0) { throw 'GitHub authentication pending.' }
    & gh repo view JHUNyizheng/awesome-wireless-coverage-intelligence --json visibility,viewerPermission
    if ($LASTEXITCODE -ne 0) { throw 'Cannot verify remote.' }
  } else {
    'Local gates only. Remote authorization, PR, CI, merge and release are separate.'
  }
} finally { Pop-Location }
