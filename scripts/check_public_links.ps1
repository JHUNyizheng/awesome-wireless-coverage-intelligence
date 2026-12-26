param([int]$TimeoutSeconds=22, [switch]$Retry)
$ErrorActionPreference='Stop'
$py = (Get-Command python3 -ErrorAction SilentlyContinue)
if (-not $py -or $IsWindows) { $py = Get-Command python }
$py = $py.Source
$parameters = @("$PSScriptRoot/link_audit.py", '--timeout', "$TimeoutSeconds")
if ($Retry) { $parameters += '--retry' }
& $py @parameters
if ($LASTEXITCODE -ne 0) { throw 'Unresolved public endpoints. See resources/link_check_latest.csv.' }
