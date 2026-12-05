# Windows Desktop App Builder

> A skill for Claude Code, Codex, Cursor and OpenCode that teaches your agent to build, test, package and ship Windows desktop apps with Python.

![License: MIT](https://img.shields.io/badge/License-MIT-00c2a8.svg)
![Windows 10 | 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4.svg)
![Agent Skills](https://img.shields.io/badge/Agent-Skills-8b5cf6.svg)
[![Smoke](https://github.com/pablolevrino3-pixel/windows-desktop-app-builder/actions/workflows/smoke.yml/badge.svg)](https://github.com/pablolevrino3-pixel/windows-desktop-app-builder/actions/workflows/smoke.yml)

![Windows Desktop App Builder](assets/banner.svg)

Coding agents can write a PySide6 window in minutes. Then they freeze when it is time to produce a `.exe`, an installer, translations and a release.

This skill encodes the last mile: Nuitka flags, Inno Setup traps, UAC and error 740, Qt translations, clean-VM testing, SHA-256 hashes and a release checklist.

## What it does

- Scaffolds a PySide6 app with `core/` and `ui/` separated.
- Writes pytest tests that run without a display.
- Packages a portable `.exe` with Nuitka.
- Builds an Inno Setup installer with multiple languages.
- Adds Qt translations and a language selector.
- Sets up GitHub Actions and a release checklist.
- Warns about SmartScreen, UAC/740, antivirus and clean-VM testing.

## Install

### Claude Code

```powershell
$dest = "$env:USERPROFILE\.claude\skills\windows-desktop-app-builder"
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
git clone https://github.com/pablolevrino3-pixel/windows-desktop-app-builder $dest
```

Or copy the folder into `.claude/skills/` in your project.

### OpenCode

```powershell
$dest = "$env:USERPROFILE\.config\opencode\skills\windows-desktop-app-builder"
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
git clone https://github.com/pablolevrino3-pixel/windows-desktop-app-builder $dest
```

Or copy it into `.opencode/skills/` in your project. Check your version's docs for the exact folder.

### Cursor and Codex

Copy `SKILL.md` into your rules/skills folder, or reference it from `AGENTS.md`. The content is plain Markdown and works as a rules file too.

## Use it

Ask your agent:

> Build a Windows desktop app that renames files in bulk. PySide6, tests, Spanish and English, portable exe and installer.

The agent reads the skill, scaffolds the project, writes the core and tests, builds the exe and the installer.

### Example session (abridged)

```text
> Build a Windows app that renames files in bulk...

● Reading skill: windows-desktop-app-builder
● Scaffolding from templates...
● Writing core/rename.py and tests/test_rename.py...
● pytest: 6 passed
● Nuitka: dist/BulkRenamer.exe
● Inno Setup: dist_installer/BulkRenamer-Setup-0.1.0.exe
● SHA-256: ...
```

## What's inside

```text
windows-desktop-app-builder/
├── SKILL.md
├── references/
│   ├── project-structure.md
│   ├── packaging-nuitka.md
│   ├── installer-inno.md
│   ├── i18n.md
│   ├── testing.md
│   └── release.md
├── templates/
│   ├── app.py
│   ├── core/
│   ├── ui/
│   ├── tests/
│   ├── installer/
│   ├── build.ps1
│   └── .github/workflows/tests.yml
└── scripts/
    ├── scaffold.py
    └── verify_release.py
```

## The traps it encodes

| Trap | What the skill does |
|---|---|
| Black console window | `--windows-console-mode=disable` |
| Qt fails at runtime | `--enable-plugin=pyside6` and the plugin path |
| Error 740 | `shellexec` in Inno Setup's `[Run]`; never `runascurrentuser` for an admin app |
| Settings in the registry | JSON in `%APPDATA%` instead of `QSettings` |
| Missing translations | `pyside6-lupdate` / `pyside6-lrelease` workflow |
| SmartScreen | SHA-256 hashes, an honest warning and signing options |
| "Works on my machine" | Clean-VM install, launch, uninstall test |

## Design principles

1. **Core separate from UI.** Tests run without a display.
2. **One source of truth for the version.** `core/version.py` feeds the app, the installer and the release script.
3. **Destructive actions ask first.** And leave a log line.
4. **Progressive disclosure.** `SKILL.md` is short; the details live in `references/` and are read only when needed.
5. **No magic.** Every command is written down and can be run by a human.

## Contributing

Issues and PRs are welcome. If your agent hits a trap that is not covered, open an issue with the command, the error and the fix.

## License

MIT. See [LICENSE](LICENSE).

## Español

Un skill para Claude Code, Codex, Cursor y OpenCode que enseña al agente a construir, testear, empaquetar y publicar apps de escritorio para Windows con Python y PySide6.

Incluye la última milla que los agentes suelen ignorar: Nuitka, Inno Setup, el error 740, las traducciones de Qt, las pruebas en una máquina limpia y los hashes SHA-256.

Para instalarlo, copia la carpeta en el directorio de skills de tu agente. Para usarlo, pídele una app de Windows con interfaz, tests e instalador. El agente leerá el skill y seguirá la receta.
