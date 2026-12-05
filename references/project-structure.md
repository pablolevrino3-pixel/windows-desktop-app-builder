# Project structure

## Recommended tree

```text
myapp/
├── app.py                  # entry point: QApplication + MainWindow
├── core/                   # no Qt imports, no display
│   ├── __init__.py
│   ├── settings.py         # JSON in %APPDATA%
│   ├── version.py          # APP_NAME, APP_VERSION, APP_PUBLISHER, APP_URL
│   └── services/           # one module per job (files, registry, api...)
├── ui/                     # Qt only
│   ├── __init__.py
│   ├── main_window.py
│   └── dialogs/
├── i18n/
│   ├── app_es.ts
│   ├── app_en.ts
│   └── app_es.qm           # generated, do not edit by hand
├── tests/
│   ├── test_core.py
│   └── test_ui_smoke.py
├── installer/
│   └── installer.iss
├── assets/
│   └── icon.ico
├── build.ps1
├── pyproject.toml
└── README.md
```

## Why `core/` and `ui/` are separate

- `core/` can be imported by tests without creating a `QApplication`.
- `core/` can be reused by a CLI, a future web API or a background worker.
- UI bugs and business-logic bugs are easier to locate.
- Packaging is more predictable: Qt is only imported by `ui/` and `app.py`.

Rule of thumb: if a module imports `PySide6`, it belongs in `ui/`. If it touches the filesystem, the registry, a network API or a database, it belongs in `core/`.

## Version in one place

`core/version.py` is the only source of truth:

```python
APP_NAME = "MyApp"
APP_VERSION = "0.1.0"
APP_PUBLISHER = "Your Name"
APP_URL = "https://github.com/you/myapp"
```

`pyproject.toml`, `installer.iss` and `scripts/verify_release.py` must read or match these values. When you bump the version, bump it here first and update the other two.

## Where to write files

| Data | Path | Why |
|---|---|---|
| User settings | `%APPDATA%\<AppName>\settings.json` | Roaming, survives reboots, per user |
| Logs | `%LOCALAPPDATA%\<AppName>\logs\app.log` | Local, not synced, safe to delete |
| Cache | `%LOCALAPPDATA%\<AppName>\cache\` | Regenerable |
| Temporary files | `tempfile.gettempdir()` or `%TEMP%` | Never hardcode `C:\Temp` |

Do not write next to the `.exe`. `Program Files` is read-only for normal users, and the installer folder is not a data folder.

## Dependency injection for OS calls

Do not call `subprocess`, `winreg` or `shutil.rmtree` directly from the UI. Wrap them in a small class or function in `core/services/`, then inject it into the UI or the tests:

```python
class FileRemover:
    def remove(self, path: Path) -> None:
        raise NotImplementedError

class RealFileRemover(FileRemover):
    def remove(self, path: Path) -> None:
        path.unlink(missing_ok=True)

class FakeFileRemover(FileRemover):
    def __init__(self) -> None:
        self.removed: list[Path] = []

    def remove(self, path: Path) -> None:
        self.removed.append(path)
```

Tests use `FakeFileRemover`; production uses `RealFileRemover`. No monkeypatching of `shutil` required.

## Naming

- Modules: `snake_case.py`.
- Classes: `PascalCase`.
- Qt widgets: `MainWindow`, `AboutDialog`, `SettingsPage`.
- Signals: `something_changed`, `finished`, `failed`.
- Core services: `FileScanner`, `RegistryReader`, `ProgramUninstaller`.

## Anti-patterns

- Importing `PySide6` in `core/`.
- Putting business logic in a widget's `__init__`.
- Using `QSettings` for everything: it writes to the registry on Windows and is harder to inspect and test. Use JSON in `%APPDATA%` unless you need Qt's native integration.
- Hardcoding paths like `C:\Users\pablo\...`.
- Reading the version from three different files.
