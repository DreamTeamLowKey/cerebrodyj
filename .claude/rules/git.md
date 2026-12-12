# Git, commits y pull requests

## Ramas
- `main` siempre desplegable y protegida: solo entra por PR con 1 aprobación y CI en verde.
- Ramas cortas: `tipo/numero-issue-descripcion`, p. ej. `feat/12-ask-endpoint`, `fix/31-acl-leak`.
- Rebase sobre `main` antes de pedir revisión. Squash merge.

## Commits — Conventional Commits 1.0.0
`tipo(ámbito): descripción en imperativo`

Tipos: `feat` (sube MINOR), `fix` (sube PATCH), `docs`, `refactor`, `test`, `chore`, `ci`, `perf`. Un cambio incompatible lleva `!` (`feat(api)!: ...`) o `BREAKING CHANGE:` en el cuerpo (sube MAJOR).

Ámbitos: `api`, `worker`, `web`, `vault`, `rag`, `auth`, `eval`, `deploy`, `docs`.

Ejemplos:
- `feat(ask): stream answers with citations`
- `fix(auth): apply folder ACL before vector search`
- `docs(adr): add 0006 reranker choice`

## Pull requests
- Un PR = un issue. Enlaza con `Closes #N`.
- Rellena la plantilla: qué, por qué, cómo probarlo, checklist.
- El otro desarrollador revisa siempre. `@claude` puede hacer una primera revisión, nunca sustituye a la humana.

## Definition of Done
- [ ] Revisado y aprobado por el otro
- [ ] CI en verde (lint, tests, eval si toca RAG)
- [ ] Tests añadidos o actualizados
- [ ] ADR / docs / CLAUDE.md actualizados si aplica
- [ ] Lección añadida si se cerró un bug
- [ ] Sin secretos ni datos reales de clientes
