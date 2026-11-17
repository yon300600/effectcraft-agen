# Uninstall

The pack's installer writes exactly one file and refuses to overwrite an existing file.

- **Windows:** close EffectCraft, then run `powershell -ExecutionPolicy Bypass -File .\Installer\Uninstall-Windows.ps1` from the extracted folder. It removes only `%APPDATA%\EffectCraft\Scripts\ScriptUI Panels\FFX Preset Pack.jsx`.
- **Linux:** run `sh Installer/uninstall.sh`. It removes only the installed panel at the documented EffectCraft user settings path.
- **macOS manual install:** remove `~/Library/Application Support/EffectCraft/Scripts/ScriptUI Panels/FFX Preset Pack.jsx`.

The original FFX files, source wrapper, reports, generated test assets, and any projects/renders created by the user are outside the installed panel and are not deleted. No unrelated files are touched.
