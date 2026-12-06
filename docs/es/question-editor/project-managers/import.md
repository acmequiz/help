# Importar preguntas

Importar trae preguntas a un proyecto desde un archivo: una hoja de cálculo, un archivo de texto, un documento de Word o un PDF. Usted asigna las columnas y los valores del archivo al proyecto, revisa cada fila y solo entonces importa.

Los administradores del proyecto, los administradores de la organización y ACME pueden importar a los proyectos de su propia organización, y solo antes de la primera publicación del proyecto. Después, la página dice **Este proyecto ya se publicó. Las preguntas solo se pueden importar antes de la primera publicación.** Cualquier otra persona ve **Solo el administrador del proyecto o un administrador puede importar preguntas.**

Abra **Construir › 1 Comenzar › Importar de un archivo**, o elija **Ir a Importar** en la tarjeta Importar de 1 Comenzar.

## Empezar con la plantilla

**Descargar plantilla** le da un archivo de Excel hecho para este proyecto. Su hoja **Preguntas** tiene una columna para cada parte de una pregunta, con listas desplegables para el libro, el tipo y la colección, y filas de ejemplo de cada tipo de pregunta. Su hoja **Instrucciones** explica cada columna y enumera los tipos de pregunta del proyecto.

La plantilla es la forma más segura: pegue sus preguntas en ella e importe eso. Antes, el proyecto necesita sus libros (**Configuración del proyecto › Libros**): hasta entonces la plantilla no tiene ninguno.

## Importar un archivo

1. **1. Elegir el archivo**: elija **Elegir un archivo…**. Se pueden importar archivos TSV o de texto separado por tabulaciones, CSV, Excel, Word (.docx) y PDF. El archivo se lee en su navegador. Para un libro de Excel con varias hojas, elija la que va a importar en **Hoja**.
2. **2. Asignar las columnas**: para cada parte de una pregunta (**Colección**, **Libro**, **Capítulo**, **Versículo**, **Hasta el versículo**, **Tipo**, **Pregunta**, **Respuesta**, **Notas**), elija la columna del archivo, o **N/A** cuando el archivo no la tenga. Marque **La primera fila tiene los nombres de las columnas** cuando sea así. La pregunta y la respuesta deben tener cada una su columna.
3. **3. Asignar los valores**: asigne cada tipo del archivo a uno de los tipos del proyecto y elija la **Colección predeterminada** para las filas sin colección. Asigne cada colección del archivo a una del proyecto.
4. **4. Elegir cómo importar**: fije las opciones (vea más abajo).
5. **5. Revisar e importar**: mire **Primeras preguntas, tal como se importarán**, elija **Revisar**, lea el informe y luego elija **Importar N preguntas**.

![Importar después de Revisar: la vista previa de las primeras preguntas, la línea de resumen y las filas señaladas.](../../assets/es/import-check.png)

Sus elecciones de tipos y colecciones se recuerdan para su organización, así que el siguiente archivo con los mismos valores empieza con ellas.

Un documento de Word o un PDF hecho de líneas ("1:1 ¿Pregunta? Respuesta") muestra **2. Cómo se leyeron las líneas** en lugar de las columnas: cada línea que empieza con una referencia se convirtió en una pregunta. Para fijar las columnas a mano, elija **Elegir las columnas usted mismo**.

¿Corrigió el archivo en otro programa? **Volver a cargar** lo lee de nuevo y conserva su hoja, sus columnas, sus tipos y sus letras de libro. **Elegir otro archivo…** empieza de nuevo con otro archivo.

## Dejar que la IA ayude

- **Sugerir con IA**, junto a **2. Asignar las columnas** y junto a los tipos, propone una asignación. Nada cambia hasta que elija **Usar estas**, y la ventana dice cuánto costó la sugerencia.
- **Leer con IA** es para un PDF cuyas preguntas el importador no encuentra, como un escaneo. Cuando el importador no encuentra ninguna, ofrece primero **Leer con IA**; si no, **Leer con IA en su lugar** aparece bajo **¿Faltan preguntas o están mal divididas?** La IA lee unas pocas páginas a la vez, el costo se muestra mientras avanza y usted puede **Detener**. Se cobra a su clave de IA o a la asignación de la organización. Revise lo que leyó antes de importar.

## Tipos, colecciones y letras de libro

- Un código de tipo que el proyecto no tiene se puede crear con **Crear los N como borradores**: cada tipo borrador tiene solo su código. Póngale un nombre y su regla en **Configuración del proyecto › Estilo de preguntas**.
- Una colección que el archivo nombra y el proyecto no tiene se puede crear con **Crear las N**.
- Cuando las preguntas terminan con referencias como "J 3:16", el importador pregunta qué libro significa cada letra, porque las letras cambian de un archivo a otro. Elija un libro para cada una, o **No es una referencia (dejar el texto)**. Las referencias se quitan del texto y pasan a ser las referencias de la pregunta.

## El informe de la revisión

**Revisar** lee cada fila y todavía no importa nada. El resumen cuenta las filas listas, los duplicados, las filas con errores y las filas reparadas. En **Mostrar**, vea las filas señaladas por grupo:

- Errores, que no se importan hasta corregirlos: un libro que no está en este proyecto, un versículo que el proyecto no tiene, un tipo o una colección sin asignar, falta la pregunta o la respuesta.
- Duplicados: la misma pregunta en el mismo versículo, antes en el archivo o ya en el proyecto.
- Reparaciones, hechas automáticamente: por ejemplo, una referencia quitada de la respuesta.
- Apartadas: filas redactadas como citas que este proyecto hace a partir de sus listas de citas.
- Advertencias, importadas en espera de aprobación: por ejemplo, las primeras palabras de una cita que aparecen más de una vez en el texto.

Haga clic en una fila para editarla; sus ediciones entran en la revisión y en la importación. **Guardar ediciones (N)** también las escribe en una copia -FIXED del archivo. Después de editar, elija **Revisar** de nuevo.

## Opciones

- **Omitir duplicados** (marcada al principio): deja fuera cada duplicado. Sin marcar, cada duplicado se importa como una copia aparte.
- **Omitir preguntas de cita (este proyecto las hace a partir de sus listas de citas)**: marcada al principio cuando el proyecto genera sus preguntas de cita; las filas redactadas como esas citas se apartan.
- **Marca del punto único**: un carácter que el archivo pone donde una pregunta se vuelve única. Se quita; el editor calcula el punto único por su cuenta.
- **Importar como ediciones pendientes (cada una necesita aprobación) en vez de aprobadas**.
- **Crear una lista de citas con las filas de cita**, con el nombre que usted le dé.

## Deshacer una importación {#undo-an-import}

Cada importación se guarda como un lote. Hasta la primera publicación del proyecto, puede eliminarla con todas sus preguntas: abra **Historial** en 1 Comenzar, busque la importación en **Importaciones anteriores** y elija **Eliminar**. No se puede deshacer.

## Quitar todas las preguntas {#remove-all-questions}

**Quitar todas las preguntas** deja el proyecto como estaba antes de que se importara o escribiera cualquier pregunta. Sirve para empezar de nuevo, por ejemplo cuando ha probado una importación varias veces y quiere un proyecto limpio otra vez, y no para quitar unas pocas preguntas (para eso use [Deshacer una importación](#undo-an-import) o [Cambiar muchas a la vez](change-many.md)).

Solo el personal de ACME tiene este botón. Usted no lo verá en su página Importar ni en 1 Comenzar, ni nadie más de su organización. Si un proyecto necesita empezar de cero, pídaselo a ACME.

Para el personal de ACME, una tarjeta roja al final de Importar, y de 1 Comenzar cuando el proyecto ya tiene preguntas, lo contiene. Está ahí solo antes de la primera publicación del proyecto.

1. Elija **Quitar todas las preguntas**.
2. Lea la ventana. Lista lo que se va: cada pregunta con sus ediciones, aprobaciones, comentarios, trabajo de IA e historial, y todas las importaciones, de modo que **Importaciones anteriores** queda vacío.
3. Escriba el nombre del proyecto y elija **Quitar todas las preguntas** otra vez. **Cancelar** cierra la ventana y no cambia nada.

Un aviso verde dice cuántas preguntas se quitaron.

Qué debe saber:

- No se puede deshacer.
- Lo que se queda: los libros, los tipos de pregunta, la guía de estilo, las colecciones y metas, las listas de citas, el equipo y las asignaciones, los hitos, el chat del equipo y el estado del proyecto.
- Las preguntas de cita vuelven. Se crean de nuevo desde las listas de citas, y el aviso dice cuántas.
- Una pregunta que otro proyecto todavía usa se queda en ese proyecto.

## Cuando el archivo no se importa bien

Si la vista previa se ve mal, elija **Informar de un problema de importación**. Si una importación falla, el editor ofrece el mismo informe por su cuenta (**Este archivo no se importó**). Diga qué se ve mal si quiere y luego elija **Enviar a ACME**: ACME arregla el importador y le avisa.

El archivo va con el informe solo si marca la casilla que lo nombra (**Permitir que ACME vea preguntas.xlsx**, con el nombre de su archivo). Se guarda en privado y se elimina cuando se arregle el problema. Sin él, ACME solo ve el error, el nombre del archivo y su tamaño. Mientras tanto, la plantilla siempre se importa.

## Salir antes de importar

Si sale de la página con un archivo leído pero sin importar, el editor pregunta primero: **Salir** o **Quedarse**.
