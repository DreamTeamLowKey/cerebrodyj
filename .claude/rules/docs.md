# Documentación y registro

Objetivo: que cualquier decisión, cambio, error o mejora quede escrito en el repo. Lo que se decide en un chat (de Claude, WhatsApp o una llamada) **no existe hasta que está en el repo**.

| Qué ocurre | Dónde queda | Formato |
|---|---|---|
| Decisión de arquitectura o convención | `docs/decisions/NNNN-titulo-en-kebab.md` | MADR (ver `0000-plantilla.md`). Numeración correlativa. Nunca se borra un ADR: se marca `superseded by NNNN` |
| Cambio de código | Commit + PR | Conventional Commits (ver `git.md`) |
| Versión | `CHANGELOG.md` + tag | Lo genera release-please; no editar a mano salvo correcciones |
| Error relevante (rompe algo, pérdida de tiempo > 2 h, fuga de datos) | `docs/postmortems/AAAA-MM-DD-titulo.md` | Plantilla `docs/postmortems/_plantilla.md`, sin culpables |
| Lección | `docs/lessons-learned.md` | 1–3 líneas, la más reciente arriba, con enlace a PR/postmortem |
| Reunión (planificación, retro) | `docs/meetings/AAAA-MM-DD.md` | Plantilla `docs/meetings/_plantilla.md`; las tareas se convierten en issues |
| Diario de sesión con Claude | Comentario en el issue o PR correspondiente | Generado con `/cierre-sesion` |

Reglas:
- Al cerrar un bug, añade una lección aunque sea de una línea.
- Si un PR cambia una convención, actualiza también `CLAUDE.md` o la regla correspondiente en el mismo PR.
- Fechas siempre en formato `AAAA-MM-DD`.
- Documentación en español.
