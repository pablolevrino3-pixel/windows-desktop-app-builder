# @@APP_NAME@@

@@APP_NAME@@ is a Windows desktop app built with Python and PySide6.

## Download

- **Installer:** `@@APP_NAME@@-Setup-@@APP_VERSION@@.exe`
- **Portable:** `@@APP_NAME@@.exe`

The installer is not code-signed yet, so SmartScreen may warn. You can verify the
download with the SHA-256 published in the release notes:

```powershell
Get-FileHash .\@@APP_NAME@@-Setup-@@APP_VERSION@@.exe -Algorithm SHA256
```

## Requirements

- Windows 10 or 11, 64-bit.
- Administrator rights if the app needs to write to `Program Files` or `HKLM`.

## Development

```powershell
py -3.13 -m pip install -e ".[dev]"
py -3.13 -m pytest -q
py -3.13 app.py
```

## Build

```powershell
.\build.ps1
```

The build runs the tests, packages with Nuitka and creates the installer with
Inno Setup. Output:

- `dist\@@APP_NAME@@.exe`
- `dist_installer\@@APP_NAME@@-Setup-@@APP_VERSION@@.exe`

## License

MIT. See [LICENSE](LICENSE).
