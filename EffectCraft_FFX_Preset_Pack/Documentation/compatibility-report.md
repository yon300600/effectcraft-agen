# Compatibility and fidelity report

## Environment inspected

| Question | Finding |
|---|---|
| Project/version | Checkout source identifies EffectCraft `0.21.0`; this is not a running build. |
| Runtime | No EffectCraft executable, `effectcraft-cli`, Rust compiler or Cargo is installed in this environment. No app was built or launched. |
| Host | Linux x86_64, not the requested Windows 11 x64 runtime. |
| Extension API | Pack is a public After Effects-style `.jsx` / ScriptUI panel. It does not bundle a plug-in binary or require proprietary plug-ins. |
| Native features | The source registry documents Timewarp/frame access, Transform, Turbulent Displace, Gaussian Blur and other built-in effects used by the actions. Source inspection is not runtime verification. |
| Runtime status | Panel load/apply/render/save/reopen remain UNVERIFIED. No render output is presented as an app render. |

## Source parsing and animation mapping

All 15 Base64 payloads were decoded to separate untouched `.ffx` files. The parser byte-compares each file to its authoritative Base64 payload and verifies size and SHA-256. It walks RIFX/FaFX chunk boundaries and extracts effect order and parameter records. It decoded the observed `tdb4` metadata and supported `lhd3`/`ldat` profiles: the current run found 70 keyframes in 26 streams, with no opaque streams in these 15 files. The per-preset semantic JSON retains raw descriptor, `tdb4`, `lhd3`, `ldat`, current-value and complete chunk payload bytes; the original FFX files remain unchanged. These results apply to the inspected pack profiles, not every FFX format.

Eight animated property tracks are currently carried into the generated action script across seven actions. The mapping is curated by source effect/parameter label to an EffectCraft native effect and parameter, and the offline test compares each generated keyframe record byte-for-structure with the decoded source record, including time, value, interpolation and tangent metadata:

- `turbulent shake`: Turbulent Displace Amount and Size → native `ADBE Turbulent Displace` `amount` and `size`.
- `skew shake`: Transform Skew → native `ADBE Geometry2` `skew`.
- `text effect 1` through `text effect 5`: Gaussian Blur Blurriness → native `ADBE Gaussian Blur 2` `blurriness`.

The script applies keyframes at decoded source absolute seconds (not shifted to the current playhead). Source interpolation and key values are applied. EffectCraft's public ease API rejects temporal influence below 0.1 percent; for those sides the script preserves the source values/times/interpolation but leaves the API's default temporal ease rather than clamping and falsely claiming exact tangent fidelity. The generated mapping artifact is `Semantic/mapped-animation-actions.json`, produced by `Tests/generate_animation_actions.py`.

The other decoded animated tracks remain unmapped. They include proprietary Sapphire/BCC/RE:Vision parameters and effects without a verified equivalent mapping. The pack has not completed the requested source-faithful reconstruction of all 15 presets. Unknown/unmapped source records and raw bytes are kept rather than replaced with made-up source data.

The stored effect order recovered from the source files is:

| Preset | Source effect order |
|---|---|
| Microwave rotation zoom anticlockwise / clockwise; microwave zoom; smooth zoom in / out | S_BlurMoCurves |
| microwave twixtor; main twixtor | Twixtor |
| turbulent shake | Motion Tile → S_Shake → Turbulent Displace |
| skew shake | Motion Tile → Transform → S_Shake |
| main twitch shake | Motion Tile → BCC Lens Blur OBS → Twitch → S_Shake → Exposure |
| text effect 1 | S_TextureCells → Deep Glow → Drop Shadow → Drop Shadow → Gaussian Blur |
| text effect 2 | Fractal Noise → Tritone → Deep Glow → Drop Shadow → Drop Shadow → Gaussian Blur |
| text effect 3 | Fractal Noise → S_EmbossShiny → CC Toner → BCC Rays Puffy → S_WarpChroma → Drop Shadow → Bevel Alpha → Deep Glow → Drop Shadow → Gaussian Blur |
| text effect 4 | Gradient Ramp → Drop Shadow → Bevel Alpha → Deep Glow → Drop Shadow → Gaussian Blur |
| text effect 5 | Fractal Noise → Tint → Bevel Alpha → Drop Shadow → Deep Glow → Drop Shadow → Drop Shadow → S_ScanLines → Turbulent Displace → Gaussian Blur |

## Remaining behavior gaps

- The 15 actions remain separate and selectable. Their native substitute stacks are not reproductions of the original third-party effect algorithms or all source parameter values.
- The five zoom actions still use generic native transform animation rather than decoded S_BlurMoCurves values. The two Twixtor-named source actions still use native Timewarp with illustrative settings; this is not Twixtor and no equivalence is claimed. Genuine source speed tracks and Twixtor's proprietary optical flow are not mapped.
- Shake actions no longer add arbitrary hand-authored position/rotation keyframes. `turbulent shake` and `skew shake` do apply the source-matched property tracks listed above. The unsupported Sapphire S_Shake/BCC/Twitch motion remains absent; `main twitch shake` therefore remains an incomplete native substitute.
- Text actions remain editable-text-only native stacks. The five Gaussian Blur animation tracks are mapped; other source effects, parameters and static values are not all mapped. Effect defaults and substituted effects mean output is still approximate.
- No effect-presence, source value, or animation equivalence implies that the app accepted the script or that an image rendered. Runtime validation is unavailable here.

## Verification matrix

`PASS` means an offline check actually ran; runtime items remain `UNVERIFIED`.

| Check | Result |
|---|---|
| 15 source files: byte equality, size and SHA-256 | PASS — 15/15 |
| RIFX/FaFX structure and effect order | PASS — parsed independently for 15/15 |
| Typed keyframe parsing | PASS — 70 records / 26 `ldat` streams for these inputs; 0 opaque streams |
| Generated action tracks vs decoded source | PASS — 8 mapped properties in 7 actions exactly record-equal, with ease-range limitation above |
| Unmapped and proprietary animation | INCOMPLETE — explicitly not represented as source-faithful output |
| Script syntax | See `Tests/TEST-RESULTS.md` for the commands run in this workspace |
| App load/apply/render/save/reopen | UNVERIFIED — no EffectCraft runtime available |
| Adobe or third-party reference render comparison | UNVERIFIED — not available |

## Next work required for acceptance

Map additional source parameter/value tracks to verified native effect properties, replace remaining generic approximations wherever possible, investigate real temporal interpolation for both Twixtor presets without relabeling Timewarp, and execute apply/render/save/reopen tests in an actual EffectCraft runtime. This package is an incremental work-in-progress, not a final source-faithful preset pack.
