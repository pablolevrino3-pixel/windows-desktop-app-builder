# Testing a desktop app

## What to test

| Layer | What | How |
|---|---|---|
| Core | Parsing, file operations, registry reads, validation | Plain pytest, temp dirs, fakes |
| Integration | Real filesystem in a temp dir, JSON settings, subprocess calls | pytest with `tmp_path` |
| UI smoke | The window constructs, the main action works | `QApplication` + `QT_QPA_PLATFORM=offscreen` |
| Packaging | The exe runs on a clean VM | Manual checklist |

Do not try to test the whole UI with pixel assertions. Test the core thoroughly and keep one or two smoke tests for the UI.

## Headless mode

Set the Qt platform to `offscreen` before importing PySide6:

```python
import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
```

Or set it in CI:

```yaml
env:
  QT_QPA_PLATFORM: offscreen
```

Without it, tests fail on a machine without a display (or open windows during the run).

## Fixtures

```python
import pytest

@pytest.fixture
def appdata(tmp_path, monkeypatch):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    return tmp_path
```

Use `tmp_path` for files. Never write to the real `%APPDATA%` or `C:\Program Files` in a test.

## Fakes over mocks

Prefer a small fake class over `unittest.mock` when the dependency is yours:

```python
class FakeRegistry:
    def __init__(self, values: dict[str, str]) -> None:
        self.values = values

    def read(self, key: str) -> str | None:
        return self.values.get(key)
```

Mocks are fine for third-party APIs and subprocess calls. Fakes are easier to read and reuse.

## UI smoke test

```python
import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow


def test_main_window_constructs() -> None:
    app = QApplication.instance() or QApplication([])
    window = MainWindow()
    assert window.windowTitle()
    window.close()
```

Keep a reference to `app` for the duration of the test. If it is garbage-collected, Qt may crash.

For interaction tests, install `pytest-qt` and use the `qtbot` fixture:

```python
def test_button_closes_window(qtbot):
    window = MainWindow()
    qtbot.addWidget(window)
    window.show()
    qtbot.mouseClick(window.close_button, Qt.MouseButton.LeftButton)
    assert not window.isVisible()
```

## Test the destructive paths

If the app deletes files, stops services or writes to the registry:

- Test the "preview" function separately from the "apply" function.
- Test that the apply function refuses paths outside the allowed roots.
- Test that a failed operation does not leave a half-deleted state.
- Test that the confirmation dialog is required.

```python
def test_remover_refuses_outside_root(tmp_path):
    remover = FileRemover(allowed_root=tmp_path / "allowed")
    with pytest.raises(ValueError):
        remover.remove(tmp_path / "outside.txt")
```

## CI

The repository smoke workflow scaffolds a demo app with a custom executable name, installs its project metadata, runs its tests offscreen, builds the portable executable and installer, then verifies their SHA-256 hashes. Generated apps use `templates/.github/workflows/tests.yml` to run their own tests on `windows-latest`.

Add a matrix only if you support multiple Python versions. For a desktop app, one Windows version is enough for the first release.

## Coverage

```powershell
py -3.13 -m pytest --cov=core --cov-report=term-missing
```

Aim for high coverage in `core/`, not in `ui/`. UI coverage is expensive and brittle.

## What not to test

- Qt's own widgets.
- The exact pixel position of a button.
- The exact wording of a system dialog.
- The installer (use the clean-VM checklist instead).
- Network calls to real servers (use a fake or a local server).
