from __future__ import annotations

from core.settings import load_settings, save_settings, settings_path
from core.version import APP_VERSION


def test_version_is_semver() -> None:
    parts = APP_VERSION.split(".")
    assert len(parts) == 3
    assert all(part.isdigit() for part in parts)


def test_settings_roundtrip(tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("APPDATA", str(tmp_path))
    save_settings({"language": "es"})
    assert load_settings() == {"language": "es"}
    assert settings_path().exists()


def test_settings_ignores_corrupt_file(tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("APPDATA", str(tmp_path))
    path = settings_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("{not json", encoding="utf-8")
    assert load_settings() == {}
