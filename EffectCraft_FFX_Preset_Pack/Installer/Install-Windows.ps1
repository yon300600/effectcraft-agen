$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot '..\Scripts\FFX Preset Pack.jsx'
$targetDir = Join-Path $env:APPDATA 'EffectCraft\Scripts\ScriptUI Panels'
$target = Join-Path $targetDir 'FFX Preset Pack.jsx'
if (-not (Test-Path -LiteralPath $source -PathType Leaf)) { throw "Panel file not found: $source" }
if (Test-Path -LiteralPath $target) { throw "Refusing to overwrite existing file: $target`nUninstall/backup it manually first, then rerun." }
New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target
Write-Host "Installed: $target"
Write-Host 'Restart EffectCraft, then open Window > FFX Preset Pack.jsx.'
