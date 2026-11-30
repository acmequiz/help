# Ajustes generales

**Configuración del proyecto › General** es la primera pestaña de la **Configuración del proyecto**. Contiene los ajustes propios del proyecto: su nombre, sus fechas, de dónde salen sus preguntas de cita, y los cuatro de abajo. Los administradores del proyecto, los administradores de la organización y ACME pueden cambiarlos. Las demás personas del proyecto no ven esta pestaña.

Cambie lo que necesite y elija **Guardar**. No se puede cambiar nada cuando el proyecto está archivado.

El nombre, **Disponible desde**, **Archivar el** y **Lista de citas** se explican en [Crear un proyecto](create-a-project.md). La hora del correo de la mañana está en [Publicaciones](releases.md).

## Estado {#status}

**Estado** dice en qué punto de su temporada está el proyecto. Les dice a los editores, y a todos los demás, si el proyecto está abierto para escribir.

- **En preparación**: el proyecto se está preparando. Los editores pueden leer el texto, pero todavía no pueden escribir preguntas.
- **En edición**: los editores escriben y aprueban preguntas.
- **Publicado**: el proyecto ya tuvo su primera publicación.
- **Archivado**: el proyecto es de solo lectura.

Casi ninguno de estos se elige aquí:

1. Un proyecto pasa de **En preparación** a **En edición** con **Empezar a editar** en su pestaña **Preparar** (vea [Crear un proyecto](create-a-project.md)), no desde este cuadro.
2. Un proyecto pasa a **Publicado** cuando usted publica una versión (vea [Publicaciones](releases.md)).
3. El único cambio que hace aquí es archivar un proyecto antes de tiempo: abra **Estado**, elija **Archivado** y elija **Guardar**.

Archivar no se puede deshacer: un proyecto archivado no puede volver a ningún otro estado. El proyecto también se archiva solo en su fecha **Archivar el**; vea [Fin de temporada](end-of-season.md).

## Aprobaciones necesarias {#sign-offs}

**Aprobaciones necesarias** es cuántas otras personas deben revisar un cambio antes de que cuente. Una pregunta nueva, un cambio a una o una solicitud para quitar una espera hasta que esa cantidad de personas haya elegido **Aprobar**. Nadie puede aprobar su propia edición.

- El número va de 0 a 10. Un proyecto nuevo empieza en 1.
- 0 significa que una edición guardada se aprueba de inmediato. Úselo cuando una sola persona trabaja en el proyecto, ya que nadie más podría aprobar, y vale también para las ediciones del propio administrador del proyecto.
- Un número mayor es más estricto: con 2, dos personas distintas deben estar de acuerdo con cada cambio.
- Las ediciones que ya esperan se cuentan con el número nuevo la próxima vez que alguien las apruebe.
- Un conjunto de más de 10 preguntas cambiadas a la vez por la IA necesita la aprobación de otro editor, diga lo que diga este número.

Cómo aprueba la gente está en [Revisar y aprobar](../editors/review-and-sign-off.md).

## Palabras en una pregunta de completar {#finish-prompt-words}

Una pregunta de completar le da al quizzer las primeras palabras de un versículo y le pide que lo termine. **Palabras en una pregunta de completar** es cuántas palabras del versículo se dan. Esas primeras palabras son el comienzo de la pregunta.

- El número va de 1 a 20. Un proyecto nuevo empieza en 5.
- Las preguntas de cita que el editor hace a partir de una lista de citas toman su comienzo de este número. También las preguntas de cita que Completar arma con el texto del versículo. Cuando un editor escribe una pregunta de cita a mano, el formulario empieza con esa cantidad de palabras y el editor puede cambiarla para esa pregunta con **Una palabra menos** y **Una palabra más**.
- Un comienzo corto puede coincidir con el inicio de otros versículos. Cuantas más palabras dé, más a menudo el comienzo es único en el texto, y menos le queda al quizzer por completar. Un comienzo que no es único se señala, como **Inicio no único** en [Listas de citas](quote-lists.md).
- Las preguntas ya hechas conservan sus palabras. Para llevar las preguntas generadas al número nuevo, genere de nuevo y marque **Actualizar también las preguntas generadas que ya existen** (vea [Generar preguntas de cita](quote-lists.md#generate-quote-questions)).

## Aplicar automáticamente las actualizaciones del texto {#apply-text-updates}

De vez en cuando ACME trae una revisión más nueva del texto bíblico de una traducción. **Aplicar automáticamente las actualizaciones del texto** decide qué hace su proyecto cuando eso pasa.

- Sin marcar (el ajuste inicial): nada cambia hasta que usted revisa la actualización y la aplica. A mitad de temporada el texto no debe cambiar para quienes ya tienen su material de estudio.
- Marcado: la actualización se aplica en cuanto ACME trae el texto nuevo, sin que nadie la revise antes. Un proyecto archivado se deja como está.

Márquelo solo cuando quiera el texto más nuevo sin un paso de revisión. Déjelo sin marcar para revisar primero cada versículo cambiado y las preguntas que tiene, como se describe en [Actualizaciones del texto](text-updates.md).

## Eliminar este proyecto {#delete-project-card}

Los administradores de la organización y ACME ven una tarjeta roja al final de esta página para eliminar todo el proyecto. Vea [Eliminar un proyecto](../org-admins/delete-a-project.md).
