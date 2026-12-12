# Código y tests

## Python (apps/api, apps/worker)
- Python 3.12+, gestor de dependencias `uv`.
- Formato y lint: `ruff format` + `ruff check`. Tipos: `mypy --strict` en código nuevo.
- FastAPI con routers por dominio (`vault`, `ask`, `auth`, `admin`, `curacion`).
- Configuración solo vía variables de entorno + `config/config.yaml`; nada de valores de cliente en el código.
- Tests con `pytest`. Cada endpoint tiene al menos un test feliz y uno de permisos.

## Frontend (apps/web)
- Colores, tipografías y logos **solo** mediante variables CSS generadas desde `branding.yaml`. Prohibido color fijo en componentes.
- Textos visibles al usuario centralizados (preparados para traducción).

## General
- Nombres de código en inglés; documentación y textos de UI en español.
- Funciones pequeñas, sin lógica de negocio en los routers.
- Nunca usar datos reales de clientes en tests ni fixtures: solo el vault ficticio de `templates/vault/`.
