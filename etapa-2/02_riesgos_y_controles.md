# Riesgos, seguridad y controles en M6

**Propuesta de recuperación basada en la [pauta consolidada](../insumos/pauta_etapa2.md).** El escenario informa problemas ya encontrados; el registro siguiente describe sus posibles consecuencias futuras y las respuestas. Diez exposiciones priorizadas, sin probabilidades o pérdidas monetarias inventadas.

P1 agrupa los cinco riesgos que pueden impedir una salida segura de campaña: carga, autorización, stock, WMS y secretos/logs. P2 agrupa los cinco que deterioran costo, plazo o beneficio y se gestionan con alcance, capacidad y gobierno. Dentro de cada grupo, el orden de la tabla siguiente refleja probabilidad e impacto cualitativos, calificados con la evidencia del caso.

| ID / prioridad | Causa → evento futuro → consecuencia | Exposición observada | Respuesta y responsable | Señal / decisión |
| --- | --- | --- | --- | --- |
| REC-01 / P1 | Autorización API vulnerable → acceso indebido → exposición de información y bloqueo de salida | Pentest con hallazgo crítico, evento 3 | Contener acceso afectado, corregir permisos por objeto/rol y repetir pruebas negativas; Tech Lead/CISO | Hallazgo crítico sin cierre verificado: impedir exposición productiva del flujo afectado. |
| REC-02 / P1 | Configuración, secretos y logs inseguros → extracción/abuso → daño y pérdida de trazabilidad confiable | Hallazgos confirmados, sin alcance de datos cuantificado | Revisar accesos y exposición, rotar secretos afectados, reducir datos en logs y verificar configuración; CISO/plataforma | Prueba o revisión aún muestra exposición: contener y corregir antes de liberar; investigar si hubo acceso, sin afirmar filtración ocurrida. |
| REC-03 / P1 | Carga de 4× supera umbral probado → saturación → interrupción y promesas incumplidas | Degradación sobre 2,7× frente a 4× esperado | Prueba representativa, capacidad, colas y control de admisión/modo degradado; Tecnología/Operaciones | No supera carga prevista con condiciones acordadas: limitar demanda admitida o diferir nueva capacidad, con decisión del comité. |
| REC-04 / P1 | Stock llega en 8–15 min → reservas sobre información antigua → cancelación y pérdida de confianza | Cancelación 5,4%; exactitud de inventario reportada 95%, sin método definido | Validar eventos/caché de extremo a extremo, reservas concurrentes, conciliación y colchón; Arquitectura/Logística | Caché rápida sin eventos recientes no cierra riesgo. Deshabilitar promesas del catálogo/punto no confiable y corregir fuente. |
| REC-05 / P1 | Actualización WMS retrasada → reserva/preparación no integradas a tiempo → corte de campaña inviable | Retraso de cuatro semanas, fecha nueva no explicitada | Confirmar entrega y compatibilidad, probar contrato con simuladores y reservar integración; PM/proveedor WMS/Compras | Fecha confirmada no deja tiempo de integración/recuperación: cambiar secuencia/cobertura; no sumar automáticamente las cuatro semanas desde hoy. |
| REC-06 / P2 | Automatización baja y defectos pendientes → fallas escapadas/retrabajo → costo, riesgo y calendario empeoran | 52% automatización, nueve defectos críticos, 12% fallos de despliegue, 19% retrabajo | Seleccionar flujos críticos, pruebas repetibles y causa raíz; QA/Tech Lead | Gate crítico fallido: corregir antes de liberar; detener entrada de opcionales mientras retrabajo impida terminar trabajo seguro. |
| REC-07 / P2 | PM/PO en conflicto y aprobaciones lentas → decisiones bloqueadas → pérdida de las ocho semanas | Conflictos del evento 5; Lead Time 16 días | Acordar autoridad, PO ordena trabajo, PM integra dependencias y Arquitectura/Seguridad participan desde diseño; PM/sponsor | Decisión supera plazo acordado: escalar con opciones e impacto, sin exigir autorización ejecutiva de cada historia. |
| REC-08 / P2 | Ineficiencia y correcciones sin forecast → obligaciones exceden financiación → recuperación interrumpida | CPI 0,8025; AC 810 frente a EV 650; propuesta adicional 110 | Reestimar restante y compromisos, separar costo incluido/incremental y decidir financiación/recorte; Finanzas/PM | EAC supera BAC 1.350 o contrato no financiado: comité decide antes de comprometer. No contabilizar reserva 170 de etapa 1 como dinero disponible. |
| REC-09 / P2 | Mejora técnica sin adopción/capacidad de tienda → proceso no cambia suficientemente → beneficios insuficientes | Preparación 5,1 h, puntualidad 87%, NPS +38; fricción con Operaciones | Validar proceso por turno y costo de servir, formación/soporte y dueño de beneficio; Operaciones/Logística/Comercial | Mejora no sostenida en cohorte comparable: corregir proceso y alcance antes de escalar; no convertir NPS en utilidad. |
| REC-10 / P2 | IA añadida sin presupuesto/datos/capacidad → desvío de recursos y nueva exposición → demora de recuperación | Evento 8, sin presupuesto específico | Diferir construcción y contratación; registrar hipótesis para revisión posterior; PO/Comercial con Finanzas/CISO | Entrada de IA desplaza correcciones obligatorias: rechazar incorporación al corte actual; revisar solo tras gates y capacidad financiada. |

## Orden de exposición

Calificación cualitativa del equipo. La probabilidad se juzga con hechos ya observados en M6; el caso no entrega frecuencias para estimarla numéricamente.

| Orden | Riesgo | Probabilidad / impacto | Fundamento |
| ---: | --- | --- | --- |
| 1 | REC-03 Carga 4× | Alta / Alto | Degradación ya observada sobre 2,7× y demanda esperada 4×. |
| 2 | REC-01 Autorización API | Alta / Alto | Hallazgo crítico confirmado por pentest; el CISO bloquea salida. |
| 3 | REC-04 Stock 8–15 min | Alta / Alto | La cancelación por stock (5,4%) ya ocurre con la sincronización actual. |
| 4 | REC-05 WMS | Alta / Alto | Retraso de cuatro semanas informado, sin fecha nueva. |
| 5 | REC-02 Secretos, configuración y logs | Media / Alto | Hallazgos confirmados; alcance de datos expuestos sin cuantificar. |
| 6 | REC-08 Costo | Alta / Medio | CPI 0,8025; se controla con alcance y tramos. |
| 7 | REC-06 Calidad de entrega | Alta / Medio | 52% automatización, 19% retrabajo, 12% fallos de despliegue. |
| 8 | REC-07 Coordinación | Alta / Medio | Conflicto PM/PO y Lead Time de 16 días. |
| 9 | REC-09 Adopción | Media / Medio | Mejoras parciales; fricción con Operaciones. |
| 10 | REC-10 IA | Baja / Medio | Baja mientras se difiere; sube si entra al corte de campaña. |

## Controles y riesgo residual

| Dominio | Prevención | Detección | Corrección / recuperación | Evidencia de aceptación |
| --- | --- | --- | --- | --- |
| Datos y API | Privilegio mínimo, autorización por objeto/rol, minimización y secretos protegidos | Pruebas negativas, revisión de configuración y logs | Revocación/rotación, contención y recuperación según diagnóstico | Retest independiente del hallazgo; conformidad CISO. |
| Inventario/pedido | Contrato de eventos, idempotencia, reserva/expiración y regla de stock reservable | Telemetría de frescura de fuente, conciliación y pedidos discrepantes | Suspender promesa afectada, conciliar y restaurar flujo | Prueba con movimientos reales y excepciones; Logística y Tecnología. |
| Campaña/operación | Capacidad, límites de admisión y despliegue gradual | Prueba 4×, disponibilidad transaccional, colas y errores | Modo degradado/reversión probado y soporte | Resultados de carga y recuperación más aceptación operativa. |

Tras cada respuesta, registrar exposición residual, evidencia y quién la acepta. No presumir que instalar el control eliminó el riesgo. La meta de defectos críticos ≤2 de la tabla no habilita dos vulnerabilidades críticas de seguridad: el bloqueo del CISO se mantiene para críticos sin mitigar.

La sesión 08, pp. 5–18, y clase 7 aportan los conceptos de riesgo/issue, control, evidencia y autoridad. Las obligaciones legales o contractuales concretas deben vincularse a controles verificables; no trasladar al retail requisitos de biometría o retención de logs del ejercicio docente.

## Evidencia de cumplimiento y proveedor

El corpus permite definir controles, pero no verificar una interpretación jurídica ni plazos regulatorios específicos. No se agregan leyes o fechas por inferencia. CISO, responsable de datos y asesoría jurídica identifican obligaciones aplicables en el expediente de salida; una conclusión legal no se sustituye por superar un pentest.

| Frente | Evidencia propuesta | Dueño y decisión |
| --- | --- | --- |
| Acceso y uso de datos | Inventario de datos/campos expuestos, destinatarios y roles, permisos por objeto y prueba negativa | CISO/responsable de datos: cerrar acceso no autorizado antes de exponer. |
| Logs, secretos y trazabilidad | Datos minimizados, acceso restringido, rotación/revocación y política de retención aprobada para este flujo | CISO/plataforma: no importar un plazo de retención del caso de onboarding; controlar exposición y conservar evidencia pertinente. |
| Incidente o sospecha | Preservación de evidencia, contención y evaluación documentada de alcance/obligaciones de comunicación | CISO con asesoría jurídica: activar protocolo si corresponde; no afirmar filtración o notificación obligatoria ya determinada. |
| WMS/eventos | Fecha confirmada, contrato de interfaz, acceso de prueba, aceptación, soporte, salida y costos/penalidades identificados | PM/Compras/proveedor: decidir ruta y compromiso financiado. No presumir entrega D28, precio fijo o compensación ya aceptados. |

La seguridad residual que se acepta debe tener autoridad y condición registradas. Los críticos sin mitigar no son una excepción aprobable por presión comercial en este escenario.
