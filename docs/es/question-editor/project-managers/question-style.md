# Estilo de preguntas

El estilo de preguntas de un proyecto dice qué clases de preguntas escribe y cómo: sus tipos de pregunta, su guía de estilo, cómo se escriben los rangos de versículos, sus reglas de la competencia y, si tiene lista de citas, sus recetas para generar citas.

Su organización guarda una plantilla con todo esto. Cada proyecto nuevo recibe su propia copia de la plantilla, que usted puede ajustar para el proyecto o actualizar después desde la organización.

## Dónde está

Abra **Configuración › Estilo de preguntas**. Los administradores de la organización y los administradores del proyecto pueden cambiarlo. Los editores leen la misma página, sin poder cambiarla, en **Estilo y listas › Estilo de preguntas** (su menú la llama **Guía de estilo**).

## Cambiar un tipo de pregunta

1. En **Tipos de pregunta**, haga clic en la fila de un tipo para abrirlo. Solo se abre un tipo a la vez.
2. Cambie lo que necesite (vea la lista de abajo).
3. Elija **Listo** para cerrarlo y luego **Guardar**.

Para crear un tipo nuevo, elija **Agregar un tipo**. Para quitar uno del proyecto, elija **Eliminar** en su fila y luego **Guardar**. Las flechas mueven un tipo hacia arriba o hacia abajo en la lista.

!!! screenshot "question-style-type"
    Configuración › Estilo de preguntas con un tipo abierto en su editor.

### Qué tiene un tipo

- **Código** y **Nombre**: el código corto que los editores ven en cada pregunta, y su nombre completo.
- **Interrogativa**: preguntas generales que preguntan quién, qué, cuándo, dónde, por qué o cómo.
- **Tipo de la lista de citas**: las preguntas de este tipo citan o terminan un pasaje de la lista de citas del proyecto. Siempre son palabra por palabra.
- **Palabras del versículo (literal)**: la pregunta y la respuesta se llenan con el texto del versículo, y los editores no pueden cambiarlas sin desbloquearlas. Van con dos opciones más: **Puede empezar a mitad de versículo**, para que un editor haga clic en una palabra y el pasaje empiece ahí, y **Versículos que abarca**, de 1 a 3.
- **Alcance de la unicidad** y **Única en estas palabras**: qué tan pronto la pregunta debe señalar un solo lugar del texto (vea abajo).
- **Palabras de sus preguntas**: **Cualquier palabra**, o solo las palabras del versículo, y las preguntas con otras palabras pertenecen a otro tipo que usted elige. El editor ofrece entonces cambiar esa pregunta a ese tipo.
- **Texto fijo**: las palabras con que empieza cada pregunta del tipo, en el idioma del proyecto. Escriba `[reference]` donde va la referencia, o fórmela con `[book]`, `[chapter]` y `[verses]`. Por ejemplo, "Según [reference]," da "Según Juan 3:16,".
- **Regla**: cómo escribir este tipo. Los editores la ven, y la IA la sigue.
- **Ejemplos**: dos o tres preguntas bien escritas del tipo, con sus respuestas. Elija **Agregar un ejemplo** para cada una. Los editores pueden seguirlas, y la IA las usa al redactar.

La parte de las preguntas de cada tipo se fija en [Colecciones y metas](collections-and-targets.md).

### Alcance de la unicidad

Cada tipo comprueba que sus preguntas sean únicas. **Única en estas palabras** fija en cuántas palabras después de la introducción de la pregunta (su texto fijo, o una frase antes de una cita) debe volverse única. 0 no comprueba nada. **Alcance de la unicidad** dice única frente a qué:

- **Proyecto**: una serie de palabras que aparece una sola vez en el texto del proyecto.
- **Capítulo**: una serie de palabras que aparece una sola vez en su capítulo. Puede estar en otras partes del proyecto.
- **Versículo**: la pregunta solo debe diferir de las demás preguntas de este tipo en el mismo versículo.

## Rangos de versículos y reglas de la competencia

- **Rangos de versículos**: cómo escribe `[verses]` dos o más versículos en el texto fijo y en las recetas de citas, por ejemplo "16-17, 16-18" o "16 al 17, 16 al 18". Una referencia como Juan 3:16-17 conserva su guion.
- **Reglas de la competencia**: cómo toman el tiempo, juzgan y puntúan las apps las respuestas a las preguntas del proyecto en la práctica y en las competencias: el tiempo para responder, los puntos por una respuesta correcta y por una incorrecta, y qué cuenta como respuesta completa. Deje un cuadro vacío para usar los valores propios de las apps.

## Sus cambios y la organización

Un cambio que usted guarda se aplica al proyecto de inmediato. También pasa a los administradores de la organización para su revisión: al guardar se indica cuántos cambios esperan, y la página muestra "cambios esperan la revisión de la organización" con **Mostrar diferencias**. Cada parte que espera lleva **Por revisar**.

Los administradores aceptan su cambio para la organización, de modo que los proyectos nuevos empiezan con él y los demás pueden recibirlo, o lo mantienen solo en su proyecto. En los dos casos su proyecto lo sigue usando. Su parte está en [Revisión de estilo](../org-admins/style-review.md).

## Actualizar desde la organización

Cuando el estilo de la organización cambió desde que su proyecto lo tomó, una línea junto a **Actualizar desde la organización** dice qué cambió y cuándo. Para recibirlo:

1. Elija **Actualizar desde la organización**.
2. Elija una opción:
    - **Actualizar los tipos de este proyecto**: cada tipo que tiene su proyecto toma la versión de la organización, con la guía de estilo, los rangos de versículos y las formas de cita. No se agregan tipos.
    - **Sincronizar todo desde la organización**: lo mismo, y se agregan los tipos de la organización que su proyecto no tiene. El panel los nombra antes.

Una actualización reemplaza con el estilo de la organización sus cambios que aún esperan revisión; el panel lo dice antes de que usted elija. Un código de tipo que la organización renombró se renombra también en su proyecto. Si nada difiere, el botón le dice que no hay nada que actualizar.

## Recetas para generar citas

Un proyecto con lista de citas tiene **Recetas para generar citas** en la misma página. Cada pasaje de una lista que da al proyecto sus preguntas de cita se convierte en hasta tres preguntas, una por forma: **Cita**, **Termine** y **Termine y dé la referencia**. Para cada forma:

1. Márquela para crear preguntas en esa forma.
2. Elija el **Tipo** en que se convierte y, si los pasajes de varios versículos deben ser de otro tipo, **Tipo, varios versículos**.
3. Cambie **Texto, un versículo** y **Texto, varios versículos** si quiere; en blanco, se usa el texto estándar que se muestra.
4. Marque **Respuestas entre comillas** si las respuestas deben ir entre comillas.
5. Elija **Guardar**.

Estas formas son para el idioma de su proyecto. Como los demás cambios de estilo, un cambio aquí espera la revisión de la organización.

## La guía de estilo

El cuadro **Guía de estilo** guarda sus reglas para escribir preguntas, en lenguaje sencillo. Los editores la leen, y la IA la sigue al redactar y revisar. La guía es para el idioma del proyecto, y el paso de preparación **Guía de estilo** queda hecho cuando tiene texto.
