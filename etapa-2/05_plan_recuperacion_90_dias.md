# Plan ejecutivo de recuperación de 90 días

**Propuesta del equipo para revisión.** Se cuenta desde el corte empresarial M6, no desde el 29 de noviembre ni desde la entrega académica. Fuente de restricciones: [pauta](../insumos/pauta_etapa2.md). Las ocho semanas disponibles para el Black Friday son aproximadamente 56 días; los 90 días incluyen estabilización posterior.

## Recomendación al comité

Mantener la arquitectura modular autorizada y concentrar la capacidad en recuperar seguridad, integridad del pedido, integración WMS y desempeño de campaña. Diferir IA y ampliaciones no esenciales. Adoptar como base una campaña acotada al volumen, catálogo y sitios que superen las pruebas, con ampliación a campaña completa en D42/D49 si la evidencia la sostiene. Si la campaña acotada tampoco resulta segura, diferir nuevas capacidades y preservar los canales existentes que puedan operar de forma segura.

No recomendar salida al volumen esperado con la plataforma actual: se degrada sobre 2,7× y se espera 4×. Tampoco basta aprobar 110 MM de eventos/caché: hay una brecha financiera previa y faltan costos de respuesta. El comité debe decidir el paquete integrado con forecast, alcance y evidencia.

La versión integrada solicita autorización máxima 1.500, hasta 150 sobre BAC, sin presumir aprobación. El máximo de restante es 690, incluida provisión. El [cierre por recursos](12_cierre_recuperacion.md) estima restante 576,50 antes de provisión y 606,50 con ella: paquete total 1.416,50. Mantiene 550 como techo protegido, no costo previsto. Los tramos son máximos; no se firma ni paga todo por llegar al día de revisión. Si recursos, dedicaciones o contratos no sostienen la ruta, reestimar y reducir alcance o diferir antes de comprometer.

## Las seis decisiones exigidas por la pauta

| Decisión | Propuesta concreta | Autoridad / evidencia |
| --- | --- | --- |
| Mantener | ERP/WMS y arquitectura modular aprobados; propósito omnicanal y continuidad. | Comité conserva mandato; cambios se evalúan contra beneficio, costo y riesgo. |
| Cambiar | Derechos PM/PO, participación temprana de Seguridad/Operaciones, proceso de Arquitectura y forecast semanal. Campaña acotada como base y financiación por tramos TR-01 a TR-04. Validar eventos/caché con fuente real en D14. | Sponsor/PM, PO, Arquitectura, CISO y Finanzas; responsables, plazos y pruebas. |
| Detener | Exposición del flujo vulnerable y propagación de liberaciones con controles críticos fallidos; entrada de opcionales que desplaza correcciones; pagos restantes de eventos/caché si falla la prueba D14. | CISO/Tecnología/Operaciones contienen; comité resuelve impacto de alcance/fecha. |
| Acelerar | Cierre de seguridad, contrato/prueba WMS, carga 4×, pruebas de pedidos/inventario y diagnóstico financiero. | Dueños técnicos y de proceso; evidencia de cierre, no porcentaje de avance declarado. |
| Diferir | Construcción/contratación del asistente generativo y expansión no esencial para el corte seguro. | PO/Comercial con comité; registrar costo de oportunidad y condición de revisión. |
| Medir | Calidad/flujo, capacidad autorizada, costo a término, CPI de recuperación semanal, con EV y AC del mismo corte y cinco indicadores de negocio de M6. | Tablero con dueño y decisión; revisar según 03/04, sin simular resultados. |

## Secuencia, responsables y puertas de decisión

| Ventana propuesta | Trabajo y resultado esperado | Responsable / puerta |
| --- | --- | --- |
| Días 1–7 | Contener exposición crítica; clasificar nueve defectos; acordar autoridad, lista única de recuperación y costo/compromisos. Confirmar fecha WMS y viabilidad/costo de eventos/caché. | PM, CISO, Arquitectura, Operaciones y Finanzas. Día 7: comité decide alcance de recuperación, límite financiero y próximos compromisos; libera TR-01 (260). |
| Días 8–14 | Primera semana de eventos/caché si se autoriza, con prueba temprana de fuente/reserva/fallos; retest de seguridad, carga y aceptación operacional. Reservar capacidad por función. | Tech Lead/QA/proveedor/Operaciones. Día 14: continuar eventos/caché y liberar TR-02 (340), o activar pool exclusivo con reserva consistente y catálogo acotado. |
| Días 15–35 | Implementar/validar eventos/caché si se autoriza, integrar WMS según su fecha confirmada y ampliar pruebas críticas/telemetría. Formación y soporte se preparan en paralelo. | Tecnología/Logística/QA. Revisar semanalmente ruta y EAC; cada retraso debe explicitar impacto en campaña. |
| Días 36–42 | Completar solución/integración inicial, revisar cohortes y costo de servir y decidir si la campaña acotada se amplía a completa. | CISO/Tecnología/Operaciones. Día 42: comité fija tamaño de campaña sujeto a aceptación integrada final; libera TR-03 (60). |
| Días 43–49 | Aceptación integrada de pedido, inventario, carga y recuperación; ensayo de reversión/soporte, turnos y admisión. | Dueño de servicio/Operaciones/CISO. Día 49: go/no-go con conformidades y ventana real de observación declarada; no iniciar ampliación productiva sin aceptación ni acreditar siete días de disponibilidad de una versión aún no expuesta. |
| Días 50–56 aproximadamente | Salida gradual en días 50–52 si se acepta; congelamiento de cambios no esenciales desde día 53 y protección de campaña. Contener, limitar admisión o revertir según el plan ensayado. | Operación/CISO y PM; comité para excepción material. Confirmar día comercial exacto. |
| Días 57–70 | Analizar incidentes, estabilizar y evaluar resultado/costo de operación. Corregir brechas que persistieron sin reintroducir alcance automático. | Dueños de servicio y beneficio; revisión quincenal. |
| Días 71–90 | Reestimar horizonte restante y revisar valor, capacidad y presupuesto; decidir nuevas expansiones e IA solo con base suficiente. | Finanzas/Comercial/Operaciones y comité. Día 90: evaluar los seis objetivos de calidad/flujo propuestos en 03, mejora de negocio comparable y exposición residual; decidir continuidad, rediseño o detención de obligaciones futuras. |

Las fechas son una propuesta de trabajo, no rendimientos garantizados. Cinco semanas de eventos/caché y cuatro semanas de retraso WMS no se suman ni se superponen automáticamente. La fecha base de la actualización WMS no está informada; confirmar si existe trabajo paralelo real. Si ambas dependencias fueran seriales, nueve semanas antes de pruebas excederían las ocho disponibles para campaña. Ese hallazgo debe cambiar alcance o fecha.

El calendario supone iniciar el trabajo autorizado de eventos/caché el día 8 y completar cinco semanas hacia el día 42, con pruebas tempranas durante construcción. Confirmar que esas cinco semanas contemplen la integración necesaria; si la validación exige tiempo adicional, usarlo para elegir cobertura o diferir, no ocultarlo dentro de los días de campaña.

La capacidad se valida por función: seguridad, ERP/WMS/OMS, QA/rendimiento, plataforma, tienda/Logística y soporte. No asumir que los equipos o células presupuestados en la primera propuesta están disponibles en M6 ni que los perfiles son intercambiables.

La ruta adopta como condición de planificación disponer de WMS compatible hacia día 28, después de confirmar fecha y alcance en día 7. No se deduce esa fecha del retraso informado. La [recomendación ejecutiva](08_recomendacion_ejecutiva.md) y los [supuestos SR2-01 a SR2-18](09_decisiones_y_supuestos.md) fijan mandato financiero, límites de prueba y respuesta cuando falla una condición.

## Tratamiento de IA

La solicitud es un asistente generativo de compras sin presupuesto específico, con dudas de calidad de datos y riesgo, y con la capacidad del equipo comprometida (PDF, p. 4). Evaluamos las cinco salidas que pide la pauta.

| Opción | Condiciones, riesgo y costo de oportunidad | Evaluación |
| --- | --- | --- |
| Incorporar ahora | Sin presupuesto. Usaría especialistas que hoy cierran seguridad, inventario y carga. Con stock de 8–15 minutos de retraso, el asistente podría ofrecer productos sin disponibilidad. | Descartada. |
| Experimentar antes de campaña | Aun acotado, exige datos permitidos, controles, pruebas de respuestas y atención humana, y compite por la misma capacidad antes de D49. | Descartada para este corte. |
| Postergar | Conserva la hipótesis comercial y deja la capacidad en la recuperación. El costo es aplazar un beneficio que todavía no está cuantificado. | Recomendada hasta D90. |
| Rechazar temporalmente | Evita el riesgo, pero sin condiciones ni fecha de revisión la hipótesis queda abandonada. | Menos útil que postergar con condiciones. |
| Reformular | Definir el problema de compra, el beneficio incremental, los datos de catálogo e inventario conciliados, la seguridad, el costo total y una capacidad propia. | Recomendada junto con postergar: el caso reformulado se presenta en D90. |

Una eventual exploración posterior requiere un límite de costo y exposición autorizado; no se presenta como experimento gratuito.

## Seguimiento y cambios de línea base

Usar los [diez riesgos](02_riesgos_y_controles.md), [gates/tablero](03_calidad_y_tablero.md) y [forecast/beneficios](04_finanzas_y_beneficios.md) como un mismo sistema. Registrar cada decisión con condición, autoridad y próxima revisión. Proponer línea base revisada de costo, alcance y calendario del paquete reducido, con presupuesto de trabajo de recuperación 576,50, previsión con provisión 1.416,50 y límite total solicitado hasta 1.500, solo después de autorización en D7. Los 30 requieren una regla de uso explícita del comité; no se presume reserva libre. Conservar la línea base original BAC 1.350, PV 780, EV 650 y AC 810 para explicar variaciones. Los 650 no se convierten en mayor EV por rebaselinar; para el trabajo futuro reconocer valor solo contra entregables aceptados y reglas acordadas, no horas gastadas o porcentaje declarado. No trasladar los CPI/SPI históricos sin identificar su base revisada.

## Recursos y decisiones ya propuestos para el cierre

El [modelo 12](12_cierre_recuperacion.md) detalla trece semanas, perfiles no intercambiables, cinco jornadas hábiles de aceptación integrada y guardia D50–60 con seis personas rotativas. Se reserva acceso/ERP desde D7 para que la prueba D14 no dependa de una partida aún sin autorización. El costo protegido se estima en 466,50 frente al techo 550, sin horas extra sostenidas. La disponibilidad de personas y tarifas son hipótesis, no confirmaciones del caso. Si la fecha real/festivos, WMS o dedicación las invalidan, se reestima y se aplica la alternativa limitada/diferida; no se oculta el cambio en la semana de campaña.
