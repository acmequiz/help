# Cambiar muchas preguntas a la vez

Las herramientas de **Construir** cambian o revisan muchas preguntas juntas: recuperan lo que se apartó, cambian preguntas según una regla, las reparten entre colecciones y buscan duplicados. Son para los administradores del proyecto, los administradores de la organización y ACME.

## Reserva y quitadas

**Reserva y quitadas** tiene dos listas:

- **Reserva (N)**: preguntas apartadas cuando un versículo tenía más que su objetivo (por Recortar, por ejemplo). No están en el editor, ni se cuentan, exportan o publican.
- **Quitadas (N)**: preguntas quitadas del proyecto. Las citas generadas dependen de su lista de citas.

Para recuperar preguntas:

1. Elija la lista de la Reserva o la de Quitadas.
2. Marque las preguntas que quiera, o la casilla de arriba para todas.
3. Elija **Recuperar N**. Vuelven tal como estaban.

Las preguntas se pueden recuperar desde Quitadas también después de una publicación.

Para vaciar la Reserva, elija **Vaciar la Reserva** y confirme con **Vaciar N**. Las preguntas vaciadas se quitan, así que todavía puede recuperarlas desde Quitadas.

Una pregunta marcada **Sin tipo equivalente** vino del proyecto de otra organización, de un tipo de pregunta que esta organización no usa. Quítela de la Reserva, o recupérela y cambie su tipo.

## Cambiar varias a la vez

**Cambiar varias a la vez** escoge preguntas con una regla, muestra las coincidencias y las cambia o las quita todas.

1. Arriba, elija cómo quedan las preguntas cambiadas en **Las preguntas cambiadas quedan**: **Aprobadas** (los cambios se aplican de inmediato, sin aprobación), **Esperando aprobación** (cada cambio pasa a ser una edición suya, para que otra persona la apruebe) o **Retenidas para revisión** (cualquiera puede aprobarla, usted incluido).
2. En **Qué preguntas**, elija lo que quiera; lo que deje en blanco coincide con todo:
    - **Tipo**, **Colección**, **Libro**, **Desde el capítulo** y **Hasta el capítulo**.
    - **En una lista de citas**: solo las preguntas cuyo pasaje está en las listas de citas que elija.
    - **Texto de la pregunta** y **Texto de la respuesta**: **Empieza con**, **Contiene**, **Termina con** o **Coincide con el patrón**, con **Solo palabras completas** si quiere, y su número de palabras.
    - **Longitud**, para ordenar las coincidencias **Cortas primero**, **Medias primero** o **Largas primero**, y **Tomar**, para quedarse solo con cierto número, con **Repartir entre versículos**.
3. Revise las coincidencias. La cuenta es lo que cambiará: las preguntas que ya tienen lo que usted fija quedan fuera.
4. En **Cambiarlas o quitarlas**, elija **Cambiar el tipo a** o **Cambiar la colección a** (lo que no cambie queda en **Dejar como está**), luego **Cambiar N preguntas** y confirme.

Para quitar las coincidencias en su lugar, deje todo en **Dejar como está** y elija **Quitar N preguntas**. Una pregunta con un cambio en espera de aprobación se deja tal cual.

![Cambiar varias a la vez: una regla con En una lista de citas elegida, las preguntas que coinciden y Cambiar la colección a.](../../assets/es/change-many-rule.png)

Ponga un nombre a una regla en **Nombre de la regla** y elija **Guardar regla** para usarla otra vez; **Cargar una regla guardada** la trae de vuelta. **Borrar** borra todas las opciones, para que coincidan todas las preguntas.

**Cambios recientes**, debajo de cada herramienta, enumera cada cambio hecho a muchas preguntas. Antes de la primera publicación, **Deshacer** devuelve las preguntas a como estaban, salvo las que cambiaron desde entonces. Después de la primera publicación, los cambios hechos aquí se convierten en ediciones que pasan por aprobación como cualquier otra.

**Vaciar las colecciones** saca cada pregunta de su colección (quedan sin asignar), para empezar el reparto de nuevo.

La pestaña **Corregir texto** busca y reemplaza palabras en las preguntas que coinciden, o hace que la IA busque problemas que corregir en ellas.

## Repartir entre colecciones

La pestaña **Repartir entre colecciones**, que aparece cuando el proyecto tiene colecciones, divide las preguntas entre colecciones. Cada tipo, capítulo y versículo se reparte en las mismas proporciones, hasta donde lo permite su cantidad.

1. En **Preguntas a repartir**, elija **Preguntas sin colección** o **Todas las preguntas**.
2. En **Repartir por**, elija **Porcentaje** o **Número de preguntas**, y luego dé a cada colección su parte. Los porcentajes deben sumar 100%. Por número, las que no se asignan se quedan donde están. **Agregar una colección** agrega una fila; **Agregar una colección nueva** crea una.
3. Para poner primero las preguntas de cita en una colección, marque **Primero, poner las preguntas de las listas de citas en una colección** y luego elija **De estos tipos**, **En estas listas de citas** y **En**. Esas preguntas van a esa colección antes de repartir el resto.
4. Elija **Vista previa**, revise las cuentas por colección y por tipo, y luego elija **Mover N preguntas**.

Antes de la primera publicación, un reparto es un solo cambio que **Cambios recientes** puede deshacer.

## Posibles duplicadas

**Posibles duplicadas** busca preguntas aprobadas que quizá preguntan lo mismo: la misma respuesta y casi las mismas palabras, o casi las mismas palabras en un capítulo. Las preguntas cuya redacción nombra lugares distintos (versículo o capítulo) se distinguen. No se usa IA.

1. Elija **Buscar posibles duplicadas**; más tarde, **Buscar de nuevo**.
2. Cada par dice por qué se encontró: **Misma respuesta** o **Mismas palabras**. Elija la referencia de una pregunta para abrirla, y luego cámbiela o quítela.
3. Si las dos están bien como están, elija **No es duplicado**. El par se oculta para siempre.

## Equilibrio de tipos

Para ver si cada tipo tiene su parte, abra el panel **Mezcla de tipos** del Resumen y elija **Detalles**. **Equilibrio de tipos** muestra la parte de cada tipo frente a su **Objetivo**: en todo el **Proyecto**, en cada colección y en los capítulos donde queda por debajo de la mitad (**Bajo en capítulos**). En rojo, una parte menor que la mitad del objetivo. Para cambiar las proporciones, vea [Colecciones y metas](collections-and-targets.md).
