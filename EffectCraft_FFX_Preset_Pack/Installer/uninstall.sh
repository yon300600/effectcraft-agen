#!/bin/sh
set -eu
base="${XDG_CONFIG_HOME:-$HOME/.config}/effectcraft/Scripts/ScriptUI Panels"
target="$base/FFX Preset Pack.jsx"
if [ -f "$target" ]; then rm -- "$target"; echo "Removed: $target"; else echo 'FFX Preset Pack panel is not installed; nothing changed.'; fi
