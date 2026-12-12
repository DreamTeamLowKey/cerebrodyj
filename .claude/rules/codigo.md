# Código y tests

## Python (apps/api, apps/worker)
- Python 3.12+, gestor de dependencias `uv`.
- Formato y lint: `ruff format` + `ruff check`. Tipos: `mypy --strict` en código nuevo.
- FastAPI con routers por dominio (`vault`, `ask`, `auth`, `admin`, `curation`).
- Configuración solo vía variables de entorno + `config/config.yaml`; nada de valores de cliente en el código.
- Tests con `pytest`. Cada endpoint tiene al menos un test feliz y uno de permisos.

## Frontend (apps/web)
- Colores, tipografías y logos **solo** mediante variables CSS generadas desde `branding.yaml`. Prohibido color fijo en componentes.
- Textos visibles al usuario centralizados (preparados para traducción).

## General
- Idioma de los nombres (ADR 0002): inglés dentro, español en la frontera con el cliente.
  - **Inglés:** módulos, clases, funciones, variables; tablas y columnas de Postgres; rutas, parámetros y campos JSON de la API; colas y trabajos; variables de entorno (prefijo `CEREBRO_`); logs; commits y ramas.
  - **Español:** claves y valores del front-matter; claves de `acl.yaml`, `branding.yaml` y `config.yaml`; carpetas del vault por defecto; textos de UI; documentación del repo.
  - **Mapeo en un único módulo** (alias de Pydantic y enums con nombre inglés y valor español). Ningún otro módulo lee claves en español directamente.
  - Las rutas del vault no se traducen: son contenido y las citas usan la ruta real.
  - Identificadores sin tildes ni ñ en ambos idiomas.
- Funciones pequeñas, sin lógica de negocio en los routers.
- Nunca usar datos reales de clientes en tests ni fixtures: solo el vault ficticio de `templates/vault/`.
