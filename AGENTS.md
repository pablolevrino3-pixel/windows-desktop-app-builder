# Windows Desktop App Builder

Este repositorio es una **skill para agentes de código** (Claude Code, OpenCode, Cursor, Codex) que enseña a construir, probar, empaquetar y publicar aplicaciones de escritorio Windows con Python y PySide6.

## ¿Qué hay dentro

- `SKILL.md` — instrucciones que lee el agente cuando la tarea coincide.
- `references/` — documentación detallada por tema (empaquetado, instalador, traducciones, tests, release).
- `templates/` — plantilla de app lista para scafftear con `scripts/scaffold.py`.
- `scripts/` — `scaffold.py` (crea una app desde las plantillas) y `verify_release.py` (hashes SHA-256).

## Cómo usarlo

Instala la skill en tu agente y pídele:

> Build a Windows desktop app that renames files in bulk. PySide6, tests, Spanish and English, portable exe and installer.

El agente lee `SKILL.md`, scafftea desde `templates/`, escribe core y tests, construye el `.exe` y el instalador.

## Enlaces

- [SKILL.md](./SKILL.md)
- [README](./README.md)
