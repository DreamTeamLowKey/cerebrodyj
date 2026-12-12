---
status: aceptado
date: 2026-12-12
decision-makers: [dev-a, dev-b]
---

# Framework de frontend: SvelteKit

## Contexto y problema

El plan (§3) deja el frontend entre **Next.js** y **SvelteKit**, con el criterio «el que ya conozcáis». Hay que decidirlo antes de la página mínima con barra de búsqueda de la demo interna (plan §15, días 8–10) y del editor de la Fase 1. El frontend es una capa fina: toda la lógica, los permisos y el LLM están en la API FastAPI.

## Factores de decisión

- **Experiencia previa del equipo**: con dos personas, la productividad pesa más que el framework (plan §3). Es el factor principal.
- La API ya es FastAPI: no necesitamos rutas de servidor ni acceso a datos en el frontend.
- Respuestas en streaming por SSE desde la API (plan §3, §8).
- Editor CodeMirror 6 con modo Markdown y vista previa.
- Tema por cliente con variables CSS generadas desde `branding.yaml`; prohibido color fijo (`codigo.md`).
- Textos de UI centralizados y preparados para traducción.
- Una imagen Docker sencilla dentro del Compose de cada instancia (ADR 0006).
- Calidad del código que genera Claude Code con cada uno.

## Opciones consideradas

- A: Next.js (React).
- B: SvelteKit (Svelte).

## Decisión

Elegimos **B: SvelteKit**, con `adapter-node` (o `adapter-static` si basta con una SPA servida por Caddy), porque:

- El frontend es fino y no aprovecha lo que hace fuerte a Next.js (React Server Components, rutas de servidor, caché de datos), que además añade complejidad. Toda la lógica está en FastAPI.
- Menos código y menos conceptos para las pantallas del MVP (plan §8), con estilos locales y variables CSS de `branding.yaml` de forma natural.
- Imagen más ligera y despliegue en Docker sin depender de convenciones pensadas para Vercel.

Reglas concretas:

1. **Svelte 5** (runes), la versión actual. Usar TypeScript o JavaScript con JSDoc queda para el PR que cree `apps/web`.
2. **Sin lógica de negocio ni acceso a datos en el frontend**: todo pasa por la API. Las rutas de servidor de SvelteKit no se usan salvo para servir la app.
3. **CodeMirror 6** se integra directamente (es JS puro), envuelto en un único componente.
4. Tema y textos según `codigo.md`: solo variables CSS desde `branding.yaml` y textos centralizados.

### Consecuencias

- Positiva: desbloquea la página mínima de la demo y la épica `editor`.
- Positiva: menos código que mantener entre dos personas.
- Negativa: ecosistema más pequeño que React; algunos componentes habrá que hacerlos a mano.
- Negativa: Claude Code tiene algo menos de soltura con la sintaxis reciente de Svelte 5; conviene revisarlo en PR y apuntar lecciones si da problemas.
- Negativa: cambiar de framework más adelante supone reescribir la web.

## Pros y contras de las opciones

### A: Next.js
- Pro: el ecosistema más grande; casi toda librería de UI tiene versión React.
- Pro: mucha documentación y ejemplos; Claude Code lo genera con soltura.
- Pro: más fácil encontrar perfiles con experiencia.
- Contra: App Router y Server Components añaden conceptos (cliente/servidor, caché) que aquí no necesitamos, porque la lógica está en FastAPI.
- Contra: el despliegue fuera de Vercel funciona (`output: "standalone"`), pero algunas funciones están pensadas para su plataforma.
- Contra: más código repetitivo para estado y efectos.

### B: SvelteKit
- Pro: menos código y menos conceptos; componentes con estilos locales y variables CSS de forma natural.
- Pro: bundles pequeños y buen rendimiento sin esfuerzo.
- Pro: adaptadores claros para Node o estático, cómodos en Docker.
- Contra: ecosistema más pequeño; algunos componentes habrá que hacerlos o envolver librerías JS sin wrapper (CodeMirror 6 es JS puro y se integra sin problema).
- Contra: menos ejemplos y algo menos de soltura de Claude Code que con React, sobre todo con la sintaxis reciente (runes de Svelte 5).
- Contra: menos perfiles disponibles si el equipo crece.

## Más información

- Plan §3 (stack), §7 (variables CSS desde `branding.yaml`), §8 (pantallas del MVP), §15 (días 8–10).
- `.claude/rules/codigo.md`, «Frontend (apps/web)».
- Decidido por Guan en el hilo del proyecto el 2026-12-12; pendiente de la revisión del otro desarrollador en el PR.
