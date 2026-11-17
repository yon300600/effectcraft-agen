# EffectCraft FFX Preset Pack

Fifteen separate native-script actions grouped as Zoom (5), Twixtor (2), Shake (3) and Text (5). `Scripts/FFX Preset Pack.jsx` is the installable entry point. See `INSTALL.md`, `UNINSTALL.md` and `Documentation/compatibility-report.md`.

## Contents

- `SourceData/FFX_sources_lossless_JSON.json` — attached lossless source wrapper, copied unchanged.
- `SourceData/Original_FFX/` — all 15 decoded binary originals, unchanged and individually checksum-verified.
- `Semantic/` — per-source structural/semantic JSON and parse reports, the 15-source summary, and `mapped-animation-actions.json` containing the currently verified subset of source keyframes applied to native properties. Raw payload bytes are retained. See the compatibility report for mapped and still-unmapped behavior.
- `Scripts/` — single grouped ScriptUI panel with 15 individually selectable actions; no fake WASM binaries or empty placeholders.
- `Installer/` — Windows and Linux install/uninstall scripts.
- `Tests/` — offline integrity tests, asset generator, and an EffectCraft script to create an editable text + moving-footage test composition.
- `Documentation/compatibility-report.md` — environment evidence, recovered source effect orders, limitations and a 15-item status matrix.

## Validation commands

From this folder:

```sh
python3 Tests/parse_ffx.py
python3 Tests/test_pack.py
python3 Tests/generate_test_assets.py
node --check < 'Scripts/FFX Preset Pack.jsx'
```

These tests validate source extraction, checksums, RIFX chunk structure and pack metadata. They do **not** substitute for runtime application/render testing. The sandbox did not have EffectCraft installed; the UI actions are therefore unverified against an actual running host. See the report for exact per-item status.
