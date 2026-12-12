---
name: adr
description: Crea un nuevo Architecture Decision Record (ADR) en docs/decisions/ con formato MADR. Usar cuando se toma o cambia una decisión de arquitectura, tecnología o convención del proyecto.
---

# Crear un ADR

1. Lista `docs/decisions/` y toma el siguiente número libre (4 dígitos, p. ej. `0006`).
2. Si el usuario no ha dado el título, pídelo. Nombre de fichero: `NNNN-titulo-en-kebab-case.md`.
3. Copia la estructura de `docs/decisions/0000-plantilla.md` y rellénala con lo hablado:
   - Contexto y problema en 2–5 frases.
   - Al menos 2 opciones consideradas, con pros y contras reales.
   - Decisión y justificación.
   - Consecuencias positivas y negativas.
   - `status: propuesto` y `date:` de hoy (AAAA-MM-DD). `decision-makers:` los dos desarrolladores.
4. Si sustituye a un ADR anterior, edita el antiguo: `status: sustituido por NNNN` y añade el enlace. Nunca lo borres.
5. Si la decisión cambia una convención, propone el cambio correspondiente en `CLAUDE.md` o `.claude/rules/`.
6. Muestra el ADR al usuario y sugiere el commit: `docs(adr): add NNNN <título>`.
