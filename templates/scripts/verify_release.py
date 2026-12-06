from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.version import APP_EXE, APP_NAME, APP_VERSION  # noqa: E402


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def main() -> int:
    parser = argparse.ArgumentParser(description="Check release files and print their SHA-256.")
    parser.add_argument("--dist", default="dist", help="Folder with the portable exe")
    parser.add_argument("--installer", default="dist_installer", help="Folder with the installer")
    parser.add_argument("--exe", default=APP_EXE, help="Portable executable filename")
    parser.add_argument("--name", default=APP_NAME, help="Display name used in installer filename")
    parser.add_argument("--version", default=APP_VERSION, help="Release version")
    args = parser.parse_args()

    portable = Path(args.dist) / args.exe
    installer = Path(args.installer) / f"{args.name}-Setup-{args.version}.exe"
    missing = [str(path) for path in (portable, installer) if not path.exists()]
    if missing:
        print("Missing files:")
        for path in missing:
            print(f"  {path}")
        return 1

    print("### SHA-256")
    print()
    print("```text")
    print(f"{portable.name:<40} {sha256(portable)}")
    print(f"{installer.name:<40} {sha256(installer)}")
    print("```")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
