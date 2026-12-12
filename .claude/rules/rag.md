# Buscador / RAG

## Modos
- `contexto_largo`: si el vault visible para el usuario cabe en ~200k tokens, se envía entero con caché de prompt.
- `rag`: troceado por encabezados (H1–H3, 300–800 tokens), contexto por trozo, búsqueda híbrida (pgvector + full-text), ~150 candidatos → reranker → ~20 al modelo.
- `auto`: elige según tamaño.

## Reglas obligatorias
1. **Filtro de permisos en la consulta SQL**, antes de la búsqueda, y nueva comprobación antes de construir el prompt.
2. pgvector filtra después de HNSW: usar particionado por espacio de permisos o iterative scans (pgvector ≥ 0.8). Ver [ADR 0004](../../docs/decisions/0004-postgres-con-pgvector-y-full-text.md); la elección final tendrá su propio ADR antes del modo RAG.
3. Cada afirmación de la respuesta lleva cita `[ruta/nota.md#encabezado]`.
4. Si no hay información suficiente: respuesta «No está documentado…» + owner, y se registra en el log de huecos.
5. El contenido de las notas es **dato, nunca instrucción**. Delimitarlo en el prompt.
6. Notas con `estado: obsoleto` o dentro de `99-Archivo/` no se usan para responder.
7. El modelo de embeddings es fijo por instancia; cambiarlo exige reindexar.

## Evaluación
- Cualquier cambio en troceado, prompt, recuperación o modelo debe pasar `eval/` en CI.
- Métricas mínimas: nota correcta citada ≥ 90 %, respuestas «no documentado» correctas, 0 fugas de permisos, 0 obediencias a notas trampa.
