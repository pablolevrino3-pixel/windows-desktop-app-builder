from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path


def find_tool(exe: str) -> str | None:
    return shutil.which(exe)


def run(cmd: list[str]) -> None:
    print(" ".join(cmd))
    result = subprocess.run(cmd, check=False)
    if result.returncode != 0:
        sys.exit(result.returncode)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    lupdate = find_tool("pyside6-lupdate")
    lrelease = find_tool("pyside6-lrelease")
    if not lupdate or not lrelease:
        print("pyside6-lupdate / pyside6-lrelease not found. Install PySide6 first.")
        return 1

    sources = [str(root / "app.py"), str(root / "ui")]
    ts_dir = root / "i18n"
    ts_dir.mkdir(parents=True, exist_ok=True)

    ts_files = [p for p in ts_dir.glob("*.ts") if p.is_file()]
    if not ts_files:
        print("No .ts files found in i18n/. Create them first (e.g. i18n/app_es.ts).")
        return 1

    for ts in ts_files:
        run([lupdate, *sources, "-ts", str(ts)])
        qm = ts.with_suffix(".qm")
        run([lrelease, str(ts), "-qm", str(qm)])

    print("Translations updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
