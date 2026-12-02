# Clase 06, 2026-11-06, grabación completa

Transcripción automática proporcionada por Maverick, extraída del HTML sin comprobar el audio. Marcas continuas de la grabación; se conservan las palabras reconocidas. Se omite un breve comentario personal ajeno a la materia, identificado en su lugar. El bloque inicial corresponde a NEXUS individual; la sesión temática 07 comienza en 28:08.

[0:01] Estoy grabando. Sí. Eh, en este primer bloque, Robinson, lo
[0:09] dejo grabado acá y si quieres después cerramos y abrimos con el bloque tuyo
[0:12] para que quede la otra grabación como como prefieres.
[0:15] Ahí en el ahí en el break. Ya, ya. Entonces, tengo abierto yo acá el caso.
[0:19] Voy a compartirles, les vamos a comentar entonces qué se trata. Nosotros nos
[0:22] habíamos comprometido a entregárselo eh antes para que tuvieran tiempo de irlo
[0:26] revisando porque ese día la evaluación es individual. Ya, así que voy a
[0:32] compartir pantalla. Ventana,
[0:39] aquí está. Ahí lo están viendo, ¿cierto?
[0:49] Bueno, es un caso de negocio ya eh en la cual en el fondo los vamos a a poner en
[0:56] un rol en particular y cada uno de ustedes va a tener que defender una
[1:00] posición con respecto a lo que vamos a entregar. Yo les voy a contar en
[1:03] términos general un poco cuál va a ser su participación o cómo va a ser esta en
[1:07] el caso y Robinson les va a explicar ya más en detalle el caso como tal. Bueno,
[1:12] el proyecto le llamamos Nexus, ¿ya? es un gobierno de APIs y plataformas de
[1:16] integración de B2B, ¿okay? Y se trata de eh MGS Pro, que busca desarrollar o
[1:24] visualizar cuáles son los proyectos de planificación estratégica 2027.
[1:28] Entonces, ¿cuál es el desafío de ustedes? Defender ante el comité
[1:32] estratégico sin Nexus, el proyecto debe ser seleccionado como una alternativa de
[1:38] las inversiones a implementar durante el 2027. Cada uno de ustedes va a tener que
[1:42] hacer una propuesta que tiene que ahí eh presentar frente a un comité
[1:47] estratégico, ¿cierto?, que vamos a hacer nosotros, en la cual en el fondo tienen
[1:52] que mostrar todas las potencialidades de de su propuesta con respecto a la de sus
[1:57] compañeros para hacer la la propuesta seleccionada.
[2:03] Entonces, el contexto de de esta evaluación, ¿cierto? Se toma como
[2:09] supuesto, cierto, que a fines del 2026 el Comité Estratégico de MGS PRO se
[2:14] encuentra definiendo las iniciativas que serán financiadas durante el año 2027.
[2:19] Distintas gerencias han presentado proyectos relacionados con crecimiento,
[2:22] eficiencia, cumplimiento, regulatorio, experiencia de cliente, datos y
[2:26] modernización tecnológica. La organización dispone de recursos
[2:31] financieros y capacidades limitadas, como en todos los casos, ¿cierto? Por
[2:34] ello, no todos los proyectos serán ejecutados durante el 2027 y cada
[2:38] iniciativa deberá demostrar por qué merece ser priorizada, qué valor genera,
[2:44] qué riesgo reduce o asume, qué capacidad de habilita y por qué resulta razonable
[2:48] comprometer los recursos. Ahora, el rol de cada uno de ustedes de forma
[2:53] individual van a asumir como responsable de la iniciativa Nexus dentro de la
[2:58] gerencia de tecnología y deberá defenderla frente al comité estratégico.
[3:02] Hablemos un poquito de MGS Pro. Es una empresa ficticia chilena de servicio
[3:07] financiero que históricamente ha desarrollado su negocio bajo un modelo
[3:11] predominante B2C. Sus productos y servicios son contratados y utilizados
[3:16] principalmente por personas naturales, ¿cierto? mediante un sitio web,
[3:19] aplicaciones móviles, sucursales y canales de atención remota. Ya aquí
[3:23] tenemos algunos antecedentes generales de de la empresa, ¿cierto? ¿Cuántos
[3:27] clientes registrados? ¿Cuántos activos? Los colaboradores, ¿cierto?
[3:31] Interacciones digitales que tiene, los desarrollos tecnológicos y un poco en
[3:35] general de lo que es su infraestructura. Durante los últimos años la organización
[3:40] ha invertido prioritariamente en funciones orientadas al cliente final.
[3:43] el resultado, una plataforma de atender razonablemente bien el modelo B2C, pero
[3:48] con limitaciones significativas para integrarse de manera estandarizada,
[3:53] segura y escalable con tercero. O sea, vamos a pretender a iniciar entonces una
[4:00] integración hacia lo que es B2B. Por lo cambio, el cambio estratégico que
[4:04] ustedes tienen que presentar es de B2C a un ecosistema B2B toc. Ya, en este
[4:10] contexto, el Plan Estratégico 2729 incorpora esta línea de crecimiento para
[4:15] desarrollar las capacidades en el ámbito de B2B que permitan distribuir
[4:19] productos, servicios de MG PR, esta empresa financiera mediante empresa
[4:24] asociada. ¿Cuáles empresas? las que tenemos ahí mencionadas,
[4:29] en las cuales en el fondo deben considerar hacia dónde quiere
[4:32] expandirse, o sea, no van a ser tampoco cualquier B2B, sino que un poco asociado
[4:37] a esto, a este ámbito que les mostramos acá. La expectativa es que un tercero
[4:42] pueda consultar producto, cortizar, validar información, realizar una una
[4:46] contratación, consultar estado, gestionar determinadas operaciones sin
[4:50] utilizar directamente las aplicaciones internas de MGS Pro. O sea, nosotros
[4:55] tenemos aplicación interna como empresa, pero con esta eh integración de el hacia
[5:00] el B2B tenemos que generar de qué manera podemos otorgar todas estas facilidades
[5:05] que acabo de mencionar sin utilizar directamente lo que es la plataforma
[5:10] interna de la empresa. Entonces, tenemos un cambio en modelo, implica
[5:14] evolucionar, ¿cierto? desde que MGC construye todos sus canales hacia un MGC
[5:20] Pro que expone las capacidades de negocio para que otros sistemas puedan
[5:23] consumirlo. Acá le mostramos una arquitectura
[5:27] eh la arquitectura actual, perdón, que nunca fue diseñada para el modelo que
[5:31] queremos proponer, que es el desafío. Ya las aplicaciones existen, acceden en
[5:35] gran parte a la lógica de datos con procedimiento almacenado ejecutado
[5:39] directamente sobre la base de datos corporativas. Ya entendemos entonces que
[5:43] esta es la la infraestructura actual que tenemos y por lo cual cualquier eh
[5:48] combina cualquier integración, cierto, de de lo que sería un B2B, tenemos que
[5:52] ver cómo eh reestructuramos un poco esto de manera que no ingresen directamente a
[5:58] lo que son las, por ejemplo, las base de datos corporativas finales que tenemos
[6:02] acá. Principales limitaciones de desde el punto de vista de la integración.
[6:06] Cada nueva integración requiere un desarrollo específico. No existe un
[6:10] catálogo corporativo de APIs. La reutilización entre aplicación es
[6:14] limitada. Arquitectura existe acoplamiento entre presentación,
[6:18] negocio, integración. Las capas que tenemos ahí anterior. Las aplicaciones
[6:22] pueden depender directamente de de estructuras internas de la base de datos
[6:27] porque no está diseñado obviamente para para hacia afuera. Los cambios en el
[6:32] sistema legacy pueden afectar múltiples aplicaciones. Eso también hay que mirar
[6:36] acá porque aquí podemos ir identificando algunos riesgos importantes. En cuanto a
[6:40] seguridad y operación, no existe un mecanismo corporativo único para
[6:43] autentificación, autenticación, perdón, de aplicación externas. Ya todo lo que
[6:48] tiene que ver con los certificados, gestiones, etcétera, de secreto, tenemos
[6:53] que revisarla porque no están definidas como tal. La traceabilidad de los
[6:57] consumidores externos es limitada y se observan también eh tener una una
[7:03] capacidad de observar sobre los volúmenes, errores y comportamiento de
[7:06] los partners que no está estandarizado actualmente. La infraestructura actual
[7:11] nunca fue dimensionada para estos solo para poder expandirse hacia las
[7:16] dimensiones que hoy nos lleva este desafío. Por lo tanto, incorporar
[7:19] múltiples empresas consumiendo servicios en tiempo real. introduce un patrón muy
[7:24] distinto al operamiento, a la operación actual. Mayor concurrencia, consumo 247,
[7:30] pico externo en en ciertos periodos, acuerdos de nivel de servicio,
[7:34] necesidades de aislamiento entre consumidores, etcétera. Ya, todo eso en
[7:40] el fondo responde como tal a las al planteamiento.
[7:44] Y aquí viene un poco ya el problema de decisión.
[7:49] Durante el 2026, distintas áreas comenzaron a solicitar integraciones
[7:53] externas. Cada equipo ha propuesto resolverlas mediante desarrollos
[7:57] particulares, lo que ocurre mucho en distintas empresas que van generando
[8:01] ciertos silos, ciertos de sistema. Y en este caso la gerencia de tecnología
[8:06] advierte que continuar de esta manera podría producir decenas de integraciones
[8:10] punto a punto con mecanismos distintos de seguridad, contratos, monitoreo,
[8:15] versionamiento y operación. realidad que no que no escapa de de varias empresas.
[8:20] Entonces, la decisión estratégica, ¿conviene continuar resolviendo cada
[8:24] integrad corporativa reutilizable? Es una gran
[8:31] pregunta que es parte del desafío. Un poco el entorno regulatorio, con esto
[8:37] termino yo. Eh, y la parte de interoperabilidad. El escenario 2027
[8:43] agrega nuevas presiones asociadas a la parte de interoperabilidad financiera,
[8:47] intercambio estructurado de información, consentimiento, trazabilidad, seguridad
[8:52] y protección de datos. Ya, elemento que no se ha mencionado bastante tangencial,
[8:56] pero que sabemos que para los efectos actuales tenemos que darle la
[9:00] importancia que lo amerita. Para efectos de este caso, el comité considera
[9:05] especialmente relevantes las exigencias, tendencias, bueno, relacionadas con las
[9:09] finanzas abiertas, REDEC y la nueva ley de protección de Datos Personales. Estas
[9:14] exigencias no determinan por sí sola la aprobación de Nexus, ¿ya? O sea, no es
[9:18] lo único que yo tengo que revisar para que el proyecto sea aprobado por la por
[9:22] este comité. pero refuerza la necesidad de discutir si MGS Pro requiere
[9:27] efectivamente capacidades permanentes de integración, gobierno, seguridad,
[9:31] consentimiento y auditoría. Eh, desde el punto de vista regulatorio,
[9:36] el alumno no debe desarrollar un análisis jurídico detallado, debe
[9:40] considerar estas exigencias como restricciones y drivers del calcio de
[9:44] negocio. Ya, eso es como todo el contexto preliminar. Y ahora Robinson
[9:49] les va a explicar un poquito más de qué en qué consiste la iniciativa del
[9:52] proyecto Nexus como tal. Ya.
[9:57] Bueno, eh la iniciativa del proyecto Nexus eh de alguna manera la gerencia de
[10:01] tecnología lo que hace es proponer incorporar al portafolio de de proyecto
[10:05] estratégico 2027 el proyecto Nexus, gobierno de APIs y plataforma de
[10:10] integración B2B. El propósito preliminar es crear una capacidad corporativa
[10:15] segura, gobernada, escalable. ir reutilizable para exponer servicios
[10:20] de negocio de MGS Pro a canales internos y organizaciones externas mediante API.
[10:25] Ya esta iniciativa eh de alguna manera ya está ya está desarrollada. Ustedes no
[10:30] tienen que trabajar en en toda esta definición inicial. Hay capacidades que
[10:36] de alguna manera la gerencia ya tiene identificada, que en el fondo es la
[10:40] plataforma tecnológica, un API Gateway, un API management, eh la el tema de
[10:46] seguridad, la autenticación de clientes, los scope, eh el Wav, ya el rate
[10:53] limiting, que en el fondo permite eh limita la el número de conexiones a la
[10:58] servicios de API, ya eh el gobierno incorporar un catálogo corporativo de
[11:04] API, estándares de diseño, versionamiento, ciclo de vida,
[11:07] ingeniería y operaciones B2B. Finalmente, lo que la gerencia quiere en
[11:12] el fondo es eh transformar la arquitectura, no sé si ahí
[11:17] ahí sí lo que quiere es transformar la
[11:19] arquitectura que estaba inicialmente, que en el fondo era una sola capa, ¿ya?
[11:24] eh con acceso directo al core mediante procedimiento almacenado,
[11:28] armar una arquitectura donde tenga en el fondo eh la posibilidad de transacciones
[11:33] B2B que sean controladas a través de un WF que pase por un API management que
[11:39] que luego en el fondo vaya a la capa de APIs de servicio y la API de servicio
[11:44] finalmente haga la orquestación con nuestro cor de negocio.
[11:50] Obviamente esta arquitectura eh la ventaja es que en el fondo no van a
[11:56] llegar, como decía Pamela, los clientes directamente a nuestro cor de negocio y
[12:02] la el lápiz management va a ser el encargado de de identificar quién tiene
[12:06] y quién no tiene acceso, ¿verdad? Eh, luego tenemos las dependencias, ¿ya?
[12:13] Y de alguna manera eh en el enunciado decía que eh este proyecto nace a partir
[12:19] de que hay iniciativas estratégicas, objetivos estratégicos que buscan
[12:23] fomentar eh el comercio B2B, ¿ya? es decir, en el fondo, acaparar clientes a
[12:29] través de otra empresa, ya que es muy común de las compañías de seguro, por si
[12:35] acaso. O sea, hoy día cuando uno va a Falabela, Falabela finalmente está
[12:39] interminando seguros de consorcio, de Suric, de eh n otras compañías, ¿verdad?
[12:47] Entonces, eh dentro de este proyecto, obviamente hay dependencias que está el
[12:51] marketplace, que el marketplace es un proyecto eh de un partner A que tiene un
[12:57] un inicio esperado en el tercer trimestre del 2027 y que su potencial
[13:02] son 80,000 nuevas operaciones anuales. Hay un partner B que es una plataforma
[13:08] empresarial que está planificada para el cuarto trimestre del 2027, que son 45000
[13:15] nuevas operaciones anuales, ¿ya? Y el partner C, que lo que va a ser en el
[13:20] fondo es un ecosistema ecosistema financiero en una etapa
[13:25] exploratoria y es un potencial eh estratégico alto sin contrato firmado
[13:30] aún. Si se fijan, estos son input que de alguna manera eh van a justificar de
[13:38] alguna de por así decirlo, el hecho de implementar una arquitectura nueva de
[13:43] comunicación, ya que en caso contrario podrían convertirse en proyectos
[13:48] riesgosos de ejecutar, ¿verdad? Eh, si baja un poquito Pame. Eh, bueno,
[13:54] después dice e habla de las restricciones del proyecto. Ya hay
[13:59] restricciones de implementación de la primera capacidad productiva, de
[14:04] continuidad, el core, arquitectura, ¿verdad? Todos estos son datos que ya lo
[14:10] sabemos. Tenemos la estimación eh preliminar de inversiones, por lo tanto,
[14:15] esos valores también ya los tenemos. Sí. eh
[14:21] más abajito en el punto número 10. Luego pasamos a los beneficios
[14:27] potenciales. Por lo tanto, si se fijan, hasta ahora
[14:32] todo este trabajo previo de análisis de lo que significa el proyecto, que es un
[14:36] poco diferenciando lo de la tarea grupal,
[14:39] eh donde en la tarea grupal en el fondo hicimos todo el trabajo de recoger qué
[14:44] significa, de qué es lo que esperamos ganar, cómo lo comparamos, ¿cierto? y
[14:49] que y en el fondo le estábamos presentando a nuestro sponsor la idea de
[14:53] llevar este proyecto a planificación estratégica.
[14:57] Eh, si se acuerdan, yo les comenté de que nosotros internamente tenemos la
[15:01] RAE, que era justamente eh la reunión que tuvimos ya desde las 9 de la mañana
[15:05] hasta las 5 de la tarde y durante todo el día se presentaron 31 proyectos. Ya
[15:10] la presentación de esos proyectos tenían un máximo de eh de 10 a 15 minutos. Cada
[15:18] cada presentador tenía ese espacio. Esos proyectos previamente
[15:23] eh los distintos expositores ya lo tenían validad con sus sponsors o
[15:27] quiénes iban eh esponsoreando el proyecto para ser presentado al comité
[15:33] de la RAE. ¿Ya? Y esto es un poco lo que busca esta tarea con todos estos
[15:37] antecedentes que ya lo tenemos recogido, donde tenemos recogidos los beneficios
[15:42] potenciales de implementar esto, ¿verdad?
[15:45] Eh, si continúa la siguiente página, pame, porfa.
[15:51] tenemos en el fondo eh lo que estamos ofreciendo es armar una eficiencia
[15:55] tecnológica que actualmente consiste en una
[15:59] integración, bueno, dice actualmente una integración externa relevante cuesta
[16:03] entre 800 y 140 millones de pesos y la demora entre 4 y 7 meses. tecnología
[16:09] estima que una plataforma reusable podría reducir entre el 30 y 50% del
[16:13] esfuerzo de nuevas integraciones, además de disminuir tiempos de incorporación de
[16:19] partner, duplicidad de componentes y esfuerzo de soporte. O sea, esto sigue
[16:22] siendo un tradeoff que de alguna manera van a seguir justificando nuestro
[16:26] proyecto, ¿verdad? Hay riesgos de cumplimiento y en el
[16:32] punto número 11 hay alternativas de decisión. la alternativa de decisión que
[16:37] como te estamos evaluando antes de presentar a esta RAE que podría llamarse
[16:42] de cualquier manera, ¿verdad? Pero este ante este comité estratégico que tiene
[16:47] que definir cuáles son los proyectos que van a pasar al a la planificación
[16:51] estratégica 2027, considera eventualmente una integración por
[16:56] proyecto, la alternativa A, un nexus mínimo y un nexus estratégico.
[17:02] Eventualmente cada uno de ustedes, al igual que en el trabajo eh grupal
[17:06] podrían exponer una cuarta alternativa, obviamente
[17:11] explicitando los supuestos y manteniendo la coherencia de las restricciones del
[17:14] caso. Ya.
[17:18] Eh, más abajo, si se fijan, eh es refleja una competencia por los recursos
[17:23] estratégicos 2027. El comité estratégico a quienes le van a
[17:28] presentar todos estos proyectos dispone de un fondo máximo de 2400 millones para
[17:32] el 2027. Y de las iniciativas que son abajo,
[17:38] obviamente el comité estratégico tiene que tiene que seleccionar las que en
[17:42] suma no se pasan de 2,400 millones de pesos, ¿verdad?
[17:47] Entonces, una de ellas es Nexus y hay otras que obviamente están dentro de la
[17:52] de las prioridades de lo que se va a presentar este comité estratégico.
[17:57] Nosotros tenemos que enfocarnos netamente en nexus. Eh, los otros son
[18:01] como antecedentes para que ustedes puedan en el fondo justificar
[18:05] dependencias eh y en el fondo también eh definir por qué es más necesario un
[18:12] Nexus que otra. Ya. Luego tenemos los desafíos
[18:18] organizacionales y los riesgos iniciales conocidos.
[18:23] Ya eh no lo voy a leer mucho porque finalmente todo eso sigue siendo
[18:26] información que a ustedes le va a servir netamente para conocer el caso. Insisto,
[18:31] ya todo esto está como desarrollado, sabemos todos estos antecedentes
[18:36] y ahora lo que tenemos que trabajar de manera individual es pensando en que
[18:42] ustedes van a ser los líderes de estos proyectos.
[18:45] Por lo tanto, con todos los antecedentes de arriba que ya están esponsoriados por
[18:50] un ejecutivo, ustedes como líder tienen que en el fondo
[18:56] eh armar una presentación para decir el por qué Nexus debería ser seleccionado
[19:02] como una inversión estratégica para el 2027.
[19:06] Eh, la recomendación debe indicar explícitamente qué alternativa propone,
[19:10] bajo qué condiciones y qué resultá qué resultados va a comprometer.
[19:15] Es válido recomendar aprobar, aprobar parcialmente, reformular,
[19:21] diferir o no aprobar nexus. Ahora, es superraro que uno vaya a un comité
[19:26] estratégico a decir, "¿Sabéis qué? Pero en realidad no deberíamos aprobarlo
[19:29] porque encontré brechas, porque ahí en el fondo estaría
[19:33] diciendo que mi sponsor no cumplió lo que tenía que hacer previo el proyecto.
[19:37] Ya dependiendo de los supuestos, obviamente y si ustedes determinan que a
[19:41] lo mejor en la parte de las competencias de recursos hay algo que ustedes dicen,
[19:46] "No, sabes que esto tiene que estar antes de hacer nexus." Ya tendríamos que
[19:50] evaluar la justificación de esa respuesta en base a la presentación que
[19:53] ustedes realizan. Ya,
[19:57] el formato de la evaluación, la modalidad es individual, la duración es
[20:01] máximos 10 minutos por alumno, no habrán preguntas posteriores de parte
[20:08] de Pamela ni mía. La exposición eh la la extensión segur
[20:15] sugerida son máximos ocho diapositivas. Ya. Y acá, chicos, es super importante
[20:21] eh eh por qué en el fondo máximo ocho diapositivas, porque finalmente si se si
[20:26] se fijan en el contenido obligatorio de la presentación
[20:30] también son ocho puntos los que básicamente tiene que contener. Ya eh no
[20:35] necesariamente exponer más información va a ser más clara la idea. De repente
[20:41] el exceso de información también tiende a confundir. Hay que tener en mente que
[20:46] el comité estratégico va a estar el sponsor, que probablemente
[20:50] va a ser el gerente de TI para este caso particular,
[20:54] pero el resto podría estar eh compuesto de gente que no necesariamente desde el
[20:59] mundo tecnológico, por ende, no tiene por qué entender lo que es una API, no
[21:04] tiene por qué entender qué es lo que son las capas de protección menos lo que es
[21:08] un WAF, ¿verdad? Y además son sponsors de otros proyectos que también van a ir
[21:13] a pelear por los mismos, que también quieren ir a pelear por los mismos 2400
[21:17] millones que hay en la mesa, ¿cierto? Entonces, eh lo extenso no lo hace
[21:25] mejor. De repente lo reducido en tamaño es lo que permite captar mejor la idea,
[21:30] ¿ya? Y obviamente las palabras que ustedes logren articular, e la idea que
[21:34] ustedes logren articular dentro de estos 10 minutos.
[21:38] Eh, por lo tanto, son máximo ocho
[21:42] diapositivas. La audiencia va a ser el Comité
[21:45] Estratégico de MGS Pro, que en este caso este rol de las 20 personas evaluadoras
[21:50] la va a ser Pamela y yo. Y el objetivo, obviamente, es lograr una
[21:55] decisión de portafolio fundamentada respecto de Nexus.
[22:00] Los criterios de evaluación están definidos cada uno de los
[22:04] criterios con el porcentaje de la ponderación correspondiente.
[22:09] Eh, no se evalúa que un estudiante llegue a una respuesta correcta
[22:12] predefinida. Se evalúa la calidad de la justificación, la coherencia entre la
[22:17] estrategia, valor arquitectura, enfoque, riesgos y finanzas. Ya,
[22:24] un punto importante a considerar eh en el contenido obligatorio de la
[22:28] presentación, nosotros colocamos como un orden. Ya es importante e que ojalás eh
[22:36] las láminas vayan en ese orden o o que, por ejemplo, no sé, el business
[22:42] case no esté repartido en seis láminas distintas, ya que es algo que dentro de
[22:47] los trabajos grupales sí pasó. Ya habían algunas presentaciones que para lograr
[22:53] identificar el Project Charter que estaba dentro del contenido obligatorio,
[22:58] tuve que ir a ver a más de una lámina para darme cuenta que en realidad el
[23:01] project charter estaba completo. Y uno en general lo que hace frente a
[23:06] una presentación es que la lámina que está frente a mi a mis ojos tiene que
[23:11] darme la claridad completa de lo que estoy visualizando, porque si abranzo
[23:15] tres láminas más, probablemente si me queda una duda ya pedirle a la persona
[23:19] que retroceda, obviamente va a cortar su tiempo de
[23:23] presentación. Ya. Eh, fuente del contexto regulatorio. Por
[23:31] último, para desarrollar el caso se consideran
[23:35] como contexto general las regulaciones y lineamientos vigentes en Chile asociados
[23:40] al sistema de finanzas abiertas, registro de deudas consolidadas y la ley
[23:44] 21719 sobre la protección y tratamiento de datos personales. El análisis
[23:49] académico debe concentrarse en las implicancias de gestión, arquitectura,
[23:56] seguridad, trazabilidad, consentimiento y gobierno, no en un análisis ejecutivo,
[24:01] jurídico, perdón, exhaustivo. Ya, no sé si hasta acá tienen alguna
[24:08] duda. Yo quería recalcar un poquito algo con
[24:14] respecto a la presentación. Eh, hay harto contexto de información que es
[24:20] como base para todos. Por lo tanto, dado que tenemos 10 minutos, se sugieren las
[24:24] ocho diapositivas, traten de considerar los elementos más importantes del caso y
[24:30] no repetir a lo mejor información que les va a quitar tiempo y espacio en la
[24:34] presentación, porque eso va a ser para todo igual. Entonces, si hay elementos
[24:38] distintivos, los cuales yo los voy a utilizar para fundamentar o para tomar
[24:42] la decisión, me tomo de eso. Ya, pero si nos vamos a poner a repetir todo lo que
[24:47] en el fondo tiene la el caso, eh podemos gastar más tiempo del del que
[24:52] necesitamos para ir directamente a la propuesta y a lo que yo pretendo eh
[24:57] presentar. Entonces ahí hay que saber identificar qué elementos de todo este
[25:01] contexto que le hemos entregado son los que en el fondo tengo que rescatar para
[25:06] mi presentación ya para que no si no se les puede ir 2 tr minutos solamente
[25:13] retomando todo esto. Piensen lo que hemos demorado hoy día nosotros en
[25:16] comentarles porque lo hemos hecho con bastante detalle obviamente, pero les
[25:20] podría pasar lo mismo si lo incorporan todo en la en la presentación. Ya.
[25:28] Sí. No sé, chicos, si si tienen alguna duda al respecto.
[25:34] No, ya no. Importante como dato, la información
[25:39] que necesitan para la presentación que tienen que hacer y la defensa está todo
[25:43] contenido dentro de este mismo dentro de este misma tarea, dentro de
[25:49] este mismo trabajo con todos los antecentes que tienen de manera previa,
[25:52] porque todo ese análisis ya lo tienen. Entonces, en el fondo, una pista para
[25:55] que no en el fondo no vayan a buscar más información de la necesaria. Lo
[26:00] importante es saber compactar, eh saber definir qué cosas son las
[26:06] importantes, relevantes y que ustedes le hace sentido que son suficientes
[26:10] para defender estas propuestas, como les digo, ante un comité ejecutivo. Ya. Eh,
[26:16] a modo de ejemplo, les comentaba recién, o sea, yo vengo de una RAE,
[26:21] la RAE, los proyectos que se presentaron tenían una limitante de cuatro láminas.
[26:27] Ya en cuatro láminas tenían que contener la misma información que nosotros le
[26:32] estamos pidiendo que sean en ocho. Ya es básicamente lo mismo.
[26:38] Y ahí va en el fondo el esquema. Podría haberle entregado un esquema. Sí, podría
[26:42] haberle entregado un esquema, pero como les decía, no hay una receta que se
[26:46] aplique para todos por igual. Por lo tanto, el diferenciador va a estar en lo
[26:50] que ustedes definan como estratégico y relevante
[26:54] para en el fondo eh poder vender el producto que tien si de un poco se
[26:59] trata. Sí,
[27:05] no hay dudas con parece que no. Ya, bueno, yo voy a dejar
[27:09] de compartir ahora para que Robinson pase a la parte de la sesión si que le
[27:14] había comentado al principio de la parte de liderazgo, equipo y comunicaciones. Y
[27:18] yo voy a dejar disponible este material en el aula inmediatamente para que ya lo
[27:22] tengan a disposición para empezar a preparar para el viernes 27. Ya,
[27:30] ahí estamos. S.
[27:34] Ya me voy yo entonces.
[28:08] Ya. Bueno, est en esta clase vamos a ver lo que es la la sesión siete. Eh, como
[28:16] dijo la la PAME de equipo liderazgo y comunicaciones,
[28:21] ya eh hasta ahora un poco lo que hemos trabajado durante este curso ha sido el
[28:28] tema de el alcance de los proyectos, la planificación,
[28:33] estimación y priorización y terminamos en la última clase con lo que era
[28:37] cronograma y flujo, ¿verdad? Hoy día vamos a entrar a una a una
[28:43] dimensión que de alguna manera en muchos en muchas compañías tiene que ver
[28:48] también con el tema de recursos humanos, ¿ya? Eh, recursos humanos, liderazgo.
[28:54] Generalmente también hay cursos que se dictan a a a jefaturas dentro de la
[28:59] empresa eh respecto a esta temática en particular que tiene que ver con la
[29:04] administración y manejo de los equipos, ¿ya?
[29:09] Eh, finalmente, eh, hoy día, bueno, dentro
[29:14] de este capítulo, nosotros tenemos un resultado de de aprendizaje,
[29:19] eh, donde primero la idea es poder diseñar equipos y roles coherentes con
[29:25] el producto, la arquitectura y las dependencias.
[29:28] Segundo, poder evaluar estilos de liderazgo y niveles de autonomía según
[29:33] el contexto y la madurez. Tercero, es gestionar conflictos,
[29:39] negociaciones y decisiones en entornos multidisciplinarios.
[29:43] Cuarto, planificar comunicaciones diferenciando información, conversación
[29:47] y decisión. Y por último, comparar cómo cambian el liderazgo, la autoridad y la
[29:53] comunicación en los enfoques predictivos, ágil e híbrido.
[29:58] El objetivo, como siempre lo he dicho, no es encontrar una estructura
[30:02] universal. Esto va a depender eh exclusivamente de la naturaleza de la
[30:07] empresa, de la naturaleza del proyecto que se esté abordando.
[30:11] Y lo importante es que podamos ser capaces de diseñar condiciones
[30:14] organizacionales que permitan decidir eh en la mejor nivel de comunicación que
[30:20] permita generar entregas de valor. La pregunta de activación, ya como es
[30:28] natural en cada una de las clases, es básicamente, ¿qué suele fallar primero
[30:32] cuando un proyecto eh es un proyecto tecnológicamente
[30:37] complejo? Ya generalmente uno piensa que eh podríamos fallar por faltas de
[30:42] competencia, ¿verdad? Hoy día no tenemos el equipo preparado para trabajar en
[30:46] este proyecto, no sé, de apificación, porque estamos trabajando, estamos
[30:51] acostumbrados a trabajar en una plataforma monolítica.
[30:55] Eh, pero también pueden fallar las interfaces. Eh, y las interface me me
[31:00] refiero a la comunicación entre los distintos equipos.
[31:04] Eh, o también puede fallar la la comunicación por sí sola. La la
[31:08] información existe, pero llega tarde, llegan sin contexto o de repente llegan
[31:13] con el actor equivocado. Ya son tres posibilidades de falla
[31:18] eh que son superrees donde, por ejemplo, una mala comunicación podría ser tan
[31:25] sencillo como no tener el sponsor adecuado para el proyecto en particular.
[31:30] Si lo llevamos un poco al contexto de de la tarea en la que vamos a trabajar de
[31:33] forma individual, cabe de cajón y bueno, la tarea dice que que el sponsor es el
[31:38] gerente de TI, pero eventualmente si yo hubiese ido a buscar al gerente
[31:41] comercial pensando en que es un proyecto que va me va a servir para la ventas
[31:49] B2B, probablemente él no va a tener el peso
[31:52] necesario para defender los montos de inversión y los otros mecanismos
[31:56] técnicos que hay que habilitar durante el proyecto.
[31:59] Por lo tanto, ese podría ser un problema de comunicación
[32:02] que podría impactar en un proyecto tecnológico. Sí.
[32:08] No sé si ustedes eh en alguna de sus empresas tienen definido algún tipo de
[32:13] problema inicial que le haya pasado, sistemas de trabajo,
[32:18] separación de equipo. Yo sé que en muchos equipos trabajan en base
[32:23] a célula o por ahí recuerdo que alguien mencionó en una clase que trabajaban los
[32:30] Give dependían de un equipo de infraestructura y ese equipo de
[32:35] infraestructura de repente se demoraba más de la cuenta en pasar. si no me
[32:39] equivoco, nombraron como un mes desde que estaban listos para pasar a
[32:42] producción y efectivamente se realizó el traspaso.
[32:47] Eso eso finalmente vendría siendo un proyecto complejo, pero por interfaz, o
[32:54] sea, es una no coordinación de los equipos.
[32:58] No sé si tienen algún caso en particular ustedes que me puedan contar,
[33:08] ¿no? Ya. Bueno, por otro lado, es importante
[33:13] entender la diferencia eh de equipo y un grupo de especialistas. Eh, un conjunto
[33:18] de personas con buenos conocimientos técnicos
[33:21] no necesariamente van a formar un equipo, ¿ya? Y eso es relevante. O sea,
[33:25] nosotros mencionamos eh en alguna de las clases pasadas la el tema de la
[33:29] conformación de las células tecnológicas, que es como generalmente
[33:33] están trabajando muchas empresas. son células que en el fondo van cumpliendo
[33:37] distintos roles en distintos proyectos y la idea es que ojalá esos roles vayan eh
[33:43] trasladándose en los distintos proyectos para generar la skill y distribuirla en
[33:49] el equipo. Si yo tengo a puros vaquén, por muy secos que sean, no me van a
[33:56] poder liderar correctamente un plan de comunicación, ni tampoco van a poder
[34:00] hacer un un proyecto de evaluación de calidad a borde a los requerimientos de
[34:05] los usuarios. Por lo tanto, es importante entender que dentro de los
[34:09] equipos, finalmente lo que va a prevalecer es el resultado más allá de
[34:15] las tareas individuales, que es el propósito, ¿verdad?
[34:19] Segundo, tenemos la interdependencia. El trabajo de una persona necesita
[34:24] coordinarse con con el de las otras. Eh, y acá es super importante en el fondo
[34:28] este plan de comunicación porque si yo de alguna manera acá creo que tengo una
[34:33] opción de escribir un lapicito. Si yo tengo, no sé si se ahorra. Ah, se
[34:38] borra. Un segundo a ver si encuentro. Creo que hay un lápiz que no se borra.
[34:44] H polígraf. Ahí parece que sí. Ya, generalmente eh en la en los equipos
[34:53] de tecnología se da mucho el hecho de que tenemos
[34:56] un equipo que realiza, no va a quedar tan bonito, pero hay un equipo que
[35:00] realiza desarrollo, luego realiza eh acá el cuat,
[35:10] ¿verdad? Y después, como decían por ahí uno de
[35:14] ustedes, el paso a producción. o suo producción.
[35:19] General esto, generalmente estos tienen interdependencia porque obviamente de la
[35:24] salida del proyecto de desarrollo hay un entregable que entra como un
[35:30] input al siguiente equipo y la salida del equipo de CUA, obviamente también
[35:36] hay un un output que sirve como input para la siguiente parte del proceso.
[35:43] Estos por sí solo, cada uno de estos de esta etapa por sí solo probablemente
[35:48] tengan procesos definidos. Sin embargo, de repente la ausencia de
[35:52] un procedimiento que contengan los procesos de cada uno
[35:58] dificultan la interdependencia de las áreas, ¿ya? Y ahí es donde finalmente se
[36:03] transforman estos silos o o en el fondo se producen estos riesgos de que los
[36:09] tiempos se diluyen y terminan siendo más extensos netamente porque los las
[36:13] salidas de un proceso no conversan con la llegada a la al siguiente a la
[36:18] siguiente fase. Y seguramente CUA tampoco saben cuáles son los proyectos
[36:24] que el equipo de desarrollo está trabajando, por lo tanto tampoco se
[36:27] prepara para recibirlo. Sí.
[36:32] Profe, entonces en ese caso dependiente del equipo que caiga la tarea, sería una
[36:36] actividad más reactiva. Por ejemplo, en el caso de desarrollo en paso cuad,
[36:40] mientras no se declare que hay un movimiento de de de elementos para para
[36:45] prueba o para paso a producción, eh un equipo o una célula no va a estar en
[36:50] actividad o no va a estar desarrollando algo hasta que se genere esta actividad,
[36:54] o sea, se genere este este traspaso de como por favor prueben, por favor,
[36:57] muevan esta producción. Efectivamente, o sea, si no existe este,
[37:01] por eso yo hablaba en el fondo de que eh se da mucho que existen procesos en cada
[37:07] una de la de los equipos, ¿verdad? Pero si el procedimiento general no está
[37:11] claro, podrían darte estos pasos y eso es lo que en el fondo uno debería
[37:15] trabajar. Y de hecho, cuando vimos el tema de los cronogramas,
[37:19] eh mencionamos el hecho de que en el cronograma uno debería ir actualizando,
[37:24] obviamente debería tener especificado cuándo va a pasar al equipo de QA la
[37:28] siguiente etapa y en la medida que voy manteniendo vivo el cronograma, porque
[37:33] obviamente podrían haber retrasos, yo debería ir actualizando ese cronograma.
[37:38] Pero el actualizar ese cronograma también tiene un objetivo y ese objetivo
[37:42] es que las personas que se ven afectadas por esa actualización también se
[37:46] enteren. ¿Y cómo se enteran? A través de un plan de comunicación, que es un poco
[37:51] este capítulo. Ya. Y acá es donde en el fondo yo le les
[37:57] dije al comienzo del curso, o sea, esto no es una clase particular de una
[38:00] metodología en particular, sino que mi idea en el fondo entregarles las
[38:04] dependencias que te deberían tener en consideración. para que de acuerdo a la
[38:08] realidad de cada uno de ustedes pueden ir armando los ajustes necesarios para
[38:12] que esta convivencia sea de manera más armónica,
[38:16] ¿cierto? Sí.
[38:19] Entonces, h de hecho creo que en el ejemplo que yo
[38:21] le di un par de clases atrás con respecto a la gestión de un paso de
[38:24] producción, ya tú fuiste ya que se demoraban harto y
[38:27] tuviste que ir a como intervenciones de tercero y en este caso
[38:30] del sponsor para para apurar los pasos a producción. Eh, en esa situación en
[38:34] particular, eh, generalmente mientras uno no levantara un ticket a través de
[38:38] un SRM o un Gira, eh, no calzaba, o sea, no había atención porque la comunicación
[38:45] lo queda implícita dentro de este este sistema de de tiquetería con respecto al
[38:51] avance de las actividades. Entonces ahí donde había que implementar en la
[38:55] comunicación adicional, que era en este caso el envío de correo con copia a
[39:01] a las grandes a las grandes mente, por decirlo de alguna manera.
[39:04] Y ahí pod avanzar con con esta situación.
[39:07] Claro. Ahí una una consulta, ¿no? No sé si en ese paso que tenía que sera
[39:14] infraestructura tú mencionaste esa cierto, el área de infraestructura el
[39:17] que hacía el paso. Sí.
[39:19] No sé si ese hito, porque finalmente la generación del ticket debería haber
[39:24] estado dentro del cronograma, dentro de la carta GAN, debería haber estado como
[39:29] unito, generar el ticket.
[39:31] Lo que pasa es que en este caso, como eran elementos de de mantención, eh
[39:36] habían fechas establecidas en donde se podían llegar paso a producción y dentro
[39:40] de ese de ese de ese, por ejemplo, de esa semana eh uno sabía que paso a
[39:44] producción el día jueves, entonces el día el día martes ya tenía que iniciar
[39:47] el paso a producción. cosa de llegar a una mesa de control de cambio que se
[39:51] llama y finalmente uno llegaba a conversar con las distintas entidades de
[39:56] de este de este cliente, por decir alguna
[39:59] manera, para no para no tant dar tanto detalle y y ahí es donde si cumplía con
[40:04] ciertos con ciertas métricas, con ciertos estándares que establecía la
[40:07] institución, eh se procedía el paso a producción o no. Y dentro de esa misma
[40:12] mesa había conversaciones de si había eh que dejaba pegada la línea en este caso
[40:18] o dejaba sin operación y sigan avanzando en estas cosas hasta que dentro de como
[40:24] eh este esta mesa de coordinación decían, "Ya, okay, no hay problema.
[40:27] Entonces, el paso de producción se hace en tal fecha, en tal en tal horario y
[40:31] necesitamos, por decirle algo, la contratación en tal día por el usuario
[40:35] final y por parte de ustedes. Ya,
[40:37] esa era como la lógica, pero habían periodos en que era, por ejemplo, eran
[40:41] los martes y sabía un sabía que el paso de producción tenía que iniciar los
[40:44] miércoles de la semana anterior o si era un jueves tenía que partir un lunes o
[40:47] más tardar un martes. Pero estas eran cosas que como eran procesos de
[40:49] mantención eh dentro de una semana uno sabía cómo tenía que moverse para que
[40:54] eso llegara a producción. Claro, por eso de alguna manera uno
[40:58] utiliza los distintos artefactos. Yo estoy coincido, o sea, sé de muchas
[41:03] empresas que trabajan como como tú lo mencionas ahí.
[41:06] Eh, y obviamente acá donde viene el hecho de decir, oye, hay procesos que
[41:11] nosotros podemos mejorar y que de alguna manera, independiente que exista, como
[41:14] les decía, independiente que existan eh procesos definidos para cada área,
[41:20] debería haber un procedimiento transversal e independiente de eso, uno
[41:24] debería tener el apoyo de artefactos que vayan comprometiendo a los equipos,
[41:29] ¿cachá? y que de alguna manera la interdependencia de las distintas áreas
[41:34] en el fondo terminen integrándose en un documento, ¿cachá? Y por eso, por eso en
[41:40] el fondo yo mencionaba cuando vimos el tema de los cronogramas, que era super
[41:44] importante definir los sitos que de respuesta de los usuarios, los de
[41:48] respuesta de si estoy trabajando con el área legal porque estoy trabajando con
[41:52] un contrato de de proveedores que me tiene que entregar una integración para
[41:56] poder yo avanzar en mi proyecto. Eso también tiene que estar planificado. Ya.
[42:02] Y obviamente cuando está eso planificado viene un artefacto que en el fondo las
[42:06] comunicaciones. Porque si yo jefe de proyecto, Joane jefe de este proyecto
[42:12] que tengo todo en mi carta gana el detalle con los hitos, los plazos, todo
[42:16] y la actualizo todos los días a las 9 de la mañana, si la actualizo y te queda
[42:21] para ti, el resto no tiene por qué enterarse que el paso se traslapó, ni
[42:28] tampoco tiene. Y fíjate que cuando uno confecciona la carta GAN de alguna
[42:32] manera, la carta GAN tampoco se o o lo que definamos como cronograma,
[42:37] dependiendo con el artefacto que estemos utilizando, esos plazos también están
[42:42] comprometidos por los distintos equipos. Legal dice, "¿Sabéis que yo el contrato
[42:45] lo voy a revisar en tres días desde el momento en que me lo entregaste?" Y son
[42:50] tres días, cachá. Pero esas son definiciones que la tienen que dar en un
[42:54] contexto de empresa. Claro, porque en primera instancia las
[42:58] definiciones de este proceso de mantención eran ondem. Entonces, dentro
[43:02] de eso, uno según el el nivel de urgencia de la de la mantención era eh
[43:08] el el periodo de establecido que uno desarrollaba documentos, establecía una
[43:13] fecha que se comprometía con en este caso la mesa técnica que era con con el
[43:16] cliente definitivo, pero para llevar la producción tenía que pasar por otra
[43:20] etapa que era como el patrocinador o el cliente que se hacía cargo de de la
[43:24] implementación eh o materializar el cambio.
[43:28] Claro. Y ahí y ahí está la carta Gun Master, ¿te acuerdas que está cuando
[43:32] veíamos la estábamos los cronogramas del proyecto particular y estaba el máster
[43:39] que en el fondo también pues cuando son temas on demand el on demand tú igual
[43:44] tení si tenías un equipo de cinco personas en infraestr estoy inventando
[43:47] un número si uno tiene un cinco personas encargadas de hacer paso a Go live son
[43:51] cinco personas no sé a 40 horas semanales verdad yo tengo 200 horas
[43:57] disponibl Estoy, este es un caso superbonito. Tengo 200 horas disponibles
[44:02] para hacer paso a productivo, independiente sean proyectos, mantenes,
[44:06] correcciones. Entonces, la el máster debería de alguna
[44:10] manera poder saber yo cuál es la carga laboral que tiene el área o el equipo
[44:15] que realizan los pasos a Golay para cuando yo tengo un proyecto nuevo decir,
[44:20] "Ah, sabéis qué, en realidad yo recién acabe un paso a producción porque
[44:24] efectivamente si yo hoy día estoy trabajando en un
[44:28] proyecto y el equipo de infraestructura tiene encolado cinco pasos a producción
[44:33] y hay cuatro ingenieros de vacaciones, por lo tanto hay una sola persona, yo en
[44:37] el máster debería darme cuenta que independiente que lo entregue hoy día
[44:40] lunes, probablemente eh infraestructura recién lo va a poder pasar en 7 días más
[44:44] porque tiene pendientes que ya están comprometidos en fecha.
[44:48] Esa situación en particular nos pasaba cuando ocurría en como en más detalles
[44:52] con temas de de datos, cuando había que entregar eh no sé, entreg se entregaban
[44:56] tablas nuevas o se entregaban procedimientos nuevos, ya que se generan
[44:59] estos artefactos de de diccionario, ya sea para para cualquier de estos
[45:04] elementos. Eh, había que esperar la aprobación de como del encargado del
[45:09] área de datos para que después llegase a un a un paso a producción. Entonces ahí
[45:13] igual provoca un encolamiento. Claro. Por eso por eso un poco todos
[45:17] estos artefactos vienen a conversar entre ellos, ¿cachá? O sea, esta etapa
[45:21] de del plan de comunicación es justamente para transmitir todo lo que
[45:24] yo ya hice en los artefactos previos, sobre todo lo que tiene que ver con la
[45:28] planificación, ¿ya? y la construcción del cronograma del proyecto, pues
[45:31] justamente para no tener estos silos que finalmente se terminan transformando en
[45:36] un riesgo de de término del proyecto, que era un poco lo que veíamos en esta
[45:40] en esta parte de acá, un riesgo más de interfaz, de comunicación que de
[45:46] competencias, porque las competencias pueden estar todas y ser tener el mejor
[45:51] equipo, tener un equipo de la NASA, pero si en falla coordinación y falla la
[45:55] comunicación, probablemente un proyecto esto va a fallar en tiempo.
[46:01] Sí, yo creo que gran parte de las situaciones que me ha tocado prescindir
[46:06] o evidenciar en este transcurso laboral ha sido temas de complejidad con
[46:12] respecto al tema de la interfaz más que falta de conocimiento y estas cosas. Sí,
[46:16] total, totalmente de acuerdo. Yo creo en esta en estos años que llevo de
[46:20] experiencia, creo que también generalmente el problema es la interfaz
[46:24] y ahí de alguna manera la invitación que tienen un poco ustedes, o sea,
[46:29] finalmente ustedes que están estudiando el magisterst, la idea de a título
[46:35] personal, la idea de un magíst obviamente también venir a a
[46:39] con los problemas que yo tengo desde el mundo laboral, ver el cómo lo debería
[46:44] hacer y volver a la empresa a tratar de hacer cambio. y no hago cambio,
[46:48] finalmente termina siendo una clase perdida, cachá. O sea, hoy día nosotros,
[46:53] bueno, yo el miércoles estuve, yo les comenté que también estoy estudiando en
[46:57] paralelo todo el tema. Tuve una clase con Guillermo Rebolleo,
[47:01] que es un profe de la de la Universidad de Chile, y nos decía al término de la
[47:06] clase, si hoy día ustedes se van y mañana siguen haciendo todo tal cual,
[47:12] no sacaron nada con hacer este curso y era un curso de liderazgo gerencial,
[47:19] entonces finalmente si uno no hace cambios dentro de los equipos,
[47:22] generalmente lo que estudiemos, hagamos y capacitemos no va a tener el efecto
[47:27] deseado. Entonces, por eso para mí es importante que ustedes se lleven más que
[47:32] en el fondo una receta, se lleven los ingredientes y lo mezclen de acuerdo a
[47:37] su realidad. Sí, yo así como para no extender más
[47:41] [Comentario personal ajeno a la materia omitido en la copia compartida; el original se conserva en el archivo del curso.]
[48:07] Buenísimo, esa es mi idea. Qué bueno, Giovan qué bueno.
[48:13] Ya. Eh, bueno, ahora del organigrama al sistema integradas
[48:20] de entrega. Esta lámina un poco lo que plantea eh un cambio de perspectiva. El
[48:25] organigrama eh siempre nos dice a quién reportar. Eh, cierto, estoy hablando del
[48:30] organigrama organizacional, o sea, finalmente todos nosotros tenemos
[48:33] dependencia jerárquica, pero no necesariamente esa dependencia
[48:37] jerárquica es la que tiene que tener un proyecto tecnológico, ¿ya? Eh, porque el
[48:44] flujo de valor va a depender de los actores y para quién estemos
[48:48] construyendo un un software o una solución tecnológica en general, ¿ya?
[48:55] Eh, ¿qué es importante en el fondo eh definir en un en un organigrama de
[49:00] proyecto? no estructurado es en el fondo poder identificar
[49:05] el valor qué concomo debe mover este equipo. Eh, obviamente la capacidad
[49:13] y obviamente también la interface, o sea, dentro de la capacidad yo también
[49:17] tengo que definir, tener claro qué habilidades necesito
[49:21] de extremo a extremo. Eh, el end to end que regularmente uno lo ve en muchos
[49:27] lados. Entonces, si se fijan, en esta etapa nosotros tenemos descubrimiento,
[49:31] tenemos desarrollo, eh integración y entrega. Y era un poco la entrega era un
[49:36] poco lo que yo me refería al al ejemplo de del equipo que pasa algo ya.
[49:43] Todas estas dependencias, estas capacidades del equipo también tienen
[49:46] que estar interconectadas. Ya. Y las interfaces son finalmente las decisiones
[49:52] de equipos que que requieren para seguir con los distintos avances. Ya, si
[49:57] pensamos, no sé, a modo de ejemplo en un equipo digital que necesita desarrollo
[50:03] QA e UX, que está obviamente ahora como que está muy muy de moda la experiencia
[50:09] del cliente. Bueno, yo cuando estaba en la UO ya hacían clases de UX, pero hoy
[50:13] día como que la experiencia del cliente, si no se arqueotipa a un cliente como
[50:18] que el proyecto no va a ser muy exitoso. son son probablemente son cinco
[50:25] aprobaciones, cuatro aprobaciones de distintas áreas de negocio que tienen
[50:29] que estar interconectadas para lograr un avance transversal. ¿Ya? Entonces,
[50:34] finalmente, el objetivo de quién lidera un proyecto,
[50:38] más que en el fondo ser quien esté todos los días con el látigo preguntando cómo
[50:42] vamos, es habilitar los caminos que permitan que estas intercomunicaciones
[50:48] y decisiones no afecten el trabajo de los equipos.
[50:53] Ya. Eh, nuestra responsabilidad va a ser que si mi equipo de desarrollo necesita
[50:57] una definición del negocio mañana, nuestra preocupación es que esté mañana.
[51:02] El equipo de desarrollo mañana no debería estarme preguntando, "Oye,
[51:05] ¿sabes qué? El usuario X todavía no me llega con la definición." Ese es nuestro
[51:09] trabajo, facilitar el camino y para eso, obviamente necesitamos contratos que
[51:15] finalmente se ven reflejado en esta matriz de comunicaciones. Pero para
[51:19] armar esta matriz de comunicaciones, necesitamos tener las definiciones de
[51:24] quiénes van a ser las personas importantes dentro de este de esta
[51:27] gestión del proyecto. Ya. Eh,
[51:34] bueno, después tenemos el tema de los roles. Cuando hablamos de roles, en el
[51:39] fondo lo que tenemos que tratar de de
[51:42] identificar es qué cuál es la responsabilidad de cada uno de ellos
[51:48] dentro de un proyecto. Ya no puede ser que todos participen en todos, porque
[51:54] eso generalmente lo que hace es generar cuello y botella. Eh, yo les mencionaba
[51:59] que que muchas veces los proyectos eh 100% ágiles fallan porque el product
[52:07] owner o el sponsor obviamente no va a poder estar en los dailist todos los
[52:11] días, ¿ya? Y acá estoy hablando más de empresas que son corporativas y que
[52:16] tienen equipos de desarrollo, o sea, una gerencia de TI dentro de
[52:22] Banco Chile, el Banco Chile su Core no es TI, su cor
[52:28] no es desarrollar productos tecnológicos. Entonces, finalmente TI
[52:32] termina siendo como un prestador de servicio para la misma banca. Entonces,
[52:36] desde ese punto de vista, los sponsor van a estar preocupados del core de
[52:41] negocio, que es la banca, los productos financieros, los préstamos de consumos,
[52:46] las inversiones, los APB, no sé qué s yo, cualquiera de
[52:50] esas otras cosas, pero su core no es generar software. Por lo tanto,
[52:55] obviamente, ahí se hace un poco complejo llevar esta metodología
[53:00] 100% ágil y por eso de repente empresas que no hemos enfrascado en tratar de ser
[53:06] ágiles, en algún momento también nos pasó a nosotros de que qucios ser 100%
[53:10] scram, no nos funciona porque en las compañías de seguros tampoco la gerencia
[53:14] de ahí es un habilitador, no es un área estratégica de crecimiento, no vendemos
[53:20] software. si se ocupa mucho ágil en empresas que
[53:24] son nacen naturalmente como empresas de software y por eso uno la startup dicen
[53:30] somos 100% ágiles porque claro ellos lo que hacen es generar un producto que
[53:35] después pueden vender, ¿verdad? Y bueno, eso es la importancia un poco
[53:40] de los roles, o sea, nosotros tenemos que ser capaces de distinguir la
[53:43] diferencia de de del sponsor, ya que el sponsor de alguna manera lo que va a
[53:49] hacer es entregar visión al propósito, eh
[53:53] va a habilitar recursos y eventualmente eh también va a hacer alusión a los
[53:59] tradeof estratégicos. Ya el PM obviamente está preocupado, como les
[54:03] dije antes de la coordinación, ya ya si tenemos al pro owner, tenemos al al
[54:08] líder técnico, al equipo y al a la gente de riesgo también que generalmente
[54:14] también va a estar en los proyectos, pero va a estar para definir riesgo, no
[54:18] va a estar en el fondo para que eh hacer una prueba en el ambiente de
[54:23] Cuba, ¿verdad, chicos? Son las 20:25.
[54:30] Nos vamos 15 minutos a break y continuamos.
[54:34] Vámonos a break. Cortamos esta para que se genere la la grabación y de ahí eh tú
[54:39] inicias con el con el otro link si prefieres para que quede ahí directo tu
[54:43] registro. Eh, vamos ser que la en las otras
[54:47] ocasiones nos pasó que la grabación salió en un solo archivo, así que a lo
[54:50] mejor podríamos probar. Ah, ya.
[54:53] Dejando grabando no más. Pues sí, pues la dejamos lo dejo pauseado no
[54:57] más ahora, ¿eh? No, lo dejáis así grabando n más y
[55:00] funcionó la última clases funcionó así y sale completo el video.
[55:03] Ah, perfecto. Ya. Eh, dejé disponible ya en el aula por si acaso el el tema del
[55:09] trabajo individual. En la sección de actividades dice trabajo individual, ya
[55:13] aparece el documento que presentamos al comienzo y también el link ahí donde se
[55:18] sube el el documento que vayan a presentar el día 21. El día 21 nos toca
[55:24] día viernes en la nos toca del bloque de la de tarde noche, por lo tanto se dejó
[55:30] disponible para que suban el material hasta las 23:59 de ese mismo día. Ya
[55:39] eso s ya nos vemos a las 2040, chicos.
[55:46] Okay. Gracias. Ya estamos de vuelta.
[1:09:40] Sí, sí. S.
[1:09:43] Ya. Entonces, habíamos quedado, como les decía, en el tema de la claridad de de
[1:09:50] los roles en los participantes dentro del proyecto, que es necesario en el
[1:09:55] fondo para poder definir la dependencia que necesitamos dentro del proyecto y
[1:10:01] saber a quién acudir dependiendo de la instancia en la que en la que nos
[1:10:04] encontremos y y la responsabilidad que va a asumir
[1:10:08] cada uno de ellos y que eso nos va a dar un input necesario para después definir
[1:10:13] nuestra matriz de comunicaciones. Ya.
[1:10:17] Eh, la matriz de comunicaciones, eh, ustedes me imagino que todos han
[1:10:22] escuchado RASI, que finalmente es la matriz de comunicaciones tradicional,
[1:10:28] ¿cierto? Sí. No, yo la escuchado
[1:10:33] ya. Eh, RCI, me voy a adelantar un poquito en la PPT, pero después lo vamos
[1:10:38] a ver más adelante. Rasi es esta matriz donde uno generalmente va
[1:10:47] definiendo todas las actividades del proyecto
[1:10:51] y define el nivel de comunicación que debe tener cada uno de los participantes
[1:10:57] dentro del proyecto. Y de acuerdo a esto, a esta sigla RAS,
[1:11:02] que es el responsable, el responsable de ejecutar, el que
[1:11:08] responde por el resultado, el consultado y el informado, uno va definiendo las
[1:11:12] comunicaciones. Por lo tanto, a modo ejemplo, el
[1:11:17] levantamiento de requerimiento, el sponsor tiene que estar informado,
[1:11:25] pero el dueño del negocio es el responsable de ejecutar el levantamiento
[1:11:30] de requerimiento. Sí.
[1:11:34] Y el líder, pero debe debe estar informado el requerimiento. Entrarse el
[1:11:39] detalle el sponsor. El el sponsor debe estar informado del
[1:11:44] requerimiento, del detalle del requerimiento. Todo
[1:11:49] podría ser. Podría ser. Pero si un gerente Pero si es un gerente
[1:11:52] comercial e también entra detalle.
[1:11:57] Por por eso en el fondo la matriz RASI lo que hace es definir eh los niveles de
[1:12:02] comunicación. Ya esto es un esto de hecho dice ejemplo
[1:12:08] acá arriba, ¿cachá? Pero pero obviamente dentro de la matriz RACI uno tiene que
[1:12:13] con los sponsor, con el equipo que va a trabajar dentro del proyecto, acordar el
[1:12:17] plan de comunicación y ese plan de comunicación debería quedar plasmado
[1:12:21] dentro de esta matriz, ¿cachá? Entonces, si eventualmente
[1:12:27] como para el caso que tú estáis dando, dependiendo del tipo de proyecto, hay
[1:12:31] sponsor que te van a decir, "¿Sabéis qué? Yo en verdad no necesito saber
[1:12:34] cuáles son los requerimientos. Ahora, personalmente, a mí que me ha
[1:12:38] tocado ser sponsor de proyectos, no saber qué es lo que se está pidiendo
[1:12:44] y yo tener que aprobar ese requerimiento también es una irresponsabilidad mía.
[1:12:49] Tal vez el detalle del requerimiento no lo necesito, pero sí necesito al menos
[1:12:53] el título de la canción. Pero como diciendo, por ejemplo, las
[1:12:56] pruebas, ya ahí yo creo que decir es un check, está listo, no le vaya a mostrar
[1:13:02] el detalle al gerente comercial, ¿no?
[1:13:05] Pasó la prueba uno, la prueba dos. Ya, claro, justamente, pero por ejemplo lo
[1:13:09] mismo que el paso a producción, o sea, tú le informáis que se realizó el paso a
[1:13:12] producción, pero no le a mostrar la orden de traspaso con todos los objetos
[1:13:15] que traspasaste, ¿me cachá? Ahí está. Sí, ahí y eso en el fondo lo
[1:13:19] que hay definiendo, pero sí para sobre todo, ¿para qué te sirve la matriz RACI
[1:13:23] en el fondo? para definir las responsabilidades y saber a quién tengo
[1:13:27] que consultar. Por ejemplo, no sé, pues el para efecto de este ejemplo en
[1:13:32] particular, ejecutar las pruebas UAT. Eh, el PM eh es el responsable del
[1:13:40] resultado porque en el fondo tiene que garantizar de que se hayan eh terminado,
[1:13:46] pero quién en el fondo la por ejemplo, ¿quién debe ser eh
[1:13:50] consultado? el dueño del negocio, porque el dueño del negocio finalmente tiene
[1:13:54] que darte lo okay con las pruebas UAT, cachá. El líder del proyecto también, el
[1:13:58] proveedor de CRM también tiene que darte cierta información.
[1:14:01] Ahí, ahí me falta un estado más. ¿Cuál?
[1:14:05] Él no aplica. Es que por eso el no aplica
[1:14:08] eventualmente en una matriz RACI es con un campo vacío,
[1:14:13] ¿ya? ¿Cachá?
[1:14:14] Pero llegaste a un acuerdo de cuál es tu matriz racis.
[1:14:17] Sí. Y esa esa matriz de comunicación es la que te tiene que permitir a ti como
[1:14:22] líder de proyecto en cada etapa saber a quién comunico y a quién no comunico.
[1:14:28] ¿Vale? Sí.
[1:14:31] Ya. Ahí vamos a ir avanzando más en detalle
[1:14:35] ya. Y independiente de la matriz RACI, obviamente hay veces que la matriz RASAI
[1:14:41] queda corta y existen otras terminologías donde está el DASI
[1:14:46] y donde está el Rapid. Ya, el DASI finalmente es una estructura donde
[1:14:52] tenemos eh un driver que que coordina, una brower que es quien decide,
[1:15:00] un contributor que en el fondo es quien aporta
[1:15:04] ya, eh y personas que son informadas. Entonces, si se fijan acá, eh define el
[1:15:11] proceso de decisión y la información necesaria. El driver
[1:15:17] eh el aprobador toma la decisión final y asume la responsabilidad.
[1:15:23] Ya, generalmente, no sé, pues en los proyectos donde que presentaron ustedes
[1:15:27] en el trabajo de grupal, donde decidieron trabajar algunos por fase, eh
[1:15:33] una eventual incremento dentro del presupuesto, no lo va a definir, no lo
[1:15:37] vamos a definir nosotros como líderes de proyecto, probablemente lo va a definir
[1:15:40] un sponsor o lo va a definir aquella persona que tiene el poder de decir,
[1:15:46] ¿sabéis qué? Okay, vamos con 10,000ones más, cachá. y que generalmente esas
[1:15:51] personas son las que dentro de la empresa aparecen dentro de los estatutos
[1:15:56] con los poderes suficientes para autorizar una factura de 10, 15, 20
[1:16:00] millones de pesos más. Sí.
[1:16:05] Y por otro lado también tenemos eh el Rapid, eh, ¿verdad? Donde podemos
[1:16:10] distinguir quién es el que recomienda, quién debe acordar, quién ejecuta, quién
[1:16:15] aporta input y quién decide. Generalmente el rapid cuando Franco,
[1:16:22] sí, yo hago rapid la matriz que que me mostraste o o no
[1:16:29] o podía hacer alguna combinación necesaria.
[1:16:34] Ya, por eso en el fondo vuelvo al principio,
[1:16:37] no existe una receta única para hacer torta.
[1:16:43] hay distintos ingredientes para depender del sabor que quieras y como a ti te
[1:16:47] guste. Entonces, uno va combinando ciertas ciertas cas ciertos casos.
[1:16:52] Generalmente el Rapid, que donde está eh el actor de propone,
[1:16:58] se da mucho cuando uno hace, por ejemplo, implementación, no sé, voy a
[1:17:03] inventar a ver del CRM Sales for, cuando tú tenés que implementar Sales for en
[1:17:08] una empresa, me imagino que todos han escuchado Salesfor como el CRM
[1:17:13] más conocido. Sí, generalmente cuando uno implementa
[1:17:18] CRM de sales for, uno dice, "¿Sabéis qué? Voy a traerme a un consultor
[1:17:23] externo que va va a actuar como un PM para este proyecto, pero que esa persona
[1:17:29] ya implementado sales force en estas en todas estas demás empresas, ¿cachá?
[1:17:34] porque tiene una expertiz distinta y probablemente me entregar una
[1:17:38] recomendación que yo como negocio hoy día no tengo considerando que lo estoy
[1:17:43] implementando por primera vez dentro de mi empresa.
[1:17:46] Y generalmente también pasan los proyectos de de implantación de SAP, de
[1:17:51] implantación, no sé, de book, donde generalmente buscáis un product owner
[1:17:56] que ya tiene experiencia en la implantación de una herramienta en
[1:17:59] distintas otras empresas. Entonces, él viene a recomendar un poco. Podía
[1:18:04] hacerlo interno, sí podía hacerlo interno, pero existen mayores riesgos.
[1:18:09] Sí, sí. Ya,
[1:18:18] liderazgo no es controlar todas las decisiones. Una decisión tradicional que
[1:18:23] que hoy día se da en muchos lados es que el líder debe tomar todas las decisiones
[1:18:28] del proyecto. Ya. Pero finalmente cuando ocurre eso, lo que pasa es que se
[1:18:35] generan cuellos de botella, o sea, un líder, no sé, Franco está a cargo de
[1:18:40] tres proyectos. Obviamente el porcentaje de dedicación no puede ser al 100% en
[1:18:45] todos los proyectos. Por lo tanto, trabajar con la misma carga que tiene
[1:18:49] todo el resto del equipo en distintas etapas generalmente va a significar de
[1:18:54] que Franco no va a poder dar respuesta a tiempo y eso va a provocar un retraso.
[1:18:58] Ya. Entonces, eso es lo que uno tiene que tratar de evitar, evitar crear los
[1:19:04] cuellos de botella. Y el liderazgo efectivo de alguna manera lo que se
[1:19:09] tiene que preocupar es son de tres cosas. Uno es dar la dar la dirección en
[1:19:15] el fondo, establecer los propósitos, las prioridades, los límites y los criterios
[1:19:19] de decisión. Ya. Segundo, tiene que ser habilitador, entregar recursos,
[1:19:24] información y eliminar los impedimientos. Y eso es lo que yo un
[1:19:28] poco decía en el fondo, eh, limpiar el camino para que los equipos cuando
[1:19:33] lleguen a esa etapa ya en el fondo tengan eh todo trazado,
[1:19:38] ¿cierto? tengan no tengan impedimientos para seguir avanzando.
[1:19:42] Y tercero, eh, desarrollar responsabilidades, el feedback,
[1:19:45] consecuencias coherentes y aprendizaje. Si nosotros tenemos a un equipo donde
[1:19:50] constantemente estamos pidiendo retroalimentación sin entregar un
[1:19:55] feedback, sin hacer mejoras dentro del equipo, termino siendo dependiente. El
[1:20:00] equipo termina siendo dependiente mío, ¿ya? Y finalmente el liderazgo lo que
[1:20:04] busca es ojalá potenciar las habilidades de cada una de las personas dentro del
[1:20:09] equipo para que vayan formando roles skill distintos. Y vuelvo al tema de de
[1:20:13] de las células que era, yo les comenté al inicio de este curso que nosotros ya
[1:20:18] hace un rato venimos trabajando con células. Uno de ustedes también me dijo,
[1:20:22] "Oye, pero necesito, me colocó el caso de que tenían
[1:20:27] un jefe, no sé, alguien de de su empresa le había dicho, ¿no?, que era difícil
[1:20:31] implementar porque necesitaba mucho más mucho más personas de las que tenían." Y
[1:20:37] yo le decía, "No, porque una cosa son los cargos y otras cosas son los roles
[1:20:41] que yo puedo ir cumpliendo los distintos proyectos."
[1:20:44] Y la gracia es que ojalá esos roles entre proyectos
[1:20:48] vayan traspasándose dentro del equipo para que todos vayan generando las
[1:20:53] distintas skills necesarias para lograr esa responsabilidad independiente del
[1:20:59] líder de proyecto. Y acá me voy a colgar de un ejemplo. Voy a volver al lapicito
[1:21:05] que no se borra. polígrafo.
[1:21:09] Hay un ejemplo que que me dieron hace poco, que lo encontré muy bueno.
[1:21:14] Generalmente hay una pirámide de responsabilidades,
[1:21:19] ¿verdad? donde está eh el líder,
[1:21:25] están los vamos a efecto de ejemplo, no más vamos a colocar un líder técnico
[1:21:31] y acá está el equipo de desarrollo.
[1:21:37] en en la imagen que que que me dieron de
[1:21:41] ejemplo era super buena porque acá en el fondo lo que había era, voy a escribirlo
[1:21:47] mejor, había un jet. Había un jet.
[1:21:53] Acá había un helicóptero y acá había un bus.
[1:22:05] ¿Cuál es la gracia de este ejemplo? que finalmente los Jets andan por dar un
[1:22:10] número cualquiera a 1,000 km/h. El helicóptero va a 200 km/h
[1:22:17] y el bus va a 100 km/h. Por lo tanto, ¿cuál es la gracia del
[1:22:22] jet? que yo en una hora avancé cinco veces más de lo que avanzó el
[1:22:28] helicóptero. Por lo tanto, puedo tener una visión anticipada de las cosas que
[1:22:33] podrían suceder a futuro. Y con esa visión anticipada, que es
[1:22:39] cinco veces más de lo que tiene el helicóptero, yo podría darle información
[1:22:43] al helicóptero que le permita prepararse para las etapas que vienen.
[1:22:49] A su vez el helicóptero que va dos veces al doble de velocidad de lo que va el
[1:22:56] bus también tiene una visión futura, no
[1:23:00] tanto como la del Jet, pero que sí le permitiría decirle al bus, oye, sabéis
[1:23:04] que por si acaso más allá vi que el camino está cortado, por lo tanto, te
[1:23:09] recomiendo seguir esta alternativa y no que se encuentre con el camino cortado y
[1:23:14] tenga que devolverse para tomar la otra ruta, porque el devolverse significa
[1:23:18] media hora, media hora de retraso. ¿Cachá? ¿A qué quiero llegar con esto?
[1:23:24] que si finalmente el Jet, el líder del proyecto,
[1:23:30] pudiendo andar a 1000 km por hora, anda a la misma velocidad que el bus,
[1:23:36] finalmente no tiene sentido tener un jet. Por lo tanto, el rol deja de tener
[1:23:42] la preponderancia que debiese tener para la
[1:23:45] gestión de proyectos, que en el fondo ver más allá del del mañana anticipando
[1:23:51] los posibles problemas para yo ir aplanando el camino. Sí se entiende como
[1:23:56] la analogía, ¿verdad? Perfecto. Ahora borro todo. Ahí está.
[1:24:08] el liderazgo situacional. Ah, y por si acaso el bus en el ejemplo, el bus es el
[1:24:15] único que anda a ras de tierra, ¿cierto? A nivel de suelo. Por lo tanto, a nivel
[1:24:21] de suelo él también tiene ciertas sensaciones que no lo va a tener ni el
[1:24:24] helicóptero ni lo va a tener el jet. Por lo tanto, ahí es donde en el fondo viene
[1:24:29] también el tema del de de la retroalimentación hacia arriba.
[1:24:36] Sí, de ir entregando eh feedback también al inversa,
[1:24:44] ¿ya? Eh, el liderago situacional eh en a diferencia del anterior eh en el
[1:24:53] fondo acá lo que hace es una persona, un líder tiene que ser capaz de de en el
[1:24:59] fondo trabajar con un equipo que tiene bajas experiencias y enfrentar el riesgo
[1:25:04] crítico. Ya necesita tener claridad y control.
[1:25:09] Eh, por otro lado, también tiene que eh ser capaz de de ser un coach
[1:25:17] competente, eh, donde en el fondo tiene que ser capaz de de guiar y entregar
[1:25:22] feedback, acompañamiento a los equipos. Si el equipo ya es competente, muchas
[1:25:27] veces conviene más apoyar eliminando obstáculos y facilitando decisiones,
[1:25:32] que sería esta parte de acá. Y eventualmente cuando uno está
[1:25:36] trabajando sobre todo con Señority, uno tiende a delegar y entregar autonomía
[1:25:42] dentro de límites claros. Sí.
[1:25:47] Eh, lo importante en el fondo acá eh no es que en el fondo uno piense que la A
[1:25:53] ver, y acá se da mucho el concepto, yo les mencionaba que el tema de Ayail
[1:25:57] depende mucho de lo de qué tan maduro sean los equipos
[1:26:02] y y también esto lo digo a título personal desde desde en el fondo desde
[1:26:06] que partimos post pandemia y de alguna manera muchas
[1:26:11] de las empresas nos quedamos en un trabajo,
[1:26:14] mucho tiempo estuvimos teletrabajo. Ya la mayoría estamos en una en un
[1:26:18] sistema híbrido donde lamentablemente hemos tenido que volver
[1:26:24] un poco más a la presencialidad. lamentablemente para efectos de
[1:26:27] traslado, porque efectivo, trabajo a yo vivo en Villa Alemana y trabajo en
[1:26:31] Valparaíso, en época escolar, eh, una hora 15 más o menos de de taco, eh, y
[1:26:38] claro, es una lata, pero cuando los equipos no tienen la
[1:26:42] suficiente autonomía, cuando están todos desde la casa, es
[1:26:47] redifícil en el fondo hacer a Jail si no tienes la
[1:26:52] capacidad de delegar, ¿cierto?
[1:26:57] Y ahí es donde finalmente lo vamos seguramente para algunos equipos, sobre
[1:27:02] todo muy junior, vamos a terminar siendo cuello de botella y probablemente
[1:27:06] nuestro jet va a andar al mismo tiempo, a la misma velocidad que el bus. Y por
[1:27:11] eso es que muchas empresas pasaron a este sistema hídrido nuevamente, cachá.
[1:27:16] muchas empresas que tenían equipo, no sé, eh en la India con otro horario,
[1:27:22] porque hay empresas grandes que efectivamente tenían equipos contratados
[1:27:25] en la India, ¿eh? Y le ha costado porque obviamente trabajar en otra zona horaria
[1:27:30] sin tener la capacidad de delegar a un equipo responsable te hacía que muchos
[1:27:36] proyectos también se retrasen, ya, sobre todo en empresas que no son
[1:27:40] multinacionales, les cuesta más llevar esa esa dirección.
[1:27:49] Eh, luego tenemos el tema de la seguridad
[1:27:56] psicológica y por eso les comentaba un poco que el tema de de liderazgo y
[1:28:01] comunicación tiene que ver mucho con la con la psicología. a ustedes como
[1:28:05] líderes de proyecto eh y y seguramente a los que todavía no
[1:28:09] le ha tocado asumir ese rol, pero han visto uno muchas veces tiene que ser
[1:28:13] además del líder de proyecto tiene que ser un poco papá, un poco psicólogo,
[1:28:18] entender las problemáticas y en el fondo también ponerle el pecho a las balas
[1:28:23] porque si no el equipo se empieza a desmotivar. Entonces, dentro de la de la
[1:28:27] seguridad psicológica,
[1:28:31] eh nosotros tenemos que tratar que los problemas dentro de los equipos se
[1:28:35] vuelvan visibles lo antes posible. Ya entre menos confianza generemos con
[1:28:41] los equipos, más difícil es llevar un control correcto de los posibles
[1:28:46] incidentes que pudiesen ocurrir a futuro.
[1:28:50] Entonces, eh muchas veces eh a las personas les cuesta decir eh no
[1:28:55] entiendo. Eh la decisión que estamos tomando no es la correcta, es muy
[1:29:01] riesgosa, cuesta mucho asumir errores, ¿ya? eh o
[1:29:06] simplemente no están de acuerdo. Entonces, eh qué pasa acá? Que
[1:29:11] finalmente eso se transforma en una inseguridad psicológica que podría
[1:29:16] colocar en riesgo el éxito de un proyecto.
[1:29:20] Y hay un hay una metodología que se llama ADCAR.
[1:29:26] Eh, más adelante le voy a dar un spoiler eh que justamente lo que hace es
[1:29:33] trabajar funciones los que los líderes puedan trabajar
[1:29:37] funciones de deseo, conocimiento. Eh,
[1:29:44] la otra palabra era empoderamiento, eh sentido de marca de los equipos,
[1:29:51] justamente para trabajar armónicamente y lograr el mejor resultado.
[1:29:57] Nosotros, ¿cuál es lo importante de los líderes los proyectos? En el fondo,
[1:30:01] lograr que los equipos puedan reportar temprano, que los capaces los equipos
[1:30:05] sean capaz de cuestionar a un líder de proyecto y en el fondo también nosotros
[1:30:11] eh lograr admitir errores y que los equipos también la lo hagan sin miedo a
[1:30:16] en el fondo a que el día de mañana me van a desvincular.
[1:30:20] Es difícil, pero finalmente nosotros tenemos que lograr esa labor. El equipo
[1:30:24] no puede sentirse amenazado por cada proyecto.
[1:30:27] Cada proyecto donde el equipo trabaja asustado porque el resultado podría
[1:30:32] significar una desvinculación, es un equipo que finalmente no está bien
[1:30:35] liderado. ¿Y por qué podría no estar bien
[1:30:38] liderado? Porque seguramente nuestra matriz de comunicación
[1:30:42] con las responsabilidades, con los riesgos, con todas esas cosas no están
[1:30:46] bien definidas. Por ende, la responsabilidad, como hablábamos en la
[1:30:51] primera lámina, tiende a decirse que es problema de las
[1:30:55] competencias del equipo más que competencias de dependencia o
[1:31:00] competencias de de comunicación. Y eso es lo que deberíamos tratar de
[1:31:04] evitar. Sí.
[1:31:12] Eh, me pasé mucho ahí. Ya. Eh, conflicto, señal de diferencias
[1:31:22] que necesitan resolución. Ya. Eh, no todo conflicto dentro de un equipo tiene
[1:31:26] que verse de manera negativa. Podemos tener conflictos de tarea, que es por en
[1:31:31] el fondo qué cosa, qué solución usar, qué prioridad elegir, qué frame
[1:31:36] utilizar, incluso qué arquitectura adoptar, ¿ya? Y
[1:31:41] eso es super bueno. Eh, generalmente, eh, y volviendo un poco al ejemplo de la
[1:31:47] tarea de la tarea individual, en la tarea individual teníamos una
[1:31:51] arquitectura monolítica, ¿cierto?
[1:31:55] Generalmente cuando uno dice, "Ah, eh, la la Pamela lo mencionó, muchas
[1:32:00] empresas trabajan en la arquitectura monolítica, empiezan a hacer a crear
[1:32:03] negocios B2B y siguen empresas externas accediendo directamente, punto a punto,
[1:32:09] a nuestro cor de negocio y seguramente mucha gente dentro de nuestros equipos
[1:32:15] levantaron la mano en algún momento, pero para evitar un conflicto que ah no
[1:32:21] es que le está colocando, está colocando Pero seguimos trabajando bajo esa
[1:32:26] estructura, pero hoy día la la de alguna manera los reguladores han establecido
[1:32:34] ciertas condiciones y por eso lo mencionamos también en la tarea. Finanza
[1:32:38] abierta a es un tema super en boga, REDEC que el fondo de registro de deuda
[1:32:45] consolidada que salió a propósito de los de los papitos corazón también algo que
[1:32:50] ha sido super regulado. Todas esas cosas vienen a cambiar el sistema, vienen a
[1:32:56] cambiar el cómo estamos haciendo las cosas, el cómo lo estamos desarrollando
[1:33:00] y justamente es donde nosotros tenemos que tener la capacidad de que ojalá
[1:33:04] alternativas de solución. Siempre le digo a mi equipo, rebátanme,
[1:33:10] pero con las justificaciones correctas. Tenemos que dar esos espacios de
[1:33:14] soluciones distintas, ¿ya? Y que los equipos sientan la confianza para
[1:33:18] plantear soluciones distintas. Si nosotros como líderes damos
[1:33:22] directrices y nadie nos cuestiona, nosotros también somos personas, también
[1:33:26] nos vamos a equivocar y y claramente un equipo de cinco personas piensan mejor
[1:33:31] que una que está metido además en otros tres, cuatro proyectos más,
[1:33:36] ¿cierto? Podemos tener eh conflictos de de
[1:33:41] proceso, cómo trabajar, cómo decidir o quién participa. Un poco lo que
[1:33:46] conversaba Giovan al principio, o sea, podemos tener procesos aislados
[1:33:52] con un procedimiento transversal, pero que a pesar de todo no funciona. Eso es
[1:33:57] un conflicto de proceso del que alguien debería hacerse cargo.
[1:34:02] De repente, el siempre de lo hemos hecho así no es la respuesta correcta. Ya. Y
[1:34:08] es lo que también eh y acá creo que es la la diferencia, el punto de
[1:34:14] diferenciador que tenemos que tener eh nosotros que trabajamos en tecnología
[1:34:19] tal vez hace 20, 30, 40 años atrás teníamos que preocuparnos solo de de ti,
[1:34:25] del teclado, del computador, del este, pero hoy día nosotros tenemos que ser
[1:34:29] diferenciadores de los negocios. Hoy día la diferencia tecnológica
[1:34:35] genera eh mayor retorno para el cliente en su experiencia que cualquier otra
[1:34:41] cosa. Por lo tanto, nosotros también hemos tenido que transformarnos en el
[1:34:45] tiempo y tenemos que ser capaces de identificar el hecho de que no porque
[1:34:49] siempre se haya hecho así, es la mejor manera de seguir los próximos 50 años.
[1:34:56] Sí, pero profe, en esa situación eh también
[1:34:59] es difícil porque si el equipo trae una cultura que está definida de cierta
[1:35:03] manera en esa en ese componente que usted menciona, la resistencia cambio
[1:35:07] igual es grande, super grande, super grande. y yo les mencionaba el ejemplo
[1:35:13] del de nosotros que tuvimos que finalmente generar una un proceso del
[1:35:19] gestión del cambio que partió con una gerencia de personas que no teníamos
[1:35:23] hasta hace 9 años atrás no teníamos una gerencia de
[1:35:27] persona y a partir de que intentamos muchas veces nos dimos muchos porrazos,
[1:35:32] nos dimos cuenta que era necesario una capa que fuera el gestión del cambio y
[1:35:38] por eso gestión del cambio entran muchos procesos tecnológicos, sobre todo donde
[1:35:43] nosotros hacemos transformación digital, ¿ya? Y y cuando yo, no sé si se
[1:35:49] recuerdan, pero yo cuando hablaba de transformación digital les decía un
[1:35:52] poco, estamos cambiando la forma de hacer las cosas donde generalmente
[1:35:56] departamentos que tenían cierta forma de trabajar.
[1:36:01] A mí me pasó, sobre todo los inicios, eh, que que trabajaba en Santiago, yo
[1:36:05] llegaba al escritorio de de una persona, decía, "¿Qué vamos a automatizar este
[1:36:10] proceso?" Algo super chiquitito, y la persona no me daba retroalimentación
[1:36:15] porque iba a perder su pega. Es lo que pensaban, ¿cachá? Y hoy día cuando
[1:36:19] cambiéis procesos eh de venta tradicionales
[1:36:24] por procesos totalmente automatizado, de repente son personas, 10, 15 personas
[1:36:30] en un departamento que a lo mejor se van a reducir a cinco, ¿cachá? Y ahí viene
[1:36:35] transformación del cambio, porque finalmente lo que busca transformación
[1:36:38] del cambio o gestión del cambio es en el fondo tratar de de transformar a esas
[1:36:43] personas para que también realicen otras funciones, porque obviamente eh bueno, y
[1:36:47] todos han visto los indicadores de la noticia de desempleo, o sea, estamos en
[1:36:50] los dos dígitos y no es lo que queremos, pero sí tenemos una responsabilidad de
[1:36:56] transformar, cachá, y generar esa independencia
[1:37:00] para que se ocupen de lo realmente importante y lo otro se puede
[1:37:04] automatizar y esa conversión es difícil, es costosa.
[1:37:09] Eh, necesita un equipo dedicado. Yo les mencioné que dentro del equipo de
[1:37:14] gestión del cambio habían psicólogos, habían periodistas, habían
[1:37:18] capacitadores, ¿cachá? Eh, hay un equipo que vive, respira y come eso.
[1:37:26] Ya, pero hay que no lo qui decir, lo que
[1:37:30] decir que normalmente hay gente que lleva tantos años con haciendo las
[1:37:34] actividades de cierta manera que ya está tan acostumbrada y tú le cambiáis un
[1:37:37] poco el proceso o le decís, "Oye, esto hay que hacerlo de esta manera y
[1:37:41] agregar, no sé, pu este a darle este plus." En este caso, un caso particular,
[1:37:45] agregar documentación que por lo general no existe
[1:37:50] o no está establecida de cierta manera con un cierto formato, eh, ya se les
[1:37:54] vuelve complejo y es como me está agregando más tareas, oye, me estás
[1:37:57] generando mayor actividad de las que tengo a diario, entonces qué hago y se
[1:38:02] quedan en esa postura. Claro, por eso te por eso te digo, no es un trabajo fácil,
[1:38:07] o sea, yo no en ningún caso les quiero transmitir eh de que van a llegar mañana
[1:38:11] y van a ser todo distinto y todos les van a decir que sí de una. Eh, lo que tú
[1:38:15] me decías, Giovane, en el fondo que te llevas varias ideas,
[1:38:20] eh, yo hice el magister por ahí por el 2015, 2014, 2015 terminé
[1:38:26] y cuando salí el magister también llegué con un montón de ideas. Llegué con un
[1:38:29] montón de ideas, armé documentos, eh, documentos cotobos formales, cachá, para
[1:38:36] presentar las nuevas ideas y las nuevas ideas, no sé, de 15,
[1:38:43] dos, tres se implementaron. otras quedaron mucho rato durmiendo. Eh,
[1:38:51] debo reconocer que en algún momento me sentí caí como el, no sé si han visto la
[1:38:56] la curva de de las personas que cuando forman su
[1:39:01] propia empresa hay una curva de de aprendizaje donde está la laguna del
[1:39:05] descenso se el valle de la muerte en ese
[1:39:08] es como el valle de la muerte, justamente el valle de la muerte que es
[1:39:11] donde generalmente la startup mueren. Fíjes si no si pasáis esa laguna, te va
[1:39:16] a ir bien, pero todas pasan por esa laguna. Yo en algún momento sentí que
[1:39:19] estaba en esa laguna porque sentía de que cosa que proponía no avanzaba.
[1:39:26] Eh, y después tuve la suerte de de que un ejecutivo, uno de los gerentes eh en
[1:39:32] estas conversaciones ya como más ya cuando yo estaba cí bajo, quería mandar
[1:39:37] todo a otro lado, me decía, "Oye, pero es que lo que
[1:39:42] estáis eh proponiendo cambiar está super bien,
[1:39:49] pero no tenemos un cambio cultural dentro de la empresa."
[1:39:53] Yo hoy día, eh, o no hoy día, hace 4 años atrás, 5 años después de que yo
[1:40:00] había hecho la propuesta, logró hacerse, pero no logró hacerse porque yo porque
[1:40:05] yo lo propuse no más. Logró hacerse porque la empresa también dijo, "Oye,
[1:40:09] ¿sabéis qué? En verdad parece que va para allá."
[1:40:12] Por lo tanto, tuvo que articular el camino y para articular el camino,
[1:40:16] obviamente tuvo que generar eh o abrir ciertos cargos que no existían con
[1:40:22] personal que tiene competencia obviamente
[1:40:25] eh de gestión del cambio que son mucho más
[1:40:29] robustas que la la pincelada que tengo yo, cachá. Y con eso permitió habilitar
[1:40:35] los drivers para realizar los cambios. ¿Ya? Entonces, en el fondo, ¿a qué es lo
[1:40:41] que quiero llegar? Eh, los cambios cuestan,
[1:40:44] pero es dentro de nuestro mindset el hecho de generar los caminos para que se
[1:40:50] vaya construyendo. ¿Vamos a terminar de construirlo
[1:40:54] nosotros? Ojalá que sí. Puede que en el camino no terminemos nosotros y siga con
[1:40:58] otra persona, pero en el fondo tenemos que generar esa
[1:41:02] instancia y de repente tenemos que entender que para que algunas cosas
[1:41:05] avancen necesitamos tener como partner a un equipo especialista.
[1:41:12] Sí. Eh, bueno, tenemos el tema los
[1:41:18] conflictos de relación, la desconfianza, falta de respeto, identidad dañada
[1:41:24] y los conflictos de valores o riesgos, donde finalmente está la seguridad
[1:41:31] privilegiada, la protección, eh el impacto a largo plazo, la
[1:41:37] sostenibilidad, super importante. Hoy día, hoy día la gente joven, no sé,
[1:41:43] estoy hablando profesionales 23 a 30 años, hoy día también tienen
[1:41:49] motivadores distintos a los que probablemente teníamos nosotros o yo
[1:41:53] tenía esa edad, porque ustedes, varios de ustedes están seguramente en ese
[1:41:55] rango también. Eh, hay motivadores que son distintos y
[1:42:00] de repente hay personas que le motiva harto la sostenibilidad
[1:42:06] como una marca de pertenencia dentro de una empresa o dentro de un equipo. ¿Ya?
[1:42:11] Entonces, esas son cosas que también como líderes tenemos que ir aprendiendo
[1:42:17] a convivir y a trabajar en función de lograr mejores resultados.
[1:42:24] Sí. La negociación, posiciones versus
[1:42:30] intereses. Una de las herramientas más útiles para resolver las tensiones es
[1:42:33] separar la posición eh del interés. Ya. Eh, posición es lo
[1:42:41] que alguien pide. Eh, quiero esta arquitectura, quiero un nuevo producto
[1:42:46] en junio, quiero una funcionalidad
[1:42:51] X completa y en realidad de repente de eso dentro
[1:42:56] de ese título de la de la canción y acá un poco lo que mencionaba Franco hacia
[1:43:02] el sponsor debía saber los requerimientos funcionales.
[1:43:06] De repente hay requerimientos funcionales que de verdad
[1:43:10] no tienen nivel de seguridad, no tienen un nivel de cumplimiento, se desalta eh
[1:43:17] lo hay hay áreas de control de gestión que tienen definido KBI corporativo, no
[1:43:24] se alínean a lo al objetivo estratégico de la empresa, no existe la capacidad
[1:43:29] operativa e incluso colocan en riesgo las las reputaciones de la empresa.
[1:43:34] Entonces, eh es reimportante eh una, por ejemplo, un centro
[1:43:41] asistencial, no sé, una clínica alemana que a alguien se le ocurre la idea de
[1:43:46] colocar los datos en redes sociales para hacer más famosa la clínica con los
[1:43:52] resultados de los exámenes de los pacientes, que una aparte de de
[1:43:56] obviamente tener temas legales, también hay temas reputacionales que esa persona
[1:43:59] no porque haya sido una mala idea, sino porque seguramente no tuvo el coaching
[1:44:03] suficiente. o nos estuvo alguien ahí respaldando
[1:44:08] este esta negociación para llegar a una solución más idónea y
[1:44:14] que efectivamente se cumplan el propósito versus las necesidades
[1:44:20] explícitas de la empresa. Sí, cuando entendemos de alguna manera eh
[1:44:28] los intereses generalmente aparecen más opciones.
[1:44:32] Conversábamos al principio del curso, cuando uno le planteaban la solución que
[1:44:37] querían implementar, no era lo ideal. Uno siempre tenía que tratar de entender
[1:44:41] el problema para a partir del problema generar distintas soluciones y de esa
[1:44:47] manera en el fondo también evaluar criterios de riesgo, costo, valor,
[1:44:51] evidencia y sostenibilidad que viene a dar sustento a un proyecto.
[1:44:55] Ya. Y acá nos estamos adentrando un poco más
[1:45:00] a lo que es la el RASI, ya importante, comunicar es distinto a
[1:45:07] enviar a información. Sí, esta lámina eh
[1:45:13] generalmente es importante entender que muchas organizaciones confunden
[1:45:19] la comunicación con con enviar información porque en general hay mucha
[1:45:25] información que se envía y no se lee ya. Entonces
[1:45:30] pasa muchas veces el el eh parece que Giovanni, tú lo decías, el caso de el
[1:45:35] ticket, le mandé el ticket al área de infraestructura
[1:45:39] y si el ticket nadie lo leyó, cachá,
[1:45:43] ahí queda durmiendo. Ahí queda durmiendo. Entonces, ¿eso es
[1:45:46] enviar información o es comunicar? para comunicar tiene que haber, no soy
[1:45:52] experto en en lengua, pero los profes de lenguaje para ver
[1:45:57] comunicación tiene que haber un emisor y un receptor. Y si ese receptor no está
[1:46:01] escuchando, no hay comunicación, hay envío de información, ¿cierto? Entonces,
[1:46:07] ahí es donde se hace importante tener estas estos artefactos que nos permitan
[1:46:12] tener a un a un emisor y a un receptor a que se genere en el fondo de la
[1:46:18] comunicación. Entonces, primero informar
[1:46:24] implica entregar estado, evidencia, contexto.
[1:46:28] Conversar es crear entendimiento, ya escuchar perspectivas y poder aclararlas
[1:46:35] y decidir, obviamente, es resolver los tradeof y los compromisos. Ya, cada
[1:46:42] propósito necesita un canal diferente. Eh, a modo de ejemplo, no sé, pues si yo
[1:46:48] quiero eh informar, podría armar un dashboard en Power BI,
[1:46:54] un dashboard, no sé, en hoy día app, no sé si lo han escuchado, pero app hoy día
[1:47:01] también ha estado bastante potente en la generación de dashboard,
[1:47:06] eh, y genera harta independencia. Eh, si no lo si no lo han escuchado y
[1:47:14] sus empresas tienen la SUIT de Google como herramienta corporativa, échele un
[1:47:19] vistazo a app. Eh, es bastante potente la herramienta,
[1:47:28] ¿ya? Y trabaja muy bien con Gemini y Nok LM.
[1:47:34] Eh, y obviamente, como les decía, cada cana eh el dashboard eh podría podría
[1:47:39] ser utilizado para informar, pero seguramente si uno necesita conversar,
[1:47:44] necesito tener una reunión ya y si necesito decidir
[1:47:52] probablemente esa reunión no va a ser con mi equipo interno, sino que va a ser
[1:47:55] con el sponsor y con a lo mejor con un equipo ejecutivo, dependiendo del nivel
[1:48:00] de decisión que tenga que tomar Y eso también lo tengo que tener definido ya.
[1:48:06] Eh, de hecho nos dan un ejemplo, eh, y a lo
[1:48:12] mejor acá Iván, no sé si está Iván conectado, pero me podría apoyar con esa
[1:48:20] eh comentario que me hizo un profesor, que era que eh después de la antes de la
[1:48:28] pandemia, hasta antes de la pandemia, todas las clases de pregrado en su
[1:48:32] mayoría eran presenciales, o sea, no existía como la posibilidad de pregrado,
[1:48:38] hacer eh clases remotas, ¿ya? Y eso obviamente cuando mandaban trabajo, ¿qué
[1:48:45] ocurría? que los estudiantes pedían una sala en la biblioteca o donde
[1:48:50] fuesen y se se juntaban a ver el trabajo después de la pandemia y a propósito de
[1:48:57] de en el fondo las las clases online y todas esas cosas, mandaban un trabajo de
[1:49:03] 10 preguntas, eran cinco integrantes y lo que hacían era divididos las dos
[1:49:08] cada uno y después juntamos. Por lo tanto, el integrante quinto que
[1:49:14] le tocó la pregunta 9 y 10 no tenía idea de lo que era la uno y la dos, ¿cachá? Y
[1:49:20] eso en el fondo empezó a generar silos, ¿cachá? Y eso un poco lo que también
[1:49:25] nosotros tenemos que entender, la diferencia entre conversar. De repente
[1:49:29] conversar eh por un meet es superdinto a conversar en una sala de reuniones,
[1:49:36] como decimos nosotros, con la pizarra en mano donde poder rayar. Ustedes vieron
[1:49:41] todo lo que me costó hacer un dibujito acá en Lamito, hacer un triángulo, me
[1:49:45] salió super malo, pero en pizarra me quedan más bonito. Ya. Y y de repente la
[1:49:50] pizarra, algo que en una M te demora 4 horas, 3 horas durante una semana, en
[1:49:57] una reunión presencial de repente lo podéis resolver en 10, 15 minutos.
[1:50:01] Y eso también son canales de comunicación que deberían quedar
[1:50:04] establecidos en una gestión del proyecto dependiendo del tipo de proyecto.
[1:50:10] Sí. Plan de comunicaciones de la audiencia a
[1:50:17] la decisión. Entonces, acá también tenemos cuatro
[1:50:22] columnas donde tenemos la audiencia donde eventualmente va a estar el
[1:50:26] sponsor. Esto es solo un ejemplo, chicos. Podrían haber más personas acá
[1:50:31] en la audiencia, pero teniendo el sponsor, el sponssor seguramente su
[1:50:35] necesidad va a ser la decisiones, los riesgos y los beneficios.
[1:50:42] El canal va a ser un uno a uno y el dueño va a ser el product manager. El
[1:50:49] equipo seguramente su necesidad va a ser eh la prioridad eh los bloqueos, atender
[1:50:56] los bloqueos y la coordinación de los trabajos y seguramente eso se atravesa
[1:51:01] se va a hacer a través de un daily, un un tablero Canva y eso va a ser con el
[1:51:06] equipo. Sí, la operación va a estar la transmisión y
[1:51:12] los redlines. En la en la operación se incluye nuevamente el ejemplo de los
[1:51:19] Golif, donde muchas veces en la mayoría de las empresas los equipos de
[1:51:23] infraestructura son encargados del paso a producción
[1:51:27] y debería estar esa transición, ¿verdad?
[1:51:31] debería estar los workshop y los checkpoint
[1:51:36] y eso eh un líder de gestión del cambio, ¿cierto?
[1:51:43] Y los ejecutivos, la plana ejecutiva van en el fondo a necesitar el valor del
[1:51:48] proyecto que estamos realizando, el forcecad, las excepciones que se están
[1:51:52] considerando y a lo mejor para los ejecutivos sí va a haber un dashboard eh
[1:51:57] con un estado que se va a ir actualizando de manera mensual. donde el
[1:52:01] encargado de transmitirle a esos ejecutivos a lo mejor va a ser el
[1:52:04] sponsor y el product manager. Ya esta es una realidad interna de
[1:52:14] nosotros, eh, por si acaso. Entonces, esto también podría acá efectivamente
[1:52:20] hay reuniones semanales de los sponsor con el product manager y hay reuniones
[1:52:26] mensuales del sponsor y el product manager con los ejecutivos para el
[1:52:30] estado del proyecto. Ya
[1:52:36] el sting comite. No sé si le suena esta palabra.
[1:52:43] Profe. Ya, eso hace referencia al comité
[1:52:47] ejecutivo. Ya comité ejecutivo. Estamos hablando de eh por así decirlo, de las
[1:52:55] personas que tienen poder de decisión, ingerencia y poder levantar el teléfono
[1:52:59] y resolver un problema. Ya. Eh, ellos finalmente lo que necesitan es
[1:53:06] gobernar y no escuchar presentaciones. Y acá vuelvo al al tema de la tarea eh de
[1:53:13] la tarea individual y un a un poco lo que les comentaba de la RAE.
[1:53:18] Las presentaciones de RAE, si bien se llaman presentaciones, son cuatro
[1:53:23] láminas donde ellos necesitan con esas cuatro láminas quedar super claro del
[1:53:29] valor, si ese valor sigue siendo vigente para la organización
[1:53:35] de las excepciones, si las tolerancias que estamos
[1:53:39] considerando entre el proyecto están dentro de lo aceptado,
[1:53:43] ya los riesgos y las decisiones que deben resolverse. Hoy
[1:53:50] vamos ejemplo y solo para ustedes. Eh
[1:53:56] nosotros generalmente proyecto estratégico trabajamos alrededor de 23
[1:54:00] proyectos estratégicos durante el 2026, además obviamente de las correcciones y
[1:54:04] mantenes. Eso también te da una experiencia
[1:54:11] respecto a la capacidad de proyectos que tú puedes llevar durante el año.
[1:54:17] Cuando se presentan 40 proyectos, tú de antemano sabes que probablemente van a
[1:54:21] quedar 15 fuera por la capacidad que tú ya tienes adquirida como experiencia de
[1:54:26] los años anteriores. Y obviamente y a partir de la misma
[1:54:29] tarea hay un presupuesto definido para el 2027. Por lo tanto, si suponiendo que
[1:54:36] salen más manos y a todos tenemos cuatro brazos y podemos hacer el doble, también
[1:54:41] hay un límite presupuestario que son las tolerancias que el comité
[1:54:45] ejecutivo debería entender y en función de eso aceptar
[1:54:52] o o rechazar. Sí.
[1:55:02] comparativa, liderazgo y comunicación por enfoque.
[1:55:06] Acá un poco lo mismo que hemos hecho en todas las sesiones. Eh, tenemos las
[1:55:13] dimensiones, liderazgo, decisión, comunicación y conflicto y las
[1:55:17] herramientas que en predictivos se utilizan, enil se utilizan y en híbrido
[1:55:24] se utilizan. Si se fijan, a nivel de liderazgo,
[1:55:29] el prectivo eh coordina eh hace la coordinación del plan y el control de
[1:55:34] avance a nivel de liderazgo, el mismo
[1:55:38] liderazgo, pero a nivel de Jail, generalmente lo que hace es facilitar el
[1:55:43] empoderamiento y autonomía del equipo, ya no es como la comunicación hacia
[1:55:49] arriba. Entonces, por eso en mi percepción Aile en las empresas
[1:55:55] que son más tradicionales, no tiene el mismo impacto que la Yel en las empresas
[1:56:00] que son más del estilo de startup, ¿sí? o son más de nicho tecnológico.
[1:56:07] Y ahí es donde en el fondo las empresas más tradicionales que tratamos en algún
[1:56:13] momento de ser 100%, dijimos, "Oh, necesitamos mezclar,
[1:56:18] necesitamos que el equipo tenga autonomía, pero además tener eh que la
[1:56:24] plana ejecutiva tenga el empoderamiento." Y ahí es donde en el
[1:56:27] fondo el híbrido empieza como a cumplir este rol, donde en el fondo empiezo a
[1:56:33] combinar los artefactos según la necesidad de a quién estoy comunicando y
[1:56:37] a quién no. Sí, la matriz de escalación o la matriz de
[1:56:47] escalamiento. Eh, básicamente acá también es super
[1:56:51] importante tener definido a qué eslabón tengo que ir. dependiendo
[1:56:56] del problema ya escalar eh una un problema al gobierno, obviamente lo
[1:57:04] único que va a generar que lo mismo el ejemplo que daba para efectos del jefe
[1:57:07] de proyecto o líder de proyecto, eh lo único que va
[1:57:12] a generar es un un cuello de botella. Entonces, finalmente esta matriz de
[1:57:17] escalamiento también tiene que estar clara. un equipo que que se salta
[1:57:23] y lo he visto bastante esto, un equipo que se salta al PM y va directamente al
[1:57:29] sponsor es porque es porque probablemente CPM
[1:57:33] no es eh el ejemplo. A ver, no quiero decir esa.
[1:57:40] Seguramente no tiene las capacidades o no es una contraparte válida para el
[1:57:45] equipo. Cuando los equipos siente que que tu
[1:57:50] líder no es una contraparte válida, generalmente uno se lo termina saltando.
[1:57:55] Y acá yo a mí me gusta siempre ejemplificar con con el fútbol. A mí me
[1:58:00] gusta harto el fútbol, eh, y ha pasado muchos años que un equipo X con los
[1:58:07] mismos 11 jugadores rinde totalmente distinto con un técnico A que con un
[1:58:12] técnico B. No cambió el equipo, no cambió la formación. simplemente cambió
[1:58:17] el técnico y eso es porque seguramente ese técnico
[1:58:22] es una contraparte válida para los 11 que entran a la cancha.
[1:58:26] Entonces, es importante eh definir este
[1:58:31] escalamiento y que ese escalamiento se pueda en el fondo eh realizar a cabo. Y
[1:58:36] también tenemos que nuestro rol como líderes también reconocer que si tenemos
[1:58:42] problemas en ese liderazgo, seguramente también tenemos que hacer ajustes que
[1:58:47] nos permitan mejorar el escalamiento y tomar responsabilidades dentro del
[1:58:51] proyecto. Ya. Seguramente ustedes también han
[1:58:55] escuchado, hay mucha está mucho tiempo, de hecho hay muchos memes donde dicen,
[1:59:00] "Oye, para qué hay un PMO si el PMO al final no lo único que hace es juntarnos
[1:59:06] para preguntarnos cómo vamos." Si el PMO está haciendo eso es porque
[1:59:10] probablemente no está cumpliendo el rol que tiene que cumplir, ni tiene la
[1:59:18] ni está familiarizado con todos los artefactos que podría tener para poner a
[1:59:23] disposición y facilitar el camino a los distintos equipos. ¿Ya? Entonces, ahí es
[1:59:27] donde tenemos que darnos cuenta si es que estamos generando un valor agregado
[1:59:29] o no, porque si somos uno más del equipo, no estamos siendo product
[1:59:34] manager. Sí,
[1:59:37] pero es como lo que pasa con el con el Scam Master en en
[1:59:41] eh Sí, porque supone que es una persona que
[1:59:44] tiene una edición general y actúa de manera transversal en todo el equipo y
[1:59:48] entra ser más un facilitador que entraría dentro del ejemplo que usted
[1:59:52] acaba de mencionar con respecto al al técnico del del equipo que interactúa
[1:59:56] con todo el equipo, pero eh genera estrategias o formas en que si
[2:00:02] el equipo se entrpado eh decir, "Oye, avancemos de esta manera. o hagamos esto
[2:00:06] de otra manera, pero cuando vas a hacer eh un rol que es más de observador y no
[2:00:12] aporta mucho y lo general que pasa en los equipos que optan por esta
[2:00:17] metodología, se pierde un poco el rol y el po se respalda en el scram y ahí
[2:00:23] queda queda la información perdida porque o no o no cacha el scram o no
[2:00:28] cacha el el pe justamente por es por eso en el fondo mi
[2:00:33] intención ha sido presentarle eh
[2:00:38] los ingredientes, pero no la receta. Lo importante es que ustedes conoc
[2:00:43] conozcan ingredientes, eh, y acá en el fondo también es una pincelada de
[2:00:46] ingredientes, porque si uno se mete a bucear, hay 100 ingredientes más y uno
[2:00:55] tiene que aterrizarlo a la realidad y entregar valor. O sea, si ese es el
[2:00:59] punto, porque lo contrario, el día de mañana la IA nos va a reemplazar a todos
[2:01:04] si nos generamos un valor distinto. Y ahí es donde tiene que marcarse la
[2:01:09] diferencia. Yo he visto lo lo he visto lo que le ha
[2:01:13] pasado a los PMO, a a los Scrap Master y es a mis ojos es única y exclusivamente
[2:01:22] porque teniendo todos los ingredientes no son capaz de mezclarlo en una olla.
[2:01:28] Sí, he visto lo mismo, así que comparto su opinión.
[2:01:32] Ya. Y bueno, acá llegamos a la matriz rac que ya nos adelantamos denante. Eh,
[2:01:36] básicamente mi idea de esta lámina era mostrarle lo que es una matriz rac para
[2:01:41] los que no lo conocen y y que finalmente esta este artefacto que podrían tenerlo,
[2:01:49] la finalidad que está detrás de este de este artefacto es que cuando yo tengo un
[2:01:54] problema en esta actividad sepa a quién le tengo que informar.
[2:02:00] ¿Quién me tiene que responder y quién tiene que ejecutar?
[2:02:05] Porque si yo al momento de integrar el RP
[2:02:09] no sé que tengo que hablar con el proveedor,
[2:02:13] sé que no tengo, no no sé que tengo que ir a consultarle al proveedor, no lo
[2:02:17] tengo mapeado, probablemente me voy a dar una vuelta más larga y la resolución
[2:02:22] del problema va a ser más lenta. Sí.
[2:02:26] Entonces, insisto, este artefacto podría no estar, pero si con esto logro
[2:02:32] resolver en una hora lo que resolvía antes en 5 días, debería tratar de
[2:02:37] adoptarlo. Ya. Ah, y acá, ojo, el de la PAM le
[2:02:45] subió material de PNBook. En PNBook, eh, la matriz de comunicación
[2:02:52] aparece desde la etapa ejecución hasta la etapa eh
[2:02:58] entrega, me parece que entrega o paso a producción, no me acuerdo bien cómo se
[2:03:02] llama esa etapa. Sin embargo, la deja fuera de la
[2:03:06] planificación y la deja fuera del cierre, o sea, no
[2:03:11] considera ni la primera ni la última etapa de la gestión del proyecto.
[2:03:18] Yo la he ocupado desde el inicio hasta el cierre del proyecto,
[2:03:23] porque el cierre de proyecto también tengo que saber a quién informarle.
[2:03:29] Entonces, si yo estoy haciendo el paso de un CRM nuevo que va a cambiar la
[2:03:34] forma de atender al cliente y nuestro objetivo estratégico es colocar al
[2:03:39] cliente en el centro, a lo mejor yo cuando haga el cierre
[2:03:42] tengo que informarle a marketing, tengo que informarle, no sé, a marketing
[2:03:46] porque a lo mejor tiene que hacer una una campaña publicitaria en la
[2:03:49] televisión, no sé, estoy inventando, tengo que informarle a lo mejor al
[2:03:52] gerente general porque él tiene que informarle al directorio y eso lo y eso
[2:03:56] lo voy a tener recién al cierre del proyecto. Entonces ahí es donde vuelvo a
[2:04:01] insistir. Penook, que es una metodología
[2:04:05] establecida, dice, "Ocúpelo desde acá hasta acá."
[2:04:09] Pero si tú querías alargarlo o querías cortarlo, va a depender desde la
[2:04:12] naturaleza de tu proyecto y ahí es donde está el valor agregado que cada uno de
[2:04:17] nosotros tiene que darle a cada artefacto dependiendo de de lo que está
[2:04:22] viendo, de lo que está trabajando o liderando.
[2:04:28] Sí. Y acá un poco los artefactos.
[2:04:33] para cada una de las como es típico los artefactos para cada una de las
[2:04:37] metodologías predictivas ail o híbrido. Ya ese artefacto también se lo dejo
[2:04:44] insumo por si pueden revisarlo alguno. Generalmente lo que más se ocupa es el
[2:04:52] RASI, el registro de skakeholders
[2:04:58] y el el registro de decisiones es lo que yo generalmente he ocupado. Ya.
[2:05:07] Eh, cinco ideas para el cierre. Los equipos deben diseñarse alrededor de
[2:05:14] las del valor y las interdependencias. La autonomía necesita propósito, límites
[2:05:22] y responsabilidades. El conflicto gestionado puede mejorar
[2:05:27] decisiones. Comunicar es informar, conversar o decidir. Y cada canal tiene
[2:05:34] una función distinta y predictivo. Ay e híbrido cambian la
[2:05:40] distribución de la autoridad, no la decisión de liderazo. Ya me pueden
[2:05:45] servir para distintas etapas dependiendo de dónde voy dentro del proyecto.
[2:05:50] Ya este caso, chiquillos, dado la hora y porque quiero darle un
[2:05:56] ¿cuánto se llama? Les dije que le iba a dar un
[2:06:00] spoiler. Este trabajo se lo dejo por si quieren
[2:06:04] revisarlo de manera individual, pero básicamente seguimos con el caso
[2:06:09] integrador, donde están los actores,
[2:06:13] están las tensiones y la idea es que podamos definir cuatro
[2:06:17] decisiones críticas, eh definir proponer las capacidades que
[2:06:22] debe que deben existir dentro del equipo en función de los actores.
[2:06:28] definir cuatro interacciones, ya definir quiénes resuelven conflictos
[2:06:34] de UX versus compliance, versus intereses y criterios. Ya, obviamente si
[2:06:39] está compliance acá seguramente hay ciertas personas que tienen que
[2:06:43] participar en la toma de decisiones, ¿ya?
[2:06:47] y eventualmente utilizar al menos tres artefactos de autoridad que es de los
[2:06:52] que están acá al menos nombrado, que acá obviamente hay muchísimos más de tres.
[2:06:58] Sí. ¿Alguna duda, consulta?
[2:07:07] ¿Les pareció o no les pareció la clase? Muy buena.
[2:07:14] Oiga, ya. y el spoiler, no sé si se dieron cuenta,
[2:07:19] eh, pero si se qué vieron de raro en la presentación.
[2:07:27] Primera consulta antes de dar el spoiler.
[2:07:34] Fíjense que todas las láminas, a propósito, eh le saqué los cuadros
[2:07:41] contexto normal. son todas son imágenes. Ya.
[2:07:49] Por por qué hizo esto porque aparte yo desde manera en una pega que estoy
[2:07:54] haciendo en mi trabajo, también estoy haciendo como agentes de inteligencia
[2:07:57] artificial que la idea es que reconozcan toda la parte presentación textual sin
[2:08:02] los títulos ni nada y genere imágenes disruptivas.
[2:08:06] Ya sigue no funcionando tamban bien porque los colores no me gustan mucho
[2:08:10] porque va con un tema de paleta de colores que no coincide con esto. Ya.
[2:08:15] Eh, ¿y cuál es la la el spoiler que les quiero dar? Es que el próximo semestre
[2:08:22] eh los que continúan en el magister eh vienen los optativos, ¿ya?
[2:08:27] Y dentro del optativo, eh, probablemente, si es que obviamente está
[2:08:33] el quórum, va a haber un obtativo de transformación digital.
[2:08:38] Ya, transformación digital como tal eh es un concepto mucho más más técnico,
[2:08:46] más práctico, donde en el fondo la idea es ver artefactos que ayudan a tomar
[2:08:51] decisiones en proyectos que netamente son de transformación digital, que son
[2:08:56] artefactos totalmente distinto a la gestión de proyecto, donde existen, por
[2:09:00] ejemplo, canvas de propuesta de valor, donde genero mecanismos eh arqueotipos
[2:09:05] de clientes, segmentación de cliente, eh, donde
[2:09:11] diversifico está donde generan los roles, no sé si han escuchado los jefes,
[2:09:18] roles tipo T, tipo pi y tipo peineta, no sé si han escuchado ese término.
[2:09:24] Ya. los roles tipo T, la T tal cual es porque en el fondo es alguien que tiene
[2:09:30] una especialidad que es la la vertical, pero tiene conocimiento en varias otras
[2:09:37] cosas. Entonces eso hace un, o sea, perdón, es
[2:09:43] tiene conocimiento en una cosa y es especialista en una sola cosa. Y el
[2:09:47] peineta, en el fondo tiene varios dientes, entonces sabe de todo un poco.
[2:09:51] Y ahí viene el concepto del devobs, cómo integro en el fondo la la el diseño de
[2:09:57] proyectos con la operación del mismo. Y ese curso probablemente dependiendo
[2:10:03] del quórum eh se va a dictar el primer semestre del 2027 para quienes continúen
[2:10:11] eh en el magister, que entendería que todos continúan
[2:10:17] ya. Eh, ese curso lo vas a dictar tú, Robinson.
[2:10:20] Lo voy a dictar yo. O sea, debería dictarlo yo. Debería dictarlo yo.
[2:10:25] Estamos ahí conversándolo con con Pamela, ya. De hecho, Pamela me pidió
[2:10:31] que le que le le diera este spoiler un poco para para
[2:10:36] obviamente que estuvieran enterados. Yo sé que van a haber otros optativos,
[2:10:40] obviamente yo no sé en qué especialidad cada uno se desempeña en sus respectivos
[2:10:45] trabajos, eh, pero se los comento por si es de su
[2:10:49] interés. Si tienen alguna consulta respecto a qué trata,
[2:10:53] pueden hacerme la próxima clase para darle otro spoiler más detallado.
[2:10:59] Eh, pero básicamente lo que busca es entregar experiencia al cliente de
[2:11:04] manera distinta, transformando conceptos del negocio desde adentro.
[2:11:09] Ya. Así que si se inscriben harto puede que
[2:11:15] esté, si se inscribe uno probablemente no vaya a estar.
[2:11:20] Ya. Eso, muchachos, estamos en la hora. La próxima clase le
[2:11:28] hago entrega. Ya está el trabajo, la etapa dos de Grupal. ya está listo, pero
[2:11:34] no se lo entregamos hoy día, obviamente porque le íbamos a entregar la tarea
[2:11:37] individual y como les dijo la Pamela, seguramente a
[2:11:44] principio de la próxima semana las notas ya van a estar publicadas en los
[2:11:46] trabajos individuales. Estuvieron bastante buenas, para serle sincero,
[2:11:50] estuvieron bastante buenas. Creo que en general estuvieron bastante buenos los
[2:11:53] trabajos. Eh, no, lamentablemente me perdí lo la retroalimentación que le
[2:11:58] entregó la PAME, pero eh a modo personal y si lo repito les
[2:12:04] pido las disculpas, eh fueron buenas las presentaciones. Creo que tienen que
[2:12:09] tener cuidado en el orden cronológico de de cómo presentan y en la
[2:12:15] concentración de la información. Si es de un mismo tema, ojalá que esté
[2:12:20] en una misma lámina y no distribuida a lo largo del proyecto
[2:12:24] y mucha información de repente no da
[2:12:30] mejores resultados. Ya es super bueno con tener anexos, ya
[2:12:36] porque de repente sí salen preguntas y uno dice, "Ah, pero esto lo tengo en mi
[2:12:41] anexo." Ya. Eso se utiliza bastante,
[2:12:47] pero generalmente cuando las presentaciones a directorio son
[2:12:50] limitadas en tiempo, uno tiene que tratar de aprovechar al máximo eso y eso
[2:12:55] un poco lo que lo que tratamos de buscar en esta evaluación individual, que ojalá
[2:13:00] que ustedes en 10 minutos puedan exponer algo que sea de impacto, ¿ya? Y eso
[2:13:06] generalmente no se consigue con muchas láminas.
[2:13:09] Sí, eso, muchachos.
[2:13:14] Vale, profe. Gracias. Le agradezco su tiempo. Espero que
[2:13:18] tengan un buen fin de semana y nos vemos la próxima semana.
[2:13:21] Gracias. Que estén bien.
[2:13:24] Chao. Chao.
[2:13:26] Ciao.
