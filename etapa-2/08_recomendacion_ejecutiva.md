# Recomendación ejecutiva integrada

**Versión de trabajo del 30 de noviembre de 2026, actualizada el 2 de diciembre:** campaña acotada como base, eventos/caché condicionado a la prueba D14 y financiación por tramos. Desarrollo autorizado por Maverick para revisión de los cuatro integrantes; no representa acuerdo del grupo ni aprobación empresarial. Los hechos provienen de la [pauta](../insumos/pauta_etapa2.md). Las decisiones, límites y protocolos adicionales se registran como [supuestos de la propuesta](09_decisiones_y_supuestos.md).

## Decisión que proponemos al comité

**Continuar ZEUS modular con un alcance de recuperación concentrado, una campaña del Black Friday acotada a lo que se pruebe y un límite total propuesto de 1.500 MM CLP, liberado por tramos en los gates D7, D14 y D42. Solicitar una ampliación máxima de 150 MM sobre el BAC de 1.350 y aprobar la reducción explícita del alcance financiado, condicionadas a un ETC completo que demuestre cabida. Priorizar seguridad, inventario/pedidos, WMS, pruebas y operación de campaña. Aprobar eventos/caché condicionado a la prueba D14, con unidades segregadas, cupos centrales y reserva consistente como alternativa; si esa ruta no supera su prueba, se retira el flujo afectado. Diferir IA y nuevas ampliaciones no esenciales.**

El límite de 1.500 retoma el máximo preliminar del caso inicial como criterio prudente de nuestra recomendación, sujeto a revisión del comité. No es el BAC actual ni dinero disponible. El monto final y la liberación se resuelven con el expediente de costos antes de contratar. Si el paquete no cabe, la decisión por defecto es acotar o diferir nuevas capacidades, no comprometer gasto adicional esperando una aprobación posterior.

**Campaña acotada como base.** La campaña base admite solo el volumen, catálogo y sitios que superen la prueba de carga y los gates de seguridad, datos y operación, con entrada probada a 4×, admisión propuesta ≤2× solo si se valida, espera máxima 60 s y cola acotada. Al llenarse, no se confirma nueva compra; se informa y registra rechazo/abandono. No se supone que el canal existente absorba gratis el exceso. La campaña completa a 4× es una ampliación que se decide en D42 y se confirma en D49 si la evidencia la sostiene, dentro del mismo límite. Fundamento: degradación actual sobre 2,7× frente a 4× esperado, eventos/caché hasta D42 y siete días de aceptación integrada. Si la campaña acotada tampoco resulta segura o financiable, se difieren nuevas capacidades de ZEUS y se preservan los canales existentes que puedan operar de forma segura. Ninguna alternativa supone que el canal actual soportará 4× sin probarlo ([SR2-19](09_decisiones_y_supuestos.md)).

## Fundamento

La arquitectura modular ya fue autorizada en el escenario. Hay mejora de negocio: cancelación baja de 7,8% a 5,4%, preparación de 7,2 a 5,1 horas y puntualidad sube de 82% a 87%. Es evidencia de avance parcial, sin atribución causal o retorno monetario demostrados. Abandonar toda capacidad omitiría ese progreso; continuar sin cambios omitiría los riesgos y el sobrecosto.

La vulnerabilidad crítica, los problemas de secretos/logs, nueve defectos críticos y degradación sobre 2,7× impiden recomendar el lanzamiento completo actual frente a una demanda esperada de 4×. La dependencia WMS, la espera de aprobaciones y el retrabajo conectan el problema técnico con coordinación, capacidad y costos.

## Alcance de recuperación elegido

| Prioridad | Decisión propuesta | Frontera |
| --- | --- | --- |
| Proteger | Corregir autorización, secretos, configuración y logs; preservar trazabilidad y recuperación. | No reducir controles o soporte para financiar funcionalidad. |
| Recuperar | Inventario/reserva, integridad del pedido, integración WMS, preparación, observabilidad y pruebas. | Eventos/caché requieren demostrar frescura desde la fuente; una respuesta rápida con datos antiguos no basta. |
| Habilitar campaña | Capacidad, límites de admisión, despliegue gradual y operación por turno. | Volumen y cobertura autorizados según evidencia; menos tiendas no resuelve automáticamente más tráfico web. |
| Diferir | IA, nuevos experimentos logísticos, nuevas funcionalidades de devolución y ampliaciones territoriales que no sean necesarias para el corte seguro. | Se difiere desarrollo nuevo, no se interrumpe atención de devoluciones o soporte existentes. Revisar impacto sobre objetivos posteriores. |

El caso no informa qué funcionalidades opcionales o contratos siguen pendientes. La lista define la prioridad de inversión futura; no se le atribuye un ahorro de caja sin comprobar cancelabilidad y trabajo no ejecutado.

## Eventos/caché: decisión condicionada y alternativa

Recomendamos aprobar la propuesta de Arquitectura (110 MM, cinco semanas) condicionada a la prueba D14: captura de movimientos desde el origen reflejados en stock reservable en ≤120 s ([SR2-17 y SR2-20](09_decisiones_y_supuestos.md)). Si falla, se detiene el contrato tras su fase de prueba solo si se pactó esa salida. La alternativa necesita prueba propia de segregación exclusiva, reserva atómica y preparación con WMS existente; si no la supera, se retira el flujo. Ver [cierre operativo y de recursos](12_cierre_recuperacion.md).

| Opción | Qué resuelve | Costo y efecto |
| --- | --- | --- |
| Eventos/caché | Stock reservable cercano al tiempo real para el catálogo de campaña. | 110 MM y cinco semanas; requiere captura real desde el origen y conciliación. |
| Stock de seguridad y catálogo acotado | Reserva solo stock por sobre un colchón por SKU/sitio y limita la campaña a combinaciones conciliadas. | Refuerzo estimado 14,40 y prueba propia; exige pool exclusivo, cupos centrales, conteo y reserva consistente. Si se evita el saldo 90, paquete previsto 1.340,90. Menor variedad y ventas; no es un reemplazo equivalente de eventos/caché. |

La alternativa también sirve de respaldo durante la construcción: el catálogo de campaña parte con colchón y se amplía a medida que eventos/caché supera sus pruebas. El tamaño del colchón y su costo de oportunidad requieren datos de rotación que el caso no entrega.

## Decisión financiera defendible

El [análisis financiero](04_finanzas_y_beneficios.md) distingue cuatro escenarios. Si el restante vuelve al costo presupuestado y los 110 de eventos/caché son adicionales, el EAC de referencia es 1.620. La sensibilidad con ineficiencia persistente es 1.792,31. Ninguno es un presupuesto aceptado de recuperación.

| ID | Regla de financiación propuesta | MM CLP |
| --- | --- | ---: |
| AUT-01 | Límite total solicitado para la recuperación, sujeto a cambio autorizado | 1.500 |
| AUT-02 | Ampliación máxima solicitada respecto del BAC actual | 150 |
| AUT-03 | Límite de costo restante, dado AC 810 | 690 |
| AUT-04 | Espacio máximo para resto y contingencia si caché cuesta 110 adicionales | 580 |
| AUT-05 | Reducción mínima frente a FC-03 para caber en AUT-01 | 120 |
| AUT-06 | Reducción frente a FC-04 para caber en AUT-01 | 292,31 |

Los 690 incluyen todo costo futuro del alcance elegido: compromisos pendientes, correcciones, eventos/caché, pruebas, adopción, operación/soporte y contingencia. No son saldo libre de caja. Los 580 tampoco son una estimación del resto; son el máximo que debería demostrarse, incluida la contingencia, si se mantiene esa solución.

El [presupuesto de límites](10_presupuesto_recuperacion_supuestos.md) conservó 550 protegidos, 150 retirados y un techo total 1.500. Ese techo no es la previsión por recursos. El comité debe autorizar menor alcance y beneficios revisados, sin reactivar automáticamente los 150. El histórico 1.650 era la suma de ese techo y todo lo retirado; la previsión actual, si se reactivara todo al mismo costo supuesto, sería 1.566,50 incluida provisión.

El [cierre del 2 de diciembre](12_cierre_recuperacion.md) estima el paquete protegido en 466,50: EAC 1.386,50 y previsión con provisión 1.416,50, dentro del límite 1.500. Los 550 permanecen como techo de control. La cohorte presupuestada es hasta diez tiendas, un CD y dos familias, como supuesto y sin nuevas altas automáticas.

Antes del día 7, Finanzas/PM contrastan ese ETC por trabajo/rol/contrato y explican qué se difiere, qué gasto se evita realmente y qué costo continúa. Si no se demuestra el ajuste, se aplica la alternativa acotada/diferida y se revisa el mandato. No se aprueba el EAC de 1.620 por llamarlo recuperación ni se contabilizan los diferimientos supuestos como ahorro ya conseguido.

## Financiación por tramos

La sesión 10 trabaja financiación por etapas y reservas con autoridad definida. Proponemos liberar el restante de 690 en tres tramos atados a gates, más la contingencia bajo autoridad del comité. Son autorizaciones máximas acumulables, no desembolsos ni compromisos automáticos por el total. Los montos se contrastan con [recursos y costo por semana](12_cierre_recuperacion.md); el pago de eventos/caché en dos partes es un supuesto de negociación ([SR2-20 y SR2-21](09_decisiones_y_supuestos.md)).

| Tramo | Gate y condición | Partidas | MM CLP |
| --- | --- | --- | ---: |
| TR-01 | D7: comité aprueba alcance, autoridad y ETC | Contención, QA, coordinación y acceso ERP para D14; prueba de eventos/caché 20; resto protegido hasta el máximo | 260 |
| TR-02 | D14: captura real desde el origen demostrada, o alternativa activada | Hasta 250 para recuperación protegida/ruta alternativa; 90 exclusivos de eventos/caché si se demuestra captura, pagados por hitos D28/D42 | 340 |
| TR-03 | D42: comité fija tamaño de campaña | PR-04 despliegue y soporte de campaña 60 | 60 |
| TR-04 | Disparador crítico aprobado por el comité | Contingencia | 30 |

Total de máximos: 690 = 1.500 − AC 810. La previsión por recursos consume 576,50 antes de provisión; las liberaciones reales pueden ser menores y el saldo no usado no financia ampliaciones automáticas. Los 90 de eventos/caché se autorizan en D14 y se pagan 45 en D28 y 45 tras aceptación D42, como condición contractual propuesta. Si D14 activa la alternativa, los 90 restantes de eventos/caché no se comprometen; el ahorro se reconoce solo si el contrato lo permite. Si el CPI de recuperación semanal cae bajo 0,95 por dos semanas se reestima antes de comprometer más; EAC >1.500 o un crítico escala inmediatamente ([SR2-22](09_decisiones_y_supuestos.md)).

## Compromisos y revisión

Proponemos diagnóstico/costo y autoridad en día 7; prueba temprana en día 14; revisión de solución y alcance en día 42; decisión de salida en día 49; despliegue gradual en días 50–52 y congelamiento de cambios no esenciales desde día 53. Los días son relativos al corte M6. El [plan de 90 días](05_plan_recuperacion_90_dias.md) separa campaña y estabilización posterior.

La fecha WMS no se deduce de su retraso de cuatro semanas. Para el calendario propuesto se exige entrega compatible hacia día 28; si el proveedor no puede sostenerla, cambiar la ruta en la primera revisión. La ejecución paralela y las cinco semanas de eventos/caché son supuestos de planificación por validar.

En día 90, el comité revisa objetivos del caso, costo/beneficio y obligaciones futuras. La IA se reconsidera con problema, datos permitidos, controles, costo y capacidad propios. Los resultados futuros no se presentan como ya alcanzados y el cambio de línea base conserva las variaciones originales.
