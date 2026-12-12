---
name: leccion
description: Añade una lección aprendida a docs/lessons-learned.md. Usar al cerrar un bug, tras una mejora que conviene recordar o cuando algo costó más de lo esperado.
---

# Añadir una lección

1. Resume la lección en 1–3 líneas: qué pasó y qué haremos distinto. Debe ser accionable.
2. Inserta la entrada **al principio** de la sección «Lecciones» de `docs/lessons-learned.md` con este formato:

   `- **AAAA-MM-DD · ámbito** — Lección. (PR #N / issue #N / postmortem)`

   Ámbitos: `api`, `worker`, `web`, `vault`, `rag`, `auth`, `eval`, `deploy`, `proceso`.
3. Si la lección implica una regla permanente, propone añadirla también en el `.claude/rules/` correspondiente.
4. Sugiere el commit: `docs(lessons): <resumen corto>`.
