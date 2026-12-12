# CLAUDE.md — Cerebro de proyecto

Este fichero es el contexto común para Claude en el equipo. Lo leen los dos desarrolladores y Claude Code al empezar cada sesión. Mantenlo por debajo de 200 líneas; el detalle va en `.claude/rules/`.

## Qué estamos construyendo

Una app web que se despliega **una vez por proyecto/cliente**. Guarda el conocimiento del proyecto como carpetas y ficheros `.md` (estilo Obsidian) y tiene una barra de búsqueda que responde en lenguaje natural **solo con ese contenido, citando siempre la nota de origen**. El contenido lo añaden a mano los Editores (OL/L3); los Lectores consultan.

Plan completo: @docs/plan/plan-app-cerebro.md

## Principios que no se negocian

1. Los `.md` en Git son la **única fuente de verdad**. Postgres es un índice reconstruible.
2. **Sin cita no hay respuesta.** Si no hay información: «No está documentado» + owner sugerido.
3. **Permisos aplicados en la consulta**, antes de que el LLM vea nada. Siempre con tests.
4. **Una instancia por cliente.** Nada de datos compartidos entre clientes.
5. Lo distinto por cliente va en **configuración** (`branding.yaml`, `config.yaml`), nunca en código ni en ramas.
6. El asistente es de **solo lectura** en el MVP: no crea tickets, no envía nada, no edita notas.

## Stack

- Backend: FastAPI (Python 3.12+), worker Arq/RQ sobre Redis
- Datos: Postgres 16 + pgvector + full-text
- Git del vault: pygit2 / CLI git
- Frontend: SvelteKit (Svelte 5 + TypeScript, ADR 0007) · Editor: CodeMirror 6
- LLM: capa compatible con API de OpenAI (LiteLLM), proveedor por configuración
- Empaquetado: Docker Compose

## Estructura del repo

- `apps/api`, `apps/worker`, `apps/web` — código
- `templates/vault/` — vault por defecto y plantillas de notas
- `eval/` — preguntas de prueba y notas trampa
- `deploy/` — docker-compose y despliegue
- `docs/decisions/` — ADRs · `docs/postmortems/` · `docs/meetings/` · `docs/lessons-learned.md`

## Reglas detalladas

- Documentación y registro: @.claude/rules/docs.md
- Git, commits y PRs: @.claude/rules/git.md
- Código y tests: @.claude/rules/codigo.md
- Buscador / RAG: @.claude/rules/rag.md
- Seguridad: @.claude/rules/seguridad.md

## Lecciones aprendidas (leer antes de proponer cambios)

@docs/lessons-learned.md

## Cómo trabajar conmigo (Claude)

- Responde en **español**. Código, nombres de variables y commits en inglés salvo que se indique otra cosa.
- Antes de un cambio grande, propón un plan corto y espera confirmación.
- Si una decisión cambia la arquitectura o una convención, **propón un ADR** (skill `/adr`).
- Si arreglamos un bug relevante, **propón una lección** (skill `/leccion`) y, si fue grave, un postmortem (`/postmortem`).
- Al terminar una sesión de trabajo, usa `/cierre-sesion` para dejar el estado por escrito.
- No inventes decisiones: si algo no está en este repo, pregunta.

## Estado actual

Fase 0 · Cimientos. Ver `docs/plan/plan-app-cerebro.md` §13 y §15.
