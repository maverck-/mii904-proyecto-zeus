# Guion de exposición: ZEUS etapa 2

**Versión para ensayo, 2-12-2026.** Sigue las 12 láminas principales de la presentación. Exposición grupal de 25 minutos, más 10 de defensa. Cada lámina indica quién expone y cuánto dura; los tiempos son orientativos y se ajustan después de cronometrar en voz alta. El texto en bloques de cita se dice y coincide con las notas del orador de la presentación; las indicaciones en cursiva son acciones.

## Lámina 1. Recomendación

**Maverick · 1:00**

> Buenos días. Les presentamos nuestra propuesta para recuperar ZEUS en los próximos noventa días.
>
> Al mes seis, y a ocho semanas de Black Friday, el proyecto muestra mejoras en el negocio, gasta más de lo previsto y tiene riesgos abiertos en seguridad, inventario y carga.
>
> Lo que recomendamos es concentrar el trabajo en seguridad, inventario, pedidos y la integración con el WMS, y preparar una campaña acotada al volumen que logremos probar. Para financiarlo pedimos hasta mil quinientos millones, que se liberan por tramos según la evidencia. La inteligencia artificial y las ampliaciones no esenciales quedan para la revisión del día noventa.
>
> Partimos por el diagnóstico.

## Lámina 2. Diagnóstico

**Maverick · 2:30**

> El directorio ya decidió la base: mantener ERP y WMS, sumar APIs y gestión de pedidos, y avanzar por incrementos. Nuestra tarea es recuperar la ejecución sobre esa base.
>
> En lo financiero, el presupuesto es de mil trescientos cincuenta millones. A esta fecha esperábamos completar trabajo por setecientos ochenta. Completamos trabajo valorado en seiscientos cincuenta, y ese trabajo costó ochocientos diez. O sea, llevamos ciento sesenta millones de sobrecosto, vamos atrasados y cada peso gastado rinde cerca de ochenta centavos de lo planificado.
>
> En capacidad, la campaña espera cuatro veces el tráfico habitual, y hoy la plataforma empieza a degradarse sobre dos coma siete veces.
>
> En el negocio hay avances. La cancelación por falta de stock baja de siete coma ocho a cinco coma cuatro por ciento, y la preparación de pedidos, de siete coma dos a cinco coma una horas. Las metas son menos de dos por ciento y menos de tres horas.
>
> ¿Qué explica esto? Vemos tres causas que se refuerzan entre sí. La primera es el dato de inventario: el ERP sincroniza cada ocho a quince minutos y la actualización del WMS viene con cuatro semanas de atraso. La segunda es la calidad: con cincuenta y dos por ciento de pruebas automatizadas, el diecinueve por ciento del esfuerzo se va en retrabajo. La tercera es la coordinación: el jefe de proyecto y el dueño de producto discuten prioridades, Arquitectura demora sus respuestas, Seguridad llega tarde y Operaciones siente que la solución no considera la realidad de las tiendas.
>
> La coordinación condiciona a las otras dos, así que Bryam parte por ella.

## Lámina 3. Gobierno y equipos

**Bryam · 3:00**

> Para ordenar la coordinación proponemos tres cambios.
>
> El primero es una sola lista de recuperación. El dueño de producto ordena el trabajo dentro de los límites que fije el comité, y el jefe de proyecto integra costo, dependencias y calendario. Si entre ambos aparece un desacuerdo que cambia el alcance o el costo, lo resuelve el sponsor al día hábil siguiente, a partir de opciones y una recomendación.
>
> El segundo es traer a los especialistas desde el inicio. Arquitectura y Seguridad participan en la definición de cada cambio y se comprometen a responder decisiones acotadas en dos días hábiles, con un suplente. Si el plazo vence, el bloqueo sube al comité con su impacto. Además, Operaciones y Logística validan cada cambio por turno y por tienda, ya que son quienes van a operar la campaña.
>
> El tercero es la cadencia de seguimiento. Nos coordinamos a diario, revisamos el costo a término cada semana y los beneficios cada quince días. El comité se reúne en las puertas de decisión y cuando se activa una alerta crítica. Recibe el estado antes de la reunión, para que ese tiempo se use en decidir. A la PMO le seguimos entregando el porcentaje de avance, y le sumamos el trabajo aceptado, los riesgos, los bloqueos y la previsión de cierre.
>
> Con los proveedores del WMS y de eventos y caché, el jefe de proyecto y Compras piden una fecha confirmada en el día siete, y los pagos se hacen contra hitos aceptados. Si un proveedor no cumple, el caso sube al comité con su impacto.
>
> Sobre el equipo, vienen ocho semanas exigentes. Proponemos reservar capacidad para corregir en cada sprint, limitar el trabajo en curso y planificar turnos de soporte con relevos para la campaña, para cerrar sin depender de horas extra sostenidas.
>
> Por último, el CISO y Operaciones mantienen la facultad de detener una salida insegura o que no se pueda operar.

## Lámina 4. Riesgos

**Alejandro · 2:30**

> Con esa forma de decidir, pasamos a los riesgos. Identificamos diez y los ordenamos por probabilidad e impacto. Como el caso no trae frecuencias, la probabilidad la calificamos como equipo, a partir de hechos ya observados al mes seis.
>
> Los cinco primeros, en rojo, pueden impedir que salgamos a campaña de forma segura. El de mayor exposición es la carga, porque la plataforma se degrada sobre dos coma siete veces y esperamos cuatro. Le sigue la vulnerabilidad de autorización en la API, que el pentest ya confirmó. Después viene el inventario que llega con hasta quince minutos de retraso, y que hoy se refleja en un cinco coma cuatro por ciento de cancelaciones. Completan el grupo el atraso del WMS, que todavía no tiene fecha nueva, y los secretos, configuraciones y registros expuestos.
>
> Los otros cinco afectan costo, plazo o beneficio: la eficiencia de costo de cero coma ochenta, la calidad de las entregas, la coordinación, la adopción en tiendas y una eventual entrada de la inteligencia artificial antes de la campaña.
>
> Para cada riesgo definimos un dueño, una señal que activa la decisión y una respuesta. Por ejemplo, en el WMS el dueño es el jefe de proyecto junto con Compras. La señal es que en el día siete el proveedor no confirme una entrega compatible para el día veintiocho. Si eso pasa, cambiamos la secuencia o reducimos la cobertura de campaña antes de seguir gastando.
>
> Después de cada respuesta revisamos el riesgo que queda y quién lo acepta.

## Lámina 5. Ciberseguridad y cumplimiento

**Alejandro · 2:00**

> Ahora, las condiciones de salida en seguridad y datos.
>
> En la API comprobamos quién puede acceder a cada operación y a cada recurso. Después de corregir, repetimos las pruebas de autorización, incluidos los intentos que deben ser rechazados, y el CISO da su conformidad.
>
> En paralelo rotamos los secretos afectados, corregimos la configuración y dejamos en los registros solo los datos necesarios, conservando la trazabilidad para investigar incidentes. Con el área legal y el responsable de datos revisamos si hubo acceso indebido y qué obligaciones de comunicación aplican.
>
> Para los pedidos, la condición es cero pedidos perdidos o duplicados sin conciliar. Lo comprobamos con pruebas de reserva simultánea, vencimiento y reintentos, y antes del día cuarenta y nueve ensayamos la reversión con soporte por turno.
>
> El CISO exige mitigar los riesgos críticos antes de salir. Como criterio del equipo, bloqueamos cualquier defecto que comprometa seguridad, pagos o pedidos. La meta de hasta dos defectos críticos que van a ver en el tablero sirve para el seguimiento general, y un defecto bloqueante detiene su flujo aunque estemos dentro de esa meta.

## Lámina 6. Desempeño y calidad

**Maverick · 3:00**

> Veamos ahora el desempeño y la calidad.
>
> Para ZEUS, calidad significa que cada pedido prometido se pueda reservar, pagar, preparar y entregar con stock real, de forma segura y recuperable. Con esa definición ordenamos las métricas en cuatro tipos, y cada una habilita una decisión.
>
> Las de proyecto son la eficiencia de costo, de cero coma ochenta, y la de plazo, de cero coma ochenta y tres. Con ellas decidimos los tramos, la línea base y el alcance.
>
> Las de flujo son el tiempo de entrega, de dieciséis días con meta de ocho, y el retrabajo, de diecinueve por ciento con meta bajo ocho. Para bajarlos limitamos el trabajo en curso, medimos aparte la espera de aprobaciones y del WMS, y reservamos capacidad para corregir en cada sprint.
>
> Las de tecnología deciden la salida. La disponibilidad del piloto es noventa y nueve coma uno por ciento, con meta de noventa y nueve coma nueve, así que sumamos tiendas solo con monitoreo y recuperación probados. Los despliegues fallidos están en doce por ciento, con meta bajo cinco, y si uno falla lo revertimos. Tenemos nueve defectos críticos y la meta es dos o menos: un crítico en pedidos o pagos bloquea ese flujo. Y la automatización de pruebas está en cincuenta y dos por ciento, con meta de ochenta, empezando por inventario, reserva, pago y devolución.
>
> Las de negocio deciden cuándo ampliar cobertura, y las vemos con los beneficios.
>
> Antes de ampliar cualquier funcionalidad pasamos cinco puertas: seguridad, datos y pedidos, carga, operación en tienda y finanzas. Y una entrega está terminada cuando tiene aceptación, pruebas de riesgo, evidencia de controles, observabilidad con alertas, soporte y recuperación. En el día siete fijamos cómo se mide cada indicador, y en el día noventa evaluamos las metas.

## Lámina 7. Finanzas y forecast

**Rogelio · 1:30**

> Gracias, Maverick. Paso a los números.
>
> Gastamos ochocientos diez millones en trabajo presupuestado en seiscientos cincuenta, una eficiencia de cero coma ochenta. Con eso estimamos cuánto costaría terminar todo el alcance original. Si el trabajo restante volviera al costo presupuestado, serían mil quinientos diez millones. Si mantenemos la eficiencia actual, cerca de mil seiscientos ochenta. Y al sumar los ciento diez de eventos y caché, esas cifras suben a mil seiscientos veinte y mil setecientos noventa y dos.
>
> Para cerrar dentro de los mil trescientos cincuenta aprobados, el trabajo restante tendría que hacerse con una eficiencia de uno coma treinta, cerca de treinta por ciento más eficiente que lo planificado. Hasta ahora llevamos cero coma ochenta, así que proponemos cambiar la línea base.

## Lámina 8. Propuesta financiera

**Rogelio · 2:00**

> Para decidir cuánto financiar, estimamos los recursos por perfil, jornadas y tarifa. El trabajo protegido suma cuatrocientos sesenta y seis coma cinco millones, bajo el techo de quinientos cincuenta que fijamos para ese trabajo. Incluye seguridad, inventario, pedidos, pruebas, operación y coordinación. Los ciento cincuenta de ampliaciones no esenciales quedan fuera del alcance financiado.
>
> Con los ochocientos diez gastados, ciento diez de eventos y caché y treinta de provisión, la previsión llega a mil cuatrocientos dieciséis coma cinco. Pedimos autorizar hasta mil quinientos, y los ochenta y tres coma cinco de diferencia solo se usan si el comité los libera.
>
> Las tarifas y la disponibilidad de las personas son supuestos de planificación. Revisamos la carga de cada semana y separamos la guardia de campaña del desarrollo. Si esas condiciones cambian, volvemos a estimar.
>
> Los tramos autorizan hasta doscientos sesenta en el día siete, trescientos cuarenta en el catorce y sesenta en el cuarenta y dos. El saldo de eventos y caché se paga contra hitos aceptados; si su prueba falla, esos noventa quedan retenidos y estimamos la alternativa.
>
> Para el seguimiento comparamos cada semana el valor de lo entregado y aceptado con su costo. Si durante dos semanas seguidas esa relación baja de cero coma noventa y cinco, revisamos el plan. Si el costo previsto supera mil quinientos o aparece un bloqueo crítico, lo escalamos de inmediato.

## Lámina 9. Beneficios

**Rogelio · 2:00**

> ¿Y qué recibe la empresa por esta inversión? Los cinco indicadores de negocio mejoran y ninguno alcanza todavía su meta. La cancelación por falta de stock baja de siete coma ocho a cinco coma cuatro por ciento, con meta bajo dos. La exactitud de inventario sube de noventa y uno a noventa y cinco por ciento. La preparación baja de siete coma dos a cinco coma una horas, los pedidos a tiempo suben cinco puntos y el NPS, seis.
>
> Los dueños de estos beneficios están en el negocio: Logística se hace cargo de la exactitud y de los pedidos a tiempo, Operaciones de la preparación y de la adopción en tiendas, y Comercial de la cancelación y del NPS.
>
> La hipótesis de valor se mantiene: con stock confiable esperamos menos cancelaciones y una preparación más rápida. La medimos como una cadena: lo que entregamos, cuánto se adopta, qué cambia en la operación, qué beneficio produce y cuánto valor neto deja. Para la adopción proponemos dos indicadores: la proporción de pedidos elegibles que pasan por el nuevo flujo y la proporción de turnos con personal formado.
>
> El caso no trae volumen, margen ni costo por pedido, así que el retorno en pesos queda pendiente hasta tener esos datos. En el día siete fijamos poblaciones y ventanas comparables, y en el día noventa el comité revisa la mejora sobre esa base.

## Lámina 10. Alternativas

**Alejandro · 2:00**

> Antes de llegar a las decisiones, les mostramos las alternativas que evaluamos y cuál recomendamos.
>
> En la campaña, la base es una campaña acotada al volumen que logremos probar: hasta dos veces la carga habitual si la prueba lo confirma, con una fila de hasta sesenta segundos para el exceso. La completa, a cuatro veces, solo va si los días cuarenta y dos y cuarenta y nueve lo demuestran, y si falla seguridad o carga, la diferimos.
>
> En inventario, recomendamos eventos y caché por ciento diez millones, si en el día catorce reflejan los movimientos reales en dos minutos o menos. Si fallan, retenemos los noventa restantes y probamos un circuito propio con unidades separadas y reserva controlada, con una previsión de mil trescientos cuarenta coma nueve y menos cobertura. Si tampoco funciona, retiramos ese flujo.
>
> En alcance, mantenerlo completo costaría entre mil seiscientos veinte y mil setecientos noventa y dos, y cerrar en mil trescientos cincuenta exigiría una eficiencia de uno coma treinta. Recomendamos el alcance reducido, con una previsión de mil cuatrocientos dieciséis coma cinco.
>
> Para el asistente de inteligencia artificial evaluamos las cinco salidas. Incorporarlo o experimentar antes de la campaña le quita capacidad a seguridad e inventario, y con stock atrasado podría ofrecer productos sin disponibilidad. Rechazarlo abandona una hipótesis comercial útil. Recomendamos postergarlo y reformular el caso para el día noventa, con beneficio, datos conciliados, costo y controles.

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
> Quinto, diferir el asistente de inteligencia artificial, reformulado para el día noventa, y las ampliaciones no esenciales.
>
> Y sexto, medir cada semana el costo a término y la eficiencia, y cada quince días los beneficios, con un dueño para cada indicador.
>
> En concreto, les pedimos aprobar hasta mil quinientos millones, ciento cincuenta sobre el presupuesto vigente, con menor alcance y autorizaciones por tramos. La previsión por recursos es de mil cuatrocientos dieciséis coma cinco, y la diferencia la libera el comité solo si hace falta.

## Lámina 12. Plan de 90 días

**Bryam · 2:00**

> Y así se ordenan los noventa días, contados desde el mes seis.
>
> En la primera semana contenemos la vulnerabilidad, clasificamos los defectos y confirmamos la fecha del WMS. En el día siete el comité aprueba el alcance y el primer tramo.
>
> Entre los días ocho y cuarenta y dos construimos eventos y caché, con la prueba de captura en el día catorce, que libera el segundo tramo. El WMS debe estar compatible cerca del día veintiocho. Si se atrasa o falla la captura, probamos el circuito propio de campaña, con unidades separadas y reserva controlada. Si tampoco funciona, retiramos el flujo afectado.
>
> En el día cuarenta y dos decidimos el tamaño de la campaña, y en el cuarenta y nueve, después de la aceptación integrada, decidimos si salimos. Abrimos de forma gradual entre los días cincuenta y cincuenta y dos, congelamos cambios y llegamos a Black Friday cerca del día cincuenta y seis.
>
> Desde ahí estabilizamos, y en el día noventa revisamos valor, costo y el caso reformulado de inteligencia artificial. Muchas gracias; quedamos atentos a sus preguntas.

## Anexos A a F

*Láminas de respaldo. No se exponen; se muestran en la defensa si preguntan por cálculos, gobierno, riesgos, protocolos o presupuesto. Las respuestas preparadas están en [notas_defensa.md](notas_defensa.md).*

## Antes de presentar

- Ensayar en voz alta con cronómetro, sobre todo las láminas 3, 6 y 10, que son las más cargadas.
- Abrir el deck en modo presentación y probar quién avanza las láminas al compartir pantalla.
- Acordar los relevos: quien termina deja la lámina siguiente en pantalla y nombra a quien sigue.
