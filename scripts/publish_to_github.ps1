param([switch]$DryRun, [switch]$SkipPublicLinkCheck)
$ErrorActionPreference = 'Stop'
if (-not $DryRun) {
  throw 'Use the existing repository and a reviewed pull request as documented in PUBLISHING.md. Direct publishing is disabled.'
}
if (-not $SkipPublicLinkCheck) { & "$PSScriptRoot/check_public_links.ps1" }
& "$PSScriptRoot/check_publish_readiness.ps1"
'No write attempted. Verify authorization, open a PR, wait for resource-check, then release the merged revision.'
