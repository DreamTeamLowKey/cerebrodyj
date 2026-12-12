---
status: aceptado
date: 2026-12-12
decision-makers: [dev-a, dev-b]
---

# Registrar las decisiones de arquitectura con ADRs

## Contexto y problema

Somos dos personas trabajando en remoto, cada una con sus propias sesiones de Claude, cuyos chats no se comparten. Necesitamos que cualquier decisión técnica quede escrita, con su motivo, para poder revisarla y no repetir errores.

## Opciones consideradas

- ADRs en formato MADR dentro del repo (`docs/decisions/`)
- Wiki de GitHub
- Notas en el Project de Claude

## Decisión

Elegimos **ADRs en formato MADR dentro del repo**, porque viven junto al código, se revisan por PR, quedan versionados y Claude Code los puede leer.

### Consecuencias

- Positiva: historial completo de decisiones y de cambios de criterio.
- Positiva: Claude tiene el mismo contexto en el ordenador de los dos.
- Negativa: requiere disciplina; lo facilitamos con la skill `/adr`.

## Más información

- Formato MADR: https://adr.github.io/madr
- `.claude/rules/docs.md`
