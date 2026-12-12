---
status: propuesto
date: 2026-12-12
decision-makers: [dev-a, dev-b]
---

# Una instancia por cliente, sin datos compartidos

## Contexto y problema

El cerebro guarda información interna y a menudo confidencial de cada proyecto. Hay que decidir si varios clientes comparten una misma instalación (multi-tenant) o si cada uno tiene la suya. La decisión afecta a la seguridad, al despliegue, a las actualizaciones y a cómo se personaliza cada cliente.

## Factores de decisión

- Mezclar información de dos clientes es el peor fallo posible del producto (plan §14).
- Cada cliente puede exigir su proveedor de LLM, su nube o su red.
- Una sola base de código: lo distinto va en configuración, nunca en código ni ramas (CLAUDE.md principio 5).
- Somos dos personas: desplegar y actualizar N instancias tiene que ser sencillo.

## Opciones consideradas

- A: Una instancia completa por cliente (Docker Compose con web, api, worker, postgres, redis y caddy).
- B: Una instalación multi-tenant con aislamiento por `tenant_id` en la base de datos.
- C: Instalación compartida con una base de datos por cliente.

## Decisión

Elegimos **A: una instancia por cliente**, con su propio vault, su Postgres, su Redis y su configuración (plan §11).

Reglas concretas:

1. **Nada se comparte entre clientes**: ni base de datos, ni índice, ni vault, ni Redis, ni claves de LLM.
2. **Una instancia es una carpeta** con `docker-compose.yml`, `.env`, `config/branding.yaml`, `config/config.yaml`, `assets/` y `vault/` (plan §11).
3. **El `docker-compose.yml` es el mismo para todos**; solo cambia la etiqueta de la imagen (`cerebro:X.Y.Z`).
4. **Lo distinto por cliente va en `branding.yaml`, `config.yaml` y `.env`**; nunca en código ni en ramas.
5. **El código no modela clientes**: no hay `tenant_id` ni lógica «si el cliente es X».
6. **Las migraciones se aplican solas al arrancar**, para que actualizar sea cambiar la etiqueta y `docker compose up -d`.

### Consecuencias

- Positiva: el aislamiento entre clientes es físico; un fallo de permisos no puede exponer datos de otro cliente.
- Positiva: cada cliente puede alojarlo en su nube y con su proveedor de LLM.
- Positiva: el código es más simple, sin multi-tenancy.
- Negativa: actualizar N instancias es N despliegues; habrá que automatizarlo (plan §13, Fase 5).
- Negativa: más coste de infraestructura por cliente que una instalación compartida.
- Negativa: la analítica entre clientes no existe por diseño; cualquier métrica global tendría que agregarse fuera y sin contenido.

## Pros y contras de las opciones

### A: Una instancia por cliente
- Pro: aislamiento total y sencillo de explicar al cliente.
- Pro: encaja con «los ficheros son del cliente» (plan §1).
- Contra: operación multiplicada por el número de clientes.

### B: Multi-tenant con `tenant_id`
- Pro: un solo despliegue que actualizar.
- Contra: un fallo en un filtro mezcla clientes; cada consulta tiene un riesgo más.
- Contra: complica que cada cliente use su propio proveedor de LLM y no permite alojarlo en su nube.

### C: Instalación compartida, base de datos por cliente
- Pro: aislamiento de datos mejor que B.
- Contra: la API, el worker y Redis siguen compartidos; la complejidad de enrutar por cliente sigue en el código.

## Más información

- Plan §1 (principio 3), §3 (empaquetado), §11 (despliegue por cliente), §14.
- `CLAUDE.md`, principios 4 y 5.
- [ADR 0005](0005-capa-llm-con-litellm.md): proveedor de LLM por configuración.
