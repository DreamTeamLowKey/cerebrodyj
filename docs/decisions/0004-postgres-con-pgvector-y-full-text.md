---
status: propuesto
date: 2026-12-12
decision-makers: [dev-a, dev-b]
---

# Postgres 16 con pgvector y full-text como índice y base de datos de la app

## Contexto y problema

La app necesita guardar usuarios, log de preguntas, borradores y trabajos de indexado, y, en el modo RAG (plan §5, modo B), un índice de trozos con búsqueda vectorial y búsqueda por palabras. Hay que elegir dónde. Además, `rag.md` (regla 2) pide decidir cómo se combinan los filtros de permisos con la búsqueda vectorial, porque pgvector aplica los filtros después del índice HNSW y con filtros restrictivos puede devolver menos resultados de los pedidos.

## Factores de decisión

- Una sola pieza que operar por instancia (dos personas, N clientes).
- Búsqueda híbrida: vectores + palabras en español.
- Filtro de permisos en la consulta, antes de que el LLM vea nada (CLAUDE.md principio 3), sin perder resultados.
- El índice es derivado y reconstruible ([ADR 0003](0003-vault-en-git-como-fuente-de-verdad.md)).
- Volumen pequeño: un proyecto son cientos o pocos miles de notas.

## Opciones consideradas

- A: Postgres 16 + pgvector + full-text de Postgres.
- B: Postgres para datos de la app + base vectorial aparte (Qdrant, Chroma).
- C: Postgres + motor de búsqueda aparte (OpenSearch/Elasticsearch) para palabras y vectores.

## Decisión

Elegimos **A: Postgres 16 con pgvector y el full-text nativo de Postgres**, porque cubre datos de la app, vectores y palabras en una sola pieza, y para el volumen de un proyecto va sobrada (plan §3).

Reglas concretas:

1. **Una base de datos por instancia** ([ADR 0006](0006-una-instancia-por-cliente.md)).
2. **Todo lo que hay en Postgres sobre contenido es derivado** del vault y se reconstruye con `POST /admin/reindex`.
3. **Full-text con configuración `spanish`** (o la que marque `idioma_por_defecto` en `config.yaml`) para stemming y stopwords.
4. **Cada trozo guarda su `permission_space`** (nombres según [ADR 0002](0002-idioma-de-los-nombres.md)), calculado a partir de `acl.yaml` al indexar, y toda consulta de recuperación filtra por los espacios que puede leer el usuario.
5. **pgvector ≥ 0.8** en la imagen, para poder usar *iterative scans*.

Queda abierto hasta la Fase 2 (épica `rag`), porque el modo «todo en el prompt» de la Fase 1 no usa embeddings:

- **Particionado por espacio de permisos o iterative scans.** Recomendación: empezar con un único índice HNSW + `hnsw.iterative_scan` activado + filtro por `permission_space`, que es lo más simple, y medirlo con el test de fugas y con `eval/`. Si con carpetas muy restringidas se pierden resultados, pasar a índices parciales por espacio de permisos. Se cierra con un ADR propio antes de implementar el modo RAG.
- **Modelo de embeddings** (multilingüe, fijo por instancia, `rag.md` regla 7) y su dimensión.

### Consecuencias

- Positiva: una sola pieza que desplegar, copiar (`pg_dump`) y vigilar.
- Positiva: los permisos y la búsqueda vectorial se resuelven en la misma consulta SQL, que es lo que pide `rag.md`.
- Positiva: la Fase 1 puede arrancar solo con las tablas de la app; pgvector no es necesario para la demo.
- Negativa: el filtrado posterior de HNSW obliga a vigilar el recall con filtros restrictivos (de ahí la regla 5 y el ADR pendiente).
- Negativa: el full-text de Postgres es menos potente que un motor dedicado (sin BM25 nativo); para el volumen de un proyecto se acepta, y el reranker compensa.

## Pros y contras de las opciones

### A: Postgres + pgvector + full-text
- Pro: una pieza; transacciones y permisos en el mismo sitio.
- Pro: SQL estándar, conocido por los dos.
- Contra: el filtro tras HNSW requiere cuidado (iterative scans o particionado).

### B: Postgres + base vectorial aparte
- Pro: filtrado previo nativo en algunas (p. ej. Qdrant).
- Contra: dos piezas más que operar por cliente y dos sitios donde aplicar permisos; más riesgo de fuga.

### C: Postgres + OpenSearch/Elasticsearch
- Pro: búsqueda por palabras de mejor calidad.
- Contra: pesado de desplegar y operar en cada instancia; desproporcionado para el volumen.

## Más información

- Plan §3 (stack), §5 (modo B y «cuidado técnico»), §9 (modelo de datos).
- `.claude/rules/rag.md`, reglas 1, 2 y 7.
- pgvector, iterative index scans (0.8.0+): https://github.com/pgvector/pgvector#iterative-index-scans
