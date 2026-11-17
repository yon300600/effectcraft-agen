# Offline test results

Environment: EffectCraft source checkout `0.21.0`, Linux x86_64. Node.js and Python 3 were available; EffectCraft executable, `effectcraft-cli`, Rust compiler and Cargo were not installed. No real EffectCraft runtime was launched.

| Check | Result |
|---|---|
| Wrapper Base64 vs each original binary | PASS — 15/15 byte-compared |
| Original sizes and SHA-256 | PASS — 15/15 |
| RIFX/FaFX structure and stored effect order | PASS — 15/15 parsed independently |
| Observed typed animation profiles | PASS — 70 keyframes in 26 `ldat` streams; 0 opaque unsupported streams in this pack |
| Raw source payload preservation | PASS — original binaries unchanged; source descriptors, current values, chunk tree, `lhd3` and `ldat` bytes retained |
| Generated action keyframe mapping | PASS — 8 mapped animated properties across 7 actions compared record-for-record to decoded source tracks |
| Mapped target actions | `turbulent shake` Amount/Size; `skew shake` Skew; `text effect 1`–`text effect 5` Gaussian Blur Blurriness |
| Public script syntax | PASS — Node.js `--check` on the JSX source copied to a `.js` path |
| 15 distinct preset IDs and panel entries | PASS |
| EffectCraft app load/apply/render/save/reopen | UNVERIFIED — runtime unavailable |
| Adobe / third-party reference comparison | UNVERIFIED — no Adobe or proprietary plug-in runtime/reference render |

Temporal influence below EffectCraft's public scripting API minimum (0.1%) is retained in the semantic source and mapping artifact but not applied; source values, times and interpolation are still applied for those keyframes. The mapped subset is not full source-faithful reconstruction of all 15 presets. The no-runtime status is not a PASS.

The numbered image files in `TestAssets/` (if present) are test inputs, not output renders.
