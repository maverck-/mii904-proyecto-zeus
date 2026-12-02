# Presupuesto de recuperación con supuestos explícitos

**30 de noviembre de 2026. Escenario académico propuesto para revisión.** La pauta permite supuestos. Esta descomposición es una estimación de planificación construida como propuesta para el equipo, no información empresarial, cotización, ahorro conseguido ni acuerdo grupal. Fuente de cifras M6: [pauta](../insumos/pauta_etapa2.md).

## Límite financiero y previsión del 2 de diciembre

El [cierre por recursos](12_cierre_recuperacion.md) sustituye la estimación anterior de 550 por una previsión de **466,50** para el trabajo protegido, usando perfiles, jornadas, tarifas nominales y servicios supuestos. Se conserva 550 como límite de control, no como gasto esperado. La nueva previsión total es **1.386,50**, o **1.416,50** con provisión 30, frente a la autorización máxima solicitada de 1.500. La diferencia 83,50 queda sin compromiso. Los cuadros PRE siguientes conservan el puente de los límites anteriores y sus sensibilidades, no son la nueva previsión.

## Referencia de la propuesta anterior

Proponer una recuperación con **1.470 MM de costo a término antes de contingencia y 30 MM de provisión**, dentro de un límite total solicitado de **1.500 MM**. Se pide autorización por hasta **150 MM sobre el BAC 1.350**, un 11,11%. Se difieren **150 MM de trabajo futuro no esencial** para concentrar el alcance. La IA no produce ahorro contabilizado, porque no tenía presupuesto propio.

El caso ya presenta una desviación de ejecución. No se recomienda aumentar el presupuesto para conservar todo el alcance sin cambios. La ampliación se acompaña de prioridades, un recorte explícito del alcance financiado, contingencia y condiciones de aceptación. Si el comité mantiene el BAC 1.350, la propuesta siguiente debe reducirse de nuevo; no se ofrece el mismo resultado por un importe menor sin reestimarlo.

## Por qué el costo previsto supera el presupuesto

AC 810 frente a EV 650 implica **160 MM de desviación desfavorable de costo para el trabajo realizado**. No significa haber gastado ya más que el BAC total, ni que EV sean ingresos. Si las tareas restantes vuelven al costo presupuestado, quedan 700 de trabajo y el cierre sería 810 + 700 = **1.510**. Si eventos/caché son adicionales, se llega a **1.620** antes de una contingencia de recuperación.

Los hallazgos de integración, retrabajo, defectos y coordinación son explicaciones plausibles de la ineficiencia, pero el caso no asigna esos 160 a causas específicas. Los 110 de eventos/caché sí son una propuesta técnica del caso. La conveniencia de esa solución exige pruebas de frescura, reserva y carga; su sola existencia no justifica cualquier ampliación.

## Descomposición supuesta del trabajo restante

Los **700** son BAC − EV, trabajo pendiente valorado al costo de la línea base. La tabla distribuye ese total como hipótesis de estimación, para poder decidir qué se protege y qué se difiere. No reconstruye contabilidad ni certifica que se pueda ejecutar al costo histórico presupuestado. Esta distribución se conserva como techo y referencia original. El cierre 12 ya estima por perfiles y verifica capacidad semanal sobre hipótesis explícitas. No acredita contratación real, disponibilidad confirmada ni probabilidades de éxito; esas validaciones corresponden al escenario de ejecución, no se inventan como realizadas.

| ID | Trabajo futuro supuesto | MM CLP | Tratamiento |
| --- | --- | ---: | --- |
| PR-01 | Inventario, reserva, pedidos e integración ERP/WMS/OMS | 190 | Proteger |
| PR-02 | Correcciones de autorización, configuración, secretos y registros | 70 | Proteger |
| PR-03 | QA, automatización crítica, carga y aceptación independiente | 110 | Proteger |
| PR-04 | Preparación operacional, formación, despliegue y soporte | 120 | Proteger |
| PR-05 | Coordinación, control financiero y cierre/traspaso | 60 | Proteger |
| PR-06 | Nuevas funcionalidades de devolución no esenciales para campaña | 60 | Diferir |
| PR-07 | Expansión adicional fuera de la cobertura recuperable | 55 | Diferir |
| PR-08 | Analítica y mejoras de experiencia no esenciales | 35 | Diferir |

Trabajo protegido: **550**. Trabajo diferido: **150**. No se retira atención de devoluciones vigente, soporte, seguridad o capacidad indispensable para el volumen autorizado. La expansión diferida reduce cobertura y puede reducir beneficios; Operaciones/PO deben expresar esa consecuencia al fijar el corte de campaña, sin mantener una promesa automática de 68 tiendas.

Supuestos que hacen utilizable esta estimación:

1. Los 150 diferidos no se ejecutaron ni están comprometidos irreversiblemente. Se pueden cancelar o posponer contratos/hitos y reducir capacidad externa pagada. Mover historias con el mismo personal fijo contratado no produce ese ahorro de caja.
2. Los 550 protegidos incluyen correcciones, obligaciones pendientes, adopción y soporte necesarios para el alcance reducido. No se agrega después una segunda bolsa por esos mismos conceptos.
3. Los 110 de eventos/caché incluyen el trabajo del proveedor y su construcción/integración definida; PR-03 cubre la aceptación independiente y pruebas del conjunto. Verificar la frontera para no contar horas dos veces.
4. Los 30 son una provisión propuesta de contingencia dentro del límite, no la reserva histórica de 170 ni una cobertura estadística demostrada. Su uso requiere autoridad. Se registra aparte del costo esperado antes de contingencia.
5. Los 150 diferidos pueden necesitar financiación posterior. Se reduce el alcance de la recuperación actual; no se declara que el costo de completar todo ZEUS haya bajado en 150.

## Puente de los límites anteriores, conservado como referencia

| ID | Concepto | MM CLP |
| --- | --- | ---: |
| PRE-01 | AC ya incurrido, dato del caso | 810 |
| PRE-02 | Trabajo original restante protegido, supuesto | 550 |
| PRE-03 | Eventos/caché adicional, supuesto de frontera | 110 |
| PRE-04 | Costo a término antes de contingencia | 1.470 |
| PRE-05 | Contingencia de recuperación propuesta | 30 |
| PRE-06 | Envolvente total solicitada | 1.500 |
| PRE-07 | Trabajo original diferido, fuera de esta envolvente | 150 |
| PRE-08 | Ampliación máxima respecto del BAC vigente | 150 |
| PRE-09 | Restante autorizado máximo, incluida contingencia | 690 |
| PRE-10 | Estrés: +20% solo sobre los 550 protegidos, conservando los otros conceptos | 1.610 |
| PRE-11 | Recuperación y eventual reactivación de todo lo diferido al mismo costo supuesto, incluida provisión | 1.650 |
| PRE-12 | Sensibilidad: persiste CPI M6 en los 550 protegidos, más 110 y provisión 30 | 1.635,38 |

La referencia FC-03 era 1.620 sin nueva contingencia. Diferir 120 solo llega a 1.500 sin margen. Por eso se proponen **150 diferidos**: 1.620 − 150 + 30 = **1.500**. La provisión no se cuenta como ahorro ni como gasto ya realizado.

## Alcance reducido y costo posterior

**1.500 no financia el alcance original completo.** Si se reactiva todo lo diferido al mismo costo supuesto, 1.500 + 150 = **1.650**, conservando la provisión y antes de otros costos posteriores. Posponer trabajo desplaza financiación; no demuestra ahorro total. Por tanto, el comité debe aprobar **ampliación de presupuesto y reducción del alcance autorizado**, con metas/cobertura y beneficios actualizados. El backlog retirado conserva la necesidad, sin compromiso automático de implementación.

El paquete protegido supone recuperación y cierre de ese alcance reducido, incluida estabilización hasta D90. La operación recurrente posterior y una eventual extensión se presentan por separado; sus montos no los entrega el caso. Si existen obligaciones inevitables de cierre/soporte posteriores, deben entrar en el ETC antes de afirmar que el alcance elegido cabe en el límite. No se afirma TCO completo de toda la iniciativa por 1.500 ni se elude un techo global distribuyendo la misma obligación en otro presupuesto.

## Qué cambia si el comité exige otro límite

Comparación bajo los mismos supuestos: AC 810 + restante 700 + eventos/caché 110 + contingencia 30 = 1.650 antes de diferimientos.

| Límite total | Trabajo que debe diferirse o evitarse respecto del restante original | Lectura |
| --- | ---: | --- |
| BAC vigente: 1.350 | 300 | Los 150 opcionales no bastan; requiere otros 150 de cambio de cobertura/solución. Reestimar operación y beneficios; no recortar controles. |
| Máximo preliminar propuesto: 1.500 | 150 | Escenario recomendado si se sostienen cancelabilidad y costos protegidos. Requiere aprobar ampliación de 150 sobre BAC. |
| Referencia 1.620 | 30 | Solo cabría con 30 diferidos o retirando la provisión; excede el máximo preliminar. No es la recomendación. |

Un límite sirve para elegir alcance y controlar compromisos; no obliga a que el forecast real sea igual al límite. Los cuatro escenarios FC originales se conservan para mostrar el diagnóstico y sus supuestos.

## Respuesta al estrés y revisión

El estrés de 20% sobre el trabajo protegido eleva la envolvente a **1.610**, 110 por encima del límite. Es una sensibilidad asumida, no probabilidad ni cotización. El plan debe reaccionar antes de comprometer ese gasto: reducir nueva expansión y demanda admitida, contrastar otro mecanismo técnico o diferir nuevas capacidades con operación segura. La reducción de demanda requiere prueba y ajuste de promesa comercial; no se supone que menos tiendas eliminen la carga web.

Si la eficiencia de costo acumulada persistiera en el trabajo protegido, el resultado sería 810 + 550/(650/810) + 110 + 30 = **1.635,38**. Esta sensibilidad conserva el alcance reducido; es distinta de FC-04, que conserva todo el restante original. Los 550 requieren una mejora que aún debe sostenerse con evidencia de entrega aceptada y costo, no solo con la expectativa de coordinar mejor.

No se afirma que existan otros 110 cancelables ni que una alternativa técnica sea gratis. Si la reestimación no cabe, se aplica campaña limitada/diferida y se vuelve al comité con opciones. La reserva de 30 por sí sola no resuelve ese estrés.

En día 7, PM/Finanzas/Compras contrastan SR2-13 a SR2-16: costos por función, trabajo opcional pendiente, pagos cancelables, penalidades, proveedor y soporte. Para la defensa académica se usa este escenario supuesto, con sus límites y consecuencias visibles. Se conserva la diferencia entre estimación, límite y autorización.

## Frase para defender la decisión

“El caso ya presenta una desviación de costo. Recomendamos concentrar el alcance y pedir hasta 150 millones adicionales, manteniendo el máximo preliminar de 1.500. Bajo nuestros supuestos, diferimos 150 de trabajo no esencial y reservamos 30 para contingencia. Si los compromisos o las pruebas invalidan ese escenario, reducimos cobertura o diferimos nuevas capacidades; no mantenemos todo el alcance con un presupuesto ficticio.”
