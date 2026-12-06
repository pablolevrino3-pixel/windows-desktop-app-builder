# Contributing

¡Gracias por querer mejorar esta skill! Aquí tienes cómo aportar.

## Reportar una trampa nueva

Si tu agente se topa con un problema al empaquetar, instalar o traducir una app PySide6 que no esté documentado, abre un issue con:

1. El comando que falló.
2. El error completo.
3. La solución que aplicaste.

Las trampas nuevas se añaden a `SKILL.md` (sección *Common traps*) y a la `references/` correspondiente.

## Añadir o mejorar una plantilla

1. Edita los archivos en `templates/`.
2. Añade o actualiza los tests en `templates/tests/`.
3. Scafftea una app demo con `scripts/scaffold.py` y verifica que `pytest` y `build.ps1` pasan.
4. Actualiza `references/` si el cambio afecta al flujo de empaquetado, instalador o release.

## Estilo de código

- Python: `ruff` con `line-length = 100`, objetivo `py311`.
- Inno Setup: comentarios explicando cada sección no trivial.
- Mantén `core/` libre de imports de PySide6.

## Licencia

MIT.
