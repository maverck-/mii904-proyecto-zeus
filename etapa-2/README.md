# ZEUS: segunda etapa, control y recuperación

Propuesta del equipo para recuperar ZEUS en 90 días, presentada el **5 de diciembre de 2026**: 25 minutos de exposición y 10 de defensa, con hasta 12 láminas principales más anexos y sin informe aparte. La [presentación, el guion y las notas de defensa](../presentacion/etapa-2/README.md) están en su propia carpeta.

## Escenario

ZEUS está en el **mes 6**, a ocho semanas del Black Friday, y el comité pide un plan de recuperación de 90 días. El directorio ya decidió la base: arquitectura modular con ERP y WMS, APIs, gestión de pedidos y capacidades incrementales. Al mes 6, **BAC 1.350, PV 780, EV 650 y AC 810 MM CLP**. Hay problemas de sincronización de inventario, carga de campaña, seguridad, atraso del WMS, gobierno, calidad y beneficios, más una solicitud de IA sin presupuesto.

Fuentes: [enunciado oficial](../insumos/enunciado-zeus-etapa2.pdf), [pauta consolidada](../insumos/pauta_etapa2.md) y [datos del caso](../insumos/datos_etapa2.json). Las cifras de la primera etapa (1.330 + 170, tramos 675/345/310) son antecedentes y no forman parte de la base financiera de este escenario.

## Cierre técnico y financiero del 2 de diciembre

El [modelo por recursos y operación](12_cierre_recuperacion.md) especifica perfiles, jornadas, tarifas, capacidad semanal, alternativa de inventario y admisión finita. Estima 466,50 de trabajo protegido, EAC 1.386,50 y paquete con provisión 1.416,50, dentro del máximo solicitado 1.500. Los 550 anteriores quedan como techo de control; la diferencia 83,50 no se compromete automáticamente. Se cierra la especificación pendiente con hipótesis calculables, sin simular recursos contratados o pruebas ejecutadas.

## Propuesta

Recomendamos concentrar el trabajo en seguridad, inventario, pedidos e integración con el WMS, preparar una campaña acotada al volumen que se logre probar y pedir hasta 1.500 MM (150 sobre el presupuesto vigente), liberados en tramos en los días 7, 14 y 42. Eventos/caché (110 MM) se aprueba con la condición de superar la prueba del día 14. El asistente de IA y las ampliaciones no esenciales se revisan en el día 90.

| Documento | Contenido |
| --- | --- |
| [Escenario M6 y brechas](00_escenario_y_brechas.md) | Punto de partida, cálculos EVM y datos que faltan. |
| [Gobierno y comunicaciones](01_gobierno_y_comunicaciones.md) | Autoridad, coordinación, escalamiento y capacidad del equipo. |
| [Riesgos y controles](02_riesgos_y_controles.md) | Diez riesgos ordenados por probabilidad e impacto, con dueño, señal y respuesta. |
| [Calidad y tablero](03_calidad_y_tablero.md) | Seis métricas de calidad y flujo, puertas de salida y tablero de decisión. |
| [Finanzas y beneficios](04_finanzas_y_beneficios.md) | EVM, forecast, eficiencia requerida, cinco beneficios con dueño y previsión por recursos. |
| [Plan de recuperación de 90 días](05_plan_recuperacion_90_dias.md) | Seis decisiones, secuencia, puertas de decisión, campaña e IA. |
| [Recomendación ejecutiva](08_recomendacion_ejecutiva.md) | Alcance, límite solicitado, financiamiento por tramos y alternativa de eventos/caché. |
| [Decisiones y supuestos](09_decisiones_y_supuestos.md) | Supuestos del equipo, cómo validarlos y qué hacer si no se sostienen. |
| [Presupuesto de recuperación](10_presupuesto_recuperacion_supuestos.md) | 550 protegidos, 150 diferidos, 110 de eventos/caché y 30 de contingencia. |
| [Cierre por recursos y operación](12_cierre_recuperacion.md) | Costos y capacidad por función, previsión 1.416,50, ruta alternativa y respuestas ante incumplimiento. |

Los aportes de las clases están en [clases 6](../registros/aportes_clase_06.md), [7 y 8](../registros/aportes_clases_07_y_08.md) y [sesiones 07 a 10](../registros/aportes_sesiones_07_a_10.md).

## Pendientes del grupo

- Ratificar la recomendación, el límite de 1.500 MM y el tratamiento de la IA.
- Ratificar los supuestos de recursos del modelo 12, el alcance reducido y la cancelabilidad de los 150 retirados. La estimación ya está desarrollada; su validez empresarial es un supuesto, no una comprobación real.
- Confirmar hora y formato de carga de la presentación.
- Ensayar 25 + 10 minutos con los cuatro integrantes.

Las cifras propuestas son supuestos académicos del equipo, sin cotizaciones ni aprobación empresarial.
