# Packaging with Nuitka

## Why Nuitka

Nuitka compiles Python to C and produces a native Windows executable. It is slower to build than PyInstaller but starts faster, produces fewer antivirus false positives and handles PySide6 well with the official plugin.

Use PyInstaller only if the user explicitly asks for it or if a dependency does not work with Nuitka.

## Install

Use a 64-bit Python. Nuitka needs a C compiler; on Windows it downloads MinGW automatically the first time.

```powershell
py -3.11 -m pip install --upgrade nuitka ordered-set zstandard
```

## Commands

### Portable one-file executable

```powershell
py -3.11 -m nuitka `
  --standalone `
  --onefile `
  --enable-plugin=pyside6 `
  --windows-console-mode=disable `
  --windows-icon-from-ico=assets/icon.ico `
  --assume-yes-for-downloads `
  --output-dir=dist `
  --output-filename=MyApp.exe `
  app.py
```

### Standalone folder (faster startup, easier debugging)

Remove `--onefile`. The output is `dist\app.dist\` with `app.exe` inside.

```powershell
py -3.11 -m nuitka `
  --standalone `
  --enable-plugin=pyside6 `
  --windows-console-mode=disable `
  --output-dir=dist `
  app.py
```

### Metadata

```powershell
--company-name="Your Name"
--product-name="MyApp"
--file-version="0.1.0.0"
--product-version="0.1.0.0"
--file-description="MyApp for Windows"
```

### Data files

```powershell
--include-data-dir=assets=assets
--include-data-files=i18n/*.qm=i18n/
```

Paths on the left are relative to the project; paths on the right are relative to the executable.

## Onefile vs standalone

| | `--onefile` | `--standalone` |
|---|---|---|
| Distribution | One `.exe` | A folder with the `.exe` and DLLs |
| Startup | Extracts to `%TEMP%` first, slower | Fast |
| Antivirus | Slightly more suspicious | Less suspicious |
| Debugging | Harder | Easier |
| Installer | Simple `[Files]` line | `recursesubdirs` |

The template defaults to a single `--onefile` executable and uses it for both the portable download and the installer. This keeps the starter build simple. A one-file app extracts to a temporary folder at startup, so choose a standalone build for the installer when startup speed matters; the current `build.ps1` does not produce both variants automatically.

## Common errors

### `ModuleNotFoundError` at runtime

Nuitka only follows imports it can see. For dynamic imports, add:

```powershell
--include-module=package.module
--include-package=package
```

### Qt platform plugin error

Symptom: `This application failed to start because no Qt platform plugin could be initialized`.

Fix: `--enable-plugin=pyside6`. If you use `--standalone`, make sure the `platforms` folder is next to the exe.

### Black console window

Add `--windows-console-mode=disable`. For a CLI tool, use `--windows-console-mode=force`.

### Antivirus false positive

Unsigned Nuitka/PyInstaller executables sometimes trigger heuristics. Mitigations:

- Build with `--standalone` instead of `--onefile`.
- Sign the binary if you can.
- Publish SHA-256 hashes.
- Submit false positives to Microsoft and the antivirus vendor.
- Do not pack unrelated tools or use UPX.

### Build takes forever

The first build compiles a lot of C. Later builds use the cache. Do not delete `%LOCALAPPDATA%\Nuitka` unless you need a clean build.

### `--onefile` is slow to start

Expected: it extracts to a temp folder. If startup matters, ship `--standalone` inside the installer.

## Test the executable

1. Copy `dist\MyApp.exe` to a clean VM or a folder without Python.
2. Run it. It must open without a console and without missing DLL errors.
3. Close it. Check Task Manager: no process should remain.
4. Test the features that touch the filesystem, the registry and the network.
5. Check the log file in `%LOCALAPPDATA%`.

## Build script

See `templates/build.ps1`. It runs the tests, builds with Nuitka, then calls Inno Setup. Do not skip the tests: a broken build is more expensive than a slow one.
