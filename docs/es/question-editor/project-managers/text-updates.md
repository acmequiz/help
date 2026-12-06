# Actualizaciones del texto

Cuando ACME trae una revisión más nueva del texto bíblico de una traducción, los proyectos en esa traducción pueden pasarse a ella. El administrador del proyecto revisa lo que cambió, con las preguntas de cada versículo cambiado, y luego aplica la actualización completa o la ignora.

Las actualizaciones del texto son para los administradores del proyecto, los administradores de la organización y ACME.

## Saber cuándo hay una lista

Cuando hay un texto más nuevo, un aviso dice **Hay una actualización del texto bíblico para este proyecto (2026-08-01 → 2026-10-15).**, con las fechas de las dos revisiones, y **Revisarla** abre la actualización. **Actualizaciones del texto**, en las herramientas de Construir, muestra un punto mientras espera.

De forma predeterminada nada cambia hasta que usted la aplica: a mitad de temporada el texto no debe cambiar para quienes ya tienen su material de estudio. Para que las actualizaciones se apliquen al llegar, marque **Aplicar automáticamente las actualizaciones del texto** en **Configuración del proyecto › General**. Está desactivado por defecto.

## Revisar y aplicar una actualización

1. Abra **Construir › Actualizaciones del texto**, o elija **Revisarla** en el aviso. La página nombra el texto más nuevo y el que usa el proyecto, y cuenta los versículos cambiados y las preguntas en ellos.
2. Mire cada versículo cambiado: **Texto anterior / nuevo** lado a lado, y **Preguntas del versículo**. Cada pregunta dice qué le hará la actualización:
    - **Regenerada**: una pregunta de cita generada, hecha de nuevo con el texto nuevo.
    - **Revisar**: una pregunta textual o una cita editada a mano, señalada para que usted la revise.
    - **Nota**: otra pregunta del versículo; recibe una nota.
3. Elija **Aplicar actualización**, lea la confirmación y confirme. Los editores ven el texto nuevo de inmediato, y las aplicaciones lo reciben con la próxima publicación. No se puede deshacer.

![Una actualización del texto lista para aplicar: los versículos cambiados, el texto anterior y el nuevo, con sus preguntas.](../../assets/es/text-updates-review.png)

Cuando una revisión no cambia el texto de ningún versículo, solo el formato (títulos, notas o etiquetas), la página lo dice: aplicarla no cambia ninguna pregunta.

Para seguir con el texto actual, elija **Ignorar**. El aviso desaparece hasta que llegue una revisión más nueva, y todavía puede aplicar esta más tarde.

## Revisar las preguntas después

Después de una actualización, la página enumera las **N preguntas por revisar tras una actualización del texto**. **Revisar** significa que la redacción textual puede ya no coincidir con el texto; **Nota** significa que el versículo cambió y la pregunta puede estar bien. Corrija en el editor las que lo necesiten, luego márquelas y elija **Marcar las seleccionadas como revisadas**, o **Marcar todas como revisadas**.

## Que la IA actualice las preguntas

En lugar de revisar cada pregunta a mano, la IA puede comparar el texto anterior y el nuevo de cada versículo cambiado y proponer correcciones:

1. En **Que la IA actualice las preguntas por revisar**, elija **Que la IA actualice estas preguntas**. El editor muestra cuántas preguntas son y el costo.
2. Con más de 100 preguntas, elija cuándo corre: en segundo plano, a mitad de precio y con resultados en un día, o ahora, mientras espera. Cada opción muestra su precio.
3. Elija **Empezar**.

Las correcciones de la IA llegan como conjuntos de cambios: **Ver cambios** abre cada uno en el editor, donde usted lo aplica, y luego pasa por la aprobación habitual. Los lotes en segundo plano vuelven cuando abre la página de nuevo.

Después de copiar desde otra traducción (vea [Construir y Comenzar](build-start.md)), la misma herramienta aparece como **Actualizar las preguntas de KJV a NIV** (los códigos de las dos traducciones), para cada pregunta copiada. Cuando termine, elija **Ya terminé; ocultar esto**.
