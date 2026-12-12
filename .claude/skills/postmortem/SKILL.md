---
name: postmortem
description: Redacta un postmortem sin culpables en docs/postmortems/ tras un error relevante (algo se rompió, se perdió mucho tiempo o hubo riesgo de fuga de datos), y añade la lección correspondiente.
---

# Crear un postmortem

1. Reúne del usuario (o de la conversación, el historial de git y los issues/PRs): qué pasó, cuándo se detectó, impacto, cómo se arregló.
2. Crea `docs/postmortems/AAAA-MM-DD-titulo-en-kebab.md` a partir de `docs/postmortems/_plantilla.md`.
3. Redacta **sin culpables**: describe sistemas y procesos, no personas.
4. Cada acción correctora debe ser concreta y verificable; propone crear un issue por cada una.
5. Añade 1–3 líneas al principio de `docs/lessons-learned.md` (usa el formato de la skill `leccion`) enlazando al postmortem.
6. Sugiere el commit: `docs(postmortem): <título>`.
