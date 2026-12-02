# Finanzas, beneficios y continuidad en M6

**Fuentes:** [pauta consolidada](../insumos/pauta_etapa2.md), PDF pp. 3–5; sesión 10 y clase 8. Los datos M6 son del escenario. Los cálculos siguientes son análisis del equipo; las respuestas y financiación son propuestas, sin cotizaciones o aprobaciones simuladas.

## Qué dicen los números y qué decisión habilitan

BAC **1.350**, PV **780**, EV **650** y AC **810 MM CLP**. [Cálculos](00_escenario_y_brechas.md): CPI **0,8025**, SPI **0,8333**, CV **-160** y SV **-130 MM**. Se completó menos trabajo presupuestado del previsto y se gastó más de lo que ese trabajo debía costar. SPI no equivale a 16,67% de retraso en días; EV no es beneficio comercial.

Quedan **540 MM** respecto del BAC y **700 MM** de trabajo presupuestado original por completar. Esa diferencia hace insuficiente pedir solamente 110 para eventos/caché sin reestimar el conjunto. Lo gastado no justifica continuar por sí mismo; se evalúan costo y beneficio futuros de cada opción.

| ID | Escenario | EAC MM CLP | Supuesto y uso |
| --- | --- | ---: | --- |
| FC-01 | Restante al costo presupuestado | 1.510,00 | 810 + (1.350 − 650). Requiere que no persista la ineficiencia; supera BAC en 160 antes de otros incrementos no incluidos. |
| FC-02 | Eficiencia acumulada persiste | 1.682,31 | BAC/CPI; supera BAC en 332,31. No constituye forecast de recuperación aceptado. |
| FC-03 | Primer escenario más eventos/caché como partida realmente adicional | 1.620,00 | Suma 110 solo si no estaban incluidos en el restante. Otros costos de respuesta aún requieren estimación. |
| FC-04 | Segundo escenario más eventos/caché como partida realmente adicional | 1.792,31 | Mismo control de doble conteo; es sensibilidad, no nuevo presupuesto aprobado. |

La propuesta de eventos/caché de **110 MM y cinco semanas** se confirma en el PDF, p. 3. Exigir frontera, entregables, costo de operación y aceptación: no garantiza por sí sola frescura de inventario ni cumplimiento de la campaña. La primera estimación 1.330 + 170 y su escalera de estrés quedan como [antecedente de etapa 1](../registros/base_ejecucion.md), sin trasladar reserva, precios máximos o capacidad a M6.

Ninguno de estos escenarios cabe en el BAC aprobado. Incluso el de 1.510 supera en diez el máximo preliminar 1.500 del enunciado inicial. Si ese límite sigue vigente, el escenario 1.620 exige reducir/reconfigurar al menos 120 MM, además de conseguir autorización sobre el BAC; para mantener 1.350, la brecha es 270 MM. No se presentan esos recortes como logrados ni se interpreta el techo preliminar como reserva disponible. Una autorización por encima de ese límite requiere cambiar expresamente el mandato, no solo actualizar la línea base.

Antes del día 7 propuesto, Finanzas/PM deben descomponer ETC por trabajo/rol y contrato: remediación, pruebas/carga, WMS, eventos/caché, operación, adopción y soporte. Separar costo incurrido, comprometido no devengado, cancelable, penalidades y reserva realmente autorizada. Reconstruir EAC sin duplicar proveedores y equipos; presentar al comité alcance, financiación y costo de salida. Rebaselinar requiere autoridad y no borra las variaciones originales.

## Variación a término y eficiencia requerida

| ID | Indicador | Valor | Cálculo / lectura |
| --- | --- | ---: | --- |
| VAC-01 | VAC con FC-01 | -160 | BAC − EAC: 1.350 − 1.510. |
| VAC-02 | VAC con FC-02 | -332,31 | 1.350 − 1.682,31. |
| VAC-03 | VAC con FC-03 | -270 | 1.350 − 1.620. |
| VAC-04 | VAC con FC-04 | -442,31 | 1.350 − 1.792,31: mantener todo el alcance con la eficiencia actual. |
| TCPI-01 | Eficiencia requerida para cerrar en BAC con el alcance original | 1,2963 | (BAC − EV) / (BAC − AC) = 700 / 540. Muy por encima del CPI 0,8025 observado. |
| TCPI-02 | Eficiencia requerida para cumplir la previsión de recuperación sin usar provisión | 1,0000 | Presupuesto de trabajo de recuperación 576,50 / costo restante previsto 576,50. |
| TCPI-03 | Eficiencia requerida si se usa la provisión 30 del paquete previsto | 0,9505 | 576,50 / 606,50. No usa el techo máximo 690 como gasto esperado. |

TCPI-01 conserva el alcance y la base históricos. TCPI-02/03 abren la base de trabajo de recuperación según [modelo 12](12_cierre_recuperacion.md): 466,50 protegidos + 110 de eventos/caché = 576,50. El límite autorizado no se convierte en valor ganado. CPI semanal = presupuesto de entregables aceptados esa semana / costo de esa semana, sin mezclar EV 650 y AC 810 históricos. Mostrar también acumulado de recuperación; no reconocer EV por horas pagadas. Si no hay costo, informar no calculable.

Alerta secundaria: CPI de recuperación <0,95 por dos semanas exige reestimar y restringir nuevos compromisos. Independientemente de esa espera, cualquier crítico o EAC total >1.500 se escala de inmediato. EAC total = 810 + AC de recuperación acumulado + ETC actualizado, con provisión restante reportada aparte. No prometer ahorro de caja por mover historias con el mismo costo fijo.

## Beneficios observados y brechas

| Indicador | Antes → M6 → meta del caso | Lectura y responsable propuesto |
| --- | --- | --- |
| Cancelación por stock | 7,8% → 5,4% → <2% | Mejora de 2,4 pp; todavía sobre meta. Comercial es dueño del beneficio; Logística ejecuta controles de stock y promesa. |
| Exactitud de inventario | 91% → 95% → ≥98% | Mejora de 4 pp; falta precisión física y conciliación, además de interfaces. Logística. |
| Preparación | 7,2 h → 5,1 h → <3 h | Baja 2,1 h, sin acreditar ahorro de nómina ni capacidad suficiente. Operaciones/Tiendas. |
| NPS digital | +32 → +38 → +48 | Sube 6 puntos NPS, no seis puntos porcentuales. Comercial es dueño; Experiencia mide y Operaciones contribuye. |
| Pedidos a tiempo | 82% → 87% → ≥95% | Sube 5 pp, pero la promesa sigue lejos de meta. Logística es dueño; Operaciones ejecuta preparación y despacho. |

Estos datos sostienen una mejora parcial, no fracaso absoluto ni rentabilidad probada. Sin muestra, ventanas, cobertura y control de mezcla, no se atribuye causalidad completa a ZEUS ni se declara cumplido SUP-16 de nuestra propuesta anterior. Mantener cohorte/denominadores y vigilar costo de servir, adopción y efectos adversos.

## Del entregable al beneficio y al valor

- **Entrega:** APIs, gestión de pedidos, reservas y procesos integrados. Tecnología responde por su aceptación y operabilidad.
- **Adopción:** pedidos elegibles que efectivamente pasan por el flujo autorizado, y turnos habilitados con personal formado. Operaciones responde por uso y formación; el caso no entrega una base de adopción.
- **Outcome:** cambio operativo observado en reserva, exactitud, preparación y puntualidad. Logística/Operaciones gestionan reglas, turnos y trabajo físico que producen esos cambios.
- **Beneficio:** más pedidos completados y puntuales, menos atención repetida o costo evitable. Comercial y dueños de proceso validan la mejora comparable.
- **Valor:** contribución incremental neta frente a costos, riesgos y alternativas. Finanzas integra el análisis y el comité decide continuidad.

No hay volumen, margen o costo por pedido para proyectar ganancias, ROI o VAN fiables. El modelo debe incorporar cobertura efectiva, pedidos adicionales realmente completados, margen neto y gasto incremental, evitando contar la misma venta como recuperación, conversión y nueva venta. Una reducción de tiempo transcurrido no es ahorro de caja automático.

Para medir adopción se propone pedidos elegibles completados por el flujo ZEUS / pedidos elegibles del mismo catálogo, sitios y periodo, junto con turnos que cuentan con personal formado / turnos habilitados. Operaciones es responsable; revisar quincenalmente y presentar conteos, sin atribuir a M6 una base no informada. Antes de abrir se exige personal formado y soporte en cada turno autorizado. El denominador de adopción no se reduce silenciosamente para aparentar mejora.

Para los cinco resultados de negocio, congelar en D7 población, ventana, fuentes y dueño. Preparación conserva unidad/estadístico; puntualidad se mide contra la promesa original, sin modificarla después para mejorar el indicador; cancelación se distingue por stock; exactitud especifica la unidad auditada; NPS mantiene pregunta y reporta respuestas. Comparar los mismos sitios/catálogo y periodos equivalentes, separando el efecto extraordinario de campaña. Una cohorte de comparación concurrente ayuda si existe; no se inventa que esté disponible ni se afirma causalidad si no se puede aislar mezcla/promoción. El caso no aporta tasas para cuantificar cuánto beneficio se pierde con la cobertura retirada.

## Opciones de inversión futura

| Opción | Evaluación al corte | Regla propuesta |
| --- | --- | --- |
| Continuar igual y añadir IA | Mantiene brechas críticas y agrega alcance sin presupuesto. | Descartar como recomendación actual. |
| Mantener todo el alcance restante | FC-03 1.620 o FC-04 1.792,31 con la eficiencia actual; ambos exceden el máximo preliminar 1.500. | Descartar como recomendación; presentar como referencia de lo que cuesta no recortar. |
| Concentrar alcance con campaña acotada como base | 1.500 con 150 diferidos, tramos por gate y alternativa de inventario. Atiende seguridad, datos, WMS, calidad y carga. | Recomendada, condicionada a ETC/financiación y gates. |
| Ampliar a campaña completa 4× | Mayor cobertura; exige prueba 4× superada en D42/D49. | Ampliación condicionada, dentro del mismo límite. |
| Diferir nuevas capacidades y conservar operación existente segura | Protege continuidad si la recuperación no llega; persiste costo de oportunidad y obligaciones de salida/soporte. | Activar cuando no se cierren condiciones de seguridad, capacidad o dependencia; no apagar el negocio por inferencia. |

A partir del día 7 propuesto, actualizar forecast semanal y revisar inversión futura con evidencia de beneficio. Ninguna opción permite exponer una vulnerabilidad crítica sin mitigar. La selección final de cobertura y monto requiere el ETC detallado; la decisión queda acotada y revisable, sin presentar cifras ilustrativas como contratos.

## Solicitud financiera de la versión integrada

La [recomendación del 30 de noviembre](08_recomendacion_ejecutiva.md) concreta la propuesta: solicitar un límite total de 1.500, hasta 150 sobre el BAC 1.350, con ETC completo ≤690 y sin presumir saldo libre. Si caché cuesta 110 adicionales, el resto y contingencia deben caber en 580. No se sustituye FC-03 de 1.620 por un forecast ficticio de 1.500: se exige demostrar al menos 120 de ajuste; si no cabe, se acota o difiere nueva capacidad. El registro [SR2-01 a SR2-03](09_decisiones_y_supuestos.md) distingue esa solicitud de un dato o aprobación del caso.

## Escenario de recuperación ahora desarrollado con supuestos

La asignación previa de [límites de recuperación](10_presupuesto_recuperacion_supuestos.md) preserva el puente de 700 originales: techo protegido 550 y 150 retirados, más 110 y provisión 30. Su envolvente era 1.500. La nueva estimación por recursos del cierre 12 es protegido 466,50, EAC 1.386,50 y paquete con provisión 1.416,50. Los FC del alcance original y PRE de los límites previos se conservan como referencias, no como la nueva previsión.

La reducción mínima de 120 de AUT-05 no incluía contingencia nueva. Se proponen 150 diferidos para incorporar los 30 dentro del límite. Los trabajos diferidos deben ser gasto futuro realmente cancelable; no se afirma ahorro por posponer historias con el mismo costo fijo. El comité debe autorizar la reducción del alcance de ZEUS, no solo mover pagos. Reactivar todo lo retirado sobre el techo anterior de 1.500 daría 1.650; sobre la previsión actual de 1.416,50, daría 1.566,50. Ambos totales incluyen provisión y excluyen costos posteriores adicionales. Las metas/beneficios de la base original no se mantienen como compromisos del alcance reducido. SR2-13 a SR2-16 registran estas condiciones; el estrés de +20% sobre 550 alcanza 1.610 y activa replanificación de alcance antes de contratar.

## Previsión de cierre por recursos, 2 de diciembre

El [modelo 12](12_cierre_recuperacion.md) calcula 466,50 de trabajo protegido, comparado con el techo previo 550. Con eventos/caché y AC, el EAC antes de provisión es 1.386,50; paquete previsto con provisión, 1.416,50. No se presume consumo del margen 83,50 hasta 1.500. La rama alternativa cuesta 14,40 adicionales de recursos, consume 20 de prueba y evita 90 solo si la salida contractual es efectiva: EAC 1.310,90 y paquete 1.340,90, con menor cobertura/beneficio y prueba propia. No comparar ramas como si ofrecieran el mismo valor.

Estrés +20% sobre lo protegido: EAC 1.479,80 y saldo hasta límite 20,20; no conservar simultáneamente 30 intactos. Con CPI M6 persistente en esos costos, EAC 1.501,33 antes de provisión adicional: activar revisión inmediata. Los FC y límites PRE anteriores se mantienen como referencias de sus respectivos alcances, no como escenarios equiparables sin identificar la base.
