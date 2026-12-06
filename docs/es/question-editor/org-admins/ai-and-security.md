# IA y seguridad

Como administrador de la organización, usted decide qué clave de IA paga el trabajo de su organización, ve cuánto gasta e inicia sesión con un segundo paso que protege a la organización.

## La clave de IA de la organización

Abra la página de la organización y su pestaña **IA** (**Organización › IA**). Solo los administradores de la organización la ven.

Sin clave propia, el trabajo con IA de la organización usa la clave de ACME, hasta un límite mensual. Con su propia clave, su trabajo con IA se cobra a esa clave, con los modelos que elija, y el límite deja de aplicarse. La clave propia de una persona sigue teniendo prioridad para su propio trabajo.

1. En **Claves de IA de la organización**, elija **Agregar una clave**.
2. Elija el **Proveedor**, pegue la clave en **Clave de API** y, si quiere, póngale un nombre en **Etiqueta (opcional)**.
3. Elija **Guardar clave**. Queda en uso para las preguntas de la organización de inmediato (su interruptor **Preguntas** está activado).

Las claves se guardan cifradas, y solo se muestran sus últimos 4 caracteres. Modelos, Probar, Copiar, Cambiar nombre y Eliminar funcionan como en su propia clave: vea [Claves de IA y costos](../project-managers/ai-keys-and-costs.md).

### Una tarea con su propia clave

Con dos o más claves de la organización guardadas, la tarjeta también muestra **La clave de cada tarea**: una fila para cada tarea de IA (**Revisión al escribir**, **Borradores**, **Chat**, **Revisión por lotes** e **Importaciones**), cada una con **La clave en uso** hasta que usted elige para ella una de las claves de la organización. Una tarea dada a una clave usa el modelo de esa clave para ella; las demás tareas usan la clave cuyo interruptor **Preguntas** está activado. Bajo las filas, una línea atenuada nombra cada tarea que ha dado a otra clave. Cómo funciona, paso a paso: [Dar una tarea a otra clave](../project-managers/ai-keys-and-costs.md#dar-una-tarea-a-otra-clave).

![Organización › IA: las claves de la organización con La clave de cada tarea debajo.](../../assets/es/ai-and-security-org-job-keys.png)

Los administradores del proyecto que no son administradores de la organización no ven la clave de la organización. En **Configuración del proyecto › IA** de su proyecto ven su propia clave y lo que gasta el proyecto.

## Lo que gasta la organización

La misma pestaña muestra **Gasto en IA este mes**: el total y el número de llamadas, cuánto del límite de ACME se ha usado, el gasto **Por clave** (**Claves propias de las personas**, **La clave de la organización**, **La clave de ACME**) y, en **Por tarea**, lo que costó cada tarea. El administrador de cada proyecto ve lo mismo para un proyecto en su **Configuración del proyecto › IA**.

![Organización › IA: el gasto de este mes y luego las claves de IA de la organización.](../../assets/es/ai-and-security-org-ai.png)

## Verificación en dos pasos

Los administradores de la organización inician sesión en dos pasos: después del código por correo, un código de una app de autenticación. Usted la configura la primera vez que inicia sesión como administrador, y guarda 10 códigos de recuperación por si pierde su teléfono. Cómo funciona, paso a paso: [Iniciar sesión](../start/sign-in.md).

## El registro de actividad

El editor guarda un registro de las acciones hechas en su organización y sus proyectos: quién hizo qué y cuándo. Las entradas solo se agregan, nunca se cambian. El registro todavía no tiene una página en el editor.
