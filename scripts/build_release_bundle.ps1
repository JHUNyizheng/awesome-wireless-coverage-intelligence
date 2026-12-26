param([int]$LinkTimeoutSeconds=22,[switch]$SkipPublicLinkCheck)
$ErrorActionPreference = 'Stop'
$py = (Get-Command python3 -ErrorAction SilentlyContinue)
if (-not $py -or $IsWindows) { $py = Get-Command python }
$py = $py.Source
if (-not $SkipPublicLinkCheck) {
  & "$PSScriptRoot/check_public_links.ps1" -TimeoutSeconds $LinkTimeoutSeconds
}
& "$PSScriptRoot/check_resources.ps1" -Root (Split-Path -Parent $PSScriptRoot)
& $py "$PSScriptRoot/release.py" build
if ($LASTEXITCODE -ne 0) { throw 'Could not build a validated release archive.' }
& "$PSScriptRoot/check_release_bundle.ps1"
