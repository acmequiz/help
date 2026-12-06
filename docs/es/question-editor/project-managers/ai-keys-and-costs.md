# Claves de IA y costos

Cada tarea de IA del editor (revisiones, borradores, el chat, las revisiones por lotes, Completar, Depurar, las importaciones) se paga con una clave de IA. Esta página dice qué clave paga, cómo agregar la suya y cuánto cuesta una ejecución antes de empezarla.

## Qué clave se usa

El editor toma la primera clave que encuentra, en este orden:

1. **Su propia clave**, si guardó una en su configuración. Su trabajo con IA se cobra a ella, con los modelos que usted elija.
2. **La clave de la organización**, si un administrador de la organización guardó una. El trabajo con IA de la organización se cobra a ella.
3. **La clave de ACME**, hasta un límite mensual para cada organización. Cuando una organización tiene su propia clave, el límite deja de aplicarse.

Las claves se guardan cifradas. Una vez guardada, de una clave solo se muestran sus últimos 4 caracteres, a cualquier persona.

Para ver qué claves usa su proyecto, abra **Configuración del proyecto › IA**. **Qué clave se usa** muestra su propia clave y, para los administradores de la organización, la de la organización. **Su Configuración** y **Página de la organización** lo llevan a donde se guarda cada una.

## El gasto de este mes

Debajo de las claves, **Gasto en IA de este proyecto este mes** muestra el total y el número de llamadas, una barra con cuánto del límite de ACME se ha usado, el gasto **Por clave** y, en **Por tarea**, lo que costó cada tarea (como **Revisión al escribir**, **Borradores**, **Chat** y **Revisión por lotes**). Los administradores de la organización ven lo mismo para toda la organización en la página de la organización: vea [IA y seguridad](../org-admins/ai-and-security.md).

![Configuración › IA: Qué clave se usa y luego el gasto de este mes del proyecto.](../../assets/es/ai-keys-spend.png)

## Agregar su propia clave

1. Abra **Configuración** y busque **Mis claves de IA**.
2. Elija **Agregar una clave**.
3. En **Proveedor**, elija el proveedor: Anthropic, OpenAI, OpenRouter, Google Gemini o xAI Grok.
4. Pegue la clave en **Clave de API** y, si quiere, póngale un nombre en **Etiqueta (opcional)**.
5. Elija sus modelos ahora o después (vacío usa los predeterminados del proveedor) y elija **Guardar clave**.

La clave que guarda es la que está en uso: su interruptor **Preguntas** está activado. Puede guardar varias claves, incluso varias de un proveedor; active **Preguntas** en la que quiera, y las demás se detienen.

El menú ⋯ de cada clave tiene:

- **Modelos**: un modelo para todas las tareas, o uno por tarea. Los modelos que ACME verificó están marcados; los demás los juzga usted. Elija **Guardar modelos**.
- **Probar**: hace una llamada corta y dice cuánto costó.
- **Copiar**: otra configuración de la misma clave, para probar otros modelos.
- **Cambiar nombre** y **Eliminar**.

**Verificado** está activado cuando ACME verificó todos los modelos que usa la clave.

## En segundo plano o ahora

Las ejecuciones grandes de IA dicen cuánto costarán antes de empezar, y muchas ofrecen dos formas de correr:

- **En segundo plano**: se envía al servicio en segundo plano del proveedor de IA, a mitad de precio. Puede cerrar la página; los resultados llegan cuando están listos, en pocas horas (hasta 24 en una revisión por lotes).
- **Ahora**: corre mientras usted espera, a precio completo; mantenga la página abierta hasta que termine.

Por ejemplo:

- **Completar** muestra **Ahora** con «Unos 3,10 US$ · unos 4 minutos» y **En segundo plano** con «Unos 1,55 US$ · listo en pocas horas», y luego **Completar ahora** o **Enviar en segundo plano**. Mientras un completado en segundo plano espera, lo dice, y **Mirar ahora** trae lo que ya está hecho.
- **Depurar** muestra «Unos 0,80 US$ en segundo plano o unos 1,60 US$ ahora», y luego **Empezar en segundo plano** o **Empezar ahora**.
- Una **Revisión por lotes** de más de 100 preguntas ofrece hacerla por lotes a mitad de precio o ahora, cada opción con su costo.

Vea [Depurar y Completar](clean-up-and-fill.md). Si el proveedor de su clave no tiene servicio en segundo plano a mitad de precio, la ejecución se hace ahora.

## Cuando se acaba el límite

Con la clave de ACME, una ejecución que el límite restante del mes no alcanza a cubrir se rechaza antes de gastar nada. El editor dice cuánto necesita la ejecución y cuánto queda, y qué puede hacer: ejecutar menos capítulos, esperar a que el límite se renueve el mes siguiente, o pedir al administrador de su organización que agregue la clave propia de la organización.
