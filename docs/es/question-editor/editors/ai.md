# La IA en el editor

La IA le ayuda mientras escribe: revisa lo que guarda, redacta preguntas para usted y responde preguntas sobre el proyecto en un chat. Nada de lo que sugiere cambia una pregunta hasta que usted, o el equipo, lo acepta.

El trabajo de la IA se paga con una clave de IA: la suya si tiene una; si no, la de su organización; si no, la de ACME, dentro de un límite mensual. Vea [Claves de IA y costos](../project-managers/ai-keys-and-costs.md).

## La pestaña Agente de IA

El panel derecho del editor tiene una pestaña **Agente de IA** con cuatro vistas: **Chat**, **Revisiones**, **Borradores** y **Cambios**. Una cifra muestra cuántos hay abiertos en cada una, y un punto marca la vista que tiene algo nuevo.

## Revisiones al escribir

Cuando guarda una pregunta, la IA la revisa frente al versículo y el estilo del proyecto. Lo que merezca una segunda mirada aparece en **Revisiones**, con su clase: **Gramática**, **Respuesta**, **Referencia**, **Regla del tipo**, **Estilo**, **Salto anticipado** o **Duplicada**.

1. Abra **Agente de IA › Revisiones**. **Mis revisiones** muestra las suyas; **De todos**, las del equipo.
2. En cada una, elija **Usar esto** para guardar la corrección de la IA como una edición, o **Sugerir una corrección** para pedirle una antes.
3. Elija **Descartar** para quitar una de la lista.

La corrección que usa se guarda como su edición y espera aprobación como cualquier cambio.

Para desactivar sus revisiones, abra **Configuración** y, en **IA**, desmarque **Revisar las preguntas mientras escribo**. Solo se detienen las suyas; las de los demás siguen.

## Redactar con IA

1. Haga clic en un versículo del texto bíblico.
2. Elija **Redactar con IA**, sobre las preguntas.
3. Fije **Desde el versículo** y **Hasta el versículo**, o elija **Todo el capítulo**.
4. Elija **Elegir tipos** e indique cuántas quiere de cada tipo; luego elija **Redactar 6**.

Los borradores aparecen en **Agente de IA › Borradores**. Todavía no se guarda nada: elija **Usar** para poner un borrador en el formulario, cámbielo como quiera y guárdelo como su propia pregunta. **Descartar** quita un borrador y **Descartar todos** los quita todos. Puede redactar hasta 20 a la vez, en 10 versículos como máximo.

Con **Completar con IA** en lugar de **Elegir tipos**, la IA completa los versículos hasta sus metas: las preguntas nuevas van directo a la lista, marcadas como preguntas de IA pendientes de aceptación. Abra una, edítela si quiere y elija **Aceptar** para enviarla a aprobación, o **Rechazar** para eliminarla.

![El diálogo Redactar preguntas con los versículos elegidos y una cantidad para cada tipo.](../../assets/es/ai-draft.png)

## Preguntar a la IA en el chat

**Agente de IA › Chat** es su propia conversación con la IA sobre este proyecto: pídale que busque preguntas débiles o duplicadas, que revise la cobertura o que haga cambios.

1. Escriba en **Pregunte a la IA…** y elija **Enviar**. Mientras trabaja, **Detener** termina la respuesta.
2. Cuando la IA propone cambios, la respuesta los muestra como un conjunto de cambios: elija **Revisar** para verlo, o **Aplicar los 5**. Si solo describe los cambios, **Convertir en un conjunto de cambios** le pide uno.
3. **Nueva conversación** borra esta conversación y empieza de nuevo; elija **Borrarla** para confirmar.

## Conjuntos de cambios

Un conjunto de cambios son varios cambios que la IA propone juntos, desde el chat, una revisión por lotes o un completado. Esperan en **Agente de IA › Cambios** hasta que alguien los aplica.

1. Abra el conjunto. Cada pregunta muestra su cambio marcado palabra por palabra.
2. Desmarque **Incluir este cambio** en los que no quiere.
3. Elija **Aplicar 3 cambios**. Los cambios pasan a ser ediciones pendientes, con las reglas de aprobación habituales del proyecto. **Cancelar este conjunto** lo descarta sin aplicar nada.

Un editor puede aplicar hasta 50 preguntas en un conjunto. Un conjunto de más de 10 preguntas necesita la aprobación de otro editor para cada cambio, aunque el proyecto no la requiera.

Después de aplicarlo, **Retirar pendientes** retira los cambios que todavía esperan aprobación, y **Revertir** devuelve lo que se aprobó a como estaba, como ediciones pendientes nuevas.

## Revisión por lotes

Los administradores del proyecto pueden pedir a la IA que revise capítulos enteros, o las preguntas que muestran los filtros, de una vez. La empiezan con **Revisión por lotes** en **Agente de IA › Cambios** y eligen qué **Buscar**: **Casi duplicadas**, **Huecos de cobertura**, **Desvíos de estilo** o **Discrepancias con el texto**. Lo que encuentra llega a **Cambios** como conjuntos de cambios, para que cualquiera los revise y aplique.

Una revisión grande puede correr en segundo plano a mitad de precio, con resultados en 24 horas. Mientras espera, muestra **En espera**; sus resultados llegan cuando alguien abre el editor. Vea [Claves de IA y costos](../project-managers/ai-keys-and-costs.md).

## Cuando la IA no puede trabajar

Si el límite que queda este mes no alcanza para una ejecución, el editor la rechaza antes de gastar nada y dice qué hacer: elegir menos versículos o capítulos, esperar a que el límite se renueve el mes siguiente, o pedir al administrador de su organización que agregue la clave de IA propia de la organización. Otros mensajes avisan cuando el proveedor de IA está ocupado o rechazó una clave; inténtelo de nuevo en un momento, o avise a su administrador del proyecto.
