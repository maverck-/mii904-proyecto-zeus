# Escenario M6 y brechas por resolver

**Base contrastada con PDF oficial el 1 de diciembre.** Fuentes: [PDF y pauta consolidada](../insumos/pauta_etapa2.md), clase 7 y material docente 08–10. Ya se dispone de tablas, rúbrica y costo/plazo de eventos/caché. Las decisiones de recuperación son propuestas del equipo; el PDF original ya está incorporado y no modifica los datos usados.

## Qué cambia respecto de nuestra primera etapa

La arquitectura modular con ERP/WMS conservados ya está aprobada en el escenario. Estamos en M6, con ocho semanas para el Black Friday, retrasos, hallazgos de seguridad, brecha de carga y mejoras piloto parciales. La evaluación solicita un plan de recuperación de 90 días. No se supone que nuestra planificación anterior se ejecutó ni que sus recursos/contratos fueron autorizados.

El presupuesto impuesto es **BAC 1.350 MM CLP**, no la envolvente propuesta de 1.500. La propuesta anterior de reserva 170, tramos y calendario queda como antecedente; no acredita financiación o saldo disponible en M6.

## Lectura financiera inicial calculada

Entradas: FIN-01 a FIN-04, leídas en 6:07–7:26. Importes en MM CLP. Estos cálculos se basan solo en esos cuatro datos y no requieren inventar incidentes o contratos.

| ID | Indicador | Valor | Cálculo / supuesto |
| --- | --- | ---: | --- |
| EVM-01 | CPI | 0,8025 | EV / AC. |
| EVM-02 | SPI | 0,8333 | EV / PV. |
| EVM-03 | CV, MM | -160 | EV − AC. |
| EVM-04 | SV, MM | -130 | EV − PV; valor presupuestado, no días de retraso. |
| EVM-05 | EAC si el restante vuelve al costo presupuestado, MM | 1.510,00 | AC + (BAC − EV). |
| EVM-06 | EAC si persiste la eficiencia de costo acumulada, MM | 1.682,31 | BAC / CPI. |

CPI/SPI bajo 1 indican menor desempeño contra la línea base valorada. El gasto 810 compra trabajo presupuestado en 650, y el trabajo completado queda por debajo de los 780 previstos. Eso no mide el beneficio comercial ni permite convertir SPI directamente en una fecha de cierre.

Los dos EAC son escenarios condicionados, no una predicción aprobada ni un rango probabilístico. Reestimar el restante por trabajo, especialidad y contrato. No añadir de nuevo costos de recuperación si ya están incluidos en ETC/EAC. Las capturas confirman 110 MM y cinco semanas de eventos/caché; falta delimitar su inclusión en el restante, alcance y costo operativo antes de sumar incrementos.

## Diagnóstico integrado

Hay mejora de negocio y brechas de ejecución contra el plan al mismo tiempo: cancelación 7,8%→5,4%, inventario 91%→95%, preparación 7,2→5,1 h, NPS +32→+38 y puntualidad 82%→87%. Todas siguen bajo las metas del caso. Disponibilidad 99,1%, Lead Time 16 días, nueve defectos críticos, 12% fallos, 19% retrabajo y 52% automatización requieren una recuperación verificable, no solo reportar avance.

La carga de campaña se estima en 4× y la plataforma se degrada sobre 2,7×. Seguridad encontró una vulnerabilidad crítica y problemas de datos/configuración/secretos; WMS se retrasa cuatro semanas. El conflicto PM/PO y las aprobaciones lentas conectan los síntomas técnicos con decisiones y coordinación. La solicitud de IA competiría por una capacidad ya comprometida.

## Qué está cerrado y qué debe decidirse

| Contenido | Estado |
| --- | --- |
| Tablas de calidad/flujo, negocio y rúbrica | Incorporadas en [pauta](../insumos/pauta_etapa2.md), desde PDF pp. 4–5 y 7, coincidentes con el PPTX previo. |
| Eventos/caché | 110 MM, cinco semanas, lámina 3. No confundir costo propuesto con autorizado ni caché con stock físico actualizado. |
| Seis decisiones de recuperación | Mantener, cambiar, detener, acelerar, diferir y medir; desarrolladas en [plan](05_plan_recuperacion_90_dias.md). |
| Presupuesto de recuperación y capacidad por función | El [cierre por recursos](12_cierre_recuperacion.md) detalla perfiles, jornadas, tarifas, servicios y capacidad semanal bajo supuestos. La previsión con provisión es 1.416,50; contratación, disponibilidad y pruebas son hitos del escenario, no resultados ya confirmados. |
| Datos de medición y retorno | Falta muestra, cobertura, ventanas, volumen, margen y costo de servir. No inventar retorno numérico. |
| Original completo y carga académica | PDF original recibido y contrastado el 1 de diciembre. Siguen pendientes hora límite y formato de carga; el PDF no los especifica. |

## Recomendación propuesta

Recuperar la arquitectura modular autorizada, con seguridad, datos, dependencia WMS y desempeño como prioridades; diferir IA. Adoptar campaña acotada como base, ampliable a completa según gates, o diferir nuevas capacidades si no se cumplen, y usar los 90 días para recuperación y estabilización posterior. La auditoría de cobertura distingue lo desarrollado de lo que el equipo debe ratificar. No se construye todavía una presentación final.
