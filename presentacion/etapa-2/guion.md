# Guion de exposición: ZEUS etapa 2

**Versión para ensayo, 4-12-2026.** Sigue las 12 láminas principales de la presentación. La exposición dura cerca de 20 minutos, dentro de los 25 disponibles, más 10 de defensa. Cada lámina indica quién expone y cuánto dura; los tiempos son orientativos y se ajustan después de cronometrar en voz alta. El texto en bloques de cita se dice y coincide con las notas del orador de la presentación; las indicaciones en cursiva son acciones. Lo subrayado marca dónde poner el énfasis.

## Lámina 1. Recomendación

**Maverick · 1:00**

> Buenos días. Les presentamos nuestra propuesta para recuperar ZEUS en los próximos noventa días.
>
> Al mes seis, y a ocho semanas del Black Friday, el proyecto muestra mejoras en el negocio, gasta más de lo previsto y tiene riesgos abiertos en seguridad, inventario y carga.
>
> Recomendamos concentrar el trabajo en seguridad, inventario, pedidos y la integración con el WMS, y preparar una <ins>campaña acotada al volumen que logremos probar</ins>.
>
> Para financiarlo pedimos <ins>hasta mil quinientos millones</ins>, que se liberan por tramos según la evidencia. La inteligencia artificial y las ampliaciones no esenciales quedan para la revisión del día noventa.
>
> Partimos por el diagnóstico.

## Lámina 2. Diagnóstico

**Maverick · 2:00**

> El directorio ya decidió la base: mantener ERP y WMS, sumar APIs y gestión de pedidos, y avanzar por incrementos. Nuestra tarea es recuperar la ejecución sobre esa base.
>
> En lo financiero, a esta fecha esperábamos completar trabajo por setecientos ochenta millones. Completamos trabajo valorado en seiscientos cincuenta, y ese trabajo costó ochocientos diez. O sea, llevamos <ins>ciento sesenta millones de sobrecosto</ins>, vamos atrasados y cada peso gastado rinde cerca de ochenta centavos de lo planificado.
>
> En capacidad, la campaña espera cuatro veces el tráfico habitual, y hoy la plataforma empieza a degradarse sobre <ins>dos coma siete veces</ins>.
>
> En el negocio hay avances. La cancelación por falta de stock baja de siete coma ocho a cinco coma cuatro por ciento, con meta bajo dos.
>
> ¿Qué explica esto? Vemos tres causas que se refuerzan entre sí.
>
> La primera es el dato de inventario: el ERP sincroniza cada ocho a quince minutos y la actualización del WMS viene con cuatro semanas de atraso. La segunda es la calidad: con cincuenta y dos por ciento de pruebas automatizadas, el diecinueve por ciento del esfuerzo se va en retrabajo.
>
> La tercera es la coordinación: el jefe de proyecto y el dueño de producto discuten prioridades, Arquitectura y Seguridad llegan tarde, y Operaciones siente que la solución no considera la realidad de las tiendas.
>
> La coordinación <ins>condiciona a las otras dos</ins>, así que Bryam parte por ella.

## Lámina 3. Gobierno y equipos

**Bryam · 2:15**

> Para ordenar la coordinación proponemos tres cambios.
>
> El primero es una sola lista de recuperación. El dueño de producto ordena el trabajo dentro de los límites que fije el comité, y el jefe de proyecto integra costo, dependencias y calendario. Si entre ambos aparece un desacuerdo que cambia el alcance o el costo, <ins>lo resuelve el sponsor al día hábil siguiente</ins>.
>
> El segundo es traer a los especialistas desde el inicio. Arquitectura y Seguridad responden decisiones acotadas <ins>en dos días hábiles, con un suplente</ins>, y si el plazo vence, el bloqueo sube al comité. Operaciones y Logística validan cada cambio por turno y por tienda, ya que son quienes van a operar la campaña.
>
> El tercero es la cadencia de seguimiento. Nos coordinamos a diario, revisamos el costo a término cada semana y los beneficios cada quince días. El comité se reúne en las puertas de decisión y ante una alerta crítica, y recibe el estado antes, para usar la reunión en decidir. A la PMO le sumamos, al porcentaje de avance, el trabajo aceptado, los riesgos, los bloqueos y la previsión de cierre.
>
> Con los proveedores del WMS y de eventos y caché pedimos una fecha confirmada en el día siete, y los pagos se hacen contra hitos aceptados.
>
> Para el equipo vienen ocho semanas exigentes. Reservamos capacidad para corregir en cada sprint y planificamos turnos de soporte con relevos para la campaña, sin depender de horas extra sostenidas.
>
> Y el CISO y Operaciones mantienen la facultad de detener una salida insegura o que no se pueda operar.

## Lámina 4. Riesgos

**Alejandro · 1:45**

> Con esa forma de decidir, pasamos a los riesgos. Identificamos diez y los ordenamos por probabilidad e impacto. Como el caso no trae frecuencias, la probabilidad la calificamos como equipo, a partir de hechos ya observados al mes seis.
>
> Los cinco en rojo <ins>pueden impedir que salgamos a campaña de forma segura</ins>. El de mayor exposición es la carga, porque la plataforma se degrada sobre dos coma siete veces y esperamos cuatro. Le sigue la vulnerabilidad de autorización en la API, que el pentest ya confirmó.
>
> Después vienen el inventario que llega con hasta quince minutos de retraso, el atraso del WMS, que todavía no tiene fecha nueva, y los secretos, configuraciones y registros expuestos. Los otros cinco riesgos afectan costo, plazo o beneficio.
>
> Para cada riesgo definimos un dueño, una señal y una respuesta. En el WMS, por ejemplo, el dueño es el jefe de proyecto junto con Compras. Si en el día siete el proveedor no confirma una entrega compatible para el día veintiocho, cambiamos la secuencia o reducimos la cobertura de campaña <ins>antes de seguir gastando</ins>.
>
> Después de cada respuesta revisamos el riesgo que queda y quién lo acepta.

## Lámina 5. Ciberseguridad y cumplimiento

**Alejandro · 1:30**

> Ahora, las condiciones de salida en seguridad y datos.
>
> En la API comprobamos quién puede acceder a cada operación y a cada recurso. Después de corregir, repetimos las pruebas de autorización, incluidos los intentos que deben ser rechazados, y el CISO da su conformidad.
>
> En paralelo rotamos los secretos afectados, corregimos la configuración y dejamos en los registros solo los datos necesarios, conservando la trazabilidad. Con el área legal y el responsable de datos revisamos si hubo acceso indebido y qué obligaciones de comunicación aplican.
>
> En pedidos, la condición es <ins>cero pedidos perdidos o duplicados sin conciliar</ins>. Lo comprobamos con pruebas de reserva simultánea, vencimiento y reintentos, y antes del día cuarenta y nueve ensayamos la reversión.
>
> El CISO exige mitigar los riesgos críticos antes de salir. Como criterio del equipo, cualquier defecto que comprometa seguridad, pagos o pedidos <ins>bloquea su flujo</ins>, aunque estemos dentro de la meta general de hasta dos críticos.

## Lámina 6. Desempeño y calidad

**Maverick · 2:15**

> Veamos ahora el desempeño y la calidad.
>
> Para ZEUS, calidad significa que cada pedido prometido se pueda reservar, pagar, preparar y entregar con stock real, de forma segura y recuperable. Con esa definición ordenamos las métricas en cuatro tipos, y cada una habilita una decisión.
>
> Las de proyecto, la eficiencia de costo y la de plazo, deciden los tramos, la línea base y el alcance.
>
> Las de flujo son el tiempo de entrega y el retrabajo. Para bajarlos limitamos el trabajo en curso, medimos aparte la espera de aprobaciones y del WMS, y reservamos capacidad para corregir.
>
> Las de tecnología deciden la salida, y <ins>hoy ninguna cumple su meta</ins>. Por eso sumamos tiendas solo con monitoreo y recuperación probados, y si un despliegue falla, lo revertimos. Un defecto crítico en pedidos o pagos bloquea ese flujo. Y la automatización de pruebas, hoy en cincuenta y dos por ciento, crece primero en inventario, reserva, pago y devolución.
>
> Las de negocio deciden cuándo ampliar cobertura, y las vemos con los beneficios.
>
> Antes de ampliar cualquier funcionalidad pasamos <ins>cinco puertas</ins>: seguridad, datos y pedidos, carga, operación en tienda y finanzas.
>
> Una entrega está terminada cuando tiene aceptación, pruebas de riesgo, evidencia de controles, observabilidad con alertas, soporte y recuperación. En el día siete fijamos cómo se mide cada indicador, y en el día noventa evaluamos las metas.

## Lámina 7. Finanzas y forecast

**Rogelio · 1:15**

> Gracias, Maverick. Paso a los números.
>
> Gastamos ochocientos diez millones en trabajo presupuestado en seiscientos cincuenta, una eficiencia de cero coma ochenta. Con eso estimamos cuánto costaría terminar el alcance original.
>
> Si el trabajo restante volviera al costo presupuestado, serían <ins>mil quinientos diez millones</ins>. Si mantenemos la eficiencia actual, cerca de mil seiscientos ochenta. Y al sumar los ciento diez de eventos y caché, esas cifras suben a mil seiscientos veinte y mil setecientos noventa y dos.
>
> Para cerrar dentro de los mil trescientos cincuenta aprobados, el trabajo restante tendría que hacerse con una <ins>eficiencia de uno coma treinta</ins>. Hasta ahora llevamos cero coma ochenta, así que proponemos cambiar la línea base.

## Lámina 8. Propuesta financiera

**Rogelio · 1:45**

> Para decidir cuánto financiar, estimamos los recursos por perfil, jornadas y tarifa. El trabajo protegido suma cuatrocientos sesenta y seis coma cinco millones, bajo el techo de quinientos cincuenta que fijamos para ese trabajo. Incluye seguridad, inventario, pedidos, pruebas, operación y coordinación. Los ciento cincuenta de ampliaciones no esenciales quedan fuera.
>
> Con los ochocientos diez gastados, ciento diez de eventos y caché y treinta de provisión, la previsión llega a <ins>mil cuatrocientos dieciséis coma cinco</ins>. Pedimos autorizar hasta mil quinientos, y los ochenta y tres coma cinco de diferencia <ins>solo se usan si el comité los libera</ins>.
>
> Las tarifas y la disponibilidad de las personas son supuestos de planificación. Si cambian, volvemos a estimar.
>
> Los tramos autorizan hasta doscientos sesenta en el día siete, trescientos cuarenta en el catorce y sesenta en el cuarenta y dos. El saldo de eventos y caché se paga contra hitos aceptados; si su prueba falla, esos noventa quedan retenidos.
>
> Cada semana comparamos el valor de lo aceptado con su costo. Si esa relación baja de cero coma noventa y cinco durante dos semanas seguidas, revisamos el plan. Si la previsión supera mil quinientos o aparece un bloqueo crítico, lo escalamos de inmediato.

## Lámina 9. Beneficios

**Rogelio · 1:30**

> ¿Y qué recibe la empresa por esta inversión? Los cinco indicadores de negocio mejoran y <ins>ninguno alcanza todavía su meta</ins>. La cancelación por falta de stock baja de siete coma ocho a cinco coma cuatro por ciento, y la preparación, de siete coma dos a cinco coma una horas. La exactitud de inventario, los pedidos a tiempo y el NPS también suben.
>
> Cada beneficio tiene un dueño en el negocio: Logística, Operaciones o Comercial.
>
> La hipótesis de valor se mantiene: con stock confiable esperamos menos cancelaciones y una preparación más rápida. La medimos como una cadena, desde lo que entregamos y cuánto se adopta hasta el valor neto que deja.
>
> El caso no trae volumen, margen ni costo por pedido, así que <ins>el retorno en pesos queda pendiente hasta tener esos datos</ins>. En el día siete fijamos poblaciones y ventanas comparables, y en el día noventa el comité revisa la mejora sobre esa base.

## Lámina 10. Alternativas

**Alejandro · 1:45**

> Antes de llegar a las decisiones, les mostramos las alternativas que evaluamos y cuál recomendamos.
>
> En la campaña, la base es una campaña acotada al volumen que logremos probar: hasta dos veces la carga habitual, con una fila de hasta sesenta segundos para el exceso. La completa, a cuatro veces, <ins>solo va si los días cuarenta y dos y cuarenta y nueve lo demuestran</ins>.
>
> En inventario, recomendamos eventos y caché por ciento diez millones, si en el día catorce reflejan los movimientos reales en dos minutos o menos. Si fallan, probamos un circuito propio con unidades separadas y reserva controlada, con menos cobertura. Si tampoco funciona, retiramos ese flujo.
>
> En alcance, recomendamos reducirlo, porque el alcance completo supera los mil quinientos.
>
> Para el asistente de inteligencia artificial evaluamos cinco salidas. Incorporarlo o experimentar antes de la campaña le quita capacidad a seguridad e inventario, y con stock atrasado podría ofrecer productos sin disponibilidad. Rechazarlo abandona una hipótesis comercial útil. <ins>Recomendamos postergarlo</ins> y reformular el caso para el día noventa.

## Lámina 11. Decisiones

**Bryam · 1:30**

> Con esas alternativas sobre la mesa, estas son las seis decisiones que les pedimos.
>
> Primero, mantener la arquitectura modular, con ERP y WMS.
>
> Segundo, cambiar la forma de decidir: una lista única, especialistas desde el inicio, campaña acotada como base y financiamiento por tramos.
>
> Tercero, detener la exposición del flujo vulnerable, cualquier liberación que falle un control crítico y el contrato de eventos y caché si no supera la prueba del día catorce.
>
> Cuarto, acelerar el cierre de seguridad, la prueba de carga, la integración con el WMS y las pruebas de inventario y pedidos.
>
> Quinto, diferir el asistente de inteligencia artificial y las ampliaciones no esenciales.
>
> Y sexto, medir cada semana el costo a término y cada quince días los beneficios, con un dueño para cada indicador.
>
> En concreto, les pedimos aprobar <ins>hasta mil quinientos millones, ciento cincuenta sobre el presupuesto vigente</ins>, con menor alcance y autorizaciones por tramos.

## Lámina 12. Plan de 90 días

**Bryam · 1:30**

> Y así se ordenan los noventa días, contados desde el mes seis.
>
> En la primera semana contenemos la vulnerabilidad, clasificamos los defectos y confirmamos la fecha del WMS. En el día siete el comité aprueba el alcance y el primer tramo.
>
> Entre los días ocho y cuarenta y dos construimos eventos y caché. La prueba del día catorce libera el segundo tramo, y el WMS debe estar compatible cerca del día veintiocho. Si el WMS se atrasa o falla la captura, pasamos al circuito propio de campaña.
>
> En el día cuarenta y dos decidimos el tamaño de la campaña, y en el cuarenta y nueve, después de la aceptación integrada, <ins>decidimos si salimos</ins>. Abrimos de forma gradual entre los días cincuenta y cincuenta y dos, congelamos cambios y llegamos al Black Friday cerca del día cincuenta y seis.
>
> Desde ahí estabilizamos, y en el día noventa revisamos valor, costo y el caso reformulado de inteligencia artificial.
>
> Muchas gracias; quedamos atentos a sus preguntas.

## Anexos A a F

*Láminas de respaldo. No se exponen; se muestran en la defensa si preguntan por cálculos, gobierno, riesgos, protocolos o presupuesto. Las respuestas preparadas están en [notas_defensa.md](notas_defensa.md).*

## Antes de presentar

- Ensayar en voz alta con cronómetro, sobre todo las láminas 3, 6 y 10, que son las más cargadas.
- Abrir el deck en modo presentación y probar quién avanza las láminas al compartir pantalla.
- Acordar los relevos: quien termina deja la lámina siguiente en pantalla y nombra a quien sigue.
