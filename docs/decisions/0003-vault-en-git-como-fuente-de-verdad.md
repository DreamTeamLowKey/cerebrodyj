---
status: propuesto
date: 2026-12-12
decision-makers: [dev-a, dev-b]
---

# El vault de `.md` en Git es la única fuente de verdad

## Contexto y problema

El cerebro guarda el conocimiento de cada proyecto como carpetas y notas `.md` con cabecera YAML (plan §4). Necesitamos decidir dónde vive ese contenido de verdad: en ficheros versionados o en la base de datos de la app. De esto dependen el historial, la auditoría, las copias de seguridad, la portabilidad para el cliente y cómo se reconstruye el índice de búsqueda. También hay que dejar claro qué fichero manda en los permisos, porque la cabecera tiene un campo `roles:` y además existe `vault/.cerebro/acl.yaml` (plan §6).

## Factores de decisión

- El cliente debe poder llevarse su conocimiento y abrirlo en Obsidian o VS Code sin la app (principio 4 del plan).
- Historial y auditoría («quién cambió qué y cuándo») sin construir un sistema propio.
- Copias de seguridad y recuperación triviales.
- Si se pierde Postgres, todo debe poder reconstruirse (plan §11).
- Una sola fuente de permisos, comprobable con tests (`seguridad.md`, `rag.md` regla 1).

## Opciones consideradas

- A: Ficheros `.md` en un repo Git por instancia; Postgres solo como índice derivado.
- B: Contenido en Postgres (tablas de notas y versiones), con exportación a `.md` bajo demanda.
- C: Ficheros `.md` en disco sin Git, con historial propio en Postgres.

## Decisión

Elegimos **A: el vault es un repo Git de ficheros `.md` y es la única fuente de verdad**. Postgres guarda solo datos derivados (trozos, embeddings, full-text, metadatos de notas) que se reconstruyen con `POST /admin/reindex` (nombres según [ADR 0002](0002-idioma-de-los-nombres.md)).

Reglas concretas:

1. **Cada guardado es un commit** con el usuario de la app como autor. Borrar una nota en el MVP la mueve a `99-Archivo/` (plan §10); nunca se borra del historial.
2. **Nada se escribe solo en Postgres** si forma parte del conocimiento. Lo que sí vive solo en Postgres son datos de la app que no son contenido: usuarios y sesiones, log de preguntas, valoraciones, borradores pendientes de aprobar y trabajos de indexado.
3. **El índice se actualiza por hash de contenido**: el worker compara el hash de cada fichero y reindexa solo lo que cambió.
4. **Permisos: solo `vault/.cerebro/acl.yaml`.** Es la única fuente de permisos y va versionado en el propio vault.
5. **`roles:` del front-matter es relevancia, nunca permiso.** Sirve para priorizar o filtrar resultados según el rol de quien pregunta («quién debería usar esto», plan §4). Que un usuario no aparezca en `roles:` no le impide leer la nota, y que aparezca no le da acceso a una carpeta que `acl.yaml` le prohíbe. Ningún código de autorización lee `roles:`.
6. **Las rutas del vault no se traducen** y las citas usan la ruta real (ADR 0002, regla 4).

Queda abierto, para decidir en el esqueleto de la API (issue de `vault`):

- **pygit2 o CLI de git.** Recomendación: empezar con la CLI de git invocada desde un módulo único (`vault/git.py` o similar), porque no necesita compilar libgit2 en la imagen Docker y cubre commit, log y diff. Si el rendimiento o el manejo de errores lo piden, se cambia a pygit2 sin tocar el resto, gracias a ese módulo.
- **Regla de resolución entre roles y grupos en `acl.yaml`** (p. ej. `leer: [L3, editor, admin]` mezcla un grupo con roles). Se documenta y se prueba en la épica `auth`.

### Consecuencias

- Positiva: historial, autoría y auditoría gratis con `git log`; recuperar una versión anterior es un `git revert`.
- Positiva: copia de seguridad = empujar el vault a un remoto privado del cliente + `pg_dump`; perder Postgres no pierde conocimiento.
- Positiva: el cliente nunca queda atrapado: su vault se abre en Obsidian.
- Positiva: una sola fuente de permisos, fácil de probar.
- Negativa: la app tiene que gestionar conflictos si alguien edita el vault fuera de ella (p. ej. un `git push` desde Obsidian). En el MVP la app es la única que escribe; la edición externa se trata en una fase posterior.
- Negativa: la edición simultánea de la misma nota no está resuelta (plan §2 la deja para v2).
- Negativa: adjuntos pesados en Git requieren Git LFS (v2).

## Pros y contras de las opciones

### A: `.md` en Git + Postgres como índice
- Pro: cumple los principios del plan tal cual (CLAUDE.md principio 1).
- Pro: el índice se puede tirar y reconstruir en cualquier momento.
- Contra: dos sitios que mantener sincronizados (vault e índice); se resuelve con el worker y el hash por fichero.

### B: Contenido en Postgres
- Pro: consultas y transacciones más sencillas; sin sincronización.
- Contra: el cliente depende de la app para leer su conocimiento; rompe el principio 4.
- Contra: historial y auditoría hay que construirlos a mano.

### C: `.md` en disco sin Git
- Pro: más simple que Git.
- Contra: sin historial fiable ni autoría; las copias de seguridad dependen de herramientas externas.

## Más información

- Plan §1 (principios), §3 (arquitectura), §4 (vault y cabecera), §6 (`acl.yaml`), §11 (copias de seguridad).
- `CLAUDE.md`, principio 1. `.claude/rules/seguridad.md` (rutas normalizadas contra la raíz del vault).
- [ADR 0002](0002-idioma-de-los-nombres.md): claves del front-matter y de `acl.yaml` en español, mapeadas en un único módulo.
