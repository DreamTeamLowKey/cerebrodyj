---
status: propuesto
date: 2026-12-12
decision-makers: [dev-a, dev-b]
---

# Capa LLM intercambiable con LiteLLM, proveedor elegido por configuración

## Contexto y problema

Cada cliente puede exigir un proveedor de LLM distinto (Azure OpenAI, Mistral, Claude vía Bedrock, un modelo local…) por contrato, residencia de datos o coste. Si el código llama directamente al SDK de un proveedor, cambiarlo por cliente obliga a tocar código o a mantener ramas, lo que prohíbe el principio 5 de `CLAUDE.md`. Hay que decidir cómo habla la app con el LLM y con el modelo de embeddings.

## Factores de decisión

- Proveedor por configuración (`config.yaml`), sin tocar código (plan §7).
- Necesitamos chat con streaming, caché de prompt (modo «todo en el prompt», plan §5) y embeddings.
- Una sola base de código para todos los clientes.
- Pocas piezas extra que operar por instancia.
- Licencia compatible con un producto propio.

## Opciones consideradas

- A: LiteLLM como librería Python dentro de la API y el worker.
- B: LiteLLM como proxy (servicio aparte en el Compose) y cliente OpenAI en la app.
- C: Cliente OpenAI a secas, apuntando a endpoints compatibles con la API de OpenAI.
- D: SDK de cada proveedor detrás de una interfaz propia.

## Decisión

Elegimos **A: LiteLLM como librería, envuelto en un único módulo de la app** (p. ej. `llm/client.py`), porque da una interfaz única con formato OpenAI para muchos proveedores sin añadir un servicio más a cada instancia.

Reglas concretas:

1. **Ningún módulo importa LiteLLM ni el SDK de un proveedor** fuera de ese módulo. El resto de la app usa funciones propias (`complete`, `stream`, `embed`).
2. **El proveedor y los modelos salen de `config.yaml`** (`llm.proveedor`, `llm.modelo_chat`, `llm.modelo_embeddings`, claves según [ADR 0002](0002-idioma-de-los-nombres.md)); las credenciales, de variables de entorno `CEREBRO_*` en `.env`.
3. **El modelo de embeddings es fijo por instancia**: cambiarlo exige reindexar (`rag.md` regla 7). La app debe detectar el cambio y negarse a mezclar embeddings.
4. **La caché de prompt se activa cuando el proveedor la soporte**; si no, el modo «todo en el prompt» funciona igual, solo más caro.
5. **Tests sin red**: el módulo se sustituye por un doble en los tests; `eval/` usa el proveedor configurado.

Queda abierto:

- **Proveedor y modelos para desarrollo y para `eval/` en CI.** Hay que elegirlos con su coste; se decide al montar `/ask` en modo contexto largo.
- Pasar a la opción B (proxy) si en algún cliente hace falta control centralizado de claves, límites o costes.

### Consecuencias

- Positiva: cambiar de proveedor en un cliente es editar `config.yaml` y `.env`.
- Positiva: una sola dependencia que vigilar y un solo sitio donde aplicar límites (`limites.preguntas_por_usuario_dia`) y registro.
- Negativa: dependemos de que LiteLLM soporte bien cada proveedor y funciones como la caché de prompt; hay que fijar versión y revisar con Dependabot.
- Negativa: las diferencias finas entre modelos (longitud de contexto, formato de citas) no desaparecen; `eval/` debe pasar con cada proveedor que se use.

## Pros y contras de las opciones

### A: LiteLLM como librería
- Pro: sin servicio extra; un `pip`/`uv` más.
- Pro: formato OpenAI común para chat, streaming y embeddings.
- Contra: la configuración de proveedores vive dentro de la app.

### B: LiteLLM como proxy
- Pro: claves, límites y costes centralizados fuera de la app.
- Contra: un contenedor más por instancia que operar y asegurar.

### C: Cliente OpenAI a secas
- Pro: lo más simple.
- Contra: solo funciona con proveedores que expongan una API compatible; Bedrock u otros necesitarían adaptadores.

### D: SDK por proveedor con interfaz propia
- Pro: control total de cada proveedor.
- Contra: mantenemos nosotros N integraciones; con dos personas no compensa.

## Más información

- Plan §3 (capa LLM), §5 (caché de prompt), §7 (`config.yaml`).
- `CLAUDE.md`, principio 5. `.claude/rules/seguridad.md` (secretos solo en `.env`).
- LiteLLM: https://github.com/BerriAI/litellm
