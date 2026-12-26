$ErrorActionPreference = 'Stop'
$py = (Get-Command python3 -ErrorAction SilentlyContinue)
if (-not $py -or $IsWindows) { $py = Get-Command python }
$py = $py.Source
& $py "$PSScriptRoot/release.py" check
if ($LASTEXITCODE -ne 0) { throw 'ZIP integrity or content validation failed.' }
