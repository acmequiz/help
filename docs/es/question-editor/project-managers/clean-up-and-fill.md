# Depurar, quitar, recortar y completar

Los pasos 2 a 5 de **Construir** dan forma a las preguntas con las que empezó: la IA las depura, usted quita los tipos que no quiere, recorta los versículos que tienen demasiadas y completa los que tienen muy pocas. Cada paso muestra lo que encontró antes de cambiar nada; repita cualquiera de ellos cuando la edición cambie las preguntas.

Estos pasos son para los administradores del proyecto, los administradores de la organización y ACME. Los pasos 3 a 5 están en la misma página Construir; **2 Depurar** tiene su propia página.

## 2 Depurar con IA

Depurar revisa las preguntas en busca de problemas. La IA corrige la redacción que puede, y quita un duplicado solo cuando ninguna nueva redacción lo salva; usted elige qué aplicar. Todo lo demás vuelve a los editores como trabajo por hacer. Los resultados vienen en tarjetas, una por cada tipo de hallazgo. La lista de pasos dice **Sin depurar** hasta la primera depuración.

1. Abra **2 Depurar**, o **Abrir Depurar** en la página Construir.
2. Arriba, elija cómo quedan las preguntas cambiadas en **Las preguntas cambiadas quedan**: **Aprobadas**, **Esperando aprobación** o **Retenidas para revisión**.
3. En **Qué preguntas**, elija **Todo el proyecto** o **Algunos capítulos**, y luego escoja los capítulos.
4. Deje marcada **Incluir la revisión de IA (ortografía y gramática, estilo, el texto del versículo, duplicados, palabras de salto)** para las correcciones de la IA. Sin ella, solo se hacen las revisiones gratuitas: preguntas que no se identifican pronto, preguntas que encajan en dos lugares, posibles duplicados y preguntas sin tipo.
5. Lea el costo. Con más de 100 preguntas, usted elige cuándo corre la IA:
    - **En segundo plano** (elegido para usted): a mitad de precio, resultados en un día. El trabajo va en lotes, uno por capítulo, y puede cerrar la página.
    - **Ahora**: un lote a la vez desde esta página; manténgala abierta hasta que termine.
6. Elija **Empezar en segundo plano** o **Empezar ahora** (**Revisar preguntas** para una revisión más pequeña).

!!! screenshot "clean-up-cost"
    Depurar antes de empezar: En segundo plano y Ahora con sus precios, y la asignación de IA que queda este mes.

Con la clave de IA de ACME, la página muestra la asignación de IA que queda este mes y lo que quedará después de esta revisión. Una revisión que no cabe se rechaza: depure menos capítulos, espere a que se renueve la asignación o pida a su administrador de la organización que agregue la clave de IA propia de la organización.

### Una revisión en segundo plano

Mientras una revisión espera, Depurar muestra quién la empezó, cuándo y cuántos lotes están hechos. **Mirar ahora** busca resultados; abrir la página también los busca. Cualquier administrador del proyecto puede traer una revisión en espera, sin importar quién la empezó. No puede empezar una segunda revisión mientras una espera. Cuando una revisión ha esperado un día, **Dejar de esperar** la suelta: lo que llegó, y los problemas de las revisiones gratuitas, pasan a ser la revisión.

### Trabajar con los resultados

**Lo que encontró la auditoría** tiene una tarjeta por cada tipo de hallazgo: **Gramática**, **Estilo**, **Texto del versículo**, **Palabras de salto**, **Duplicadas**, **Dos lugares** y **Sin tipo**, en ese orden, y solo las que tienen algo. Cada tarjeta dice cuántas encontró, cuántas traen una corrección lista y cuántas requieren la decisión de una persona: "4 encontradas · 2 con corrección · 2 requieren la decisión de una persona".

!!! screenshot "clean-up-cards"
    Lo que encontró la auditoría: una tarjeta por cada tipo de hallazgo, con sus cuentas y los botones de toda la tarjeta.

**Mostrar**, sobre las tarjetas, oculta los tipos que no quiere mirar. Última auditoría dice cuándo se hizo y quién la empezó; la auditoría se guarda mientras trabaja, así que salir de la página no pierde nada.

#### Abrir una tarjeta

Elija el nombre de una tarjeta, o la flecha a su lado, para ver sus preguntas. Las tarjetas **Duplicadas**, **Dos lugares**, **Sin tipo** y **Sin revisar** se abren solas, porque una persona tiene que leer cada una.

!!! screenshot "clean-up-card-open"
    La tarjeta Gramática abierta: cada corrección con la redacción anterior sobre la nueva, y luego las preguntas que requieren la decisión de una persona.

- Las correcciones van primero. Cada fila tiene una casilla (marcada quiere decir que se aplicará), el lugar y el tipo de la pregunta, la redacción anterior sobre la nueva y el motivo. Una eliminación está marcada **Quitar**, y una etiqueta como "También: Estilo" dice que otro tipo de hallazgo nombra la misma pregunta. **Elegir todos** y **Ninguno** marcan o desmarcan todas las filas de la tarjeta.
- **Requieren la decisión de una persona (N)** viene después: las preguntas donde la IA no pudo elegir, cada una con una **Nota** que dice por qué. Edite la nota si quiere; va al editor.
- Una fila marcada **Aún no creada** es una pregunta que todavía espera aprobación. El cambio de la IA para ella es solo una sugerencia, que se ve en su nota, así que decide su autor. Su nota espera en la tarjeta: la fila dice "Aún no se envía: su nota saldrá cuando se cree esta pregunta", y su casilla está desmarcada y no se puede marcar. No cuenta en **Enviar N a los editores**. Cuando se cree la pregunta, abra Depurar otra vez y la nota se podrá enviar.

#### Aplicar las correcciones de una tarjeta

1. Marque las correcciones que quiere. Deje sin marcar las demás.
2. Elija **Aplicar N correcciones** arriba en la tarjeta. En una tarjeta cerrada esto abre primero la tarjeta, para que vea cada antes y después; elija el botón otra vez para seguir.
3. La tarjeta pregunta en el mismo lugar, sin ventana: "¿Aplicar N correcciones (Gramática)?" Dice cómo quedan las preguntas cambiadas (la opción **Las preguntas cambiadas quedan** de arriba de la página) y, si hay una eliminación entre ellas, que la pregunta va a Reservadas y eliminadas (**Reserva y quitadas** en el menú), de donde se puede recuperar. Elija **Aplicar N correcciones** otra vez para confirmar, o **Cancelar**.

!!! screenshot "clean-up-apply"
    La tarjeta Gramática preguntando en el mismo lugar: ¿Aplicar 2 correcciones (Gramática)?, con Aplicar 2 correcciones y Cancelar.

#### Deshacer

Después de aplicar, la tarjeta dice cuándo se aplicó y como qué ("Aplicadas 7:31 AM como Aprobadas"), y aparece el botón **Deshacer: N correcciones (Gramática)**. Elíjalo y confirme: vuelve la redacción anterior, y las correcciones y los problemas de esas preguntas regresan a la tarjeta, marcados como antes. Una pregunta que alguien cambió después se deja como está y se muestra en la lista. Esto se ofrece hasta la primera publicación; el cambio también está en **Cambios recientes**, en Cambiar varias a la vez. Después de la primera publicación, un cambio hecho aquí pasa por aprobación como cualquier otro. Salir de la página olvida el botón Deshacer, pero no el cambio.

!!! screenshot "clean-up-undo"
    Después de aplicar: Aplicadas como Aprobadas, con el botón Deshacer.

#### Dos lugares

Una pregunta cuyas palabras encajan en dos lugares del texto no está mal. Cada fila tiene **Convertirla en Según** y, cuando encaja en dos a cuatro lugares, **Convertirla en Contexto**. Para toda la tarjeta a la vez, elija **Pasarlas a «Según»**; pregunta en el mismo lugar y no tiene botón Deshacer, porque cambia el tipo de cada pregunta.

#### Sin revisar

Cuando la IA no dio respuesta para un capítulo, **Sin revisar** lista ese capítulo. Nunca se envía a los editores: audite de nuevo.

#### Enviar el resto a los editores

Lo que debe decidir una persona va al editor asignado al capítulo (o al último autor de la pregunta), en Requieren atención con su nota, y se menciona al editor en la pregunta.

1. Marque los problemas que quiere enviar, en cada tarjeta, y edite sus notas.
2. Marque **Enviar también las correcciones que no aplicó, como sugerencias** para enviarlas también. Empieza sin marcar.
3. Elija **Enviar N a los editores**, debajo de las tarjetas. N cuenta las notas marcadas que pueden salir ahora, más las correcciones que no aplicó cuando la casilla de arriba está marcada. Una nota que espera a que se cree su pregunta no está en N; una línea bajo el botón dice cuántas esperan.

!!! screenshot "clean-up-send"
    La última tarjeta y, debajo de las tarjetas, la casilla y el botón Enviar.

Cuando todas las tarjetas están atendidas, la página dice "No queda nada de esta auditoría", con cuántas correcciones aplicó y cuántas envió. Salir mientras una auditoría corre en la página pregunta primero, porque esa auditoría se detiene.

## 3 Quitar tipos

Quitar tipos muestra lo que tiene el proyecto, **Por tipo** y **Por palabras iniciales** (las primeras palabras que comparten muchas preguntas). Úselo para quitar clases enteras de una vez, como todas las preguntas que empiezan con "Complete, en esencia".

1. Marque los tipos o los comienzos que no quiere. Para nombrar un comienzo usted mismo, escríbalo en **O preguntas que empiezan con**.
2. Elija **Quitar N** y confirme.

Las preguntas van a Quitadas, donde se pueden recuperar. Antes de la primera publicación se quitan de inmediato; después, cada eliminación pasa por aprobación. Una pregunta con un cambio en espera se queda.

## 4 Recortar hasta las metas

Recortar busca los versículos con más preguntas que su objetivo. Cada uno conserva el mejor conjunto (las proporciones de los tipos, sin casi duplicados, la mayor parte del versículo cubierta, sin señalar, primero las editadas), y el resto pasa a la Reserva: oculto pero guardado.

1. Mire la vista previa, por capítulo y versículo: cada pregunta está marcada **Conservar** o **A la Reserva**. Las preguntas de IA todavía pendientes de aceptación que no se conservan se rechazan.
2. Elija **Pasar N a la Reserva**.

Todo el recorte es un lote: **Deshacer (N)** trae de vuelta las mismas preguntas. También puede recuperar cualquier pregunta después desde **Reserva y quitadas** (vea [Cambiar varias a la vez](change-many.md)).

!!! screenshot "clean-up-trim"
    La vista previa de Recortar por capítulo y versículo, con Conservar y A la Reserva, sobre el botón Pasar a la Reserva.

## 5 Completar

Completar hace lo que le falta a cada versículo para sus metas, según las proporciones de los tipos, en todo el proyecto. Trabaja en este orden:

1. Primero vuelven las preguntas de la Reserva, tal como estaban.
2. Los tipos textuales que no son de cita se hacen a partir del texto del versículo, gratis.
3. La IA redacta el resto.

Antes hay que fijar las proporciones de los tipos, en **Colecciones y objetivos**; vea [Colecciones y metas](collections-and-targets.md).

Completar muestra cuántas preguntas faltan, en cuántos capítulos y lotes, y el precio de las dos formas:

- **Ahora**: tres lotes a la vez desde esta página; manténgala abierta hasta que termine. Elija **Completar ahora**. **Detener** lo detiene y conserva lo hecho.
- **En segundo plano**: a mitad de precio, listo en pocas horas. Elija **Enviar en segundo plano**; puede cerrar la página, y las preguntas aparecen en el editor cuando termina. **Mirar ahora** trae un completado terminado.

Cuando nada necesita la IA, no hay precio que elegir: Completar ofrece **Hacer N a partir del texto**, o **Recuperar N de la Reserva** cuando la Reserva sola cubre lo que falta. Las dos cosas no cuestan nada.

Cada pregunta que hace Completar entra en la lista de preguntas pendiente de aceptación: alguien acepta cada una (o la edita), y luego se revisa como siempre. Las preguntas hechas a partir del texto están marcadas **Del texto**. Rechazar una la elimina, y Completar no la vuelve a hacer desde ese comienzo.

## Entregar

Cuando las preguntas están listas, el último paso está en Equipo: **Entregar en Equipo** reparte entre los editores los capítulos que aún no tienen a nadie. Vea [Equipo](team.md).
