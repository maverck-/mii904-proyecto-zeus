# Estimación y capacidad supuestas para cerrar la recuperación

**2 de diciembre de 2026. Propuesta académica para revisión.** Este modelo dimensiona trabajo por perfil, jornadas, tarifa y servicio. Sus entradas son supuestos nominales, no cotizaciones, disponibilidad confirmada ni resultados de pruebas. Se contrastan con el límite anterior de 550; no se redistribuyen esos 550 para hacerlos coincidir por construcción.

## Decisión financiera resultante

Mantener la solicitud de autorización máxima de **1.500 MM**, con liberaciones condicionadas y menor alcance. La estimación de trabajo protegido es **466,50**, frente al límite de control de 550. Con AC 810 y eventos/caché 110, el costo previsto es **1.386,50**; una provisión de 30 lleva el paquete previsto a **1.416,50**. Los **83,50** restantes hasta el límite quedan sin compromiso y no se suman como segunda reserva ni ingreso. La autorización máxima sigue requiriendo hasta 150 sobre BAC, pero el caso base no presume gastar todo el máximo.

Los 550 conservan su función de techo del paquete protegido; los 150 retirados del alcance siguen fuera de financiación. Reactivarlos al mismo costo supuesto elevaría la previsión con provisión a **1.566,50**, por encima de 1.500. La operación recurrente posterior a D90 y obligaciones inevitables deben declararse antes de aprobar, sin ocultarlas en otro proyecto.

## Frontera y disponibilidad asumidas

Hasta **10 tiendas elegibles del piloto, un CD y dos familias**, máximo **100 SKU por tienda**, dos turnos por tienda. El escenario M6 no da esos tamaños: son límites propuestos de recuperación. No se promete extender a 68 tiendas. Si el piloto real difiere o más sitios son necesarios, el costo debe recalcularse.

D1 se modela como lunes. S1–S13 tienen cinco jornadas hábiles; D90 es sábado. Gates de fin de semana pueden resolverse al cierre hábil anterior. La fecha real y festivos requieren remapeo, no se heredan como hechos.

- Las personas de cada perfil son distintas; ningún perfil se intercambia automáticamente.
- Jornadas contratadas dedicadas a ZEUS según la matriz, sin horas extra sostenidas.
- Contención/diagnóstico S1 solo con recursos ya autorizados en BAC; ningún adicional se contrata antes de D7.
- Tarifas nominales supuestas, cargadas con costos de empleador/proveedor y tributos aplicables para este ejercicio; no estimaciones de mercado.
- 264 horas de guardia cubren once días continuos con seis personas rotativas, sin cargar esas mismas horas a desarrollo o mesa de ayuda.
- No se compromete dotación ni cobertura superior sin recalcular costo y capacidad.

El equipo técnico de integración comprende un arquitecto, seis desarrolladores y dos especialistas ERP/WMS/OMS. QA, Seguridad, tienda y soporte son frentes distintos. Los referentes locales participan parcialmente; no son veinte desarrolladores ni veinte personas a jornada completa durante todo el plan.

## Cálculo por perfil

MM CLP por jornada de ocho horas. Costo = jornadas totales × tarifa; no confundir jornadas asignadas con trabajo aceptado para EV.

| ID | Partida | Perfil | Personas máx. | Jornadas totales | MM/jornada | MM |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| R01 | PR-01 | Arquitectura | 1 | 40 | 0,45 | 18 |
| R02 | PR-01 | Backend e integraciones | 6 | 330 | 0,32 | 105,60 |
| R03 | PR-01 | Especialistas ERP/WMS/OMS | 2 | 90 | 0,38 | 34,20 |
| R04 | PR-02 | Seguridad | 2 | 70 | 0,38 | 26,60 |
| R05 | PR-02 | Plataforma para remediación | 1 | 45 | 0,34 | 15,30 |
| R06 | PR-03 | QA y automatización | 4 | 220 | 0,24 | 52,80 |
| R07 | PR-03 | Rendimiento y admisión | 2 | 60 | 0,32 | 19,20 |
| R08 | PR-04 | Logística y proceso de tienda | 2 | 80 | 0,22 | 17,60 |
| R09 | PR-04 | Formación y despliegue en terreno | 4 | 120 | 0,16 | 19,20 |
| R10 | PR-04 | Referentes locales, dos por tienda | 20 | 80 | 0,10 | 8 |
| R11 | PR-04 | Mesa de ayuda a tiendas | 2 | 70 | 0,14 | 9,80 |
| R12 | PR-05 | Project Manager | 1 | 60 | 0,30 | 18 |
| R13 | PR-05 | Product Owner | 1 | 45 | 0,26 | 11,70 |
| R14 | PR-05 | Control financiero y PMO | 1 | 35 | 0,22 | 7,70 |
| R15 | PR-05 | Documentación y traspaso | 1 | 20 | 0,20 | 4 |

## Servicios y costos distintos de las jornadas

| ID | Partida | Concepto supuesto | MM |
| --- | --- | --- | ---: |
| S01 | PR-01 | Adaptación del proveedor WMS | 20 |
| S02 | PR-02 | Pentest y retest independiente | 15 |
| S03 | PR-03 | Entorno, telemetría y servicio de admisión para pruebas | 18 |
| S04 | PR-04 | Guardia de operación D50–60: 264 h a 0,075 MM/h | 19,80 |
| S05 | PR-04 | Traslados para diez tiendas | 12 |
| S06 | PR-04 | Dispositivos de apoyo para diez tiendas | 10 |
| S07 | PR-04 | Materiales y preparación de formación | 4 |

La adaptación WMS, el pentest, infraestructura, dispositivos y guardia son montos de planificación a negociar. El contrato de 110 cubre captura/eventos/caché; integración de pedidos/admisión y aceptación independiente se imputan a PR-01/PR-03. Cada hora y factura se registra una sola vez. L1 atiende a las tiendas; la guardia externa cubre operación/alertas y contención de campaña. Requiere personal capaz de triage, reversión y escalamiento, no disponibilidad ilimitada de todas las especialidades por una sola persona.

## Resultado por partida

| ID | Estimación por recursos MM | Techo previo MM | Entrega verificable |
| --- | ---: | ---: | --- |
| PR-01 | 177,80 | 190 | Reserva/pedido e interfaz WMS; admisión y conciliación aceptadas |
| PR-02 | 56,90 | 70 | Corrección y retest de autorización, secretos y logs |
| PR-03 | 90 | 110 | Pruebas críticas, carga de entrada/admitida y recuperación |
| PR-04 | 100,40 | 120 | Conteo, formación por turno, sitios aceptados y soporte hasta D90 |
| PR-05 | 41,40 | 60 | Decisiones, forecast y traspaso/cierre del alcance reducido |

Total protegido estimado: **466,50 MM**. Sus tarifas y disponibilidades siguen siendo hipótesis. Se puede auditar la cuenta y el solapamiento; no se certifica que un proveedor acepte esos precios.

## Carga semanal y aceptación

La matriz detallada por perfil queda en las herramientas locales. Esta tabla permite comprobar la carga agregada y los hitos. Ningún perfil supera cinco jornadas por persona/semana en el caso base; la guardia de campaña es un servicio separado con rotación.

| Semana | Días calendario | Jornadas asignadas | Equivalente de dedicación semanal | Hito/resultado |
| --- | --- | ---: | ---: | --- |
| S1 | D1–D7 | 59 | 11,80 | Contención, diagnóstico y autorización D7 |
| S2 | D8–D14 | 85 | 17 | Prueba de captura D14; acceso ERP financiado desde D7 |
| S3 | D15–D21 | 104 | 20,80 | Construcción, pruebas, adopción o estabilización según el frente |
| S4 | D22–D28 | 103 | 20,60 | Compatibilidad WMS hacia D28 o ruta alternativa |
| S5 | D29–D35 | 111 | 22,20 | Construcción, pruebas, adopción o estabilización según el frente |
| S6 | D36–D42 | 131 | 26,20 | Solución e integración inicial hacia D42 |
| S7 | D43–D49 | 153 | 30,60 | Aceptación integrada D43–49, cinco jornadas hábiles |
| S8 | D50–D56 | 150 | 30 | Salida D50–52 y campaña ≈D56 |
| S9 | D57–D63 | 126 | 25,20 | Campaña/estabilización y cierre de guardia D60 |
| S10 | D64–D70 | 110 | 22 | Construcción, pruebas, adopción o estabilización según el frente |
| S11 | D71–D77 | 96 | 19,20 | Construcción, pruebas, adopción o estabilización según el frente |
| S12 | D78–D84 | 76 | 15,20 | Construcción, pruebas, adopción o estabilización según el frente |
| S13 | D85–D90 | 61 | 12,20 | Traspaso y revisión D90 |

Se integran pruebas desde construcción; las cinco jornadas hábiles finales no sustituyen las pruebas previas. D14 exige una prueba real de captura, no WMS nuevo completo. En D7 se reservan explícitamente arquitectura/ERP para esa prueba. Si falta acceso o personal, se activa la ruta alternativa o se cambia el corte de campaña.

## Alternativa si falla captura o WMS

La alternativa requiere una prueba separada: segregación física/lógica exclusiva de unidades, registro central de cupos y reserva atómica. Un colchón con datos de 8–15 minutos no reemplaza esa integridad. Se usa la versión WMS existente solo si ya admite bloqueo/segregación y preparación/trazabilidad del pedido; si no, el flujo afectado no se ofrece en campaña. No se supone que inventario resuelva por sí solo preparación o transporte.

| ID | Refuerzo activable | Jornadas | MM/jornada | MM |
| --- | --- | ---: | ---: | ---: |
| AL-01 | Tercer especialista ERP temporal D15–28 | 10 | 0,38 | 3,80 |
| AL-02 | QA adicional temporal D15–28 | 10 | 0,24 | 2,40 |
| AL-03 | Dos jornadas adicionales por referente local | 40 | 0,10 | 4 |
| AL-04 | Logística adicional dentro de capacidad semanal disponible | 10 | 0,22 | 2,20 |
| AL-05 | Etiquetado y segregación física | Servicio | Monto supuesto | 2 |

ERP y QA incorporan un especialista adicional por frente durante S3–S4; referentes locales suman dos jornadas por persona en S4 y Logística usa jornadas disponibles de S4–S6. Esas jornadas adicionales sí se pagan; no se mezclan con las ya presupuestadas. La matriz comprueba su capacidad.

Refuerzo adicional: **14,40 MM**. Si la prueba consume 20 y se cancelan los 90 restantes sin penalidad, la previsión alternativa es **1.310,90** y, con provisión 30, **1.340,90**. No tiene los mismos beneficios o cobertura potencial que eventos/caché. Si hay penalidad, personal no disponible o otra solución, se suma su costo y se vuelve al comité.

La reserva de unidades exige: conteo conciliado al comienzo de turno; pool exclusivo que POS/otros canales no consumen; cupos centrales decrementados de forma atómica; liberación por expiración solo si no hay pago confirmado; restitución tras cancelación/devolución física verificada. Se propone colchón del 10% de las unidades segregadas, redondeado hacia arriba, como hipótesis conservadora por calibrar, sin garantía estadística. Si no se sostiene conteo, exclusividad o consistencia, se suspende ese SKU/sitio.

## Campaña y seguimiento

La base acotada propone admitir como máximo **2×** la carga habitual de referencia, solo si supera prueba; 2,7× no se trata como capacidad segura. La puerta de entrada/cola se prueba con **4×** durante 60 minutos, mientras el procesamiento se limita al volumen validado. Se propone espera máxima de **60 segundos** y cola máxima igual a tasa admitida por esos 60 segundos; alcanzado el límite, no se confirma nueva compra y se informa/reintenta según política comercial. Bajo llegada sostenida 4× y servicio 2× no se atiende todo: reportar rechazo/abandono y pedidos completados sobre la demanda total, sin esconder pérdida de beneficio tras el denominador admitido.

Para flujos admitidos: error de aplicación ≤1%, p95 de respuesta del flujo ≤1,2× el p95 válido a 1×, y cero pedidos perdidos/duplicados sin conciliar. La espera en cola se mide aparte. La ampliación a 4× exige prueba de todo el flujo y conformidades D42/D49, dentro del mismo techo, sin recursos extra gratuitos.

CPI de recuperación semanal = valor presupuestado de entregables aceptados esa semana / costo incurrido esa semana. Se abre una base de trabajo de recuperación de 576,50 (466,50 + 110); no se mezcla con EV 650/AC 810 del corte original ni se gana EV por pagar jornadas. Mostrar también acumulado desde D1; si no hay costo, reportar no calculable, no infinito. El umbral 0,95 por dos semanas es una alerta secundaria; cualquier crítico o EAC total superior a 1.500 se escala de inmediato y frena nuevos compromisos.

EAC total = 810 + costo real de recuperación acumulado + estimación actualizada del restante. Revisar semanalmente ETC, provisión restante, obligaciones y posibilidad real de cancelar. El TCPI de referencia original 700/540 = 1,2963 sigue siendo histórico del alcance original; los TCPI de la nueva recuperación se calculan con su propio presupuesto/alcance.

## Sensibilidades y autoridad

Con +20% sobre 466,50, el EAC antes de provisión adicional sería **1.479,80** y restarían **20,20** hasta el límite; no se conserva simultáneamente una provisión intacta de 30. Si el CPI histórico persistiera en esos costos, EAC ≈**1.501,33**, antes de provisión adicional: activa revisión inmediata, no dos semanas de espera. No se afirma confianza probabilística ni resultado de ahorro conseguido.

El comité autoriza el límite, el menor alcance, los contratos y el uso de provisión. El grupo académico ratifica la propuesta y el reparto. Esas decisiones no se simulan. La confirmación de hora/formato de carga y el ensayo real siguen pendientes; la arquitectura técnica, el modelo de costo y sus respuestas quedan propuestos para revisión.
