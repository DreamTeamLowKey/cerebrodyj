---
name: cierre-sesion
description: Al terminar una sesión de trabajo, resume qué se hizo, qué se decidió y qué queda pendiente, para que el otro desarrollador pueda continuar. Usar cuando el usuario diga que termina, cierra o se va.
---

# Cierre de sesión

1. Revisa `git status`, `git log` de la sesión y la conversación.
2. Redacta un resumen breve en este formato:

   ```
   ## Sesión AAAA-MM-DD · <nombre>
   **Hecho:** …
   **Decidido:** … (¿necesita ADR? → proponerlo con /adr)
   **Problemas / aprendido:** … (¿lección? → proponerla con /leccion)
   **Pendiente / siguiente paso:** …
   **Rama / PR:** …
   ```
3. Propón dónde dejarlo: como comentario en el issue o PR activo (con `gh issue comment` / `gh pr comment` si está disponible y el usuario lo aprueba), o en la descripción del PR.
4. Recuerda hacer commit y push de lo pendiente si hay cambios sin subir.
