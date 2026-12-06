# Listas de citas

Las listas de citas son los pasajes de los que salen las preguntas de cita. Están en **Configuración del proyecto › Listas de citas**.

Los administradores del proyecto y los administradores de la organización cambian las listas. Los editores las ven, solo para lectura, en la barra lateral, como **Listas de citas**. No se puede cambiar nada mientras el proyecto está archivado, o bloqueado después de su última publicación.

Cómo usa el proyecto sus listas es su ajuste **Lista de citas**: Sí (las preguntas de cita se generan de las listas), Sugerida (las listas guían las preguntas de cita escritas a mano) o No. Lo elige al crear el proyecto y puede cambiarlo después en **Configuración del proyecto › General**; vea [Crear un proyecto](create-a-project.md).

## Listas de las que salen las preguntas de cita, y listas de estudio

Cada lista da al proyecto sus preguntas de cita, o es una lista de estudio, solo para materiales de estudio, marcada **Solo estudio**.

1. Elija **Nueva lista** y escriba su **Nombre**.
2. Marque **Las preguntas de cita salen de esta lista**, o déjelo sin marcar para una lista de estudio.
3. Elija **Crear**.

Puede cambiar el nombre de una lista abierta en **Nombre**, y marcar o desmarcar la misma casilla después. Lo que significa la casilla depende del ajuste del proyecto:

- Sí: los pasajes de la lista se convierten en preguntas de cita. Un pasaje en varias listas recibe una sola pregunta por forma.
- Sugerida: los versículos de la lista se marcan en el editor, y una pregunta de cita en un versículo que no está en ninguna lista recibe un aviso.
- No: las preguntas de cita pueden ser de cualquier versículo, y toda lista es de estudio.

Para quitar una lista que ya no necesita, vea [Eliminar una lista](#delete-a-list).

## Eliminar una lista {#delete-a-list}

Elimine una lista cuando ya no quiera sus pasajes, por ejemplo una lista que hizo por error. Se va con todos sus pasajes, para siempre. Los administradores del proyecto y los administradores de la organización pueden eliminar listas, y no cuando el proyecto está archivado o bloqueado después de su última publicación.

1. Abra la lista que quiere eliminar.
2. Elija **Eliminar la lista…**, encima de los pasajes de la lista. Una ventana pregunta si desea eliminar la lista, con su nombre, y dice cuántos pasajes se van con ella.
3. Elija **Eliminar la lista**, o **Cancelar** para conservarla. Un aviso verde dice que la lista se eliminó.

Qué debe saber:

- Eliminar no se puede deshacer. La lista y sus pasajes desaparecen, y nada los trae de vuelta.
- Las preguntas de cita ya hechas con la lista se quedan. En un proyecto con el ajuste Sí, la ventana lo dice: se quedan hasta que vuelva a generar, y entonces la vista previa ofrece quitarlas, para que primero las revise. Vea [Generar preguntas de cita](#generate-quote-questions).
- Una lista de otro proyecto que estaba enlazada con esta no se elimina. Deja de seguirla. También se puede eliminar una lista que está enlazada aquí; la lista de la que viene no se toca.

## Agregar pasajes

Un pasaje tiene de 1 a 3 versículos. Abra una lista; en **Agregar citas** hay tres formas:

1. **Un pasaje**: elija el libro, escriba el **Capítulo** y el **Versículo**, elija cuántos **Versículos** y elija **Agregar**.
2. **Del texto**: elija **Elegir del texto…** y haga clic en versículos de un capítulo. Un clic agrega un pasaje que empieza allí, o lo quita. Los versículos de la lista están sombreados, y una etiqueta marca dónde empieza cada pasaje y cuántos versículos tiene.
3. **De un archivo**: elija **Importar mvs.txt**, elija un archivo o pegue las líneas, y elija **Importar**. Cada línea tiene cuatro números separados por espacios: libro, capítulo, versículo y cantidad de versículos, así que `1 3 16 2` es 3:16-17 del primer libro del proyecto. El cuadro muestra los números de libro del proyecto. Las líneas que no encajan se omiten y se listan; los pasajes que ya están en la lista se guardan una sola vez.

La fila de cada pasaje muestra cuántas preguntas de cita salen de él, o **Ninguna aún**. **Eliminar** quita un pasaje. Para ver solo los pasajes que todavía no tienen preguntas, marque **Solo citas sin preguntas de cita (12)**.

![Una lista de la que salen las preguntas de cita, con Agregar citas, Generar preguntas de cita y sus pasajes.](../../assets/es/quote-lists-list.png)

## Generar preguntas de cita {#generate-quote-questions}

En un proyecto con Sí, las preguntas de cita se generan de las listas y se mantienen al día con ellas.

1. Abra una lista de la que salen las preguntas de cita y elija **Generar preguntas de cita…**.
2. En **Formas**, marque las formas que quiere crear: **Cita**, **Termine**, **Termine y dé la referencia**. Desmarque una forma para dejarla por ahora, por ejemplo para poner las preguntas Termine en una colección y las Cita en otra. El tipo y la redacción de cada forma están en **Configuración del proyecto › Estilo de preguntas** (vea [Estilo de preguntas](question-style.md)).
3. En **Poner las nuevas preguntas generadas en**, no elija ninguna colección (quedan sin asignar hasta que alguien las ponga en una), elija una (todas van allí) o varias (el mismo número en cada una, y cada forma repartida también).
4. Para poner al día la redacción y el tipo de las preguntas generadas antes, marque **Actualizar también las preguntas generadas que ya existen**. Para incluir las editadas a mano, marque también **Restablecer también las preguntas editadas a mano a la redacción de la receta**: se pierden sus ediciones.
5. Elija **Ver los cambios**. **Sincronizar preguntas de cita** muestra lo que se agregaría, quitaría y actualizaría. Nada cambia hasta que elija **Aplicar**; **Atrás** lo lleva a sus opciones.

Después de cambiar una lista, vuelva a generar: agrega las preguntas que piden las listas y quita las que ya ninguna lista pide. Las preguntas editadas a mano se conservan.

Cuando las preguntas de cita generadas no coinciden con las listas, un aviso lo dice en las páginas del proyecto, con **Ver y aplicar los cambios**. El proyecto no se puede publicar hasta que vuelvan a coincidir.

## Preguntas generadas

- Una pregunta generada muestra **Generada** como su estado, y registra el pasaje y la forma de los que salió.
- Al editar una pregunta generada, pasa a ser una pregunta normal: la lista no la volverá a generar ni a quitar. El editor lo avisa cuando empieza a editarla.
- **Inicio no único** en un pasaje significa que las primeras palabras de su pregunta Termine también comienzan otro pasaje del mismo tipo en las listas. La pregunta conserva esas palabras; considere editarla a mano.

## Generar una vez, para preguntas de cita escritas a mano

En un proyecto con Sugerida, las preguntas de cita se escriben a mano. Aun así puede generarlas una vez a partir de una lista de la que salen las preguntas de cita: elija **Generar preguntas de cita…**, elija las formas y las colecciones, elija **Ver los cambios** y luego **Aplicar**. Se omite un pasaje y forma que ya tenga una pregunta. Lo que se crea son preguntas comunes, que no siguen los cambios posteriores de la lista.

## Copiar o enlazar la lista de otro proyecto

1. Elija **Copiar o enlazar una lista**.
2. En **Lista**, elija la lista de un proyecto.
3. En **Cómo**, elija **Copiarla** para una copia independiente que edita aquí, o **Enlazarla (adoptarla)** para una lista que sirve a varios proyectos: los cambios que se hagan allí llegan aquí.
4. Elija **Copiar la lista** o **Enlazar la lista**.

Los pasajes de libros que este proyecto no tiene no se traen.

Una lista enlazada muestra **Enlazada** y el proyecto del que viene, y no se puede editar aquí. Para que sea su propia copia, elija **Desenlazar**: los cambios posteriores en la lista de origen no llegarán.

En un proyecto con Sí, enlazar o copiar una lista puede mostrar preguntas de cita escritas a mano. Aparecen en «Preguntas de cita escritas a mano para revisar»: revise si cada una repite una generada y luego quítela o cambie su tipo.

## Editar las listas desde el editor de preguntas

Puede cambiar las listas sin salir del editor de preguntas:

1. Seleccione un versículo y pulse ++q++, o elija **Lista de citas** junto al texto.
2. El panel **Listas de citas · Juan 3:16** muestra cada lista, los pasajes que empiezan en este versículo y cuántas preguntas de cita salen de ellos.
3. En una lista, elija una **Longitud** (1, 2 o 3 versículos desde este versículo) para agregar ese pasaje, o elíjala de nuevo para quitarlo. ++1++, ++2++ o ++3++ hacen lo mismo en la primera lista que usted puede cambiar, y ++esc++ cierra el panel.

Las listas enlazadas son solo de lectura aquí. Cuando otros proyectos enlazan una lista, el panel dice cuántos cambian con ella. Si las preguntas de cita están desactualizadas, una línea arriba del texto ofrece **Generar…**. **Abrir listas de citas** lleva a la página completa.

![El panel Listas de citas en el editor de preguntas, para un versículo que está en dos listas.](../../assets/es/quote-lists-editor-panel.png)
