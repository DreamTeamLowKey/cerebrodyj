---
status: propuesto
date: 2026-12-12
decision-makers: [dev-a, dev-b]
---

# Idioma de los nombres: inglés en el código, español en lo que edita el cliente

## Contexto y problema

`CLAUDE.md` y `.claude/rules/codigo.md` dicen que los nombres de código van en inglés, pero el plan (§4, §6, §7, §9, §10) define en español las tablas (`usuarios`, `notas`, `trozos`), los campos (`revisar_antes_de`, `hash_contenido`), las rutas de la API (`/vault/arbol`, `/curacion/huecos`, `/borradores/{id}/aprobar`) y las claves de los YAML (`titulo`, `leer`, `colores.primario`). Hay que decidirlo antes de escribir el esqueleto de la API y las migraciones, porque cambiar nombres de tablas, rutas o claves después rompe instancias ya desplegadas y vaults de clientes.

## Factores de decisión

- Coherencia con la regla ya escrita: código en inglés.
- Los ficheros que edita el cliente (notas, `acl.yaml`, `branding.yaml`, `config.yaml`) los escriben Editores y Admins hispanohablantes, a menudo en Obsidian o VS Code, sin ayuda de la app.
- El vault es «del cliente» y debe leerse sin la app: las claves tienen que ser comprensibles para él.
- Librerías, ORMs, OpenAPI y Claude Code funcionan mejor con identificadores en inglés y sin tildes.
- Una sola base de código para todos los clientes, quizá alguno no hispanohablante en el futuro.

## Opciones consideradas

- A: Todo en inglés (código, BD, API y también claves de front-matter y YAML de cliente).
- B: Todo en español (código, BD, API y YAML), como en el plan.
- C: Mixto con frontera clara: inglés en todo lo interno (código, BD, API, variables de entorno); español en todo lo que edita el cliente (claves y valores de front-matter, `acl.yaml`, `branding.yaml`, `config.yaml`, carpetas del vault, textos de UI), con el mapeo en un único módulo.

## Decisión

Elegimos **C: inglés dentro, español en la frontera con el cliente**, porque respeta la regla de `codigo.md` sin obligar a los Editores a escribir `review_before:` en sus notas, y concentra la traducción en un solo sitio que se puede ampliar a otros idiomas.

Reglas concretas:

1. **En inglés:** módulos, clases, funciones y variables; tablas y columnas de Postgres; rutas, parámetros y campos JSON de la API; nombres de colas y trabajos; variables de entorno (prefijo `CEREBRO_`); logs; commits y ramas.
2. **En español:** claves y valores del front-matter; claves de `acl.yaml`, `branding.yaml` y `config.yaml`; nombres de carpetas del vault por defecto; textos de UI (centralizados); documentación del repo.
3. **Mapeo en un único sitio:** modelos Pydantic con alias (`review_before: date = Field(alias="revisar_antes_de")`) y enums con nombre inglés y valor español (`NoteType.PROCEDURE = "procedimiento"`, `NoteStatus.OBSOLETE = "obsoleto"`). Ningún otro módulo lee claves en español directamente.
4. **Las rutas del vault no se traducen:** son contenido. Las citas usan la ruta real (`02-Roles/L2-Tecnico.md#herramientas`).
5. **Identificadores sin tildes ni ñ** en ambos idiomas (`revisar_antes_de`, `formacion`), para evitar problemas de codificación y de comparación.

Nombres resultantes (sustituyen a los del plan §9 y §10):

| Plan (es) | Código / BD / API (en) |
|---|---|
| `usuarios`, `notas`, `trozos` | `users`, `notes`, `chunks` |
| `preguntas`, `borradores`, `trabajos_indexado` | `questions`, `drafts`, `index_jobs` |
| `revisar_antes_de`, `hash_contenido`, `espacio_permiso` | `review_before`, `content_hash`, `permission_space` |
| `GET /vault/arbol`, `GET /vault/nota`, `GET /vault/historial` | `GET /vault/tree`, `GET /vault/note`, `GET /vault/history` |
| `POST /ask/{id}/valoracion` | `POST /ask/{id}/feedback` |
| `GET /curacion/huecos` | `GET /curation/gaps` |
| `POST /transcripciones`, `POST /borradores/{id}/aprobar` | `POST /transcripts`, `POST /drafts/{id}/approve` |
| `GET /admin/analitica`, `POST /admin/reindexar` | `GET /admin/analytics`, `POST /admin/reindex` |

### Consecuencias

- Positiva: el código sigue la convención ya escrita y es idiomático para librerías, OpenAPI y Claude Code.
- Positiva: Editores y Admins trabajan en su idioma; un vault se entiende abierto en Obsidian sin la app.
- Positiva: añadir otro idioma de cliente más adelante es añadir alias en el módulo de mapeo, no tocar la lógica.
- Negativa: hay una capa de traducción que mantener; si alguien lee una clave en español fuera del módulo, se rompe la frontera. Se mitiga con un test que busque claves del front-matter fuera de ese módulo y revisión en PR.
- Negativa: hay que actualizar §9 y §10 del plan con los nombres en inglés.

## Pros y contras de las opciones

### A: Todo en inglés
- Pro: una sola convención, cero traducción.
- Contra: los Editores escriben claves en inglés en sus notas; peor experiencia y más errores en la cabecera, que es lo que hace funcionar el buscador.
- Contra: contradice el plan en todo lo visible para el cliente.

### B: Todo en español
- Pro: coincide literalmente con el plan.
- Contra: contradice `CLAUDE.md` y `codigo.md`.
- Contra: mezcla inevitable con identificadores de librerías en inglés (`get_session`, `BaseModel`) y problemas con tildes y ñ.
- Contra: un cliente futuro no hispanohablante tendría que leer la API en español.

### C: Mixto con frontera clara
- Pro: cada público trabaja en su idioma.
- Pro: la traducción está en un solo módulo y es comprobable con tests.
- Contra: dos idiomas en el repo; exige disciplina (la regla 3).

## Más información

- `CLAUDE.md` («Cómo trabajar conmigo»), `.claude/rules/codigo.md` («General»).
- Plan: §4 (front-matter), §6 (`acl.yaml`), §7 (`branding.yaml`, `config.yaml`), §9 (modelo de datos), §10 (API).
- Al aceptarlo: actualizar `codigo.md` con las reglas 1–5 y anotar en el plan §9 y §10 que los nombres finales están en este ADR.
