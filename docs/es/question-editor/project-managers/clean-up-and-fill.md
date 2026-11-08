# Depurar, quitar, recortar y completar

Los pasos 2 a 5 de **Construir** dan forma a las preguntas con las que empezó: la IA las depura, usted quita los tipos que no quiere, recorta los versículos que tienen demasiadas y completa los que tienen muy pocas. Cada paso muestra lo que encontró antes de cambiar nada; repita cualquiera de ellos cuando la edición cambie las preguntas.

Estos pasos son para los administradores del proyecto, los administradores de la organización y ACME. Los pasos 3 a 5 están en la misma página Construir; **2 Depurar** tiene su propia página.

## 2 Depurar con IA

Depurar revisa las preguntas en busca de problemas. La IA corrige la redacción que puede, y quita un duplicado solo cuando ninguna nueva redacción lo salva; usted elige qué aplicar. Todo lo demás vuelve a los editores como trabajo por hacer. La lista de pasos dice **Sin depurar** hasta la primera depuración.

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

- **Correcciones y eliminaciones (N)**: cada corrección muestra la nueva redacción, y una eliminación está marcada **Quitar**. Marque las que quiera y elija **Aplicar N cambios**. Una pregunta que encaja en dos lugares se puede cambiar con **Convertirla en Según** o **Convertirla en Contexto**.
- **Problemas para los editores (N)**: cada uno va al editor asignado a su capítulo (o al último autor de la pregunta) en Necesita atención, con su nota. Edite una **Nota** si quiere y luego elija **Enviar N a los editores**. Marque **Enviar también las correcciones que no aplicó, como sugerencias** para enviarlas también.

La revisión se guarda mientras trabaja, así que salir de la página no pierde nada. Salir mientras una revisión corre en la página pregunta primero, porque esa revisión se detiene.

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
