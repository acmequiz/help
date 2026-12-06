# Formatos de quiz

Un formato de quiz dice de qué se compone un quiz: sus secciones, cuántas preguntas de cada tipo van en ellas y dónde van algunos tipos. Los entrenadores eligen un formato al preparar los sets, y el predeterminado se elige primero. Su organización guarda sus formatos en **Organización › Formatos de quiz**.

Los administradores de la organización y ACME añaden, cambian y eliminan formatos. Un administrador del proyecto que sigue el enlace de la organización desde un proyecto ve la misma pestaña, solo para leer (vea [Si no puede cambiar los formatos](#si-no-puede-cambiar-los-formatos)). Los cambios llegan a las aplicaciones en su próxima sincronización.

## Ver sus formatos

Cada formato es una fila: su nombre, **Predeterminado** en el que los entrenadores reciben primero, y una línea de resumen (por ejemplo, "20 preguntas · 4 reglas · última pregunta P"). El predeterminado siempre va primero. Una fila tiene estos botones:

- **Hacer predeterminado** lo convierte en el formato que los entrenadores reciben primero. El predeterminado anterior pasa a ser un formato común.
- Las flechas a la izquierda de una fila (**Subir** y **Bajar**) cambian el orden de los formatos que siguen al predeterminado. El predeterminado se queda primero.
- **Eliminar** pregunta en la misma fila: **Eliminar** otra vez para confirmar, o **Cancelar**. Los entrenadores pierden el formato en su próxima sincronización; los sets que ya imprimieron quedan como están. El **Eliminar** del predeterminado está desactivado mientras haya otros formatos: primero haga predeterminado a otro.

Una organización puede tener hasta 10 formatos. Abajo, "3 de 10 formatos" los cuenta, y **Añadir formato** se desactiva al llegar a 10. Sin ninguno, la pestaña dice **Aún no hay formatos de quiz**. Los entrenadores necesitan al menos uno para preparar sets.

![La pestaña Formatos de quiz con tres formatos: el predeterminado primero, y los botones de cada fila.](../../assets/es/quiz-formats-list.png)

## Añadir un formato

1. Elija **Añadir formato**. Un formato nuevo se abre en su lugar, como copia del predeterminado (con "(copia)" añadido a su nombre). El primer formato que añade una organización empieza con una sección de 20 preguntas y sin reglas.
2. Póngale un **Nombre**.
3. Prepare sus secciones (vea [Una sección](#una-seccion)).
4. Elija **Guardar** en la barra al pie de la página. **Guardar** está desactivado hasta que el formato esté completo; la barra dice qué falta.

Un formato nuevo sigue abierto después de guardarlo. Elija **Cerrar** para volver a la lista.

## Cambiar un formato

Elija su fila para abrirlo en su lugar. Cambie lo que necesite y elija **Guardar**. Para salir sin guardar, elija **Cerrar**: si algo cambió, se le pregunta **¿Cerrar sin guardar?** Elija **Seguir editando** para volver, o **Descartar cambios**.

Solo hay un formato abierto a la vez. Si otra persona guardó un formato mientras usted lo tenía abierto, **Guardar** lo dice; ciérrelo y ábralo de nuevo.

![Un formato abierto en su lugar: su nombre, la sección con sus reglas, la colocación y los números como se imprimen.](../../assets/es/quiz-formats-open.png)

## Una sección {#una-seccion}

Un formato tiene de una a cuatro secciones (**Añadir sección**; cuatro es el máximo). Cada sección tiene:

- **Se imprime como**: **Preguntas**, **Preguntas rápidas** o **Preguntas de bonificación**.
- **Número de preguntas**: **Un número** o, en una sección posterior, **Porcentaje de la sección 1** (o de otra sección anterior). La línea al comienzo de la sección dice, por ejemplo, "Preguntas · 20".
- **Orden**: **Mezcladas, como elija el entrenador**, o **En el orden de las reglas**, que imprime los tipos en el orden de las reglas de abajo.

Una sección después de la primera tiene **Eliminar** arriba a la derecha.

### Cuántas de cada tipo

**Cuántas de cada tipo** es una tabla de reglas. Cada regla dice qué tipos abarca y cuántas de las preguntas forman:

- **Tipos**: elija **Elegir tipos** para abrir la lista de los tipos de su organización (y de sus categorías, si tiene), marque los que abarca la regla y elija **Listo**. **De la lista de versículos de memoria** limita la regla a las preguntas de memoria (**Preguntas de memoria**, **Sin memoria**, **Memoria de cita**, **Memoria de completar** o **Completar con referencia**).
- **Cuántas**: **Exactamente** una cantidad, **Entre** un mínimo y un máximo, un **Porcentaje** de la sección (el cuadro muestra a cuánto equivale, por ejemplo "% = 2"), o **El resto**, que toma lo que dejan las otras reglas. Solo una regla de cada sección puede tomar el resto.
- **Repartidas entre ellos**: aparece cuando una regla abarca más de un tipo. **Según haya** toma lo que el entrenador tenga; **Por igual** reparte las preguntas entre los tipos.

Elija **Añadir regla** para otra, **Eliminar** para quitar una, y las flechas a su izquierda para moverla.

Debajo de la tabla, una línea suma las reglas: por ejemplo, "Las reglas piden al menos 13; «El resto» toma lo que queda de las 20." En una sección cuya única regla es **El resto**, la línea dice "«El resto» toma lo que queda de las 20 preguntas de la sección."

Una regla que nombra un tipo que la organización ya no tiene muestra una nota en su fila. La nota dice que el tipo ya no es uno de los tipos de la organización y lo que verán los entrenadores: "Esta edición no tiene preguntas P." Elimine la regla o elija otro tipo.

### Colocación

**Colocación** mantiene un tipo en ciertos lugares. Sin ninguna, dice "Ninguna: todas las posiciones van mezcladas." Elija **Añadir colocación**, escoja los tipos y luego **Dónde**:

- **En posiciones**: escriba los números de las preguntas, separados por comas (por ejemplo 4, 8, 12).
- **Entre posiciones**: **Desde** un número **hasta** otro, contando desde **El principio** o **El final** (**Contando desde**).
- **La última pregunta**: el tipo es siempre la última pregunta de la sección.

Una colocación que nombra un tipo que la organización ya no tiene muestra la misma nota: el tipo ya no es uno de los tipos de la organización, y los entrenadores ven "Esta edición no tiene preguntas P." Cambie o elimine su colocación.

### Impresión y puntos

El resumen junto a **Impresión y puntos** dice cómo se imprime la sección (por ejemplo, "Numeradas de 1 a 20 · Siempre se imprime · Sin puntos"). Elija **Cambiar** para ajustarlo y **Ocultar** para plegarlo:

- **Se imprime** (desde la segunda sección): **Después de la sección 1**, o **En su propia hoja**.
- **Numeración** (desde la segunda sección): **Empieza en 1**, o **Continúa desde la sección 1**.
- **Marca**: **Solo números**, o un asterisco (las opciones dicen "\* en lugar del número" y "\* antes del número"). Con un asterisco, **Desde la pregunta** dice dónde empieza.
- **El entrenador puede omitirla**: **No, siempre se imprime**, **Sí, incluida al empezar** o **Sí, omitida al empezar**.
- **Puntos por pregunta**: un número, o vacío para no dar puntos.

Al final de la sección, **Se imprime como** muestra los números de las preguntas como se imprimen. Un tipo fijado en un lugar muestra su código bajo su número, y una **Colocación** entre posiciones añade "Se mantiene entre las posiciones 6 y 10".

## Cuando un formato no se puede guardar

Un formato con un problema no se puede guardar. El problema se dice con palabras bajo la sección a la que pertenece, y la barra al pie nombra el primero junto a **Guardar**: una regla necesita un tipo, los mínimos suman más que las preguntas de la sección, una posición está después de la última pregunta, el nombre ya está en uso, y así. Corríjalo y **Guardar** se activa.

![Un formato con un problema: la sección dice que los mínimos suman más que sus preguntas, y la barra al pie lo nombra.](../../assets/es/quiz-formats-problem.png)

## Si no puede cambiar los formatos {#si-no-puede-cambiar-los-formatos}

Si puede abrir la página de la organización pero no la administra, ve los formatos y sus secciones, y puede abrir un formato para leerlo, pero nada cambia: no hay **Añadir formato**, ni flechas, ni **Eliminar**. La pestaña dice que los formatos los definen los administradores de la organización.

![La pestaña Formatos de quiz como la ve un administrador del proyecto: los formatos, sin botones.](../../assets/es/quiz-formats-read-only.png)

## En el teléfono

La pestaña funciona en el teléfono, salvo que las flechas que cambian el orden de los formatos están ocultas. Cambie el orden desde una computadora.
