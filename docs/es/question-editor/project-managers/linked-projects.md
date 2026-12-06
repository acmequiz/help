# Proyectos vinculados

Un libro vinculado comparte sus preguntas con el mismo libro de otro proyecto, por ejemplo el Juan de dos organizaciones en la misma traducción. Los cambios aprobados en uno se sugieren al otro, que los acepta o rechaza por su cuenta. Un vínculo se hace en **1 Comenzar** con Vincular; vea [Construir y Comenzar](build-start.md).

## Los dos modos de vínculo

Cómo fluyen los cambios queda fijo al hacer el vínculo:

- **Principal**: los cambios aprobados en el proyecto de origen se sugieren aquí. Los cambios hechos aquí nunca dan trabajo al origen; puede verlos y tomar uno si quiere.
- **Simétrico**: los cambios aprobados en cualquiera de los dos proyectos se sugieren al otro. Cada uno los acepta o rechaza en su propia revisión.

En **1 Comenzar**, la tarjeta **Libros vinculados** muestra cada libro vinculado: el proyecto desde el que está vinculado, con su modo, o cuántos proyectos siguen a este en ese libro.

## Sugerencias externas

Un cambio aprobado en un proyecto vinculado (una **Adición**, una **Edición** o una **Eliminación**) llega aquí como sugerencia externa. Las sugerencias nunca detienen un hito ni una publicación, y solo se guarda la más reciente por pregunta.

Se entera de ellas en varios lugares:

- **Resumen**, en la barra lateral, las cuenta, y **Sugerencias externas** en la parte de arriba del Resumen muestra cuántas esperan.
- La franja **Le esperan** del Resumen ofrece **Revisar N sugerencias externas**.
- El resumen por correo enumera las sugerencias externas en espera, y cuántas son nuevas.
- En el editor, una pregunta que tiene una dice **Un proyecto vinculado sugiere un cambio aquí (edición).** **Verla** la abre.

Para decidir sobre ellas:

1. Abra **Sugerencias externas**. La pestaña **En espera (N)** enumera cada sugerencia: de dónde viene, qué cambia y la pregunta **Ahora:**.
2. Elija **Aceptar** o **Rechazar** en una. No hace falta dar una razón.
3. Para decidir sobre varias a la vez, márquelas (o **Todas**) y elija **Aceptar N** o **Rechazar N**.

Cualquier persona del proyecto puede aceptar o rechazar sugerencias.

![Sugerencias externas: la pestaña En espera con una edición de un proyecto vinculado, y Aceptar y Rechazar.](../../assets/es/linked-projects-suggestions.png)

### Cambios en proyectos que lo siguen

Cuando otros proyectos siguen a este en modo principal, sus cambios no le dan trabajo. La pestaña **Cambios en proyectos que lo siguen (N)** muestra lo que cambiaron; elija **Tomar** en lo que quiera como una edición propia.

## Reglas para ignorar

Las reglas para ignorar apartan las sugerencias que nunca quiere revisar, como todas las ediciones de un tipo de pregunta. Las configuran los administradores del proyecto, los administradores de la organización y ACME; no se ignora nada hasta que usted lo haga.

1. Abra **Sugerencias externas** y la pestaña **Reglas para ignorar (N)**.
2. En **Ignorar las sugerencias que sean…**, elija la **Clase** (o **Cualquier clase**), el **Tipo de pregunta** y, si quiere, **Texto de la pregunta** con las palabras con que empieza, que contiene, con que termina o con que coincide.
3. Elija **Agregar regla**.

Desde entonces, las sugerencias que coinciden van directo a la pestaña **Ignoradas (N)** en lugar de esperar revisión. Todavía puede aceptarlas o rechazarlas ahí. Si elige **Eliminar** en una regla, las sugerencias que ignoraba se ofrecen de nuevo.

## Desvincular un libro o una pregunta

Desvincular termina un vínculo para siempre. Solo ACME puede volver a vincular un libro desvinculado.

Para desvincular un libro entero:

1. En **1 Comenzar**, busque el libro en **Libros vinculados** y elija **Desvincular**.
2. Lea la confirmación y elija **Desvincular**.

El proyecto conserva su propia copia de las preguntas y dejan de llegar sugerencias entre los dos proyectos. Un libro vinculado debe desvincularse antes de quitarlo de los libros del proyecto.

Para desvincular una sola pregunta, abra sus detalles en el editor y elija **Separar esta pregunta**. Esa pregunta pasa a ser una copia propia de este proyecto; el resto del libro sigue vinculado. Una edición suya que espera en ella pasa a esperar solo las aprobaciones de este proyecto. Solo los administradores del proyecto, los administradores de la organización y ACME pueden desvincular.
