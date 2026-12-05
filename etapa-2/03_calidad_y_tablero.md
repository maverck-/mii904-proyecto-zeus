# Calidad y tablero de recuperación

**Datos del escenario M6:** [pauta, PDF pp. 4–5](../insumos/pauta_etapa2.md). Las metas siguientes provienen de esa tabla; ventanas, denominadores y muestreo deben precisarse antes de comparar cortes. Las acciones y cadencias son propuestas del equipo, apoyadas en sesión 09 y clase 8.

## Qué significa calidad para ZEUS

Para ZEUS, calidad significa que cada pedido prometido se pueda reservar, pagar, preparar y entregar con stock real, de forma segura, recuperable y operable por las tiendas durante la campaña. Las métricas, las puertas y la definición de terminado de este documento comprueban esa definición; una tasa agregada favorable no compensa un fallo en un flujo crítico.

## Métricas por tipo y decisión que habilitan

| Tipo | Métricas al M6 → objetivo | Decisión que habilita |
| --- | --- | --- |
| Proyecto | CPI 0,80; SPI 0,83; EAC, VAC y TCPI de [finanzas](04_finanzas_y_beneficios.md) | Liberar o reducir tramos, cambiar la línea base y ajustar alcance. |
| Flujo | Lead time 16 → ≤8 días; retrabajo 19% → <8% | Limitar trabajo en curso, separar esperas y reservar capacidad de corrección. |
| Tecnología | Disponibilidad 99,1% → 99,9%; fallos de despliegue 12% → <5%; defectos críticos 9 → ≤2; automatización 52% → ≥80%; degradación sobre 2,7× frente a 4× esperado | Abrir tiendas solo con monitoreo y recuperación probados, revertir despliegues fallidos, bloquear flujos con críticos y fijar la admisión de campaña. |
| Negocio | Cancelación 5,4% → <2%; exactitud 95% → ≥98%; preparación 5,1 → <3 h; pedidos a tiempo 87% → ≥95%; NPS +38 → +48 | Ampliar cobertura y validar beneficios con sus dueños. |

## Calidad y flujo: cada señal debe habilitar una decisión

| Indicador | Actual → objetivo del caso | Decisión / evidencia propuesta | Dueño / revisión |
| --- | --- | --- | --- |
| Disponibilidad piloto | 99,1% → 99,9% | Identificar causa de indisponibilidad, verificar monitoreo transaccional y recuperación; no abrir nueva exposición si falta una operación recuperable. | Dueño de servicio / diario, comité semanal. |
| Lead Time | 16 → ≤8 días | Separar espera de aprobación, dependencia WMS y trabajo activo; limitar WIP y resolver bloqueos. No reducir controles para bajar el indicador. | PM/PO / diario, tendencia por semana. |
| Defectos críticos | 9 → ≤2 | Clasificar por severidad/flujo, corregir y probar. Para la vulnerabilidad crítica del pentest rige cierre antes de salir, aunque la tabla permita hasta dos defectos de otra naturaleza. | QA/CISO/Tech Lead / cada corte. |
| Fallos de despliegue | 12% → <5% | Definir fallos/despliegues y observar lotes, prueba previa y reversión; detener propagación de una versión fallida. | Plataforma/QA / por despliegue. |
| Retrabajo | 19% → <8% | Acordar denominador de esfuerzo y causa; proteger capacidad de reparación y mejorar aceptación temprana. | PO/QA / por sprint. |
| Automatización de pruebas | 52% → ≥80% | Definir universo de pruebas y priorizar las de mayor riesgo. Llegar a 80% con pruebas triviales no acredita seguridad de inventario, pedidos o devolución. | QA/Tech Lead / por incremento. |

La prueba de campaña debe cubrir **4× tráfico habitual**, mezcla de transacciones y dependencias representativas; hoy hay degradación sobre 2,7×. Acordar latencia/errores y duración de prueba antes de ejecutarla: el caso no entrega esos umbrales. Reducir tiendas por sí solo no resuelve una carga web cuatro veces mayor; debe existir capacidad o admisión controlada para el volumen autorizado.

Para cerrar el diseño se propone SR2-09: ensayo de 60 minutos a 4×, p95 de los flujos críticos ≤1,2× la línea base válida a 1× y error de aplicación ≤1%, sin críticos de seguridad ni pedidos perdidos/duplicados sin conciliar. Son parámetros del equipo para ratificar según negocio y entorno, no cifras de la pauta. La disponibilidad se mide además en operación: ventana móvil propuesta de siete días cuando exista una serie completa de la misma versión/alcance y seguimiento de treinta días. La primera salida nueva es D50 y campaña aproximadamente D56: no hay siete días completos anteriores a campaña. La primera ventana de siete días completaría D57 si abre D50. El go/no-go D49 usa carga, recuperación y evidencia disponible del piloto, sin acreditar disponibilidad futura de la nueva versión. No mezclar versiones o alcance para completar una ventana. Un ensayo de una hora no acredita por sí solo 99,9% de servicio durante campaña. Ver [registro de supuestos](09_decisiones_y_supuestos.md).

## Gates propuestos antes de ampliar o exponer funcionalidad

| Gate | Evidencia exigida | Quién acepta / respuesta ante incumplimiento |
| --- | --- | --- |
| Seguridad | Cierre verificado de autorización crítica, revisión de secretos/configuración y minimización de datos en logs | CISO con Tecnología. Contener flujo afectado y corregir; no aceptar salida con crítico sin mitigar. |
| Datos/pedidos | Frescura de fuente, reserva concurrente, expiración, reintentos y conciliación probadas con ERP/WMS | Logística/Tecnología. Acotar catálogo/punto o detener nuevas reservas afectadas si no hay promesa confiable. |
| Campaña | Prueba de carga prevista y recuperación; soporte y contingencia operables | Tecnología/Operaciones. Si no soporta demanda, comité elige alcance/admisión limitada probados o diferir nuevo lanzamiento. |
| Operación de tienda | Formación por turno, proceso validado, soporte, trazabilidad y reversión | Operaciones/Logística/dueño de servicio. No abrir sitios sin aceptación. |
| Finanzas | Forecast y compromisos con financiación aprobada para el corte | Finanzas/comité. Reordenar alcance o autorizar cambio explícito antes de contratar. |

DoD común: aceptación funcional, pruebas de riesgo, evidencia de controles, observabilidad (telemetría, trazas y alertas), documentación, soporte y recuperación. Aceptar una historia no prueba todavía beneficio; cumplir una tasa agregada no compensa un fallo bloqueante.

## Tablero ejecutivo

Cada señal muestra base, actual, meta, tendencia disponible, causa, próxima acción, dueño y decisión requerida. Hay un solo corte M6 y una comparación «antes/actual» de negocio; no se inventan tendencias semanales ni tamaño de muestra.

- **Proyecto:** CPI/SPI, EAC por supuesto, compromisos y decisión sobre financiación.
- **Flujo:** Lead Time, trabajo en curso y antigüedad de bloqueos; el caso no entrega una cifra de WIP inicial.
- **Tecnología/calidad:** disponibilidad, defectos, fallo de despliegue, pruebas y resultado 4×.
- **Negocio:** cancelación, exactitud, preparación, puntualidad y NPS; contrastar uso y costo de servir con Operaciones.

Durante recuperación, proponer revisión operativa diaria, forecast semanal y revisión quincenal de beneficios por cohorte. Las metas de la pauta no se convierten automáticamente en compromisos para el Black Friday o día 90: el plan debe explicitar qué se acepta para el corte y cómo se corrige lo pendiente.

## Aceptación concreta de inventario y de los flujos críticos

Protocolo adicional **propuesto**, no dato del caso: antes de autorizar el catálogo/punto, Logística valida conteo físico y conciliación de las combinaciones SKU/ubicación elegibles. Se propone exigir ≥98% de exactitud en ese universo auditable; una discrepancia relevante deja esa combinación fuera de la promesa hasta corregirse. El 95% del caso no trae definición ni muestra: no se afirma que sea la misma medición física ni que una muestra de aceptación represente todas las tiendas. Añadir conteo cíclico de combinaciones con discrepancias o alta rotación, con personas/turnos dentro de PR-04; si no caben, reducir el catálogo aceptado.

Para los eventos se propone un retraso máximo de **120 segundos** entre el movimiento confirmado en origen y su reflejo en stock reservable, probado con venta, devolución, ajuste, reserva y expiración. Medir con IDs y tiempos de origen/destino y detectar pérdida de eventos. Este umbral es un supuesto de diseño, sin demostrar viabilidad de ERP/WMS. Si no puede comprobarse vigencia de fuente, no confirmar una promesa basada solo en la caché. La reserva debe confirmarse de forma consistente o suspenderse para el flujo afectado; el umbral por sí solo no evita sobreventa concurrente.

La prueba D14 debe demostrar captura real desde la fuente. Si solo se reciben lotes de 8–15 minutos, la solución de caché no supera este criterio aunque responda rápido. Cambiar el mecanismo o activar alcance/fecha alternativos; no asumir otra integración gratuita dentro de 110. El costo/frontera de captura de cambios y monitoreo debe estar incluido en ese contrato o explicitarse en el ETC.

En los flujos que se habiliten se propone **cero defectos funcionales bloqueantes**, además de cero críticos de seguridad sin mitigar. La meta agregada ≤2 del caso se conserva para seguimiento, sin utilizarla para autorizar pérdida de pedidos, cobros incorrectos o una operación irrecuperable. Cada salida registra versión, sitio/catálogo, casos críticos aprobados, fecha y conformidades.

## Qué significa recuperación al día 90

Como objetivo propuesto de recuperación, evaluar al D90 las seis metas de calidad/flujo de la pauta sobre universos y ventanas definidos: disponibilidad 99,9%, Lead Time ≤8 días, defectos críticos ≤2, fallos <5%, retrabajo <8% y automatización ≥80%. La interpretación operativa propuesta de disponibilidad es ≥99,9%; el valor literal del caso es una meta sin operador. Mantener el bloqueo de seguridad/función anterior. Cumplir solo una tasa agregada no acredita recuperación.

En D7 se fijan las definiciones: disponibilidad sobre operaciones críticas/ventana; Lead Time con inicio, fin y estadístico; fallos por despliegues; retrabajo sobre esfuerzo total; automatización sobre un universo de casos congelado. Presentar numerador/denominador y tamaño del corte. Si la base M6 no es comparable, conservarla como antecedente y abrir serie nueva, sin inventar reducción. Un número escaso de despliegues o respuestas no sostiene una conclusión general por sí solo.

Las metas de negocio originales continúan como dirección estratégica. Para el alcance reducido no se promete alcanzarlas todas en D90: el comité revisa mejora comparable, adopción, costo de servir y riesgo residual, y aprueba el horizonte de beneficios que permanezca financiado. Si faltan datos para comparar, el resultado se reporta inconcluso y se decide cómo medir o cambiar alcance; no se etiqueta éxito por haber instalado componentes.

## Ruta alternativa y admisión cerradas al 2 de diciembre

El [cierre 12](12_cierre_recuperacion.md) incorpora una alternativa con recursos propios: unidades segregadas exclusivamente, cupos centrales con reserva atómica y preparación/trazabilidad comprobadas en la versión WMS existente. Ese pool puede operar sin eventos de stock generales solo porque otros canales no consumen sus unidades. No se aplica a datos antiguos sin exclusividad ni se considera que un colchón sustituya la reserva. Si no se demuestra el circuito, se suspende ese SKU/sitio. El criterio de ≤120 s corresponde a la ruta de eventos; la alternativa se acepta contra integridad y conciliación de su pool, manteniendo seguridad, carga y aceptación operacional.

Base de campaña propuesta: entrada externa 4×, procesamiento admitido ≤2× solo si se valida, cola de espera ≤60 s, tamaño máximo = tasa admitida ×60 s, y negativa a confirmar nuevas compras al saturarse. Probar puerta/cola y backend con esa mezcla, medir espera, abandonos y completados sobre la demanda total. p95 es del tiempo de respuesta de flujos admitidos frente al p95 válido a 1×; no se compara tiempo con cantidad de tráfico. Error de aplicación ≤1%, común a guion, parámetros y lámina.
