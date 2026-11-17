#!/bin/sh
set -eu
src="$(CDPATH= cd -- "$(dirname -- "$0")/../Scripts" && pwd)/FFX Preset Pack.jsx"
base="${XDG_CONFIG_HOME:-$HOME/.config}/effectcraft/Scripts/ScriptUI Panels"
target="$base/FFX Preset Pack.jsx"
[ -f "$src" ] || { echo "Panel file not found: $src" >&2; exit 1; }
[ ! -e "$target" ] || { echo "Refusing to overwrite existing file: $target" >&2; exit 1; }
mkdir -p "$base"
cp "$src" "$target"
echo "Installed: $target"
echo 'Restart EffectCraft, then open Window > FFX Preset Pack.jsx.'
