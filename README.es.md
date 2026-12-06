# Windows Desktop App Builder

> Un skill para Claude Code, Codex, Cursor y OpenCode que enseña a tu agente a construir, testear, empaquetar y publicar apps de escritorio para Windows con Python y PySide6.

[Read in English](README.md)

![License: MIT](https://img.shields.io/badge/License-MIT-00c2a8.svg)
![Windows 10 | 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4.svg)
![Agent Skills](https://img.shields.io/badge/Agent-Skills-8b5cf6.svg)
[![Smoke](https://github.com/pablolevrino3-pixel/windows-desktop-app-builder/actions/workflows/smoke.yml/badge.svg)](https://github.com/pablolevrino3-pixel/windows-desktop-app-builder/actions/workflows/smoke.yml)

![Banner: Windows Desktop App Builder, un skill para Claude Code, Codex, Cursor y OpenCode](assets/banner.svg)

Los agentes de código escriben una ventana en PySide6 en minutos. Luego se bloquean cuando toca producir un `.exe`, un instalador, traducciones y una release.

Este skill codifica la última milla: flags de Nuitka, trampas de Inno Setup, UAC y el error 740, traducciones de Qt, pruebas en una máquina limpia, hashes SHA-256 y una lista de comprobación para publicar.

![Demo breve del flujo de generación, pruebas, empaquetado y publicación](assets/demo.gif)

![Bulk Renamer, una app de ejemplo creada con las plantillas](assets/screenshot.png)

## Qué hace

- Genera una app PySide6 con `core/` y `ui/` separados.
- Escribe tests de pytest que corren sin pantalla.
- Empaqueta un `.exe` portable con Nuitka.
- Construye un instalador con Inno Setup y varios idiomas.
- Añade traducciones de Qt y un selector de idioma.
- Configura GitHub Actions y una lista de comprobación para la release.
- Avisa de SmartScreen, UAC/740, antivirus y pruebas en máquina limpia.

## Para quién es

Desarrolladores de Python que usan Claude Code, Codex, Cursor u OpenCode y necesitan publicar una app de Windows, no solo prototiparla. Ya sabes Python y Qt; este skill cubre la última milla: tests, empaquetado, instalador, traducciones y release.

## Requisitos

- Windows 10 u 11, 64 bits.
- Python 3.11 o superior.
- [Nuitka](https://nuitka.net/) e [Inno Setup 6](https://jrsoftware.org/isinfo.php) para los pasos de empaquetado.
- Claude Code, Codex, Cursor u OpenCode para leer el skill.
- No hace falta un certificado de firma para compilar, pero los instaladores sin firmar activan SmartScreen.

## Instalar

### Recomendado: usa la CLI de Agent Skills

```bash
npx skills add pablolevrino3-pixel/windows-desktop-app-builder --skill windows-desktop-app-builder
```

La CLI instala el skill para Claude Code, Codex, Cursor, OpenCode y otros agentes compatibles. Elige el agente y el alcance de instalación cuando te lo pida.

### Instalación manual

### Claude Code

```powershell
$dest = "$env:USERPROFILE\.claude\skills\windows-desktop-app-builder"
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
git clone https://github.com/pablolevrino3-pixel/windows-desktop-app-builder $dest
```

O copia la carpeta en `.claude/skills/` dentro de tu proyecto.

### OpenCode

```powershell
$dest = "$env:USERPROFILE\.config\opencode\skills\windows-desktop-app-builder"
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
git clone https://github.com/pablolevrino3-pixel/windows-desktop-app-builder $dest
```

O cópiala en `.opencode/skills/` dentro de tu proyecto. Consulta la documentación de tu versión para la carpeta exacta.

### Cursor y Codex

Copia `SKILL.md` en tu carpeta de reglas o skills, o referéncialo desde `AGENTS.md`. El contenido es Markdown plano y también funciona como archivo de reglas.

## Úsalo

Pídele a tu agente:

> Crea una app de escritorio para Windows que renombre archivos en lote. PySide6, tests, español e inglés, exe portable e instalador.

El agente lee el skill, genera el proyecto, escribe el core y los tests, compila el exe y crea el instalador.

### Sesión de ejemplo (resumida)

```text
> Crea una app de Windows que renombre archivos en lote...

● Leyendo skill: windows-desktop-app-builder
● Generando proyecto desde las plantillas...
● Escribiendo core/rename.py y tests/test_rename.py...
● pytest: 6 pasados
● Nuitka: dist/BulkRenamer.exe
● Inno Setup: dist_installer/BulkRenamer-Setup-0.1.0.exe
● SHA-256: ...
```

## Qué contiene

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

## Más información

- [SKILL.md](SKILL.md) — las instrucciones que lee tu agente.
- [references/project-structure.md](references/project-structure.md) — la separación de `core/` y `ui/`.
- [references/packaging-nuitka.md](references/packaging-nuitka.md) — flags de Nuitka y trampas del empaquetado.
- [references/installer-inno.md](references/installer-inno.md) — Inno Setup, UAC y el error 740.
- [references/i18n.md](references/i18n.md) — traducciones de Qt.
- [references/testing.md](references/testing.md) — pytest, modo offscreen y CI.
- [references/release.md](references/release.md) — hashes, lista de comprobación en máquina limpia y winget.
- [templates/](templates/) — la app, los tests, el instalador y el script de build.
- [scripts/scaffold.py](scripts/scaffold.py) — crea una app nueva desde las plantillas.

Documentación externa:

- [Documentación de skills de Claude Code](https://code.claude.com/docs/en/skills)
- [Documentación de skills de OpenCode](https://opencode.ai/docs/skills/)
- [Documentación de PySide6](https://doc.qt.io/qtforpython-6/)
- [Documentación de Nuitka](https://nuitka.net/user-documentation/)
- [Documentación de Inno Setup](https://jrsoftware.org/inno-setup/documentation/)

## Las trampas que codifica

| Trampa | Qué hace el skill |
|---|---|
| Ventana de consola negra | `--windows-console-mode=disable` |
| Qt falla en tiempo de ejecución | `--enable-plugin=pyside6` y la ruta de los plugins |
| Error 740 | `shellexec` en `[Run]` de Inno Setup; nunca `runascurrentuser` para una app de admin |
| Ajustes en el registro | JSON en `%APPDATA%` en vez de `QSettings` |
| Traducciones que faltan | Flujo con `pyside6-lupdate` / `pyside6-lrelease` |
| SmartScreen | Hashes SHA-256, un aviso honesto y opciones de firma |
| "Funciona en mi máquina" | Instalar, abrir y desinstalar en una máquina limpia |

## Nuitka vs PyInstaller

| | Nuitka | PyInstaller |
|---|---|---|
| Salida | C compilado, ejecutable nativo | Intérprete de Python empaquetado |
| Arranque | Rápido | Más lento con `--onefile` |
| Antivirus | Menos falsos positivos | Más falsos positivos |
| Tiempo de build | Más lento | Más rápido |
| PySide6 | Plugin oficial | Hooks e imports ocultos |

Usa Nuitka para una app de Windows distribuible. Usa PyInstaller solo si una dependencia no funciona con Nuitka o si el usuario lo pide.

## FAQ

### ¿Qué es un skill?

Una carpeta con un archivo `SKILL.md` y, opcionalmente, referencias, plantillas y scripts. Un agente de código lo lee cuando la tarea encaja, así sigue un flujo conocido en vez de improvisar. No es un plugin, una librería ni un ejecutable.

### ¿Funciona con Claude Code, Codex, Cursor y OpenCode?

Sí. Las instrucciones son Markdown plano. Claude Code y OpenCode cargan `SKILL.md` desde su carpeta de skills. Cursor y Codex pueden leerlo como archivo de reglas o desde `AGENTS.md`. Ver [Instalar](#instalar).

### ¿Por qué Nuitka en lugar de PyInstaller?

Nuitka compila Python a C, arranca más rápido y genera menos falsos positivos de antivirus. PyInstaller compila más rápido pero empaqueta el intérprete. Ver [Nuitka vs PyInstaller](#nuitka-vs-pyinstaller).

### ¿Cómo creo un instalador para una app PySide6?

Compila una carpeta standalone con Nuitka y envuélvela con Inno Setup. La plantilla incluye un `installer.iss` que funciona, con idiomas, accesos directos y el flag `shellexec` que evita el error 740. Ver [references/installer-inno.md](references/installer-inno.md).

### ¿Cómo añado traducciones a una app PySide6?

Marca las cadenas con `self.tr()`, ejecuta `pyside6-lupdate`, traduce los archivos `.ts`, compílalos con `pyside6-lrelease` y carga el `.qm` antes de crear las ventanas. Ver [references/i18n.md](references/i18n.md).

### ¿Funciona en macOS o Linux?

No. El skill apunta a Windows 10 y 11. Los flags de Nuitka para Windows, Inno Setup, UAC y SmartScreen son específicos de Windows. El código de Python y Qt es portable; el flujo de empaquetado no.

### ¿Es gratis?

Sí. Licencia MIT. Úsalo, haz fork y publica lo que quieras.

## Principios de diseño

1. **Core separado de la UI.** Los tests corren sin pantalla.
2. **Una sola fuente de verdad para la versión.** `core/version.py` alimenta la app, el instalador y el script de release.
3. **Las acciones destructivas piden confirmación.** Y dejan una línea en el log.
4. **Divulgación progresiva.** `SKILL.md` es corto; los detalles viven en `references/` y se leen solo cuando hacen falta.
5. **Sin magia.** Cada comando está escrito y una persona puede ejecutarlo.

## Contribuir

Las issues y los PRs son bienvenidos. Si tu agente se topa con una trampa que no está cubierta, abre una issue con el comando, el error y la solución.

## Licencia

MIT. Ver [LICENSE](LICENSE).

Si te ahorró tiempo, dale una estrella al repo. Ayuda a que otros desarrolladores lo encuentren.

## English

[Read the README in English](README.md).
