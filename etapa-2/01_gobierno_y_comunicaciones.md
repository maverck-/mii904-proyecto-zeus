# Gobierno y comunicaciones

**Propuesta contrastada con el [PDF/pauta de etapa 2](../insumos/pauta_etapa2.md) y el escenario M6; pendiente de ratificación del equipo.** Se desarrolla el [Charter](../trabajo/03_charter.md), sin sustituirlo. Fundamento: sesión 07, pp. 6–7, 14–19. Los roles siguientes pertenecen a M-GesPro Retail.

El problema de autoridad ya está descrito: PM y PO compiten por prioridades, Arquitectura tarda, Seguridad llega tarde y Operaciones no reconoce su realidad en la solución. Proponer una lista única de recuperación: PO ordena contenido dentro de los límites acordados, PM integra dependencias/capacidad/costo y los especialistas participan desde el refinamiento. La PMO recibe entregables aceptados, bloqueos, forecast y riesgo, además de cualquier porcentaje que necesite; el porcentaje aislado no habilita decidir.

## Decisiones y autoridad

| Decisión | Quién prepara | Quién decide | Condición y evidencia |
| --- | --- | --- | --- |
| Ordenar historias y ajustar detalle dentro del release | PO con equipo, Operaciones y Arquitectura | PO dentro de límites autorizados | Conservar objetivos, controles, techo y dependencias; actualizar backlog y forecast. |
| Habilitar o revertir una tienda/ola | Tecnología y Operaciones reúnen pruebas y aceptación de sitio | Autoridad de release de Tecnología, con conformidad operativa de Operaciones/Logística y conformidad de seguridad del CISO | Stock conciliado, formación por turno, soporte, trazabilidad y reversión probados. Cada conformidad tiene alcance definido; un bloqueo crítico impide abrir. |
| Liberar financiación o usar contingencia | PM y Finanzas, con dueños de beneficios | Comité Ejecutivo, con sponsor | Costo a término, contratos, beneficio esperado y riesgo residual. La propuesta de gasto no equivale a autorización. |
| Cambiar cobertura, objetivo, horizonte o alternativa | PM integra opciones de PO, Tecnología, Operaciones y Finanzas | Comité Ejecutivo | Comparar alcance, costo, plazo, beneficio y costo de salida. Actualizar Charter, estimación y roadmap si se acepta. |

Nombrar a las personas que ocuparían estas funciones y acordar suplencias antes de autorizar ejecución. El sponsor sigue siendo el Gerente General; el Director de Canales del ejercicio de onboarding no se traslada a ZEUS.

## Cadencias propuestas

| Audiencia | Propósito | Canal y frecuencia | Dueño | Resultado |
| --- | --- | --- | --- | --- |
| Equipos de producto y especialistas ERP/WMS/OMS | Resolver bloqueos y coordinar dependencias | Tablero continuo y coordinación breve diaria durante integración | Tech Lead / PM | Bloqueo con dueño, siguiente acción y efecto en forecast. |
| PO, Operaciones, Logística y tiendas piloto | Validar flujo, adopción y capacidad de preparación/soporte | Revisión por sprint y aceptación antes de cada alta/ola | PO / responsable operativo | Evidencia de uso y decisión de corregir o ampliar. |
| Arquitectura, CISO y proveedores | Resolver riesgos y verificar controles | Revisión por riesgo y por cambio relevante; evidencia automatizada cuando aplique | Tech Lead / CISO | Decisión técnica y riesgo residual trazables. |
| Sponsor, Finanzas y dueños de beneficio | Decidir excepciones e inversión | Resumen semanal previo; comité en gates y ante disparadores críticos | PM | Decisión, condiciones, responsable y próxima revisión. |

Las reuniones se concentran en decisiones. El estado se distribuye antes y cada excepción incluye opciones y recomendación. No añadir un comité para cada historia.

## Tensiones que deben resolverse

- **Comercial pide más tiendas y Operaciones no puede absorberlas:** mantener requisitos de salida, revisar cantidad/ritmo de altas y valorar refuerzo. El comité decide un cambio material de cobertura o financiación.
- **PO busca velocidad y CISO identifica una exposición crítica:** acotar funcionalidad o posponer salida mientras se corrige el control. La continuidad y seguridad forman parte de la calidad del incremento.
- **Proveedor WMS desplaza una interfaz:** Tech Lead prueba la dependencia; PM actualiza ruta y opciones; Compras negocia compromisos verificables. En el corte M6 la prioridad es la ventana de campaña, no tratar M5 como hito futuro.
- **Más aprobaciones retrasan el flujo:** delegar decisiones reversibles dentro de límites y usar evidencia común; reservar revisiones ejecutivas para excepciones materiales.

## Equipo y capacidad durante la recuperación

Ocho semanas con campaña elevan el riesgo de desgaste y de errores por cansancio. Se propone proteger capacidad de corrección en cada sprint, limitar el trabajo en curso por equipo, planificar turnos de soporte y guardia para D50–D60 con relevos, y revisar la dotación por función en D7 ([SR2-13](09_decisiones_y_supuestos.md)). Las horas extra sostenidas no se usan como supuesto de capacidad. Incorporar a Operaciones en el refinamiento y reconocer en la revisión semanal el trabajo aceptado ayuda a reducir la fricción descrita en el evento 5.

## Escalamiento y memoria

El equipo resuelve decisiones reversibles dentro de límites. PM/PO coordinan prioridades y dependencias. Sponsor/comité resuelven cambios materiales e inversión. CISO y Operaciones conservan su facultad de impedir una salida insegura o no operable.

Durante recuperación se propone respuesta de Arquitectura/Seguridad a decisiones acotadas en dos días hábiles, con revisión conjunta y suplencia; es un acuerdo de servicio por validar, no un plazo que entregue la pauta. Si no llega respuesta o afecta la ruta de campaña, PM escala con alternativas, impacto y recomendación. El comité no sustituye el cierre técnico de un hallazgo crítico.

Si PM y PO discrepan, el PO conserva el orden del backlog dentro del mandato y PM documenta restricciones de costo/dependencia. Una incompatibilidad material se eleva al sponsor con opciones; un bloqueo de seguridad u operación se contiene de inmediato, sin esperar el comité ordinario. Proponer respuesta del sponsor al siguiente día hábil para ese conflicto, con suplente. No se requiere una nueva revisión de arquitectura completa para cada tienda que reproduce una versión ya aceptada: se reutiliza la evidencia técnica vigente y Operaciones valida la preparación local; cambios de versión, riesgo o configuración relevante reabren el control correspondiente. No hay aprobación por silencio.

La [clase 6](../registros/aportes_clase_06.md), 33:13–45:40 y 1:45:00–1:54:52, refuerza la conexión entre cronograma y comunicaciones. Para cada dependencia acordar quién entrega, quién recibe/acepta y cuándo debe responder. Cuando cambie el forecast, comunicar la nueva expectativa a esos participantes y obtener respuesta; actualizar solo el tablero no confirma que el receptor conozca o pueda sostener el cambio.

Registrar cada decisión con: ID, fecha/corte, problema y fuente, alternativas, recomendación, autoridad, resolución efectiva, condiciones, dueño/plazo, costo/plazo/beneficio afectados y archivos actualizados. Usar los [acuerdos y supuestos existentes](../registros/acuerdos_y_supuestos.md) como registro común y enlazar la evidencia de esta carpeta. La clase 7 ya proporciona problemas y arquitectura aprobada del escenario M6. Registrar las decisiones de recuperación como propuestas hasta resolverlas en la defensa; no simular autorizaciones adicionales.
