from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".py", ".toml", ".iss", ".ps1", ".yml", ".yaml", ".md", ".txt", ".json"}


def scaffold(target: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "scaffold.py"), str(target), *arguments],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_custom_executable_and_version_are_wired_through_build(tmp_path: Path) -> None:
    app = tmp_path / "demo"
    result = scaffold(
        app,
        "--name",
        "Demo App",
        "--exe",
        "DemoRunner.exe",
        "--version",
        "2.4.1",
        "--publisher",
        "CI",
        "--url",
        "https://example.com",
    )

    assert result.returncode == 0, result.stderr
    version = (app / "core" / "version.py").read_text(encoding="utf-8")
    assert 'APP_EXE = "DemoRunner.exe"' in version
    assert 'APP_VERSION = "2.4.1"' in version

    pyproject = (app / "pyproject.toml").read_text(encoding="utf-8")
    assert 'dynamic = ["version"]' in pyproject
    assert 'version = {attr = "core.version.APP_VERSION"}' in pyproject
    assert 'version = "2.4.1"' not in pyproject

    build = (app / "build.ps1").read_text(encoding="utf-8")
    assert "from core.version import APP_EXE; print(APP_EXE)" in build
    assert "from core.version import APP_VERSION; print(APP_VERSION)" in build
    assert "--output-filename=$ExecutableName" in build
    assert '"/DAppVersion=$AppVersion" "/DAppExeName=$ExecutableName"' in build

    installer = (app / "installer" / "installer.iss").read_text(encoding="utf-8")
    assert "#ifndef AppVersion" in installer
    assert "#ifndef AppExeName" in installer
    assert r'Source: "..\dist\{#AppExeName}"' in installer

    readme = (app / "README.md").read_text(encoding="utf-8")
    assert "DemoRunner.exe" in readme

    assert (app / "scripts" / "verify_release.py").is_file()
    for path in app.rglob("*"):
        if path.is_file() and (path.suffix.lower() in TEXT_SUFFIXES or path.name == ".gitignore"):
            assert not re.search(r"@@[A-Z_]+@@", path.read_text(encoding="utf-8")), path

    dist = app / "dist"
    installer_dist = app / "dist_installer"
    dist.mkdir()
    installer_dist.mkdir()
    (dist / "DemoRunner.exe").write_bytes(b"portable")
    (installer_dist / "Demo App-Setup-2.4.1.exe").write_bytes(b"installer")
    verified = subprocess.run(
        [
            sys.executable,
            str(app / "scripts" / "verify_release.py"),
            "--dist",
            str(dist),
            "--installer",
            str(installer_dist),
        ],
        cwd=app,
        capture_output=True,
        text=True,
        check=False,
    )
    assert verified.returncode == 0, verified.stdout + verified.stderr
    assert "DemoRunner.exe" in verified.stdout
    assert "Demo App-Setup-2.4.1.exe" in verified.stdout
    assert "SHA-256" in verified.stdout


def test_scaffold_rejects_executable_paths(tmp_path: Path) -> None:
    result = scaffold(tmp_path / "bad", "--exe", "../outside.exe")
    assert result.returncode == 2
    assert "--exe must be a file name ending in .exe" in result.stderr
