# Installer with Inno Setup

## Install

Download Inno Setup 6 from <https://jrsoftware.org/isinfo.php>. The compiler is `ISCC.exe`:

- `C:\Program Files (x86)\Inno Setup 6\ISCC.exe`
- or `%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe`

Compile from PowerShell:

```powershell
& "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer\installer.iss
```

## Script anatomy

See `templates/installer/installer.iss` for the full file. The important sections:

```iss
[Setup]
AppId={{YOUR-GUID}
AppName=MyApp
AppVersion=0.1.0
DefaultDirName={autopf}\MyApp
OutputDir=..\dist_installer
OutputBaseFilename=MyApp-Setup-0.1.0
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
```

- `AppId` must be stable across versions. Use a GUID. The double `{{` is an escape: `AppId={{1234...}` produces `{1234...}`.
- `DefaultDirName={autopf}` resolves to `Program Files` for a 64-bit admin install.
- `OutputDir` is relative to the `.iss` file.
- `PrivilegesRequired=admin` is only needed if the app writes to `Program Files`, `HKLM`, services or scheduled tasks. For a per-user app, use `lowest`.

## Languages

Inno Setup has its own language files. They are not the app's translations.

```iss
[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"
Name: "pt"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"
Name: "de"; MessagesFile: "compiler:Languages\German.isl"
Name: "it"; MessagesFile: "compiler:Languages\Italian.isl"
Name: "ru"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "zh"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"
Name: "ja"; MessagesFile: "compiler:Languages\Japanese.isl"
```

`ShowLanguageDialog=yes` lets the user pick the installer language. The app still needs its own language selector.

## Error 740

Symptom: after installation, the app does not open and Windows shows error 740 ("The requested operation requires elevation").

Cause: the app's manifest has `requireAdministrator`, but the installer launches it with `CreateProcess` from a non-elevated process. Windows refuses.

Fix: use `shellexec` in `[Run]`:

```iss
[Run]
Filename: "{app}\MyApp.exe"; Flags: nowait postinstall skipifsilent shellexec
```

Do **not** use `runascurrentuser` for an app that requires administrator: it deliberately drops elevation and triggers the same error.

If the app does not need admin, use `PrivilegesRequired=lowest` and `runascurrentuser` is fine.

## Files

For a one-file build:

```iss
[Files]
Source: "..\dist\MyApp.exe"; DestDir: "{app}"; Flags: ignoreversion
```

For a standalone build:

```iss
[Files]
Source: "..\dist\MyApp.dist\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
```

## Icons and shortcuts

```iss
[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Icons]
Name: "{group}\MyApp"; Filename: "{app}\MyApp.exe"
Name: "{autodesktop}\MyApp"; Filename: "{app}\MyApp.exe"; Tasks: desktopicon
```

## Uninstall

Inno Setup removes what it installed. If the app creates data in `{app}`, remove it explicitly:

```iss
[UninstallDelete]
Type: filesandordirs; Name: "{app}"
```

Do not delete user data in `%APPDATA%` unless the user asks for it. Offer a "remove my settings" checkbox instead.

## Signing and SmartScreen

An unsigned installer triggers SmartScreen ("Windows protected your PC"). Options:

- Buy a code-signing certificate (expensive).
- Use a free signing service if you qualify (e.g., SignPath for open source).
- Ship unsigned, publish SHA-256, and explain the warning in the README.

Never hide the warning. Users trust honesty more than a fake "clean" promise.

## Clean-VM test

1. Start a clean Windows 10/11 VM (no Python, no Qt).
2. Run the installer. Pick a non-English language.
3. Verify the install folder, Start Menu shortcut and desktop shortcut.
4. Launch the app. It must open elevated if it needs admin, without error 740.
5. Close it. Check Task Manager: no process left.
6. Uninstall from Settings > Apps. Verify the folder and shortcuts are gone.
7. Reinstall. Verify it works the second time.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `Source file ... does not exist` | Wrong relative path or build not run | Build first; check `..\dist` |
| `Could not read ... .isl` | Language file name is wrong | Check `Languages\` in the Inno Setup folder |
| Error 740 | `CreateProcess` on an admin app | `shellexec` in `[Run]` |
| App opens with a console | Nuitka flag missing | `--windows-console-mode=disable` |
| Installer is huge | `--onefile` plus compression | Normal; use `lzma2` |
| Uninstall leaves files | App wrote to `{app}` | Add `[UninstallDelete]` |
