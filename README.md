# Windows Desktop App Builder

> A skill for Claude Code, Codex, Cursor and OpenCode that teaches your agent to build, test, package and ship Windows desktop apps with Python and PySide6.

[Leer en español](README.es.md)

![License: MIT](https://img.shields.io/badge/License-MIT-00c2a8.svg)
![Windows 10 | 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4.svg)
![Agent Skills](https://img.shields.io/badge/Agent-Skills-8b5cf6.svg)
[![Smoke](https://github.com/pablolevrino3-pixel/windows-desktop-app-builder/actions/workflows/smoke.yml/badge.svg)](https://github.com/pablolevrino3-pixel/windows-desktop-app-builder/actions/workflows/smoke.yml)

![Banner: Windows Desktop App Builder, a skill for Claude Code, Codex, Cursor and OpenCode](assets/banner.svg)

Coding agents can write a PySide6 window in minutes. Then they freeze when it is time to produce a `.exe`, an installer, translations and a release.

This skill encodes the last mile: Nuitka flags, Inno Setup traps, UAC and error 740, Qt translations, clean-VM testing, SHA-256 hashes and a release checklist.

![Short demo of scaffolding, testing, packaging, and release guidance](assets/demo.gif)

![Bulk Renamer, an example desktop app built from the templates](assets/screenshot.png)

## What it does

- Scaffolds a PySide6 app with `core/` and `ui/` separated.
- Writes pytest tests that run without a display.
- Packages a portable `.exe` with Nuitka.
- Builds an Inno Setup installer with multiple languages.
- Adds Qt translations and a language selector.
- Sets up GitHub Actions and a release checklist.
- Warns about SmartScreen, UAC/740, antivirus and clean-VM testing.

## Who it's for

Python developers using Claude Code, Codex, Cursor or OpenCode who need to ship a Windows app, not just prototype one. You already know Python and Qt; this skill covers the last mile: tests, packaging, installer, translations and release.

## Requirements

- Windows 10 or 11, 64-bit.
- Python 3.11 or newer.
- [Nuitka](https://nuitka.net/) and [Inno Setup 6](https://jrsoftware.org/isinfo.php) for the packaging steps.
- Claude Code, Codex, Cursor or OpenCode to read the skill.
- No code-signing certificate is required to build, but unsigned installers trigger SmartScreen.

## Install

### Recommended: use the Agent Skills CLI

```bash
npx skills add pablolevrino3-pixel/windows-desktop-app-builder --skill windows-desktop-app-builder
```

The CLI installs the skill for Claude Code, Codex, Cursor, OpenCode, and other supported agents. Choose the agent and install scope when prompted.

### Manual installation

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

## Learn more

- [SKILL.md](SKILL.md) — the instructions your agent reads.
- [references/project-structure.md](references/project-structure.md) — the `core/` and `ui/` split.
- [references/packaging-nuitka.md](references/packaging-nuitka.md) — Nuitka flags and packaging traps.
- [references/installer-inno.md](references/installer-inno.md) — Inno Setup, UAC and error 740.
- [references/i18n.md](references/i18n.md) — Qt translations.
- [references/testing.md](references/testing.md) — pytest, offscreen mode and CI.
- [references/release.md](references/release.md) — hashes, clean-VM checklist and winget.
- [templates/](templates/) — the app, tests, installer and build script.
- [scripts/scaffold.py](scripts/scaffold.py) — create a new app from the templates.

External documentation:

- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [OpenCode skills documentation](https://opencode.ai/docs/skills/)
- [PySide6 documentation](https://doc.qt.io/qtforpython-6/)
- [Nuitka user documentation](https://nuitka.net/user-documentation/)
- [Inno Setup documentation](https://jrsoftware.org/inno-setup/documentation/)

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

## Nuitka vs PyInstaller

| | Nuitka | PyInstaller |
|---|---|---|
| Output | Compiled C, native executable | Bundled Python interpreter |
| Startup | Fast | Slower with `--onefile` |
| Antivirus | Fewer false positives | More false positives |
| Build time | Slower | Faster |
| PySide6 | Official plugin | Hooks and hidden imports |

Use Nuitka for a distributable Windows app. Use PyInstaller only if a dependency does not work with Nuitka or the user asks for it.

## FAQ

### What is a skill?

A folder with a `SKILL.md` file and optional references, templates and scripts. A coding agent reads it when the task matches, so it follows a known workflow instead of improvising. It is not a plugin, a library or an executable.

### Does it work with Claude Code, Codex, Cursor and OpenCode?

Yes. The instructions are plain Markdown. Claude Code and OpenCode load `SKILL.md` from their skills folders. Cursor and Codex can read it as a rules file or from `AGENTS.md`. See [Install](#install).

### Why Nuitka instead of PyInstaller?

Nuitka compiles Python to C, starts faster and triggers fewer antivirus false positives. PyInstaller builds faster but bundles the interpreter. See [Nuitka vs PyInstaller](#nuitka-vs-pyinstaller).

### How do I create a Windows installer for a PySide6 app?

Build a standalone folder with Nuitka, then wrap it with Inno Setup. The template includes a working `installer.iss` with languages, shortcuts and the `shellexec` flag that avoids error 740. See [references/installer-inno.md](references/installer-inno.md).

### How do I add translations to a PySide6 app?

Mark strings with `self.tr()`, run `pyside6-lupdate`, translate the `.ts` files, compile them with `pyside6-lrelease`, and load the `.qm` file before creating windows. See [references/i18n.md](references/i18n.md).

### Does it work on macOS or Linux?

No. The skill targets Windows 10 and 11. Nuitka's Windows flags, Inno Setup, UAC and SmartScreen are Windows-specific. The Python and Qt code is portable; the packaging workflow is not.

### Is it free?

Yes. MIT license. Use it, fork it, ship it.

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

If this saved you time, star the repo. It helps other developers find it.

## Español

[Leer el README en español](README.es.md).

Un skill para Claude Code, Codex, Cursor y OpenCode que enseña al agente a construir, testear, empaquetar y publicar apps de escritorio para Windows con Python y PySide6.

Incluye la última milla que los agentes suelen ignorar: Nuitka, Inno Setup, el error 740, las traducciones de Qt, las pruebas en una máquina limpia y los hashes SHA-256.

Para instalarlo, copia la carpeta en el directorio de skills de tu agente. Para usarlo, pídele una app de Windows con interfaz, tests e instalador. El agente leerá el skill y seguirá la receta.
