# Cerebro de proyecto

App web que se despliega una vez por proyecto/cliente: el conocimiento del proyecto vive en carpetas de ficheros `.md` y cualquier miembro lo consulta en lenguaje natural, con respuestas que citan siempre la nota de origen.

- Plan del producto: [`docs/plan/plan-app-cerebro.md`](docs/plan/plan-app-cerebro.md)
- Decisiones: [`docs/decisions/`](docs/decisions/)
- Lecciones aprendidas: [`docs/lessons-learned.md`](docs/lessons-learned.md)
- Cambios por versión: [`CHANGELOG.md`](CHANGELOG.md)

## Puesta en marcha para desarrolladores

1. Clona el repo.
2. Instala [Claude Code](https://code.claude.com/docs) y abre el repo: `claude` desde la raíz. Leerá `CLAUDE.md`, las reglas de `.claude/rules/` y las skills de `.claude/skills/` automáticamente.
3. Para notas personales que no deben subirse, crea `CLAUDE.local.md` (está en `.gitignore`).

## Forma de trabajar

Issue → rama → commits convencionales → PR → revisión → squash merge → release automática. Detalle en [`.claude/rules/git.md`](.claude/rules/git.md) y [`.claude/rules/docs.md`](.claude/rules/docs.md).
