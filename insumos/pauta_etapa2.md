# Pauta de ZEUS, segunda etapa: registro consolidado

**Actualizado el 1 de diciembre de 2026. Fuente principal: [PDF oficial entregado por el profesor](enunciado-zeus-etapa2.pdf).** Ocho páginas: portada en p. 1, contenido en pp. 2–7 y una última página con cabecera/pie, sin requisitos adicionales. El contraste del 1 de diciembre no detectó diferencias sustantivas respecto de las capturas y clases utilizadas.

Las referencias de este resumen se actualizan a páginas del PDF; ya no falta el original. Las aclaraciones orales de [clase 7](../transcripciones/clase-07_completa.md) y [clase 8](../transcripciones/clase-08_completa.md) siguen sustentando fecha y presentación sin informe adicional, que el PDF no explicita.

## Objetivo y escenario

Recuperar el desempeño de ZEUS, gestionar riesgos y proteger el valor estratégico, mediante una propuesta ejecutiva al comité. Aplicar sesiones 7 a 10 integrando fundamentos y decisiones de la primera etapa (PDF, p. 6).

Al corte **M6**, faltan aproximadamente **ocho semanas para Black Friday**. El directorio aprobó arquitectura modular, ERP/WMS conservados, APIs, gestión de pedidos y capacidades incrementales (PDF, p. 3). La situación rige aunque la primera propuesta del grupo hubiera sido otra. Mantener supuestos explícitos, coherencia entre artefactos y dominio del conjunto por los integrantes; la cantidad de documentos no agrega puntaje por sí sola (PDF, p. 2).

## Estado financiero y eventos

PDF, p. 3: **BAC 1.350, PV 780, EV 650, AC 810 MM CLP**. Se admite EVM u otra técnica de análisis, conectando cualquier cálculo con una decisión de gestión. Los datos estructurados están en [datos_etapa2.json](datos_etapa2.json).

| Evento | Dato confirmado en PDF | Fuente |
| --- | --- | --- |
| 1. Inventario | Sincronización ERP de 8–15 min. Arquitectura propone eventos/caché por **110 MM CLP y cinco semanas**. | PDF, p. 3. |
| 2. Campaña | Demanda prevista de 4× tráfico habitual; degradación sobre 2,7×; negocio insiste en salir. | PDF, p. 3. |
| 3. Ciberseguridad | Vulnerabilidad crítica de autorización API, exposición excesiva de datos en logs, configuración insegura y gestión de secretos deficiente. CISO impide salida con críticos sin mitigar. | PDF, pp. 3–4. |
| 4. WMS | Actualización necesaria con cuatro semanas de retraso; afecta reserva, preparación y tiendas. No se entrega aquí una nueva fecha absoluta. | PDF, p. 4. |
| 5. Gobierno | Conflicto PM/PO, Arquitectura lenta, autonomía discutida, Seguridad tardía, brecha con Operaciones y reporte porcentual a PMO tradicional. | PDF, p. 4. |
| 6. Calidad | Indicadores técnicos/flujo bajo objetivo y pruebas automatizadas insuficientes. | PDF, pp. 4–5. |
| 7. Beneficios | Mejoras piloto parciales, lejos de metas estratégicas. | PDF, pp. 4–5. |
| 8. IA | Asistente generativo de compras sin presupuesto específico; dudas de calidad de datos/riesgos y capacidad comprometida. | PDF, p. 4, y clase 7, 11:02–11:30. |

## Indicadores de calidad y flujo

PDF, pp. 4–5: tabla de calidad y su continuación. Los operadores explícitos se conservan; «<» no equivale a «≤». Disponibilidad muestra 99,9% sin operador y se registra como meta; un criterio ≥99,9% debe identificarse como definición operativa del equipo.

| ID | Indicador | Actual | Objetivo |
| --- | --- | ---: | ---: |
| Q-01 | Disponibilidad piloto | 99,1 % | meta 99,9 % |
| Q-02 | Lead Time | 16 días | <= 8 días |
| Q-03 | Defectos críticos | 9 cantidad | <= 2 cantidad |
| Q-04 | Fallos de despliegue | 12 % | < 5 % |
| Q-05 | Retrabajo | 19 % | < 8 % |
| Q-06 | Automatización de pruebas | 52 % | >= 80 % |

## Indicadores de negocio

PDF, p. 5, tabla de negocio. NPS se expresa en puntos, no en porcentaje. La tabla no entrega volumen, margen, muestra, denominadores o una serie temporal completa.

| ID | Indicador | Antes | Actual | Meta |
| --- | --- | ---: | ---: | ---: |
| B-01 | Cancelación por stock | 7,8 % | 5,4 % | < 2 % |
| B-02 | Exactitud de inventario | 91 % | 95 % | >= 98 % |
| B-03 | Tiempo preparación | 7,2 h | 5,1 h | < 3 h |
| B-04 | NPS digital | 32 puntos NPS | 38 puntos NPS | meta 48 puntos NPS |
| B-05 | Pedidos a tiempo | 82 % | 87 % | >= 95 % |

La pregunta del sponsor es si el sobrecosto señala fracaso o construcción de capacidad con beneficios futuros. La respuesta debe relacionar desempeño, riesgo y valor; ni EV ni mejora de un indicador operativo demuestran por sí solos retorno monetario.

## Análisis requerido

PDF, p. 6, contrastado con clase 7, 13:43–16:57:

1. Liderazgo, equipos y comunicaciones: conflictos PM/PO, derechos de decisión, Arquitectura, Seguridad, Operaciones, proveedores y escalamiento; proponer cambios concretos.
2. Aproximadamente **8–10 riesgos críticos**, con causa, evento, consecuencia, exposición, respuesta, responsable y señal de control.
3. Calidad: prevención/control, quality gates, DoD, pruebas, seguridad, desempeño, disponibilidad y observabilidad.
4. Métricas de proyecto, flujo, tecnología y negocio; indicar la decisión que habilita cada una.
5. Finanzas: PV/EV/AC, forecast, escenarios y mantener o revisar línea base.
6. Beneficios: cadena entrega → adopción → outcome → beneficio → valor y dueños de realización.
7. IA: decidir incorporar, experimentar, postergar, rechazar temporalmente o reformular; justificar condiciones, riesgo y costo de oportunidad.
8. Plan ejecutivo de recuperación de **90 días**.

El PDF, pp. 6–7, exige explicitar seis tipos de decisión en el plan: **mantener, cambiar, detener, acelerar, diferir y medir**. No son seis metodologías ni seis documentos separados.

## Presentación y evaluación

PDF, p. 7: máximo **35 minutos**, estructura recomendada **25 de exposición + 10 de preguntas/defensa**, hasta **12 diapositivas principales + anexos**. Narrativa sugerida: estado real → causas → riesgos → desempeño → calidad → finanzas → beneficios → alternativas → decisiones → plan de 90 días.

La clase 7, 18:24–18:50, aclara **presentación sin informe aparte**. Fecha: **5 de diciembre de 2026**, confirmada por clase 7, 2:10–2:23, y clase 8, 0:23–0:40. No se identifica hora límite de carga ni formato de archivo en el PDF; el calendario de clase 09:35–12:10 no los sustituye.

| Criterio | Ponderación |
| --- | ---: |
| Diagnóstico integrado y decisiones críticas | 10% |
| Equipos, liderazgo y comunicaciones | 15% |
| Riesgos, ciberseguridad y cumplimiento | 20% |
| Calidad, métricas y desempeño | 20% |
| Gestión financiera y forecast | 15% |
| Beneficios y generación de valor | 10% |
| Plan integrado de recuperación y gobernanza | 5% |
| Defensa ejecutiva | 5% |

**Total: 100%.** La rúbrica de primera etapa permanece en su [pauta original](pauta.md), sin reemplazarse por esta. Foco de evaluación: seleccionar, integrar y justificar decisiones con criterio profesional sobre valor, incertidumbre, restricciones y trade-offs (PDF, p. 7).

## Procedencia y comparación local

PDF conservado sin modificación en `enunciado-zeus-etapa2.pdf`. Nombre recibido: «Trabajo Grupal - Proyecto ZEUS (2da Etapa).pdf». SHA-256: `6054962026e3b44bc6ba3de57cfb47b66fca3b26c3066234a1cab724b88cd6b0`. Tamaño: 220295 bytes. Recibido el 1 de diciembre de 2026. Tablas extraídas y contrastadas con los datos previamente registrados; revisión visual de las ocho páginas. Coinciden cuatro entradas financieras, seis indicadores de calidad/flujo, cinco de negocio, ocho ponderaciones y seis decisiones del plan, incluidos los operadores.

El PPTX previo se conserva con su huella `fcb15f522adcd6eb10d9c71cb8bf2f09e39bceab47c546152a0baa40974fd7d4`. Sus referencias por lámina quedan como historial. Las presentaciones temáticas 08/09/10 son apoyo conceptual de otros ejercicios, no reemplazan este PDF.
