from __future__ import annotations

import argparse
import re
import shutil
import uuid
from pathlib import Path, PureWindowsPath

PLACEHOLDER = re.compile(r"@@([A-Z_]+)@@")
TEXT_SUFFIXES = {".py", ".toml", ".iss", ".ps1", ".yml", ".yaml", ".md", ".txt", ".json"}


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "myapp"


def replace_in_file(path: Path, values: dict[str, str]) -> None:
    text = path.read_text(encoding="utf-8")

    def repl(match: re.Match[str]) -> str:
        return values.get(match.group(1), match.group(0))

    new_text = PLACEHOLDER.sub(repl, text)
    if new_text != text:
        path.write_text(new_text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a PySide6 Windows desktop app from the templates."
    )
    parser.add_argument("target", help="Directory to create the app in")
    parser.add_argument("--name", default="MyApp", help="Display name")
    parser.add_argument("--version", default="0.1.0", help="Initial version")
    parser.add_argument("--publisher", default="Your Name", help="Publisher name")
    parser.add_argument("--url", default="https://example.com", help="Project URL")
    parser.add_argument("--exe", default=None, help="Executable name (default: <name>.exe)")
    args = parser.parse_args()
    exe_name = args.exe or f"{args.name}.exe"
    if PureWindowsPath(exe_name).name != exe_name or not exe_name.casefold().endswith(".exe"):
        parser.error("--exe must be a file name ending in .exe")

    target = Path(args.target).resolve()
    if target.exists() and not target.is_dir():
        parser.error(f"{target} exists and is not a directory")
    if target.exists() and any(target.iterdir()):
        parser.error(f"{target} is not empty")

    templates = Path(__file__).resolve().parent.parent / "templates"
    if not templates.is_dir():
        parser.error(f"templates directory not found: {templates}")

    shutil.copytree(templates, target, dirs_exist_ok=True)

    values = {
        "APP_NAME": args.name,
        "APP_SLUG": slugify(args.name),
        "APP_VERSION": args.version,
        "APP_PUBLISHER": args.publisher,
        "APP_URL": args.url,
        "APP_EXE": exe_name,
        "APP_ID": str(uuid.uuid4()).upper(),
    }

    for path in target.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name == ".gitignore":
            replace_in_file(path, values)

    print(f"Scaffolded {args.name} in {target}")
    print(f"Next: cd \"{target}\" and run py -3.13 -m pytest -q")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
