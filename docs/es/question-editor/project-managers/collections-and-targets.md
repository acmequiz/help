# Colecciones y metas

Las colecciones agrupan las preguntas de un proyecto según su uso. Las metas indican cuántas preguntas son suficientes. Ambas están en **Configuración del proyecto › Colecciones y metas**.

Los administradores del proyecto y los administradores de la organización cambian esta pestaña. Los editores ven la misma pestaña, solo para lectura, en la barra lateral, como **Colecciones y metas**. Cambie lo que necesite y elija **Guardar** al pie de la página. Mientras el proyecto está bloqueado después de su última publicación, la pestaña espera hasta que se planifique otra publicación (vea [Publicaciones](releases.md)).

## Fijar la meta del proyecto

En **Metas**:

1. En **Objetivo del proyecto**, elija cómo contar: **Total de preguntas** (5000 al principio), repartidas por igual entre los versículos, o **Por versículo**, con **Preguntas por versículo**. El cuadro muestra a cuánto equivale el otro número, por ejemplo «Unas 6 por versículo en 830 versículos».
2. Fije la **Marca de “exceso”**: un versículo muestra ▲ cuando sus preguntas alcanzan su meta más este número.

Las preguntas aprobadas y las nuevas en espera de aprobación cuentan para el versículo al que se refieren. Las preguntas quitadas y las de cita no cuentan. Cada cambio se registra, y los conteos de todo el proyecto se recalculan al instante.

Cada hito también puede tener su propia meta para sus capítulos. Se fija con el hito en la página Publicar; si queda vacía, es la meta del proyecto repartida por versículos. El progreso respecto de las metas está en el Resumen (vea [Progreso](progress.md)).

## Fijar un porcentaje para cada tipo de pregunta

En **Tipos de pregunta** puede dar a cada tipo un porcentaje de las preguntas del proyecto. Un total de 100 % es lo más claro; los porcentajes se toman unos respecto de otros. Los tipos de cita no aparecen, porque las preguntas de cita no cuentan. Cuando el estilo de la organización sugiere un porcentaje, aparece debajo del cuadro.

La redacción con IA y el tipo sugerido apuntan a estos porcentajes. Un tipo por debajo se muestra como aviso, nunca como color del versículo.

**Tipo seleccionado para preguntas nuevas** elige el tipo con el que empieza una pregunta nueva, o **Ninguno**.

## Colecciones

Cada pregunta está en exactamente una colección, con un nombre según el uso de sus preguntas: por ejemplo Estudio, Práctica, Local, Distrito, Oficial o Torneo.

1. En **Colecciones**, elija **Agregar una colección** y escriba su **Nombre**.
2. Elija un **Color**, o déjelo en **Automático**. Las flechas suben o bajan una colección en la lista.
3. Elija su **Disponibilidad** (vea abajo).
4. Para dar un mínimo a las colecciones, elija **Mínimos de colección en**: **Número de preguntas** o **Porcentaje del objetivo del proyecto**. Luego complete **Cantidad mínima** o **Mínimo (% del objetivo)** para cada una.
5. En **Colección para preguntas nuevas**, elija adónde van las preguntas nuevas. Los editores pueden cambiarla en cada pregunta.

![La tarjeta Colecciones con tres colecciones, su disponibilidad y sus mínimos, y Colección para preguntas nuevas.](../../assets/es/collections-and-targets-collections.png)

Si no hay colección para preguntas nuevas, las preguntas nuevas quedan **Sin asignar**. Las preguntas sin asignar nunca se sirven a las aplicaciones, y las preguntas aprobadas sin colección impiden publicar el proyecto.

**Eliminar** quita una colección de la lista al guardar. Sus preguntas quedan sin asignar.

## Colecciones abiertas y restringidas

La **Disponibilidad** de cada colección es una de estas:

- **Abierta**: sus preguntas van a las aplicaciones con cada publicación.
- **Restringida**: sus preguntas nunca van a las aplicaciones. Solo van a los directores de torneo a quienes usted dé acceso (vea abajo).
- **Restringida hasta una fecha**: restringida hasta la fecha de **Hasta**, y luego publicada.

Una colección restringida hasta una fecha se publica en esa fecha, a medianoche en la zona horaria del administrador del proyecto, o antes con **Publicar ahora** en la página Publicar. Nunca se publica antes de la primera publicación del proyecto, y se publica aunque el proyecto esté bloqueado. Publicarla y cambiar su fecha se hace en la página Publicar; vea [Publicaciones](releases.md).

## Acceso de torneo

La tarjeta **Acceso de torneo** da a los directores de torneo las preguntas publicadas de colecciones restringidas, por correo, hasta una fecha de fin. La ven los administradores del proyecto y de la organización; los editores no. Los directores descargan una lista de preguntas o un archivo de Excel con su nombre al pie (vea [Conjuntos de torneo](../tournament-directors/tournament-sets.md)). Los archivos ya descargados no se pueden recuperar.

### Dar acceso a una persona

1. Elija **Dar acceso**. El botón aparece cuando el proyecto tiene guardada una colección restringida.
2. Elija las **Colecciones** (solo restringidas), escriba el **Correo** y elija el **Último día**: a más tardar, la fecha «Archivar el» del proyecto.
3. Si quiere, agregue una **Nota**, de una línea, como el nombre de un distrito.
4. Elija **Dar acceso**. El director recibe un correo con un enlace a sus conjuntos de torneo.

Una dirección tiene un solo acceso por proyecto: para darle más, cambie su fecha o revóquelo primero.

![La tarjeta Acceso de torneo con dos directores, su estado y sus descargas, y un código de acceso.](../../assets/es/collections-and-targets-access.png)

### Estados

- **Esperando el primer inicio de sesión**: el director todavía no ha iniciado sesión.
- **Activo**: ya inició sesión, y el conjunto está en su página Conjuntos de torneo.
- **Terminado**: el último día ya pasó.
- **Revocado**: usted u otro administrador lo revocó; debajo del estado se ve quién y cuándo.
- **Caducado**: alguien usó un código pero no inició sesión en 7 días. Dé acceso de nuevo si todavía lo necesita.

**Descargas** muestra cuántas veces se descargó el conjunto, y cuándo fue la última.

### Cambiar, enviar de nuevo o revocar

Abra el menú al final de la fila:

- **Cambiar fecha** mueve el último día, nunca después de la fecha «Archivar el» del proyecto.
- **Enviar de nuevo** vuelve a enviar el correo al director, hasta 3 veces al día.
- **Revocar** termina el acceso de inmediato: el conjunto sale de su página Conjuntos de torneo.

Archivar el proyecto termina todos los accesos.

Si un director elimina su cuenta, el acceso con el que nunca inició sesión se quita de la lista. El acceso que usó aparece **Revocado**, con «Cuenta eliminada» y la fecha debajo. Su correo se queda solo donde descargó un conjunto, como su registro de quién tiene esos archivos, hasta que se elimine el proyecto.

### Códigos de acceso

Un solo código puede servir a varios directores. En **Códigos de acceso**:

1. Elija **Crear un código**.
2. Elija las **Colecciones**, el número de **Personas** (de 1 a 200), el **Último día** y una **Nota** opcional, y elija **Crear un código**.
3. **Su código de acceso** muestra el código. Es la única vez que se muestra: elija **Copiar código** y luego **Listo**.
4. Dé el código a los directores con la dirección que muestra el cuadro. Cada uno lo escribe con su correo y recibe un correo para iniciar sesión.

La fila de cada código muestra cuántos lugares están ocupados, como **3 de 20 usados**, y su estado: **Activo**, **Agotado**, **Terminado** o **Revocado**. Un uso sin inicio de sesión en 7 días caduca y deja libre su lugar. Cada persona que usa un código aparece en la lista de arriba, con **Con el código …4F2K** debajo de su nombre.

**Revocar** impide que alguien use el código desde ahora. El acceso ya dado con él sigue: revóquelo uno por uno.
