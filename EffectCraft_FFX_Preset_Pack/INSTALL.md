# Install — EffectCraft FFX Preset Pack

This is an EffectCraft **script/panel pack**, not an Adobe `.ffx` import or a compiled plug-in. It has no third-party plug-in dependency. The 15 actions are exposed in one panel.

## Windows 11 x64

1. Extract the ZIP to a permanent folder.
2. Close EffectCraft if it is running.
3. Open PowerShell in the extracted `EffectCraft_FFX_Preset_Pack` folder.
4. Run:

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\Installer\Install-Windows.ps1
   ```

   The installer copies only `FFX Preset Pack.jsx` to `%APPDATA%\EffectCraft\Scripts\ScriptUI Panels\`. If a file with that name already exists, it stops without replacing it.
5. Start/restart EffectCraft. Open **Window → FFX Preset Pack.jsx**.
6. Open a composition and select exactly one compatible layer. Choose one of the 15 individual buttons. Text actions require a native editable text layer. The other actions require a video/image/solid/shape/text AV layer.

Enable the host's scripting settings only if EffectCraft warns that scripts are disabled. The panel performs each action as an undo group. Applying an action multiple times intentionally adds another native effect stack / key sequence; undo once to remove one application.

## Linux (from source-supported settings path)

From the extracted folder, run `sh Installer/install.sh`; restart EffectCraft and use **Window → FFX Preset Pack.jsx**. The script targets `$XDG_CONFIG_HOME/effectcraft` or `~/.config/effectcraft`.

## macOS

The documented EffectCraft settings folder is `~/Library/Application Support/EffectCraft`. The included install scripts target Windows and Linux. For macOS, copy only `Scripts/FFX Preset Pack.jsx` into `~/Library/Application Support/EffectCraft/Scripts/ScriptUI Panels/` (create the folder if needed), without overwriting an existing file, then restart EffectCraft.

## Compatibility warning

The repository source inspected for this pack identifies version 0.21.0 and documents the ScriptUI API. This sandbox had no EffectCraft executable, compiler or CLI, so runtime panel loading, clicking, rendering and project save/reopen are **UNVERIFIED**. See `Documentation/compatibility-report.md` before production use. Original FFX parameter and animation data are preserved for later decoder work but are not fully mapped to the native alternatives yet.
