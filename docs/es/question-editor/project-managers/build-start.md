# Construir y Comenzar

La página **Construir** es donde usted lleva un proyecto desde ninguna pregunta hasta la cobertura completa, listo para entregarlo a los editores. Su primer paso, **1 Comenzar**, decide de dónde vienen las preguntas: de otro proyecto, de un archivo o de nada.

Construir es para los administradores del proyecto, los administradores de la organización y ACME. Cualquier otra persona que la abra ve **Solo el administrador del proyecto construye las preguntas.**

## La página Construir

Abra la página **Construir**. Junto a la página abierta hay dos listas:

- **Construir las preguntas**: los pasos en orden, **1 Comenzar**, **2 Depurar**, **3 Quitar tipos**, **4 Recortar**, **5 Completar** y **Entregar**, que se hace en Equipo.
- **Herramientas**: **Cambiar varias a la vez**, **Posibles duplicadas**, **Reserva y quitadas**, **Actualizaciones del texto** e **Historial**.

Cada elemento muestra lo que encontró. 1 Comenzar dice **Ahora** hasta que el proyecto tenga preguntas, y luego las cuenta. 2 Depurar dice **Sin depurar**, **En segundo plano** o el día de la última depuración. **Reserva y quitadas** cuenta las preguntas apartadas, y **Actualizaciones del texto** muestra un punto cuando **Hay una actualización del texto lista**.

La página misma, **Construir las preguntas**, muestra cada paso como una tarjeta con lo que encontró y sus botones. Los pasos 3 a 5 se hacen ahí mismo; los demás abren su propia página. Repita cualquier paso cuando la edición cambie las preguntas.

En un teléfono, las dos listas son un menú desplegable encima de la página. Al pasar a otro elemento, primero se guarda su trabajo sin guardar, o se le pregunta.

![La página Construir: la lista de pasos y las herramientas a la izquierda, las tarjetas de los pasos al lado.](../../assets/es/build-start-steps.png)

## Elegir cómo empieza el proyecto

Mientras el proyecto no tenga preguntas, **1 Comenzar** ofrece tres tarjetas. Cada una dice qué se trae, qué revisa usted y si se puede deshacer.

- **Copiar**: este proyecto recibe su propia copia de las preguntas de otro proyecto, independiente desde entonces.
- **Vincular**: este proyecto empieza con las mismas preguntas que otro, y los cambios se sugieren entre ellos.
- **Importar**: preguntas desde una hoja de cálculo, un archivo de texto, un documento de Word o un PDF. **Ir a Importar** abre la página de importación: vea [Importar preguntas](import.md).

Copiar y Vincular traen los libros, las preguntas aprobadas, los tipos de pregunta, la guía de estilo y las colecciones. No traen personas, asignaciones, hitos ni metas. Las preguntas de cita generadas no se copian: este proyecto genera las suyas a partir de sus listas de citas.

Para copiar o vincular un proyecto entero:

1. Elija **Copiar un proyecto** o **Vincular a un proyecto**.
2. En **Del proyecto**, elija el proyecto. Para Vincular, solo se pueden elegir proyectos en la traducción de este proyecto.
3. Para Vincular, elija en **Cómo fluyen los cambios**: **Principal** o **Simétrico** (vea más abajo). Queda fijo una vez hecho el vínculo.
4. Marque las opciones que quiera:
    - **Quitar las preguntas de cita**: no copiar las preguntas de cita del origen; este proyecto genera o escribe las suyas.
    - **Copiar también sus listas de citas de estos libros**: en listas con el mismo nombre aquí, que se crean si hace falta.
    - **Archivar el proyecto de origen al terminar**: el origen pasa a ser de solo lectura. Solo su administrador o ACME pueden archivarlo.
5. Lea **Qué pasará**: cuántas preguntas se traen, los libros (reemplazan los libros de este proyecto) y qué pasa con los tipos, la guía de estilo y las colecciones.
6. Elija **Copiar N preguntas** o **Vincular N preguntas**.

![1 Comenzar con Copiar elegido: el proyecto de origen, las opciones y el resumen Qué pasará sobre el botón Copiar.](../../assets/es/build-start-summary.png)

Una copia no se puede deshacer como tal: solo ACME puede vaciar un proyecto (vea [Quitar todas las preguntas](import.md#remove-all-questions)). Una pregunta cuyo tipo no usa esta organización pasa a la Reserva, marcada **Sin tipo equivalente**: recupérela y cambie su tipo, o quítela de la Reserva (vea [Cambiar varias a la vez](change-many.md)).

## Copiar o vincular más libros

Cuando el proyecto ya tiene preguntas, 1 Comenzar muestra cuántas tiene, sus libros vinculados y **Copiar o vincular libros de otro proyecto…**. Úselo para traer un libro a la vez, por ejemplo Juan de la temporada pasada.

1. Elija **Copiar o vincular libros de otro proyecto…**.
2. En **Del proyecto**, elija el proyecto y luego **Copiar** o **Vincular**.
3. En **Libros**, deje los libros que quiera. Solo se ofrecen los libros que tienen los dos proyectos.
4. Marque las opciones que quiera, como arriba.
5. Elija **Vista previa**. Cada libro muestra sus preguntas y un **Resultado**: **Listo**, **Este proyecto ya tiene preguntas para este libro**, **Ya está vinculado** o **Se desvinculó; solo ACME puede vincularlo de nuevo**.
6. Elija **Copiar** o **Vincular**.

Un libro solo se copia en un libro de este proyecto que aún no tenga preguntas. Vincular requiere la misma traducción en los dos proyectos: con cualquier otro origen, Vincular está desactivado y el cuadro dice **Para vincular se necesita la misma traducción.**

## Los dos modos de vínculo

**Cómo fluyen los cambios** se elige al hacer el vínculo y nunca cambia:

- **Principal**: los cambios aprobados en el proyecto de origen se sugieren aquí. Los cambios hechos aquí nunca dan trabajo al origen; puede verlos y tomar uno si quiere.
- **Simétrico**: los cambios aprobados en cualquiera de los dos proyectos se sugieren al otro. Cada uno los acepta o rechaza en su propia revisión.

Cómo trabajar con un vínculo desde entonces, y cómo terminarlo, está en [Proyectos vinculados](linked-projects.md).

## Pasar un conjunto a otra traducción

Mientras el proyecto no tenga preguntas, su **Traducción** todavía puede cambiar en 1 Comenzar. Para pasar un conjunto de preguntas a otra traducción:

1. Elija la traducción nueva en **Traducción**.
2. Elija **Copiar un proyecto** y el proyecto cuyas preguntas quiere.

No se puede vincular entre traducciones, así que use Copiar. El resumen dice para qué traducción se escribieron las preguntas: después de copiarlas, revíselas contra el texto de este proyecto en **Actualizaciones del texto**.

## Copiar desde una revisión anterior del texto

Cuando el proyecto de origen usa una revisión del texto más antigua que este, Copiar o Vincular lo dice antes de seguir:

- Si este proyecto aún no tiene preguntas, empieza con la revisión del origen. Luego se ofrece el texto más nuevo como actualización, con las preguntas que afecta.
- Si ya tiene preguntas, las preguntas copiadas de los versículos que cambiaron desde entonces aparecen en **Actualizaciones del texto** para revisarlas.

Vea [Actualizaciones del texto](text-updates.md).

## Depurar después de Copiar o Vincular

Justo después de Copiar o Vincular, una tarjeta ofrece el paso siguiente: **Depurar estas N preguntas con IA**. Dice qué revisa la IA (gramática, estilo, el texto del versículo, duplicados y palabras de salto), el precio y qué significa una corrección para un proyecto vinculado:

- Las preguntas copiadas son de este proyecto, así que las correcciones solo cambian este proyecto.
- Vinculado en modo simétrico: cada corrección que aplique se le ofrece al otro proyecto como sugerencia externa.
- Vinculado desde un proyecto principal: el proyecto principal no recibe trabajo por sus correcciones.

**Abrir Depurar para Juan** (con los libros recién copiados) abre **2 Depurar** con esos libros; vea [Depurar y completar](clean-up-and-fill.md). **Más tarde** guarda la tarjeta, y el paso 2 mantiene **Sin depurar** para más tarde.

Después de copiar desde otra traducción, la tarjeta tiene dos pasos, en este orden para que nunca propongan la misma corrección dos veces: primero **Abrir Actualizaciones del texto**, donde la IA actualiza la redacción a la traducción de este proyecto, y luego **Depurar con IA**.

## Historial de importaciones

**Historial** abre la lista de importaciones anteriores en 1 Comenzar, donde una importación se puede eliminar hasta la primera publicación. Vea [Importar preguntas](import.md).
