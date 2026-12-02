# Notas para la defensa

**Respaldo para estudiar, no texto para leer durante la exposición.** Versión actualizada el 2 de diciembre de 2026. Cierre por recursos y operación en [modelo 12](../../etapa-2/12_cierre_recuperacion.md). El [guion](guion.md) contiene el discurso, con expositor y tiempo por lámina. Estas respuestas separan [hechos del caso](../../insumos/datos_etapa2.json) de [supuestos del equipo](../../etapa-2/09_decisiones_y_supuestos.md). Todos deben poder responder cualquiera.

## Recomendación y diagnóstico

**¿ZEUS fracasó?** El caso muestra mejora parcial en los cinco indicadores de negocio y problemas serios de ejecución: CPI 0,80, SPI 0,83, nueve defectos críticos y degradación sobre 2,7× frente a 4× esperado. Recomendamos corregir con límites y una alternativa real si la recuperación no llega.

**¿Por qué seguimos con la arquitectura modular?** El escenario la da por aprobada. La decisión de esta etapa es cómo recuperar su ejecución.

**¿Por qué una campaña acotada y no la completa?** La plataforma se degrada sobre 2,7× y se esperan 4×; eventos/caché terminan cerca de D42 y quedan siete días de aceptación integrada. Con esos plazos, la base es admitir solo el volumen, catálogo y tiendas probados. Si la prueba de D42 demuestra 4×, ampliamos a campaña completa dentro del mismo límite (SR2-19).

**¿Qué pasa si no soportamos ni la campaña acotada?** Se difieren nuevas capacidades de ZEUS y se preservan los canales existentes que operen de forma segura. El canal actual tampoco se presume capaz de 4× sin prueba.

**¿Qué es el control de admisión?** Entrada probada con 4× y procesamiento base hasta 2× validado, espera máxima 60 s, cola finita y no confirmación de compras al saturarse. Se prueban ambos frentes y se reporta pérdida de demanda; no se supone cola ilimitada.

## Gobierno y equipo

**¿Cómo resuelven el conflicto PM/PO?** El PO ordena la lista dentro de los límites del comité; el PM integra costo, dependencias y calendario. Un desacuerdo que cambia alcance o costo lo decide el sponsor al día hábil siguiente, con opciones. Un bloqueo de seguridad u operación se contiene de inmediato.

**¿Los dos días hábiles de Arquitectura/Seguridad son de la pauta?** Es una propuesta del equipo (SR2-07). Si el plazo vence, el bloqueo sube con su impacto; el control se mantiene.

**¿Y el desgaste del equipo?** Reservamos capacidad para corregir en cada sprint, limitamos el trabajo en curso y planificamos turnos de soporte con relevos para D50–D60. La dotación por función se revisa en D7.

## Riesgos y seguridad

**¿Por qué ese orden de riesgos?** Probabilidad e impacto cualitativos, calificados con hechos ya observados: la carga ya se degrada, el pentest ya confirmó la vulnerabilidad, la cancelación por stock ya ocurre y el retraso del WMS ya está informado. El caso no trae frecuencias para calcular probabilidades.

**¿Podemos salir con dos defectos críticos?** La meta ≤2 aplica al seguimiento general de defectos. Las vulnerabilidades críticas de seguridad se cierran todas antes de salir, como exige el CISO, y en lo liberado se exige cero defectos funcionales bloqueantes.

**¿Hubo filtración de datos?** El caso informa hallazgos: autorización vulnerable, datos excesivos en logs, configuración insegura y secretos mal gestionados. CISO, responsable de datos y área legal revisan si hubo acceso indebido y qué obligaciones de comunicación aplican. No lo afirmamos como hecho.

## Inventario y eventos/caché

**¿Aprueban los 110 de eventos/caché?** Sí, condicionados a la prueba D14: captura desde el origen y reflejo en stock reservable en ≤120 s. Si falla, el saldo de 90 queda sin comprometer y se prueba la ruta de unidades segregadas, con cupos centrales y reserva consistente (modelo 12); si tampoco funciona, se retira el flujo de campaña (SR2-20).

**¿Una caché arregla el stock?** Acelera la respuesta; la exactitud depende de que el dato venga fresco desde el origen, de la reserva consistente y del conteo físico. Por eso la prueba D14 mide captura real y Logística concilia el catálogo de campaña.

**¿Cuánto cuesta la alternativa?** La ruta alternativa tiene refuerzo incremental supuesto de 14,40 (ERP/QA temporales, referentes, logística y segregación). Solo es viable si el WMS actual y el pool exclusivo sostienen reserva/preparación/trazabilidad. Se estima paquete 1.340,90 incluida provisión si se evita el saldo 90 sin penalidad. Menor variedad y stock segregado tienen costo de oportunidad no cuantificado; no es equivalente ni gratuita.

**¿Cómo caben cinco semanas de caché y cuatro de atraso WMS?** La fecha base del WMS es desconocida. La ruta exige confirmar fecha en D7 y compatibilidad hacia D28; eventos/caché va de D8 a D42. Si resultan seriales, se reduce cobertura o se activa la alternativa.

## Calidad y carga

**¿De dónde salen los umbrales de la prueba de carga?** Son del equipo (SR2-09): una hora a 4×, p95 hasta 1,2 veces la referencia a carga normal, error de aplicación ≤1%, sin críticos de seguridad ni pedidos perdidos o duplicados sin conciliar. Se ratifican con el negocio.

**¿Una hora de prueba acredita 99,9%?** Carga y disponibilidad son evidencias distintas. La disponibilidad se mide en ventanas de siete y treinta días por versión. Con salida D50 y campaña cerca de D56, la primera ventana completa de la nueva versión cierra en D57; el go/no-go de D49 usa carga, recuperación y datos del piloto.

**¿Por qué el retrabajo es la métrica que más pesa en el costo?** Con 19% del esfuerzo en rehacer trabajo, cada punto que baja libera capacidad. Es uno de los tres apoyos del supuesto de eficiencia cercana a 1,0.

## Finanzas

**¿Qué significa CPI 0,80?** EV/AC = 650/810: por cada peso gastado se completó trabajo presupuestado por 0,80. SPI = 650/780 = 0,83: falta 16,7% del trabajo previsto a la fecha. SPI no se convierte directamente en días de atraso.

**¿Por qué 1.500 si el presupuesto es 1.350?** BAC 1.350 es dato. 1.500 es el máximo preliminar del caso inicial, que adoptamos como límite solicitado. Implica pedir hasta 150 adicionales con menor alcance.

**¿Qué es el TCPI y por qué importa?** Es la eficiencia que necesita el trabajo restante para cerrar en una meta. Para cerrar en 1.350 con todo el alcance: (1.350 − 650)/(1.350 − 810) = 1,30, muy lejos del 0,80 observado. Para el alcance reducido: se abre una base propia de trabajo 576,50: TCPI 576,50/576,50 = 1,0 para la previsión sin provisión y 576,50/606,50 = 0,9505 usando los 30. El techo 1.500 no se convierte en valor ganado.

**¿Por qué creen que la eficiencia sube de 0,80 a cerca de 1,0?** Es el supuesto más exigente. Se apoya en menos alcance en paralelo, menos retrabajo y una sola lista de prioridades. Lo vigilamos cada semana: CPI de recuperación = EV de entregables aceptados en la semana / AC de esa semana, separado del histórico M6. <0,95 por dos semanas reestima; EAC >1.500 o un crítico escala de inmediato. Con CPI histórico persistente sobre la nueva estimación 466,50, EAC 1.501,33 antes de provisión adicional. La sensibilidad anterior 1.635,38 corresponde al techo 550, no a la nueva previsión.

**¿Cómo se liberan los fondos?** Por máximos de autorización: hasta 260 en D7, hasta 340 en D14 (250 protegidos/alternativa y 90 exclusivos de caché si pasa), hasta 60 en D42 y provisión 30 bajo comité. La liberación real se limita al ETC y puede ser menor. Suma 690 = 1.500 − 810 (SR2-21).

**¿Dónde están los 150 diferidos?** 60 en nuevas funcionalidades de devolución, 55 en expansión y 35 en analítica y mejoras no esenciales. Es gasto futuro supuestamente cancelable. Reactivarlo todo lleva la previsión con provisión a 1.566,50; el antiguo techo con todo reactivado era 1.650.

**¿Por qué no mantener todo el alcance, como en el cálculo de 1.792?** Con la eficiencia actual cuesta ≈1.792 (FC-04), ≈292 sobre el máximo preliminar y ≈442 sobre el BAC; con una reserva adicional se acerca a ≈1.967. Lo mostramos como referencia de lo que cuesta no recortar.

**¿Por qué no aprobar solo los 110?** La brecha de costo ya existe sin ellos, y la caché por sí sola deja pendientes seguridad, carga, calidad y operación.

**¿Qué pasa si el costo protegido sube 20%?** Sobre 466,50, el EAC sin provisión adicional es 1.479,80 y quedan 20,20 hasta el límite. No se mantiene una provisión intacta de 30 a la vez. Sobre el techo anterior 550, el cálculo con provisión era 1.610. Si se supera el límite, se reestima antes de comprometer.

## Beneficios e IA

**¿Qué beneficio económico prometemos?** Mejora operacional parcial con dueños. Faltan volumen, margen y costo por pedido para un retorno en pesos fiable; en D7 se fijan poblaciones y ventanas comparables.

**¿Por qué diferir la IA si Comercial la pide?** Evaluamos incorporar, experimentar, postergar, rechazar temporalmente y reformular. Incorporar o experimentar antes de campaña quita capacidad a seguridad, inventario y carga, y con stock de 8–15 minutos el asistente podría ofrecer productos sin disponibilidad. Recomendamos postergar a D90 y reformular el caso con beneficio incremental, datos conciliados, controles, costo y capacidad propios ([plan 05](../../etapa-2/05_plan_recuperacion_90_dias.md#tratamiento-de-ia)).

## Si los profesores cambian una condición

| Cambio planteado | Respuesta |
| --- | --- |
| El presupuesto debe quedarse en 1.350 | Para el caso base por recursos (1.416,50 con provisión), faltaría reducir 66,50 o revisar solución. La alternativa controlada supone 1.340,90 con provisión y menor cobertura/beneficio; necesita disponibilidad, salida contractual y prueba de pool/reserva. No prometer el mismo resultado por menos. |
| El WMS llega después de D28 | Aceptar solo el pool segregado cuyo circuito de reserva, preparación y trazabilidad funcione con la versión actual. Si no lo demuestra, retirar flujo; un colchón no sustituye WMS incompatible. |
| La campaña espera más de 4× | Repetir la prueba con la nueva demanda y ajustar el tamaño de la campaña acotada. |
| La vulnerabilidad sigue abierta en D49 | Bloquear el flujo afectado y salir solo con lo que esté cerrado, o diferir. |
| Los 110 ya estaban incluidos en el restante | Revisar exactamente qué contrato/horas están incluidos; no restar 110 a ciegas ni reactivar alcance automáticamente. Rehacer ETC por partidas y solicitar autorización si cambia el alcance. |
| Se exige IA antes de campaña | Presentar recursos, presupuesto, riesgo y trabajo desplazado; sin esa evidencia, mantener el diferimiento. |
| La prueba D14 de caché falla | No comprometer los 90 si el contrato permite esa salida. Autorizar la parte protegida necesaria y el refuerzo alternativo 14,40 solo con prueba de pool exclusivo/reserva y ETC aceptado; si falla, retirar flujo. |

## Términos para explicar en simple

- **BAC:** presupuesto aprobado del alcance de referencia.
- **PV / EV / AC:** trabajo planificado valorado / trabajo completado valorado / costo real.
- **CPI / SPI:** eficiencia de costo (EV/AC) / eficiencia de plazo (EV/PV).
- **ETC / EAC / VAC:** costo para terminar / costo total al cierre / diferencia entre presupuesto y costo al cierre.
- **TCPI:** eficiencia necesaria en lo que falta para cerrar en una meta.
- **CISO:** responsable de seguridad de la información; puede bloquear la salida.
- **WMS:** sistema de gestión de almacenes.
- **p95:** valor bajo el cual queda el 95% de las mediciones.
- **Gate o puerta:** punto de decisión con evidencia y autoridad.
- **DoD:** condiciones comunes para dar un trabajo por terminado.
- **Control de admisión:** limita o pone en fila el tráfico que excede la capacidad probada.

## Cierre con supuestos del 2 de diciembre

**¿Los 550 siguen sin sustento?** Ahora son techo de control. El modelo por perfiles, jornadas y servicios estima 466,50 y verifica capacidad semanal, con tarifas y disponibilidades nominales declaradas. Caso base: EAC 1.386,50 y paquete con provisión 1.416,50. Autorización máxima 1.500; diferencia 83,50 sin compromiso. No es cotización ni personas confirmadas.

**¿Cuántos recursos y qué cobertura?** Hasta diez tiendas del piloto, un CD, dos familias y cien SKU por tienda, todo como supuesto. Integración tiene un arquitecto, seis backend y dos especialistas; QA/Seguridad, terreno y referentes locales son frentes distintos y parciales. La matriz cubre trece semanas y paga la guardia D50–60 aparte. No se promete 68 tiendas con esos recursos.

**¿Cómo se sostiene la alternativa sin eventos rápidos?** Pool de unidades segregadas que otros canales no consumen, cupos centrales y reserva atómica. El WMS actual debe permitir preparar y trazar ese pedido. El criterio ≤120 s aplica a eventos; la alternativa se valida por exclusividad/conciliación/integridad, sin aceptar stock general antiguo. Refuerzo pagado 14,40, con ERP y QA temporales; si se evita el saldo 90, paquete previsto 1.340,90 con provisión. Menor cobertura y beneficio, no una alternativa equivalente gratuita.

**¿Qué pasa cuando la demanda excede lo admitido?** La entrada se prueba con 4× y el procesamiento base con hasta 2× validado. Cola de máximo 60 s y capacidad igual a tasa admitida por 60 s. Al saturarse no se confirma una nueva compra. Reportar rechazos, abandono y completados sobre toda la demanda; una cola no crea capacidad ni convierte la demanda perdida en beneficio.

**¿Los tramos son pagos al proveedor?** Son máximos de autorización; la liberación real depende del ETC y puede ser menor. D14 separa recuperación protegida de los 90 de caché: si falla captura, esos 90 no se comprometen, y puede autorizarse otra distribución para la alternativa. Se proponen pagos de 45 tras hito D28 y 45 tras aceptación D42. Si el contrato no admite fases/salida o trae penalidades, se reestima; no se declara ahorro automático.
