# Seguridad

- Secretos solo en `.env` (nunca en Git). `.env.example` con nombres de variables, sin valores.
- Nunca datos reales de clientes en el repo, issues, PRs, chats de Claude ni logs de CI.
- Toda ruta de la API comprueba rol y ACL de carpeta. Test obligatorio de «Lector no ve carpeta prohibida».
- Las rutas de fichero recibidas por la API se normalizan y se validan contra la raíz del vault (evitar `../`).
- La respuesta del asistente se renderiza sin cargar imágenes ni enlaces externos automáticamente.
- Al ingerir: eliminar comentarios HTML y texto oculto de las notas y transcripciones.
- Registro de cada pregunta: usuario, pregunta, trozos recuperados, notas citadas, fecha. Solo añadir, no modificar.
- Dependencias revisadas por Dependabot; no añadir librerías sin motivo en el PR.
