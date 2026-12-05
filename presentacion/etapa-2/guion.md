# Guion de exposición: ZEUS etapa 2

**Versión para ensayo, 4-12-2026.** Sigue las 12 láminas principales de la presentación. La exposición dura cerca de 20 minutos, dentro de los 25 disponibles, más 10 de defensa. Cada lámina indica quién expone y cuánto dura; los tiempos son orientativos y se ajustan después de cronometrar en voz alta. El texto en bloques de cita se dice y coincide con las notas del orador de la presentación; las indicaciones en cursiva son acciones. Lo subrayado marca dónde poner el énfasis.

## Lámina 1. Recomendación

**Maverick · 1:00**

> Buenos días. Les presentamos nuestra propuesta para recuperar ZEUS en los próximos 90 días.
>
> Al mes 6, y a 8 semanas del Black Friday, el proyecto muestra mejoras en el negocio, gasta más de lo previsto y tiene riesgos abiertos en seguridad, inventario y carga.
>
> Por lo mismo recomendamos concentrar el trabajo en estas áreas, y preparar una <ins>campaña acotada al volumen que logremos probar</ins>.
>
> Para financiarlo pedimos <ins>hasta 1.500 millones</ins>, que se liberan por tramos según la evidencia. La inteligencia artificial y las ampliaciones no esenciales quedan para la revisión del día 90.
>
> Comencemos por el diagnóstico.

## Lámina 2. Diagnóstico

**Maverick · 2:00**

> El directorio ya decidió la base: mantener ERP y WMS, sumar APIs y gestión de pedidos, y avanzar por incrementos. Nuestra tarea es recuperar la ejecución sobre esa base.
>
> En lo financiero, a esta fecha esperábamos completar trabajo por 780 millones. Completamos trabajo valorado en 650, y ese trabajo costó 810. O sea, llevamos <ins>160 millones de sobrecosto</ins>, vamos atrasados y de cada 100 pesos que gastamos, obtenemos trabajo por cerca de 80.
>
> En capacidad, la campaña espera 4 veces el tráfico habitual, y hoy la plataforma empieza a degradarse sobre <ins>2,7 veces</ins>.
>
> En el negocio hay avances. La cancelación por falta de stock bajó de 7,8% a 5,4%, con meta bajo 2%.

*Clic: aparecen las tres causas.*

> ¿Qué explica esto? Vemos tres causas que se refuerzan entre sí.
>
> La primera es el dato de inventario: el ERP sincroniza cada 8 a 15 minutos y la actualización del WMS viene con 4 semanas de atraso. La segunda es la calidad: la automatización de pruebas está en 52% y el retrabajo, en 19%.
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
> El segundo es traer a los especialistas desde el inicio. Arquitectura y Seguridad responden decisiones acotadas <ins>en 2 días hábiles, con un suplente</ins>, y si el plazo vence, el bloqueo sube al comité. Operaciones y Logística validan cada cambio por turno y por tienda, ya que son quienes van a operar la campaña.
>
> El tercero es la cadencia de seguimiento, que ven en esta barra de los 90 días. Nos coordinamos a diario, revisamos el costo a término cada semana y los beneficios cada 15 días. El comité se reúne en las puertas de decisión y ante una alerta crítica. Recibe el estado por adelantado, para que la reunión se dedique a decidir. A la PMO le sumamos, al porcentaje de avance, el trabajo aceptado, los riesgos, los bloqueos y la previsión de cierre.
>
> Con los proveedores del WMS y de eventos y caché pedimos una fecha confirmada en el día 7, y los pagos se hacen contra hitos aceptados.
>
> Para el equipo vienen 8 semanas exigentes. Reservamos capacidad para corregir en cada sprint y planificamos turnos de soporte con relevos para la campaña, sin depender de horas extra sostenidas.
>
> Y el CISO y Operaciones mantienen la facultad de detener una salida insegura o que no se pueda operar.

## Lámina 4. Riesgos

**Alejandro · 1:45**

> Con esa forma de decidir, pasamos a los riesgos. Identificamos diez y los ordenamos por probabilidad e impacto. Como el caso no trae frecuencias, la probabilidad la calificamos como equipo, a partir de hechos ya observados al mes 6.
>
> Los cinco en rojo <ins>pueden impedir que salgamos a campaña de forma segura</ins>. El de mayor exposición es la carga, porque la plataforma se degrada sobre 2,7 veces y esperamos 4. Le sigue la vulnerabilidad de autorización en la API, que el pentest ya confirmó.
>
> Después vienen el inventario que llega con hasta 15 minutos de retraso, el atraso del WMS, que todavía no tiene fecha nueva, y los secretos, configuraciones y registros expuestos. Los otros cinco riesgos afectan costo, plazo o beneficio.
>
> Para cada riesgo definimos un dueño, una señal y una respuesta. En el WMS, por ejemplo, el dueño es el jefe de proyecto junto con Compras. Si en el día 7 el proveedor no confirma una entrega compatible para el día 28, cambiamos la secuencia o reducimos la cobertura de campaña <ins>antes de seguir gastando</ins>.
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
> En pedidos, la condición es <ins>cero pedidos perdidos o duplicados sin conciliar</ins>. Lo comprobamos con pruebas de reserva simultánea, vencimiento y reintentos, y antes del día 49 ensayamos la reversión.
>
> El CISO exige mitigar los riesgos críticos antes de salir. Como criterio del equipo, cualquier defecto que comprometa seguridad, pagos o pedidos <ins>bloquea su flujo</ins>, aunque estemos dentro de la meta general de hasta 2 críticos.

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
> Las de tecnología deciden la salida, y <ins>hoy ninguna cumple su meta</ins>. Por eso sumamos tiendas solo con monitoreo y recuperación probados, y si un despliegue falla, lo revertimos. Un defecto crítico en pedidos o pagos bloquea ese flujo. Y la automatización de pruebas, hoy en 52%, crece primero en inventario, reserva, pago y devolución.
>
> Las de negocio deciden cuándo ampliar cobertura, y las vemos con los beneficios.
>
> Antes de ampliar cualquier funcionalidad pasamos <ins>cinco puertas</ins>: seguridad, datos y pedidos, carga, operación en tienda y finanzas.
>
> Una entrega está terminada cuando tiene aceptación, pruebas de riesgo, evidencia de controles, observabilidad con alertas, soporte y recuperación. En el día 7 fijamos cómo se mide cada indicador, y en el día 90 evaluamos las metas.

## Lámina 7. Finanzas y forecast

**Rogelio · 1:15**

> Gracias, Maverick. Paso a los números.
>
> Gastamos 810 millones en trabajo presupuestado en 650, una eficiencia de 0,80. Con eso estimamos cuánto costaría terminar el alcance original.
>
> Si el trabajo restante volviera al costo presupuestado, serían <ins>1.510 millones</ins>. Si mantenemos la eficiencia actual, cerca de 1.680. Y al sumar los 110 de eventos y caché, esas cifras suben a 1.620 y 1.792. En todos los escenarios, terminar el alcance original supera el máximo de 1.500.
>
> Para cerrar dentro de los 1.350 aprobados, el trabajo restante tendría que hacerse con una <ins>eficiencia de 1,30</ins>. Hasta ahora llevamos 0,80, así que proponemos cambiar la línea base.

## Lámina 8. Propuesta financiera

**Rogelio · 2:00**

> Para decidir cuánto financiar, estimamos los recursos por perfil, jornadas y tarifa. El trabajo protegido suma 466,5 millones, bajo el techo de 550 que fijamos para ese trabajo. Incluye seguridad, inventario, pedidos, pruebas, operación y coordinación, para hasta 10 tiendas elegibles, un centro de distribución y dos familias de productos. Los 150 de ampliaciones no esenciales quedan fuera.
>
> Con los 810 gastados, 110 de eventos y caché y 30 de provisión, la previsión llega a <ins>1.416,5</ins>. Pedimos autorizar hasta 1.500, y los 83,5 de diferencia <ins>solo se usan si el comité los libera</ins>.
>
> Las tarifas, la disponibilidad de las personas y una mejor eficiencia son supuestos de planificación. Esperamos esa mejora porque habrá menos trabajo en paralelo, menos retrabajo y decisiones más rápidas. Si se mantiene la eficiencia histórica, la estimación sube a 1.501 millones sin contar la provisión, y eso activa una revisión inmediata.
>
> Los tramos autorizan hasta 260 en el día 7, 340 en el 14 y 60 en el 42. El saldo de eventos y caché se paga contra hitos aceptados; si su prueba falla, esos 90 quedan retenidos.
>
> Cada semana comparamos el valor de lo aceptado con su costo. Si esa relación baja de 0,95 durante 2 semanas seguidas, revisamos el plan. Si la previsión supera 1.500 o aparece un bloqueo crítico, lo escalamos de inmediato.

## Lámina 9. Beneficios

**Rogelio · 1:15**

> ¿Y qué recibe la empresa por esta inversión? Los cinco indicadores de negocio mejoran y <ins>ninguno alcanza todavía su meta</ins>. La cancelación por falta de stock baja de 7,8% a 5,4%, y la preparación, de 7,2 a 5,1 horas. La exactitud de inventario, los pedidos a tiempo y el NPS también suben.
>
> Cada beneficio tiene un dueño en el negocio: Logística, Operaciones o Comercial.
>
> La hipótesis de valor se mantiene: con stock confiable esperamos menos cancelaciones y una preparación más rápida. La medimos como una cadena, desde lo que entregamos y cuánto se adopta hasta el valor neto que deja.
>
> El caso no trae volumen, margen ni costo por pedido, así que <ins>el retorno en pesos queda pendiente hasta tener esos datos</ins>. En el día 7 fijamos poblaciones y ventanas comparables, y en el día 90 el comité revisa la mejora sobre esa base.

## Lámina 10. Alternativas

**Alejandro · 1:45**

> Antes de llegar a las decisiones, les mostramos las alternativas que evaluamos y cuál recomendamos.
>
> En la campaña, la base es una campaña acotada al volumen que logremos probar: hasta 2 veces la carga habitual, con una fila de hasta 60 segundos para el exceso. Si la fila se llena, dejamos de admitir nuevas compras y registramos los rechazos y abandonos. La completa, a 4 veces, <ins>solo va si los días 42 y 49 lo demuestran</ins>.
>
> En inventario, recomendamos eventos y caché por 110 millones, si en el día 14 reflejan los movimientos reales en 2 minutos o menos. Si fallan, probamos un circuito propio con unidades separadas y reserva controlada, con menos cobertura. Si tampoco funciona, retiramos ese flujo.
>
> En alcance, recomendamos reducirlo, porque el alcance completo supera los 1.500.
>
> Para el asistente de inteligencia artificial evaluamos cinco salidas. Incorporarlo o experimentar antes de la campaña le quita capacidad a seguridad e inventario, y con stock atrasado podría ofrecer productos sin disponibilidad. Rechazarlo abandona una hipótesis comercial útil. <ins>Recomendamos postergarlo</ins> y reformular el caso para el día 90.

## Lámina 11. Decisiones

**Bryam · 1:30**

> Con esas alternativas sobre la mesa, estas son las seis decisiones que les pedimos.
>
> Primero, mantener la arquitectura modular, con ERP y WMS.
>
> Segundo, cambiar la forma de decidir: una lista única, especialistas desde el inicio, campaña acotada como base y financiamiento por tramos.
>
> Tercero, detener la exposición del flujo vulnerable, cualquier liberación que falle un control crítico y el contrato de eventos y caché si no supera la prueba del día 14.
>
> Cuarto, acelerar el cierre de seguridad, la prueba de carga, la integración con el WMS y las pruebas de inventario y pedidos.
>
> Quinto, diferir el asistente de inteligencia artificial y las ampliaciones no esenciales.
>
> Y sexto, medir cada semana el costo a término y cada 15 días los beneficios, con un dueño para cada indicador.
>
> En concreto, les pedimos aprobar <ins>hasta 1.500 millones, 150 sobre el presupuesto vigente</ins>, con menor alcance y autorizaciones por tramos.

## Lámina 12. Plan de 90 días

**Bryam · 1:30**

> Y así se ordenan los 90 días, contados desde el mes 6.
>
> En la primera semana contenemos la vulnerabilidad, clasificamos los defectos y confirmamos la fecha del WMS. En el día 7 el comité aprueba el alcance y el primer tramo.
>
> Entre los días 8 y 42 construimos eventos y caché. La prueba del día 14 libera el segundo tramo, y el WMS debe estar compatible cerca del día 28. Si el WMS se atrasa o falla la captura, pasamos al circuito propio de campaña.
>
> En el día 42 decidimos el tamaño de la campaña y liberamos el tercer tramo, y en el 49, después de la aceptación integrada, <ins>decidimos si salimos</ins>. Abrimos de forma gradual entre los días 50 y 52, congelamos cambios y llegamos al Black Friday cerca del día 56.
>
> Desde ahí estabilizamos, y en el día 90 revisamos valor, costo y el caso reformulado de inteligencia artificial.
>
> Muchas gracias; quedamos atentos a sus preguntas.

## Anexos A a F

*Láminas de respaldo. No se exponen; se muestran en la defensa si preguntan por cálculos, gobierno, riesgos, protocolos o presupuesto. Las respuestas preparadas están en [notas_defensa.md](notas_defensa.md).*

## Antes de presentar

- Ensayar en voz alta con cronómetro, sobre todo las láminas 3, 6 y 10, que son las más cargadas.
- Abrir el deck en modo presentación y probar quién avanza las láminas al compartir pantalla.
- Acordar los relevos: quien termina deja la lámina siguiente en pantalla y nombra a quien sigue.
