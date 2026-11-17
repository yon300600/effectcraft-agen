$ErrorActionPreference = 'Stop'
$target = Join-Path $env:APPDATA 'EffectCraft\Scripts\ScriptUI Panels\FFX Preset Pack.jsx'
if (Test-Path -LiteralPath $target -PathType Leaf) {
  Remove-Item -LiteralPath $target
  Write-Host "Removed: $target"
} else { Write-Host 'FFX Preset Pack panel is not installed; nothing changed.' }
