# Clase 08, 2026-11-21, grabación completa

Transcripción automática proporcionada por Maverick y extraída del HTML sin comprobar el audio. Marcas continuas; se conservan las palabras reconocidas. Un breve comentario personal ajeno a la materia se reemplaza por una marca editorial. La clase desarrolla las sesiones 09, Calidad, métricas y desempeño, y 10, Gestión financiera y beneficios. Los ejercicios de onboarding se distinguen del caso ZEUS retail.

[0:10] Ya, muchachos, vamos a comenzar considerando que tenemos dos eh sesiones
[0:16] que ver hoy día. Eh,
[0:23] bueno, como les comentaba, con la semana pasada con el cierre de estas dos
[0:27] sesiones deberían tener la información necesaria para poder hacer el cierre del
[0:32] trabajo grupal que se entrega que se entrega el 5 de diciembre donde
[0:40] se presentan, ¿verdad? Ya. En esta sesión de calidad métrica y
[0:49] desempeño, la idea de este capítulo básicamente es poder profundizar un poco
[0:54] en la idea que ha estado apareciendo a lo largo de todo el
[0:58] de todo el curso y básicamente es que la generación de los distintos artefactos,
[1:05] mediciones y todo el tema no tiene una finalidad controladora, sino que eh
[1:11] básicamente eh la La idea de los distintos de los
[1:17] distintos artefactos que nos acompañan es poder mejorar la toma de decisiones
[1:22] en pos de la generación de un proyecto de de mayor valor tanto para el negocio
[1:27] como para los usuarios final. ¿Ya? Eh, entonces, un punto importante acá es que
[1:35] nosotros dentro de cuando desarrollamos el tailoring, muchas veces eh
[1:40] mencionamos el hecho de que no sacamos nada con tener un montón de artefactos o
[1:45] indicadores si finalmente ninguno de ellos no
[1:49] permite tomar la decisión porque simplemente estamos llenando una hoja de
[1:52] ruta que no tiene poder. Ya. Dentro de este dentro de esta sesión, la
[2:01] idea básicamente es poder establecer criterios de calidad, aceptación y
[2:07] evidencias proporcionales. Eh, poder analizar los atributos de
[2:12] calidad de software, deuda técnica de efecto y costos de calidad,
[2:18] eh seleccionar métricas de entrega de flujo confiabilidad y producto.
[2:23] interpretar dashboard, tendencias, tolerancias y señales, evitando métricas
[2:27] de vanidad y comparar eh el control de calidad y desempeño en los distintos
[2:33] enfoques. Ya. La pregunta de activación,
[2:45] supongamos que tenemos tres proyectos donde el proyecto A está en fecha, pero
[2:51] tiene un 8% de defectos escapados a producción.
[2:57] El B lleva dos semanas de retraso, eh, pero eh adopción y confiabilidad están
[3:05] sobre el objetivo y se aumenta la velocidad sprint tras
[3:12] sprint, pero también aumenta el retrabajo.
[3:18] La pregunta es, ¿cuál de estos tres casos eventualmente tiene mejor
[3:22] desempeño? ¿Alguien
[3:29] podría jugársela con algo? El B,
[3:35] el perdón, el B
[3:37] B. Ya. ¿Por qué? Porque, o sea, bueno, quizás los
[3:42] proyectos se pueden, salvo que sea una fecha comprometida, por ejemplo, como el
[3:46] Cyber Mand, que tú no la puedes mover, eh muchas veces retrasar un proyecto eh
[3:52] se puede dar en la práctica sin mayores impactos, depende caso a caso,
[3:56] lógicamente, pero si tiene confiabilidad y tiene un retraso acotado, está
[4:03] en la mejor opción que yo por lo menos. Sper s. ¿Alguien piensa distintos
[4:09] francos? ¿Tiene alguna otra idea?
[4:17] Ya. Acá básicamente eh yo también creo que el B con los antecedentes que están
[4:22] puestos sobre la lámina es la mejor opción. Sin embargo, y obviamente esto
[4:28] va a depender de de del contexto, eh, y cuál va a tener mejor desempeño de
[4:34] estos tres, va a depender mucho de de la dimensión en la que se esté evaluando,
[4:38] porque, por ejemplo, eh, si en el proyecto A eh lo que se
[4:43] quiere proteger es la fecha de puesta en producción
[4:47] más que la calidad, efectivamente, a lo mejor eh el esos ese 8% de defecto de
[4:53] escapado producción podrían estar controlados con con planes de
[4:57] mitigación, que creo que lo conversamos la semana pasada. Eh, podría tener
[5:02] controles compensatorio que a lo mejor van a cubrir ese 8% de
[5:07] defecto en función de cumplir la fecha. Ya.
[5:11] Ahora, eh en el caso de ver si lo que nuestra dimensión lo que es no es
[5:16] proteger tiempo, sino que proteger calidad, claramente eh es la opción eh
[5:24] que merece en el fondo más fichas porque de alguna manera si que estamos
[5:29] sacrificando plazos, sí estamos generando eh mejor outcome o beneficio
[5:35] final, ¿verdad? Y en el caso del C, eh, claro, uno
[5:41] podría decir, "Sí, efectivamente estoy generando más sprint, pero cada sprint
[5:46] también eh significa que estoy generando más trabajo del del que estaba
[5:50] inicialmente programado." Entonces, eso finalmente eh es un aumento de deuda
[5:58] y que va en contradicción con cualquier otro proyecto futuro, ¿ya?
[6:07] Bueno, dentro de la de la calidad del software, eh tenemos que ser capaces de
[6:11] identificar tres cosas distintas. uno que es la calidad propiamente tal, que
[6:16] es el es el grado eh en el que el resultado satisface los
[6:21] requerimientos y necesidades que establece el cliente.
[6:25] Ya el grado, por su lado, es el nivel o categoría de las prestaciones ofrecidas
[6:31] por la herramienta El software. Ya. Eh, a modo de ejemplo, acá abajo dice
[6:38] definimos el grado de servicio, ejemplo, el 99,5% de disponibilidad.
[6:43] Pero otro ejemplo podría ser que no sé, tenemos una versión, hablábamos siempre
[6:47] del CRM, tenemos un CRM que es capaz tiene más puntos de unicanalidad que que
[6:54] una alternativa desarrollada interna. Entonces también
[6:59] eh ahí van a estar los niveles básicos estándar o premium. Va va a depender un
[7:04] poco de de cuántas funcionalidades tiene disponible cada versión también. Eso
[7:08] también es un es un grado ya. Y el desempeño, por último, es el
[7:13] comportamiento observado del proyecto, producto, sistema, frente a ciertos
[7:17] objetivos, donde básicamente entra la medición eh postpas producción, ¿ya?
[7:24] Entonces, básicamente, en resumen, eh uno podría tener un producto que tiene
[7:30] menos funcionalidades, que eso sería de acuerdo al ejemplo que
[7:35] vimos, es tener menor grado, pero aún así, en base a esas pocas
[7:40] funcionalidades que sí tiene disponible, tener una alta calidad, ¿ya? Pero
[7:45] eventualmente podría tener un mal desempeño. Entonces, son mediciones en
[7:50] distintos instantes de tiempo eh que en el fondo eh responden a calidad, grado o
[7:57] desempeño. Ya. Eh, chicos,
[8:02] ahí el tema eh bueno que lo puso frente a los objetivos porque uno tiene que
[8:07] pensar siempre en cómo lo que estoy implementando soluciona la problemática
[8:11] de negocio. un desarrollo muy simple. Yo me acuerdo
[8:15] que hicimos una desarrollo ser simple para cuando está en Falavera eh para
[8:21] detener, o sea, para poder evitar hacer notas de crédito y el desarrollo era
[8:25] bien simple, no tenía mucha sofisticación, pero era muy útil para el
[8:29] punto de vista del negocio. Entonces, lo mismo pasa con los aplicativos que
[8:32] quizás tienen exceso funcionalidades que uno usa y no necesariamente un un a lo
[8:38] que no necesariamente un producto software que tenga más potencialidad es
[8:42] mejor. justamente. Y ahí y ahí volvemos un poco
[8:46] a lo que decíamos hace hartas clases atrás, ya no recuerdo en cuál, pero que
[8:49] básicamente la importancia de entender el problema más que nos den una
[8:54] solución, porque efectivamente uno de repente se
[8:58] se compra una bazuca para matar una mosca, entonces termina siendo demasiado
[9:05] grande el software y terminamos también desperdiciando
[9:09] inversión, pues porque obviamente esos software muy grandes, si si por ejemplo
[9:14] no son desarrollados eh y son adquiridos afuera. Seguramente
[9:18] eh es un costo en licencia que se va a a malgastar durante muchísimos años y y si
[9:27] es desarrollo interno, obviamente hay hh sobreutilizado.
[9:34] Y otra cosa, Franco, que yo agregaría es el hecho de que efectivamente uno tiene
[9:39] que cumplir con los objetivos de un área específica
[9:43] sin perder de de lado el hecho de que hay
[9:48] eh definiciones de calidad que están
[9:53] establecidas dentro de la empresa que pasarían a ser como requerimientos no
[9:58] funcionales que deberían estar consideradas como base en todo
[10:01] desarrollo. Voy a dar algo s simple a modo de ejemplo, podría ser el hecho de
[10:05] que uno tiene en la aplicacies hace un login y si la
[10:12] empresa tiene establecida una política de seguridad donde dice que el login
[10:15] tiene que ser, no sé, eh caracteres alfanuméricos con caracteres especiales,
[10:22] mezclando mayúscula y minúscula y tiene que ser de al menos 12 caracteres.
[10:27] Seguramente no va a estar en la especificación de usuario, pero si va a
[10:29] estar dentro de una política corporativa que debería estar considerada
[10:34] y y por eso decía requerimiento no funcional, porque en el fondo digo no
[10:37] funcional porque no viene pedida directamente por el área de negocio,
[10:40] sino que se subentiende a partir de una política establecida por la empresa.
[10:45] Entonces, implícito en el requerimiento. Claro. Entonces, eso como lo
[10:50] conversábamos la semana pasada, si no me equivoco, a propósito de la definición
[10:55] de ciertos estándares, eh
[10:59] la semana pasada estamos hablando de NIS, de de del tema de ciberseguridad y
[11:04] todo y todas esas cosas. Entonces, eh muchas veces pasa que existiendo
[11:09] políticas eh las políticas pasan a hacer un un
[11:16] compliance que es para hacer el el check no más dentro de una evaluación
[11:21] de auditoría externa, pero finalmente no existe dentro de la corporación una
[11:26] preocupación por estar constantemente capacitando
[11:30] a a los colaboradores en esas políticas y que no se pierdan en el tiempo.
[11:35] Ya, profesor, una pregunta,
[11:40] dígame. En su empresa particular, para saber un
[11:43] caso real, eh la tecnología está definida dentro de las políticas, ¿me
[11:48] explico? Nosotros desarrollamos siempre en Angular con un baquen enango o y eso
[11:53] es parte de las políticas o se ve caso a caso para cada desarrollo
[11:58] está definido dentro de las políticas, las tecnologías a utilizar, pero dentro
[12:02] de las mismas políticas te establece la posibilidad de de hacer investigación en
[12:08] nuevas tecnologías previa autorización de ciertas áreas,
[12:14] como por ejemplo como por ejemplo el oficial de seguridad. el oficial de
[12:17] seguridad dentro de nuestra empresa está él y tiene un equipo de que que es de
[12:22] sistemas de de seguridad de la información, pero asociada a al ámbito
[12:27] como más regulatorio y ellos en parte tienen que eh si
[12:31] nosotros, por ejemplo, desarrollamos en una tecnología nueva, eh tenemos que
[12:37] pasar por ellos para que ellos hagan las inspecciones respectivas que no afecten
[12:42] los los objetivos del negocio, cachá. pero queda ahí también establecido.
[12:48] Entonces, no sé, por ejemplo, el tema de Python eh es algo que hoy día
[12:55] textualmente no está autorizado, cachá, dentro de la de la política, pero
[13:01] sí eh hay pilotos que están avanzando en ambientes controlados para saber si
[13:08] puede ser una herramienta utilízar a futuro. Ya,
[13:11] pero ¿por qué? por preocupación de seguridad, por
[13:14] por preocupación de seguridad, básicamente, porque finalmente, Franco,
[13:18] pasa que eh bueno, y como deben saber la mayoría de ustedes, o sea, Python eh es
[13:24] una herramienta superpotente, pero también va mucho de la mano de
[13:29] quién desarrolla detrás de ese Python. Entonces, eh hoy día me atrevería a
[13:34] decir que en en incluso en lo en carreras que no son relacionadas con TI,
[13:40] ya Python lo utilizan como una macro de Excel, cachá. O sea, yo he visto mucha
[13:44] gente que ha dejado de ocupar las macros de Excel por automatizar en Python, pero
[13:50] esas personas no tienen un criterio formado respecto a a la a la utilización
[13:55] correcta y adecuada y ética de la información y de los impactos que podían
[13:59] ocasionar. Entonces, a modo de ejemplo, tú podrías generar perfectamente una
[14:04] denegación de servicios con Python sin que la persona que lo desarrolló haya
[14:08] sido su intención, ¿me cacháis? Pero en el fondo si no sé,
[14:14] eh, yo digo a no es por menospreciar a ninguna carrera por si acaso, pero si
[14:20] yo, por ejemplo, dijese, ya sabéis que marketing, marketing va a tener la
[14:23] posibilidad de desarrollar en Python, pero marketing por detrás no tiene
[14:27] ninguna política de control. para testear ese ese
[14:34] Python, para ver los parámetros de calidad, para para ver los niveles de
[14:37] seguridad, para saber con qué se está integrando, qué información está
[14:41] saliendo. Entonces, ellos lo hacen no más porque para ellos es, como te digo,
[14:46] generar un Excel adicional. Pero profesor, que yo yo yo no soy yo soy
[14:51] industrial, no soy informático, algo programado, pero
[14:53] pero me está diciendo que hay otras tecnologías que están son más seguras
[14:56] que Python o ustedes no tienen el conocimiento maduro como para poder o
[15:02] las políticas maduras como para poder desarrollar en Python segundo
[15:06] no. eh más que en el fondo que hayan cosas, porque yo creo que todo tiene su
[15:11] nivel de riesgo. Pasa que si no está dentro de un marco controlado de trabajo
[15:15] es redifícil eh definir los riesgos. Por ejemplo, ¿no?
[15:23] Desarrollamos generalmente Reax, eh PHP e
[15:29] y ahí las áreas de desarrollo tienen un ambiente de desarrollo, tienen un
[15:34] ambiente de calidad, ¿verdad? y tienen el ambiente productivo, ¿cierto?
[15:39] Sin embargo, ah, y además hay filtros, hay filtros de
[15:45] eh hay segmentación de red. Entonces, el área, por ejemplo, de desarrollo está
[15:50] dentro de un segmento de red distinto al segmento de red donde está, por ejemplo,
[15:54] el área comercial, ¿ya? Por lo tanto, eh el área de desarrollo si de alguna
[15:59] manera se equivoca, se va a equivocar dentro de ese segmento de red sin
[16:04] afectar la red corporativa. ¿Me explico? Sí.
[16:08] Ya. Entonces, ¿qué pasa? que cuando tú entregáis una herramienta a un área que
[16:13] no está con todas esas condiciones de seguridad, sin querer podría generar una
[16:19] denegación de servicio. Por ejemplo, por ahí yo vi una alguien
[16:24] que estaba haciendo, no no es un caso de mi empresa, pero alguien hizo un Python
[16:30] que lo que generaba era automatizar cierta generación de solicitudes en una
[16:34] plataforma X, ¿ya?
[16:38] y eh cómo se generaban esas solicitudes a través de Python. Entonces, la persona
[16:43] en vez de tener que ingresar al aplicativo e ingresar un montón de
[16:46] datos, él lo que hacía era exhortar porque ingresaba un organismo externo y
[16:53] de ahí tenía que sacar cierta información. Entonces, él lo
[16:56] transformaba, lo transformaba a CSB y lo montaba al Python y el Python se
[17:02] encargaba de generar todas las solicitudes en este aplicativo X que
[17:05] está ahí. El tema es que ese aplicativo X eh como
[17:10] estaba pensado para que fuera utilizado por funcionarios,
[17:15] también tenía una capacidad de entrada de, no sé, pues 1000 peticiones por
[17:20] hora. Sin embargo, cuando hicieron ese SSB, si
[17:25] bien salían 30 transacciones, nunca lo probaron con 30,000 transacciones,
[17:31] cachá. Entonces, si ejecutan un Python donde le
[17:35] están pidiendo al servidor cargar 30,000 transacciones en un lapso de 30 segundos
[17:40] cuando el desarrollo original estaba pensado para que lo hicieran persona con
[17:45] un rango de 1000 transacciones, probablemente te puedes generar unación
[17:49] de servicio que dependiendo dónde esté ese aplicativo te podría afectar al
[17:53] negocio completo. Pero eso no es problema de de Python, eso es el
[17:57] problema que él que desarrolló un código que generaba muchas peticiones y no lo
[18:02] es un problema de Python eso, ¿no? Justamente no es un problema de
[18:06] Python, pero por eso detrás tienen que haber políticas que en el fondo
[18:09] establezcan bajo qué condiciones voy a permitir o no permitir utilizar la
[18:13] herramienta. Sí,
[18:15] cachá. Porque detrás de eso, eh, ¿quién genera las políticas de seguridad?
[18:19] Finalmente su su labor es que la empresa no pierda la continuidad operativa del
[18:26] negocio, cachá. Entonces, por eso en el fondo pastelero tus pastelas, porque en
[18:30] el fondo yo podría decir, "Oye, eh, no sé, sabéis que área de inversiones,
[18:34] ahora ustedes no van a ser los únicos que van a invertir, sino que también van
[18:37] a invertir los de ti y los de TI van a invertir, decir, "Ah, pero es que yo no
[18:42] es problema mío que la bolsa haya bajado." Pero hay mecanismos de control
[18:46] para saber en qué cosa invertir, bajo qué escenarios, cachá. Y y obviamente
[18:51] antes de entregarle el poder a alguien, tengo que en el fondo generar las
[18:56] medidas de mitigación para que no se me escape de las manos, que es lo mismo con
[19:00] el acceso a las bases de datos. O sea, el acceso a la base de datos también
[19:04] debería ser restringido, cachá. Tú podéis generar Power BI con cierta
[19:09] información, podéis generar reportería con cierta información para áreas que no
[19:13] son especialistas, eh, pero de plano decir, "¿Sabéis que yo
[19:17] voy a voy a habilitarle un navegador para que él mismo pueda hacer un un
[19:22] select asterisco, estoy habilitando el riesgo de que en
[19:26] vez de hacer un select me haga un delete eh asteriscop?"
[19:29] Bueno, pero ahí hay que habilitar una base de datos analítica, pues no una
[19:32] base de datos completa. Créeme que he visto de todo.
[19:36] O sea, nosotros, por ejemplo, eh tenemos, yo entro en la ingeniería de
[19:40] datos para llevar los datos a BQU o yo tengo un servidor personal y ahí estaba
[19:44] probando, bueno, se me fue el nombre una base de datos columnar, pero hacer
[19:48] inteligencia de negocio sobre la base de producción. Creo que
[19:51] claro, pero por ejemplo, si tú estás haciendo eso y tení información, lo tení
[19:55] en un servidor eh aparte en tu computador,
[19:59] en la no. En la empresa tenemos BQUing, que es la herramienta de Google, una
[20:04] base de datos analítica que uno tiene 15 millones de filas y colocas una consulta
[20:11] muela. Lo mismo he estado probando en mi casa solamente para explorar tecnología
[20:16] una base de que se llama Click House también con 30 millones de dato. Mi
[20:20] punto es que si uno quiere hacer analítica no puede hacerla sobre la base
[20:23] de producción sino que sobre estas bases, no sé cómo se llaman, analíticas.
[20:27] Eh, sí, sí, efectivamente. Es que así
[20:29] debería ser, Franco, pero créeme que hay hay veces que eh yo me ha tocado ver
[20:34] casos donde sí tienen acceso solo como de lectura a base de datos productivas,
[20:39] ¿cachá? o a veces efectivamente están trabajando con con herramientas de BI
[20:46] dentro de computadores corporativos, pero esos computadores corporativos no
[20:50] tienen agentes de DLP, por ejemplo, para eh
[20:55] sacar la información fuer fuera de la corporación, ¿cachá? Entonces, si por
[20:58] ejemplo tú me decís, "No, yo sabéis que puedo efectivamente de esa base de datos
[21:02] de Google eh puedo sacar un modelo local en mi equipo y eso lo puedo mandar por
[21:07] correo electrónico, me lo podéis mandar a mí, yo te diría que entonces las
[21:11] políticas no están funcionando de manera correcta,
[21:14] ¿cachá?" Porque hay un hay un riesgo de fuga de información importante
[21:18] que no está siendo controlado. Entonces, eh no sé, pues a modo de ejemplo, yo en
[21:23] mi equipo corporativo, yo no puedo acceder a otra cuenta Gmail.
[21:28] que no sea la Gsite corporativa, ¿cachá? Y si yo quiero eh conectarme a
[21:34] un drive que no sea de @mutualdeseguros, tampoco voy a poder.
[21:40] Entonces, porque todas esas esas eh condiciones eh están establecidas
[21:44] previamente en un principio, efectivamente cuando recién empezamos
[21:48] con esto. Claro, tú decí, "Ya sabéis que voy a
[21:51] habilitar el dominio gmail.com porque obviamente mi empresa trabaja con con
[21:57] Jesuite." Pero claro, si tú abrías ahí una ventana
[22:01] con Gsite y después abrí ahí el Edge y habría ahí otra con tu Git personal,
[22:05] podíais hacerlo. Por lo tanto, existía el riesgo de fuga de información a
[22:09] través de tu cuenta personal que no iba a estar controlada por la corporativa,
[22:13] ¿cachá? Entonces ahí es donde empiezan las medidas de mitigación. Entonces,
[22:17] ¿cuál es el riesgo de las personas que trabajan con datos?
[22:20] las personas que trabajan con datos y a propósito de lo que hemos hablado de la
[22:23] ley de protección de datos, si hoy día Franco no tiene un DLP o un agente en su
[22:29] equipo que permita determinar la fuga de información, probablemente hay un
[22:34] incumplimiento, cachá. Y si y si llega a ver una fuga, los que primero van a ir a
[22:39] buscar es a los que tienen acceso a datos masivos,
[22:42] ¿me cachá? CL porque podría porque podríais tener un DLP en tu correo
[22:46] electrónico, pero no un agente dentro de tu computador, cachá. Y si por ejemplo
[22:51] tu computador no tiene los puertos USB bloqueados, también hay otro riesgo de
[22:55] fuego de información y eso debería estar definido en la política.
[22:59] Claro, cachá.
[23:01] Gracias. De nada,
[23:06] profe. Una consulta. En este caso es la definición de del uso
[23:10] de nuevas tecnologías eh a modo ejemplo donde usted trabaja, eh hacen partícipe
[23:16] al al CISO para el CISO cualquier cosa cualquier cosa
[23:22] nueva sí o sí tiene que estar el CISO. Mi pregunta va, aparte de hacerlo
[23:27] partícipe, es un conjunto en donde él está incluido dentro de esta actividad
[23:31] de de investigación o de de avanzada, por decir alguna manera.
[23:34] O sea, la investigación finalmente generalmente la hace el equipo que la
[23:38] propone, pero el SISO va pidiendo cierta cierta información para que él pueda
[23:42] evaluar con su equipo lo que le compete a él,
[23:45] cachá. Porque generalmente el SISO en nuestro caso que si tiene informático,
[23:50] él no es informático en el fondo de de yo digo de de arremengarse las manos y
[23:56] colocarse a paliarme, cachá. Es más, no se sucia las manos, es más de
[24:01] es más claro, es como más de control. más de control, está más, él conoce
[24:06] mucho sobre la ISO, sobre todas las normativas eh
[24:12] eh sobre las regulaciones chilenas. Es más un ISO más eh legal, diría yo.
[24:17] Ya hay términos legales sabe mucho. Entonces,
[24:21] él entrega esa parte de conocimiento, ¿cachá? Pero generalmente cuando hay
[24:26] algo que no le cuadra al equipo que está investigando, le dice, "Oye, necesito
[24:31] esta otra información." ¿Cachá? Y generalmente también pasa por cuando el
[24:35] SISO en el fondo no tiene la capacidad de resolver por el solo, pasa por el
[24:39] comité de seguridad. El comité de seguridad
[24:42] está conformado por el CISO, pero además hay gente del área de riego, gente del
[24:46] área contraloría, gente del área de ciberseguridad. Es un comité más grande,
[24:50] son como de 10 personas, está el área de cumplimiento, cachá. Y ahí se empiezan a
[24:55] evaluar justamente en función de decir, "Oye,
[24:59] ¿y el USB está lo tiene abierto?" Sí. Ah, entonces cambiémoslo, me cachá.
[25:06] Es que es que el US, o sea, por eso te digo la fuga de información, por
[25:10] ejemplo, si alguien trabaja en en rentas vitalicias,
[25:16] no sé, o en servicios de salud, si tú tenías el puerto USB habilitado,
[25:23] es un riesgo s, o sea, es algo super básico para extraer información
[25:28] delicada. Sí, de hecho, con respecto a lo que
[25:33] hacía alusión de los permisos de de acceso a la a las bases de datos, eh en
[25:38] un lugar donde estuve trabajando eh se generaba una solicitud en donde se se
[25:43] perfilaba la persona y se se entregaban medente un documento los accesos que
[25:48] debía tener y las acciones que podía realizar. Entonces ahí se de cierta
[25:51] manera se discriminaba el el que por ejemplo el ejemplo que usted
[25:55] da que un delete from o un drop the base tiene alguna complicación
[26:01] en frente a eso. Ahora entiendo que frente a eso igual hay riesgos que
[26:04] pueden pueden surgir porque siempre se escapan ciertos elementos de
[26:08] configuración, pero sí, o sea, uno puede colocar hay un
[26:12] montón de herramientas que te permiten en el fondo controlar eh la las eh
[26:17] modificaciones en ambiente productivo, cachá. Si, si finalmente, como te digo,
[26:21] más que el problema de acceder es que en el fondo uno dentro de la calidad
[26:27] eh lo veíamos en una clase, eh nosotros de la los sistemas deberían trabajar en
[26:32] función del del privilegio mínimo, o sea, en el fondo, ¿por qué? Porque la
[26:37] información es delicada, tienen dueño, ¿cachá? Eh, generalmente ti termina
[26:42] siendo el custodio, pero no el dueño de la información.
[26:46] Entonces, eh la importancia de establecer el privilegio mínimo es en
[26:50] función de que en el fondo yo tenga que acceder a lo realmente necesario para
[26:54] poder completar mi información. Si se acuerdan, en la sesión pasada veíamos
[27:00] que uno debería incluso en los formularios de de solicitud de datos, yo
[27:06] le colocaba el ejemplo del colegio, si van a generar
[27:10] eh clase extraprogramática en función de las
[27:14] lucas que gana el papá, eso obviamente eh entra en un en un,
[27:21] ¿cómo se llama? entra en la categoría de que en el fondo
[27:26] empiezo a a marginar a cierta gente por la cantidad
[27:30] de lucra y no debería ser la situación. Entonces, cumple la finalidad del
[27:34] servicio que estoy entregando, cumple la finalidad del objetivo que yo tengo como
[27:39] área. Entonces, en función de eso, el tener acceso a una base de dato
[27:42] productiva, independiente que bloqueaste la posibilidad de hacer delete, de hacer
[27:46] update, de hacer lo que sea, es que esa persona sí puede hacer select y se puede
[27:51] llegar a tener información, por ejemplo, y este caso de verdad que pasa harto,
[27:57] podría tener una persona que está dentro de la empresa que coquetea con el jefe,
[28:02] ya tenido relaciones y sabéis qué, quiero saber quién es quién es su señora
[28:07] y cuál es el teléfono de la señora ¿Y cuál es la de? No sé, me cacháis.
[28:13] Estamos en sitión conflictiva. Entonces, por eso te digo, cachá.
[28:17] Entonces, como por ahí me dice mi jefe, siempre tiene que ser uno colocarse en
[28:22] el peor de los escenarios y ser mal pensado.
[28:26] Siempre tiene que ser mal pensado ante esas situaciones, porque podría existir
[28:30] ética. Sí, claramente uno espera que la mayoría tenga ética, pero sabemos que no
[28:36] todo funciona así. Entonces siempre eh la empresa tiene que resguardarse en
[28:41] función de eso. Sí, porque además si si llegase pasar eso la culpa no es de la
[28:47] persona, sino que finalmente a la empresa le va a llegar el hecho de que
[28:50] tiene está disponibilizando información que no debería tener la X persona.
[28:56] Entonces, por eso también cuando uno hace la matriz de roles y perfiles
[28:59] corporativas debería tener el acceso de mínimo privilegio,
[29:03] que eso generalmente también lo arma entre el área de riesgo y seguridad de
[29:09] la información. Gracias.
[29:14] Ya. Eh, bueno, dentro de del de la calidad, eh,
[29:21] nosotros tenemos tres conceptos que que tenemos que tener claro, que primero el
[29:26] planificar, que básicamente es definir qué significa calidad y cómo la vamos a
[29:32] verificar dentro de cada proyecto. Eh, y eso obviamente van en las etapas
[29:37] tempranas del proyecto. Cuando uno hace la presentación, generalmente en el
[29:41] project charter uno define la calidad cómo la va la va a medir y la va a
[29:46] verificar. Eh, tenemos que asegurar, evaluar si
[29:50] nuestros procesos y prácticas tienen la capacidad de producir esa calidad y eso
[29:54] obviamente va durante la marcha y el desarrollo de proyectos generalmente
[29:57] asociado a los equipos de Cuba, ¿verdad? eh y controlar que tiene que
[30:03] ver con observar el resultado real y detectar deviaciones o defecto. Y acá un
[30:09] punto importante es que este controlar tiene que ver justamente con lo con la
[30:14] el posterior a la apuesta en producción, o sea, eh generalmente hay procesos que
[30:20] cuando uno trabaja en proyectos que son procesos eh
[30:25] mensuales, no sé, hay generación de de cobranza,
[30:29] esos proyectos generalmente son procesos que se ejecutan una vez al mes. Por lo
[30:33] tanto, cuando uno hace una marcha blanca sobre un proyecto que es de ejecución
[30:38] mensual, obviamente la marcha blanca debería considerar, no sé, 4 o 5 meses,
[30:43] porque en el fondo va a evaluar cuatro o cinco controles, ¿verdad? Que es
[30:48] superdinto a a una aplicación que se ejecuta de manera diaria, cachá, donde a
[30:52] lo mejor mi marcha blanca van a ser dos semanas.
[30:55] Ya, no obstante terminaba la marcha blanca, si los líderes de procesos de
[31:02] negocio o del sistema que se está desarrollando debería igual llevar un
[31:06] control, porque de repente también hay muchas cosas que
[31:11] de resultado o desviaciones que se producen
[31:15] por la por la cantidad de transacciones en el
[31:19] tiempo. O sea, no sé, a modo ejemplo, si yo tengo un sistema de de comisiones eh
[31:27] por venta y y no sé, pues en el primer mes genero comisiones a 100 personas, en
[31:33] el segundo mes a 100 más, por lo tanto ya estoy en 200, pero ya al año estoy
[31:38] generando comisiones a 100 personas distintas,
[31:42] podría haber una una un degradado en los tiempos que se demora ese proceso y que
[31:47] tiene que ver por una situación natural del incremento de datos con los que está
[31:52] trabajando. Entonces, obviamente eso también se debería ir midiendo en el
[31:57] tiempo en función de no generar deuda técnica en el futuro. O sea, no sé si a
[32:01] alguien le ha pasado, pero a nosotros si nos ha pasado que de repente procesos
[32:05] que durante los primeros meses se demoraban 10 minutos, 15 minutos,
[32:10] después de algunos años ya estaban en la hora y media y esa hora y media eh
[32:16] finalmente termina afectando a una malla de procesos que tienen que ejecutarse al
[32:21] cierre de mes. ¿Sí? Entonces, por eso es la importancia de la medición, porque
[32:25] ahí obviamente uno podría ir generando ciertas mejoras.
[32:30] Ya. Eh, el costo de la calidad tiene cuatro
[32:34] componentes. Eh, tenemos la prevención, que es básicamente el diseño,
[32:39] capacitación, automatización y la utilización de estándares,
[32:44] eh la evaluación que tiene que ver con la con las pruebas, la revisión y la
[32:48] auditoría, eh la falla interna que tiene que ver
[32:54] con el retrabajo antes de que llegue al cliente y la falla externa. que tiene
[32:59] que ver con incidentes, pérdida de confianza, soporte y compensaciones. Ya.
[33:04] Eh, acá la parte de pérdida de confianza e sobre todo para estos ejemplos de de
[33:11] proyectos que tienen que ver con con plata. Eh, y con plata me refiero a
[33:17] procesos de cobranza, como les decía, eh, procesos de recaudación.
[33:23] Eh, por ahí, no sé si a ustedes les pasó,
[33:28] les tocó trabajar con alguna pasarela de pago, no, no voy a dar el
[33:33] nombre de la pasarela, pero hay algunas pasarelas de pago que
[33:38] que es bastante tiene bastante eh
[33:45] no sé decir la palabra correcta, pero tiene alto poder en la cantidad de
[33:50] transacciones que maneja. tiene una falla super importante que es
[33:54] que cuando eh se recibe una persona hace un pago,
[34:00] se aprieta al final cuando ya sale el voucher y el comprobante eh dice hay una
[34:05] opción que dice volver al comercio. Si al hacer clic en ese botón aprieta dos
[34:09] veces, esa pasarela manda dos confirmaciones de pago al a la empresa
[34:14] que está utilizando esa pasarela. ¿Cachá? Entonces, finalmente, esas dos
[34:20] confirmaciones eh si no están controlados por el lado de de la
[34:25] empresa, genera dos contabilizaciones y duplica
[34:29] el pago. Y si eso no se da cuenta uno a tiempo, finalmente podría generar que
[34:34] después la persona vaya a realizar un retiro de esas lucas y le le terminéis
[34:38] pagando más de lo que esa persona tenía. ¿Me explico?
[34:43] Entonces, finalmente, todas esas cosas uno debería ser capaz de controlar.
[34:48] Eh, a nosotros nos nos pasó ese caso, lo revisamos con la empresa esta y era
[34:56] conocido por ellos, pero pero en el fondo tampoco dentro de ningún manual de
[34:59] ellos decía que el cliente tenía que preocuparse de no recibir dos respuestas
[35:04] positivas, ¿cachá? Y eran dos respuestas con con
[35:09] distinto código, entonces finalmente uno sí podía asumir de que eran dos
[35:13] respuestas distintas. ¿Ya?
[35:17] Entonces, bueno, eso fue hace muchos años atrás y ahí también las pasarelas
[35:20] de pago empezaron a a hacer ciertas customizaciones y a disponibilizar
[35:25] ciertas API para también ir hacer ir haciendo comparativas periódicas de las
[35:31] transacciones que ya siendo aprobadas, ¿cachá? Entonces, incluso hay algunas
[35:35] que ya dejaron de que fuese el botón volver al comercio el que gatillara el
[35:39] evento, sino que finalmente hay un disponibilizan API a las que uno le está
[35:44] pegando cada un minuto para saber las transacciones aprobadas.
[35:50] Eh, bueno, dentro de todo, dentro de todo el
[35:56] marco de lo que es la calidad de software, principalmente está la ISO
[36:01] 2510. que finalmente es un estándar de de
[36:06] calidad que se enfoca en lo que es la la
[36:11] funcionalidad, rendimiento, compatibilidad, usabilidad,
[36:17] eh confiabilidad, seguridad y otros. Y dentro de esos otros hay cosas
[36:23] importantes como la portabilidad, la mantenibilidad,
[36:28] ya eh la flexibilidad, adaptación y evolución. Eh,
[36:35] y esoene y esta parte de flexibilidad a adaptación y y evolución tiene que ver
[36:40] con, creo que una de las de los puntos que si bien lo dice la ISO 2510,
[36:49] probablemente es uno de los mayores dolores de cabeza de de las empresas del
[36:53] rubro financiero eh respecto a a la deuda técnica de estos sistemas eh Cobol
[37:02] que que quedaron ahí, quedaron mucho tiempo ahí porque
[37:07] era confiable, rendían bien, funcionaban bien, eh los tiempos eran buenos, pero
[37:15] finalmente pasó de que hay hubo un riesgo que tiene que ver con con también
[37:20] con con las personas y que en el fondo los
[37:23] profesionales que empezaron a desaparecer, los profesionales de Google
[37:28] y obviamente cada vez hacía más caro el poder mantenerlo, el poder adecuarlo y
[37:34] poder llevarlo a una nueva tecnología. ¿Ya? Entonces, esto también es una parte
[37:40] e la flexibilidad es una parte que también debería, a mi juicio, abordarse.
[37:48] dentro de los requisitos no funcionales, obviamente está y acá es super
[37:53] importante esto dentro de no funcionales, como conversábamos
[37:58] hace un ratito, e generalmente estas cosas deberían estar
[38:03] definidas en alguna parte de la política de las políticas corporativas que tienen
[38:08] que ver con el rendimiento, eh disponibilidad, seguridad y
[38:13] mantenibilidad. Generalmente en el tema de disponibilidad
[38:17] eh hay dos cosas, a mi juicio, super importantes. Eh dentro de un de un PCN,
[38:24] un plan de continuidad de negocio, generalmente se definen la los procesos
[38:29] de negocios que son críticos y por ende también se definen los
[38:33] tiempos de recuperación que deberían tener, ¿verdad? Entonces hay algunos que
[38:38] dicen que yo tengo que estar disponible dentro de las próximas 4 o 8 horas.
[38:43] otras puedo estar disponible de tr a 5 días, etcétera, etcétera, etcétera.
[38:48] Y y en función de eso, uno también debería generar soluciones de software
[38:52] que probablemente no la va a decir el área de negocio, pero existiendo un plan
[38:55] de continuidad de negocio, uno debería entender de que si estoy haciendo un
[38:59] sistema que me afecta a la fuerza de venta y mi
[39:04] negocio se mueve en función de la fuerza de venta, seguramente mi aplicativo
[39:08] debería estar en un en un en una arquitectura activo activo con un
[39:13] balanceador de carga, ¿verdad? eh que me permita distribuir a ambos lados por si
[39:18] es que alguno llega a fallar, porque es la única manera que tengo de de en el
[39:22] fondo cumplir el tema de disponibilidad, porque mi mi
[39:29] capacidad de hacer un roll swap es de 10 horas y como la política dice que tengo
[39:34] que estar disponible en al menos 4 horas, me obliga a tener un activo
[39:37] activo. ¿Me explico? ¿Sí o no?
[39:43] Asumo que sí. Sí. Sí. Entonces,
[39:47] acá es donde finalmente entran todos estos requerimientos no funcionales, que
[39:51] son los que están declarado, insisto, generalmente dentro de
[39:55] documentos corporativos que se actualizan anualmente, que por lo
[40:00] general también están aprobados por el Consejo Directivo,
[40:04] tienen vital importancia dentro de los conocimientos de los equipos, ¿ya? Y ahí
[40:08] es donde en el fondo de, por ejemplo, dentro de mi labor constantemente estoy
[40:14] eh hinchando a mi equipo va a decir, "Oye, pero viste esta actualización,
[40:19] viste esta política, viste cómo le pega allá, viste cómo le pega atrás, cachá,
[40:24] deberíamos tener un activo activo, ¿no? Este, en realidad debería seguir siendo
[40:28] una monolítica porque la verdad tiene cero impacto. Entonces, ¿para qué vamos
[40:31] a a sobrecargar la réplica?" Porque obviamente el tener el tener
[40:38] arquitecturas distintos también te va te va a pegar en las réplicas. En las
[40:43] réplicas me refiero a cuando una aplicación está transfiriendo datos
[40:47] hacia el ambiente de contingencia para que si eventualmente falla levantarlo en
[40:51] contingencia. Entonces, eh todas esas cosas uno
[40:55] debería tenerlas definidas porque obviamente
[40:59] lo los enlaces de internet que uno tiene las corporaciones, la MPLS,
[41:04] eh independiente de que uno tenga una MPLS super grande para Casa Madrid, no
[41:09] necesariamente va a ser infinita. Entonces tiene que uno estar
[41:13] constantemente trabajando en tod en todas esas condiciones,
[41:19] ¿ya? Eh, los criterios de adaptación y definition
[41:24] of es cosas que ya nosotros habíamos visto cuando vimos el capítulo de de
[41:29] alcance. Eh, pero la idea de de volver a a tocarlo acá es porque un poco lo
[41:35] estamos acercando a lo que es justamente la las condiciones de control de
[41:40] calidad, ¿ya? Eh, y los criterios de aceptación eh
[41:46] son las condiciones básicamente eh observables que debe cumplir un software
[41:51] o una funcionalidad específica que estamos desarrollando. Y los definition
[41:55] of es qué estándar eh debe cumplir todo el trabajo que estamos realizando y que
[42:03] vamos a dar por terminado. Entonces, lo mismo dentro de ese definition of, uno
[42:08] debería justamente tomar los requerimientos no funcionales,
[42:12] alimentarlo con la con las políticas eh corporativas eh y obviamente eh
[42:19] documentarla. Ya. Ahora, ¿por qué por qué es
[42:24] importante todo esto? Porque obviamente eh si una historia eh dentro de la
[42:29] gestión del proyecto nosotros marcamos una historia como cumplida,
[42:33] pero sin embargo todavía necesitamos hacer evaluaciones postpuesta
[42:37] producción, eh generalmente va a ser eh tiempo que nosotros vamos a estar
[42:41] escondiendo y donde es muy altamente probable no lo vamos a hacer de buena
[42:46] manera. Ya. Eh eh a nosotros no nos pasaba, no nos ha
[42:52] pasado y de hecho fue una discusión que tuvimos hace poco dentro de de este
[42:55] comité RAE que yo le les comentaba eh que efectivamente hay proyectos que
[43:01] estando en producción y teniendo una periosidad de ejecución eh mensual,
[43:05] trimestral, porque depende, no sé, de una petición de la CMF,
[43:11] eh uno deja de tener visibilidad del equipo que tiene del equipo responsable
[43:15] de hacer ciertas mediciones. para saber si la operabilidad de esa
[43:20] plataforma funcionó en base a lo que se definió originalmente y si es que
[43:24] necesario hacer mejora. Entonces, como los recursos generalmente eh el 100,1%
[43:31] de las veces es finito, eh uno tiende a a dejar eso de lado,
[43:37] ¿ya? y y es importante justamente dejarlo declarado
[43:42] porque si bien no garantiza que te vayan a dar las manos, sí garantiza de que se
[43:47] tomó una decisión en función de lo que significaba no realizarlo, porque eso de
[43:53] no realizarlo finalmente terminó de siendo un definition of a transformarse
[43:58] en un riesgo y como riesgo debería tener un un apetito, una tolerancia, un
[44:04] apetito al riesgo y en función de eso decidir si lo hago o no lo hago. ¿Me
[44:08] explico? Bueno, eh luego tenemos lo que es el
[44:16] chief left y chief right y básicamente esto lo que considera es decir
[44:23] necesitamos tener evidencia antes y después del del despliegue. Ya.
[44:31] El cheat left básicamente lo que significa es
[44:36] es trabajar en función de la prevención y detección en etapas tempranas. O sea,
[44:42] si se fijan dentro de esta imagen, el chef está asociado como al de, entonces
[44:48] tiene que ver en el fondo con prueba automatizada. ¿Sabes? Cuando yo le le
[44:52] conversábamos del de los despliegues que hoy día dentro de GIFA uno podría cierta
[44:58] de alguna manera generar eh o instalar PUlines que te permitan hacer revisiones
[45:05] automatizadas antes de los despliegues en ambientes de calidad o de producción.
[45:10] eh generar feit continuo eh y ojalás que esas pruebas en ambiente de
[45:18] desarrollo también sean lo más reales a lo que va a ser en productivo.
[45:24] Es superdfícil eso que se cumpla siempre porque
[45:29] generalmente los ambientes de desarrollo cuentan con
[45:32] capacidades distintas de procesamiento, eh están en segmentos de red distinto,
[45:38] por lo tanto, obviamente hay un margen limitante que a uno lo no lo va a
[45:43] permitir comprobar todo, pero sí obviamente debería tratar de disminuir
[45:48] esa brecha y los casos de borde obviamente nunca
[45:53] deberían perderse, pues. Y esos casos de borde,
[45:57] dado que se ha ido perdiendo la gestión del conocimiento, generalmente terminan
[46:01] siendo de segunda importancia para el negocio,
[46:06] ¿ya? y el chief ride básicamente es observar
[46:10] el comportamiento real y ahí tiene que ver con el tema del log, la telemetría,
[46:16] eh los SLA, eh la experiencia en producción y y este
[46:21] es el punto que que generalmente no se realiza porque uno termina haciendo
[46:27] hasta la marcha blanca, si es que todos tienen marcha blanca, no sé si si todos
[46:31] tienen marcha blanca, pero en nuestro caso particular generalmente llegamos
[46:35] solo hasta la marcha blanca. y y no debería ser así, sobre todo en
[46:40] sistemas crítico, debería existir un tiempo mayor de revisión
[46:45] y y ahí es donde también entra el como uno eh organizacionalmente arma sus
[46:52] equipos y los porcentajes de Yo les comentaba que nosotros generalmente
[46:57] nuestro equipo de trabajo existe un 70 80%
[47:02] eh de las HH que se dedica a proyecto y el otro 20 30% se reserva
[47:09] para trabajo interno que tiene que ver justamente con la adecuación, nosotros
[47:13] le llamamos adecuación tecnológica, pero que finalmente tiene que ver con todo
[47:16] este mantenimiento futuro que permita garantizar la continuidad de la
[47:20] operación. Ya.
[47:26] Eh, la deuda técnica, eh, la deuda técnica básicamente nace a partir de de
[47:34] todas estas decisiones previas que tomamos respecto a dejar de hacer
[47:37] ciertas cosas, ciertas evaluaciones eh posterior a la apuesta de del Gulive,
[47:43] ¿cachá? eh a al hecho de decir
[47:49] dejamos de invertir hh que finalmente es dejar de invertir economía
[47:55] eh en un equipo para que haya un mantenimiento continuo.
[48:00] Y finalmente esa deuda técnica eh en muchas ocasiones termina siendo
[48:06] intencional. Eh y y ¿por qué intencional? Porque finalmente el
[48:10] negocio, sabiendo que que un desarrollo X se hizo, no sé,
[48:16] en el 2010, eh como sigue funcionando, tampoco le
[48:21] coloca intención en querer modernizarlo. Entonces es un poco, llevándolo a un
[48:29] ejemplo caricaturesco, uno no cambia la cocina hasta que ya
[48:34] hasta que ya no le prende ningún quemador.
[48:39] Profesor, yo tengo un matillo. Yo tengo un mat
[48:42] ya. Porque si la problemática de negocio no cambia, ¿para qué hay que
[48:46] modernizarlo? Por ejemplo, nosotros tenemos un proceso
[48:50] que un software que desarrollé, uno de los pocos que he desarrollado, que es
[48:54] para entregar materiales a los técnicos. No señ una empresa y servicio, uno
[48:58] entrega material y básicamente es poder pasamos del papel y pasamos a controlar
[49:04] con presupuesto, que el técnico tiene el supervisor tiene un presupuesto.
[49:08] Esa problemática de los 4 años que lleva, no me acuerdo cuánto lleva, no ha
[49:12] cambiado. Entonces, perfecto. ¿Para qué la voy a modernizar
[49:15] si el fondo es como si me cambio el negocio ahí, salvo que pasaran 10 años y
[49:21] hubiera un tema de tecnología, algo, pero si la problemática de negocio no
[49:25] cambia, ¿por qué voy a modernizar? Ya, mira,
[49:29] te voy a dar un solo ejemplo. En el 2010 eh
[49:35] incluso hasta el 2015 estuvo e te lo digo porque en el fondo nosotros
[49:42] trabajamos con PHP, tuvimos estaba vigente la versión de PHP 5.3.
[49:51] Hoy en día está la versión 8.3.50 50 y algo ya. Eh, pero hace la semana
[50:00] previa a la sesión pasada de ciberseguridad hablamos de que a fines
[50:03] de octubre había estuvo el incidente mundial de PHP donde salieron cosas
[50:07] super importantes, ¿cierto? El jueves 19, jueves 19, sí, estamos 21,
[50:14] el jueves 19 salieron ocho vulnerabilidades más de PHP y dos son
[50:18] críticas. Sí.
[50:21] Entonces, finalmente, y ahí en el fondo va a depender de qué aplicativo, de la
[50:26] exposición, del PNC, del plan de continuidad de negocio, de qué tan
[50:30] crítica sea la aplicación, va vamos en elond en el fondo tener que
[50:34] identificar, oye, ¿cuál es el riesgo de tener esta aplicación en una versión?
[50:38] Como te decía, para efectos del ejemplo, si yo tengo una versión de un sistema
[50:42] desde el 2010 que no he actualizado, pero está en un PHP4
[50:46] y está en un servidor que está expuesto hacia internet, pero la funcionalidad no
[50:52] ha cambiado para el negocio, la no ha cambiado la problemática, sigue
[50:55] resolviendo la problemática. La diferencia es que en el 2010
[51:00] existían cero o no sé, 10 probabilidades de que alguien pudiese eh ingresar a mi
[51:07] servidor a través de esa aplicación, pero hoy día esa cuestión se exponenció
[51:12] y ahora son 10 millones de personas posibles atacantes.
[51:15] Sí, gracias. Buen ejemplo. Lo veo.
[51:19] Entonces ahí no cambiaste nada de la funcionalidad, pero sí tuviste que hacer
[51:22] adecuaciones producto de la tecnología. Ya. Eh,
[51:29] puede ser accidental, eh que finalmente fue por una deficiencia en el diseño
[51:37] o eh de interés, que fenomenalmente es más tiempo, más costo, más defecto, más
[51:42] fragilidad y y se vuelve eh dificultoso eh
[51:48] evolucionar. Ya. Y ahí está eh volviendo al mismo ejemplo que hablábamos recién,
[51:53] o sea, es superdinto hacer una migración de un PHP4, saltarse de una a un PHP 8.3
[52:01] a decir, "¿Sabéis qué? Yo voy a ir haciendo mantenimiento sostenido en el
[52:04] tiempo y una vez al año al menos voy a preocuparme de irme a la siguiente
[52:09] versión de PHP." ¿Por qué? ¿Por qué es difícil? Porque obviamente y acá los que
[52:14] los que somos informáticos de base, cada versión nueva eh tiende a deprecar
[52:20] funcionalidades que ya existían. Por lo tanto, si mi sistema desde la cuatro a
[52:25] la cinco se deprecaron se deprecaron solo dos funcionalidades,
[52:30] e el migrarla a una nueva versión termina no siendo tan costoso porque
[52:34] solamente tengo que irme fijando en esas dos funcionalidades que degan. Pero si
[52:38] dejé pasar 16 años, ya no son dos deprecaciones, probablemente van a ser
[52:44] 100 deprecaciones. Por lo tanto, el costo de actualizarlo
[52:48] 16, 15 años después es mucho más caro que actualizarlo anualmente. Entonces,
[52:54] eh no es la suma de los tiempos. Si yo dedico un día al año en hacer estas
[53:00] actualizaciones ya y son en 10 años son 10 días, pero seguramente el decir, ya
[53:07] sabes qué, voy a esperar cada 10 años, no van a ser los mismos 10 días por lo
[53:10] probablemente esos días 10 días van a ser ahora un mes,
[53:14] ¿cachá? y manteniendo el riesgo. Entonces, ahí es donde se empieza a ser
[53:19] complicado. Ya la calidad basada en riesgo eh,
[53:26] básicamente eh es entender que no todos los componentes merecen la misma
[53:32] intensidad de aseguramiento. Ya nosotros podemos, al menos deberíamos
[53:37] analizar cuatro dimensiones que son la criticidad,
[53:41] cuál es la consecuencia del fallo, la probabilidad que tan frecuente es el
[53:48] fallo, la detectabilidad en el fondo que tan rápido sabemos que ocurrió y cuánto
[53:54] es el costo de de reversarlo. Ya. la probabilidad a modo de ejemplo y esto
[54:01] también pasa mucho en venta. Creo que ventas generalmente es un super buen
[54:05] ejemplo. una plataforma de venta que falla
[54:10] dos veces al día, pero que sí funcionó 9900 veces al día.
[54:19] Es una es una probabilidad super baja de de ocurrencia y que si uno lo lleva a un
[54:24] SLA probablemente termine traduciéndose en que hay una disponibilidad de un
[54:28] 99,2% por decir algo, un número cualquiera.
[54:33] Entonces, ¿por qué es importante tener las mediciones? Porque generalmente
[54:38] cuando hay dos, tres fallas y te empiezan a llamar por teléfono y
[54:42] empezamos a generar ruido de algo que que en realidad no tiene importancia,
[54:46] pero que no tiene importancia porque que el resto le da importancia porque no lo
[54:50] ha medido sobre el universo total, terminamos generando una balsa una falsa
[54:55] alerta de riesgo sobre algo que no es riesgoso. Ya.
[55:00] Y lo mismo que la criticidad, pues es superdinto decir, "Oye, sabéis que
[55:03] tenemos una desviación de 50 pesos." Es decir, tenemos una desviación de
[55:07] 50,000on. Sí. Entonces, lo importante de esto es
[55:13] que tiene que estar todo en contexto. Eh, la comparativa y la calidad por
[55:21] enfoque. Dentro de lo que es predictivo para la
[55:26] definición están los planes, los estándares, los criterios de calidad
[55:31] para la verificación, las pruebas de de Cuba, las pruebas de aceptación, que
[55:36] finalmente las pruebas de aceptación son las pruebas de usuario.
[55:41] el análisis formal de para el cambio, el análisis formal de de alcance, costo,
[55:46] plazo y riesgo en los artefactos que ya vimos en las otras clases.
[55:51] En la evidencia dejar los registros que corresponden a a las modificaciones
[55:56] producto de calidad. Ya. Eh, para ágiles tenemos otra serie de de artefactos que
[56:02] se van modificando y obviamente en el híbrido hay una combinación de ambas
[56:07] donde aparecen conceptos importantes como son el CCD
[56:13] para la automatización de prueba. Ya. Eh, en la jerarquía eh básicamente se
[56:24] conectan conceptos que ya vimos también en las sesiones pasadas. eh en la parte
[56:28] de alcance donde uno en el fondo también teníamos que definir
[56:32] eh un ciclo desde la actividad, eh la
[56:38] salida, el beneficio real, el el beneficio en función del proceso, el
[56:42] beneficio real y el valor. Entonces, acá la básicamente también la
[56:47] importancia de esto es que nosotros tenemos que entender que eh decir que
[56:53] terminamos 100 historias de usuario eh no mide una actividad, sino que eh
[56:59] más bien demuestra una un trabajo realizado, perdón, no
[57:06] mide un notum, pero sí mide un trabajo realizado.
[57:11] Pero, por ejemplo, si nosotros decimos ahí que el 30% de usuario migra a un
[57:16] canal digital, ese esa migración al canal digital finalmente termina siendo
[57:20] un comportamiento de la operación, ¿verdad?
[57:25] Eh, ahora si ese el 10% menos de costo de atención eh el que las personas hayan
[57:32] migrado un canal digital implica que mi costo de operación para la atención de
[57:37] clientes disminuyó en un 10%, eso termina siendo un beneficio, ¿verdad?
[57:42] Entonces, para los conceptos de calidad y cómo voy a manejar la información, va
[57:47] a depender de qué etapa dentro de este ciclo estoy midiendo, porque tengo que
[57:52] medir cosas distintas. Entonces, volviendo al ejemplo del outcom, si yo
[57:56] dentro del outcomigró a este canal digital, fue solo un 5%,
[58:04] voy a tener que generar una alerta que a lo mejor me va a impactar en la gestión
[58:08] del cambio o en una campaña de marketing donde a lo mejor voy a incentivar que
[58:13] esas personas, suponiendo que estamos hablando de usuarios cliente final, son
[58:18] los que tienen que acceder a esta plataforma donde a lo mejor voy a tener
[58:21] que meter a modo de ejemplo las típicas Giftcard, cachá que hoy día, si tú te
[58:25] fijáis, eh, muchas veces la empresa, la giftcar es la palanca para para que las
[58:31] personas hagan la compra a través de la PP de París, a través de la PP de
[58:34] Falavela, en vez de ir a a ¿cuánto se llama? Al local propiamente
[58:41] tal. De hecho, no sé si si se han fijado, pero hay muchas ofertas que si
[58:46] bien están en la aplicación, no las respetan en la tienda y eso es
[58:50] básicamente una estrategia de de es una estrategia de gestión del cambio que lo
[58:55] que hace es apuntar a un cambio en el comportamiento o la operación, ¿ya?
[59:01] Y directamente lo hacen lo hacen para eso. O sea, en el fondo ellos quieren
[59:06] evitar que uno vaya a la tienda. Sí.
[59:12] Eh, bueno, el leading y eling también lo vimos en la en la etapa de alcance de
[59:20] proyectos, ¿ya? Eh, y básicamente eh acá también la idea es
[59:28] saber qué qué cantidad de porcentaje de pruebas críticas nosotros podemos
[59:32] automatizarla en etapas tempranas, ¿ya?
[59:37] Eh, y cuáles podríamos en el fondo hacerla a futuro, ¿cachá? En función de
[59:42] los incidentes que se generen en producción, eh, los beneficios que
[59:46] realmente son obtenidos, en el abandono de usuarios, ¿ya? y los
[59:52] defectos en el fondo que que no se detectaron o no fueron definidos en el
[59:57] en la previa, pero sí se detectaron en producción, ya que finalmente eso se
[1:00:02] termina también generando eh mantención al aplicativo,
[1:00:08] ¿ya? Eh, las métricas de flujo que también un poco la las vimos también
[1:00:14] cuando hablamos de de los alcances de los proyectos.
[1:00:18] Eh, bueno, no voy a entrar al detalle de lo que era WIP Cle time porque eso eso
[1:00:22] lo conversamos, ¿verdad? Eh, acá lo importante obviamente de cuando uno hace
[1:00:28] calidad es tener la profundidad de la entender la cómo está la distribución
[1:00:38] en cada uno de estos ciclos de trabajo en función de la calidad que le estoy
[1:00:42] colocando al software. Eh, ¿por qué? Porque básicamente eh si
[1:00:47] nosotros miramos el promedio eh no sé, miramos el promedio de manera mensual en
[1:00:53] un trabajo en proceso, a lo mejor nos va a dar que tenemos una media de cinco
[1:00:58] tareas semanales, pero si me doy cuenta que eh yendo al
[1:01:04] trabajo, a la distribución de eso, nos damos
[1:01:09] cuenta que en la semana uno habían, dije el ejemplo dije cinco semanales,
[1:01:14] ¿verdad? Si en la semana uno habían 15, en la semana dos habían dos y en la otra
[1:01:20] había dos y en la cuarta un uno, probablemente la, o sea, claramente la
[1:01:26] semana uno tiene una sobrecarga que no me va a cumplir, no me va a permitir
[1:01:30] cumplir con esas 15 tareas y me va a impactar en la carga seguramente de las
[1:01:36] tareas futuras que tengo programadas para la semana 2, 3 y cu. Entonces,
[1:01:40] finalmente, hay un riesgo dentro de la calidad que tiene que ver por una
[1:01:43] distribución del trabajo. ¿Sí? Y básicamente acá en estas métricas
[1:01:48] de flujo eso es lo que uno trata de de plasmar y un poco lo que les decía de
[1:01:53] antes, o sea, dentro de todo uno cuando hace esto es transparentar cuáles son
[1:01:59] los riesgos de no generar cierta calidad al desarrollo de software, dejarla
[1:02:03] dentro de una planificación y en función de eso decidir qué es lo que se hace y
[1:02:07] qué es lo que no se hace. Pero eso obviamente tiene una asignación del
[1:02:10] equipo y que debería estar dentro del trabajo proceso de los ciclos eh el
[1:02:16] ciclo of time, ¿verdad? eh los dashboard. Eh, y acá hayas
[1:02:27] herramientas de dashboard que hoy día se pueden automatizar. Eh, pero un
[1:02:31] dashboard también tienen una importancia eh, y que tienen que ir asociada
[1:02:38] primero a al objetivo. Eh, ¿qué pregunta busca responder? Segundo, a la
[1:02:44] tendencia, ¿cómo se mueve respecto a a la línea base o o al periodo anterior
[1:02:49] con el que lo estoy comparando? Tercero, eh definir un umbral, eh qué
[1:02:55] condición garía una a una tensión o a una escalación, ¿ya?
[1:03:01] Eh, cuarto, eh, la la acción que vamos a tomar.
[1:03:06] Entonces, eh acá a modo de ejemplo, no sé, pues si nosotros, volviendo un poco
[1:03:12] a la lámina anterior, si nosotros tuvieramos un cle time de 12 días,
[1:03:18] probablemente va a ser un contexto eh y eso lo estamos mostrando en un
[1:03:22] dashboard, probablemente va a ser un un contexto, una información que no va a
[1:03:26] tener contexto y no nos va a servir para comparar nada porque no sabemos si eso
[1:03:31] está subiendo, si está dentro del percentil 85 que definimos. al momento
[1:03:35] de planificar nuestro proyecto. Eh, no sabemos cuánto era el tiempo que
[1:03:43] realmente esperábamos, porque si el tiempo era de 10 y vamos en 12, ya por
[1:03:47] posiblemente estemos fuera de métrica y tampoco sabemos cuál es la acción que
[1:03:53] vamos a realizar porque no sabemos si vamos a asignar más recursos, si vamos a
[1:03:56] ir a contratar una célula externa. Entonces, finalmente, el touch das touch
[1:04:00] termina siendo una pantalla bonita, pero que no nos genera ninguna acción
[1:04:04] mitigadora dentro del equipo. Sí.
[1:04:11] Eh, bueno, acá como siempre están los artefactos de calidad métrica y
[1:04:16] desempeño ya para las distintas metodologías.
[1:04:24] Y básicamente para el cierre de esta sesión, eh,
[1:04:29] primero la calidad se diseña y se construye, no se no se ejecuta.
[1:04:35] Simplemente los atributos de calidad también
[1:04:39] necesitan umbrales que sean verificables para saber qué cosas estoy dispuesto a
[1:04:44] asumir y qué cosas no, porque una calidad en el fondo que se asume tiene
[1:04:48] que ser un un riesgo que tiene que ser tratado, ¿verdad?
[1:04:53] Eh, las métricas de plan, flujo, confidencia, eh confiabilidad y producto
[1:04:58] responden producto eh responden preguntas distintas.
[1:05:03] Entonces, también es super co, ¿qué es lo que queremos cubrir?
[1:05:08] Y una mé una métrica se debe convertir en control siempre y cuando tengamos un
[1:05:14] umbral, una capacidad de decisión y y definido al responsable que va a
[1:05:20] tener que tomar esa decisión, ¿ya? O sea, eh dentro de la calidad, el el
[1:05:27] acontibility o la responsabilidad tiene que estar supercara y bien delegada para
[1:05:33] poder tener un trabajo
[1:05:37] como se espera. Ya. Y último, eh el desempeño finalmente
[1:05:45] debe estar en equilibrar los compromisos, la calidad del riesgo y
[1:05:49] el valor, ¿ya? O sea, básicamente los compromisos, el desarrollo del proyecto,
[1:05:53] la calidad con la que lo entregamos, que aquellas pruebas que decidimos asumir
[1:05:58] como riesgo o que decidimos no probar eh se transformen en riesgos que sean
[1:06:04] controlados y que finalmente todo eso desemboque en una generación de valor
[1:06:08] para el negocio. Ya. Eh, y el caso de
[1:06:18] el caso que venemos tratando eh se los voy a dejar acá porque ya estamos en la
[1:06:23] hora como del break. Eh, se los voy a dejar para la que lo
[1:06:28] puedan analizar. Si gustan lo revisamos un poco a la vuelta
[1:06:33] del break, nos juntamos a las 11 y seguimos, ¿verdad? ¿Les parece?
[1:06:40] Sí, sí, profe. Sí, profesor.
[1:06:43] Ya. ¿Alguna duda, chicos? Ya. Buenísimo. Nos vemos en 15 minutos
[1:06:53] más, entonces. Ya estamos de vuelta.
[1:23:13] S. Ya, ¿quién quiere jugársela acá
[1:23:23] con los criterios de calidad?
[1:23:41] ¿Alguien? ¿no? Ya a modo de ejemplo para un poco
[1:23:46] avanzar rápido en función del tiempo, eh nosotros dentro de los criterios de
[1:23:50] calidad, bueno, acá se se establecen ya resultado y calidad eh
[1:23:56] en este recuadro de acá donde aparece que el abandono
[1:24:00] eh piloto es de un 31%, falsos rechazos biométricos de un 6%.
[1:24:05] Es verdad. Eh el P95 de latencia de 2,8 segundos.
[1:24:11] eh dosy incidentes de sería alta y retrabajo consume el 22% de la
[1:24:15] capacidad. Entonces, básicamente, si nosotros nos
[1:24:19] vamos solamente a los datos que tenemos en la lámina, uno perfectamente podría
[1:24:24] decir dentro de los criterios de de aceptación,
[1:24:27] eh, que a lo mejor la biometría debería ser un parámetro de calidad eh
[1:24:35] que debería definir en función de los rechazos
[1:24:38] y eso básicamente es decir, hoy vamos a definir un umbral donde dado cierta
[1:24:44] cantidad de rechazos Eh, nosotros vamos a hablar con el
[1:24:48] negocio si es que conviene o no conviene seguir con esta solución. Eh, yo les
[1:24:52] comentaba en la clase pasada, si no me equivoco, que si finalmente el tema de
[1:24:56] la biometría produce una baja adaptación, eh, dado de que en el fondo
[1:25:02] las personas no pueden contratar un servicio porque entre mayor edad menor
[1:25:07] es la calidad de la biometría y por ende un componente
[1:25:12] o un plan B para poder captar a esos clientes, eh probablemente va a ser una
[1:25:17] solución que me va a impactar en el resultado.
[1:25:22] Otra otra opción podría ser también eh el performance, ya que en el fondo acá
[1:25:28] en el performance yo estoy diciendo que la latancia tiene que ser 2,8 segundos.
[1:25:33] En el resultado estoy diciendo que es de 2,8 segundos. Yo podría definir que eh
[1:25:38] mi performance debería estar definido para cierta cantidad de segundos una vez
[1:25:43] que esté en producción y cualquier medición posterior a ella debería
[1:25:48] controlarla. Diego. Ah, sí, quería aclarar que es P95 de
[1:25:53] latencia. Está dando vuelta. Sí,
[1:26:00] sí. Ya. Eh,
[1:26:07] en el caso de de no sé de la de las Bueno, las otras dos se las dejo ahí
[1:26:12] para que ustedes puedan revisarlas. Profe,
[1:26:16] sí, soy lo que dije. No sé si se escuchaba
[1:26:20] bien. Parece que tenía problema con el micrófono.
[1:26:22] Es que escuché, me preguntaste si el P95 era la latencia.
[1:26:27] No, no, no. Ah, tenía un problema con el micrófono, entonces no quería aclarar
[1:26:30] queé significaba P95 de latencia, que no había entendido bien el
[1:26:34] Ah, que en el fondo mi mi percentil 95 de latencia tiene que estar
[1:26:43] por sobre el 2,8% 2,8 segundos. O sea, en el fondo que el
[1:26:48] 95% de las transacciones que yo realice tiene que ser en no más de 2,8 segundos.
[1:26:56] Ah, okay. Bien. Si por ejemplo el 10% de mis transacciones se demoran más que
[1:27:00] eso, probablemente yo debería hacer un ajuste en en la latencia. Ya. Y ahí está
[1:27:06] en el fondo el tema de de los que le decía generalmente donde se utilizan los
[1:27:10] balanceadores de carga, los tiempos de respuesta, servidores dedicados,
[1:27:16] eh, cachá, como que se se toman ese tipo de soluciones. Les comentaba el hecho de
[1:27:22] les comentaba, no me acuerdo si la semana pasada de
[1:27:26] de estos requisitos, el el six, la el servicio de consulta de seguro, que en
[1:27:32] el fondo la CMF define que uno debe responder con un tiempo no más allá de
[1:27:36] un o 2 segundos a las peticiones de la CMF, que
[1:27:40] cualquier eh respuesta mayores umbral, la CMF empieza a tirar notificaciones a
[1:27:46] la empresa y para que la empresa haga la la los ajustes que tenga que realizar en
[1:27:51] función de que ese esa métrica se cumpla. Ya
[1:27:57] eh es una exigencia que está definido por la CMF y así internamente uno
[1:28:00] también podría tener ciertas definiciones en función de los tiempos
[1:28:03] de respuesta, ¿ya? Eh, en las métricas,
[1:28:11] eh, uno podría decir, por ejemplo, eh si se fijan acá dice que
[1:28:16] el cycle time mediano bajó a 12 días. Eh, entonces
[1:28:23] uno podría en el fondo definir como métricas
[1:28:27] la evaluación del cycle time para justamente
[1:28:33] permitir visualizar la velocidad del flujo de trabajo, ¿ya? Cosa que ante
[1:28:38] cualquier aumento uno pudiese tomar acciones eh que permitan reparar la
[1:28:44] desviación. Ya, otro ejemplo podría hacer por eh el tema
[1:28:50] del retrabajo que consume el 22% de la capacidad.
[1:28:56] Uno podría también definir dentro de las métricas, oye, ¿sabes qué? Este
[1:29:01] indicador finalmente termina siendo preocupante porque al final estoy
[1:29:05] gastando un quinto del tiempo solamente en corregir trabajo anterior.
[1:29:11] Entonces esa corrección del trabajo anterior es porque hubo una mala
[1:29:15] calidad, hubo una mala estimación. Entonces estas cosas también deberían
[1:29:21] ser métricas que yo debería tener visualizadas para poder medirla.
[1:29:26] Sí. En umbrales, por ejemplo, ¿alguien se le
[1:29:34] ocurre algo? Fíjese que acá en los resultados, por
[1:29:47] ejemplo, dice dos incidentes de de severidad alta.
[1:29:51] Entonces, eh esto estamos estamos en un piloto.
[1:29:57] Entonces, finalmente, cuando uno dice, "Ah, sabéis que, si los incidentes de
[1:30:02] severidad alta siguen en aumento, a lo mejor yo debería
[1:30:07] eh suspender la la exposición del piloto y a lo mejor debería hacer un
[1:30:12] escalamiento para identificar por qué la las
[1:30:16] vulnerabilidades altas están aumentando antes de yo sacar un una exposición a
[1:30:23] ambiente productivo masiva. Y otra opción podría ser, por ejemplo,
[1:30:31] la acá tenemos la el abandono del piloto,
[1:30:37] eh, que estaba en un 31%. O si sube el por de falsos rechazos
[1:30:42] biométrico, ¿no? También puede ser también podría ser un umbral de acción,
[1:30:47] cachá. Eh, el abandono. Eh, también creo que en
[1:30:51] las láminas iniciales estaba definido que el abandono eh ojalá no sea superior
[1:30:58] al 28%. Entonces, si se fijan en el piloto
[1:31:02] va en un 31%. Entonces también podría ser un umbral
[1:31:07] definir que si dentro del piloto mi abandono está aumentando, también
[1:31:12] tendría debería tomar ciertas acciones, como les decía, el tema de la gestión
[1:31:16] del cambio, la adopción, el marketing, cualquier palanca que a lo mejor no es
[1:31:21] propia del sistema, pero que se debería eh tomar para justamente apalancar el
[1:31:28] hecho de que la el abandono siga aumentando.
[1:31:35] Ya. Eh, y los otros chicos se los voy a
[1:31:41] dejar a ustedes en función del tiempo para para alcanzar a ver el siguiente
[1:31:45] capítulo, ¿les parece? Okay.
[1:31:52] Ya. Entonces, vamos a lo que es la gestión
[1:31:57] financiera y de beneficios. Eh, acá dentro de lo importante de esto,
[1:32:04] eh, ah, y perdón, antes de pasar a a este capítulo,
[1:32:10] eh, les quería consultar respecto a si ustedes dentro de su empresa
[1:32:17] han visto algún plan de acción a propósito
[1:32:21] de la de las incidencias que conversamos la semana pasada, pero
[1:32:26] que durante esta semana también hubieron varios
[1:32:29] otros ataques. En el caso de mi empresa, nosotros
[1:32:33] tenemos un proveedor que tiene una aplicación móvil, ya que es bien
[1:32:37] importante para la operación. Eh, si eventualmente tuvo levantaron de como
[1:32:42] era una multinacional, desde afuera levantaron los riesgos y se le dio un
[1:32:45] tiempo acotado para que respondiera. Eh, pero básicamente fue contactar al peor.
[1:32:51] Eh, hay una buena relación con él eh y solucionó las brechas, las primeras
[1:32:56] brechas que se detectaron. Segunda, no tengo visibilidad, pero pero nosotros no
[1:33:01] hacemos del desarrollo en House esa aplicación.
[1:33:04] Ya, ya. Esta semana hubo, no sé si lo vieron, pero hubo una un ataque a Kipu
[1:33:12] que tenía que ver con con la pasarela de pago de de equipo, donde estaban de
[1:33:18] alguna manera eh sacando la información de de los clientes que pagaban a través
[1:33:23] de eso, estaban robando las las credenciales, las tarjetas de crédito y
[1:33:27] todas esas cosas. Eh, ¿por qué se lo se los comento?
[1:33:31] Porque de alguna manera y cuando conversábamos de sobre todo de del up
[1:33:35] time eh a esto a juicio personal mío y que lo
[1:33:41] hemos conversado también dentro de la interna es justamente que las
[1:33:45] aplicaciones que van de cara al cliente y que son están definidas dentro del
[1:33:49] plan de continuidad de negocio como crítica
[1:33:52] eh es reimportante empezar ya a elaborar los conceptos de de activo activo. Yo sé
[1:33:59] que si bien es un término super antiguo, eh la me atrevería a decir que muy pocos
[1:34:08] muy pocos tenemos eh me incluyo en eso, tenemos
[1:34:12] aplicaciones activas activa eh como por naturaleza, como por default, generarla
[1:34:18] bajo esa arquitectura, ya porque obviamente eso también tiene costo, hay
[1:34:22] balanceadores por de por medios que obviamente uno también tiene que que
[1:34:26] contratar y y activar. Entonces, pero sin embargo hoy día con
[1:34:32] como están los los ataques y que seguramente van a seguir en aumento,
[1:34:37] eh se creo que es un punto a considerar en estas aplicaciones de cara al cliente
[1:34:43] junto junto también con el con el tema de la de la exposición y la respuesta. Y
[1:34:49] yo les conversaba eh respecto a esta capa o servidores de API
[1:34:55] que uno utiliza donde efectivamente debería tratar de atender a a aquellas
[1:35:01] eh servidores que están después de expuestos hacia internet para
[1:35:06] disponibilizar cierta API, que ojalá esa esos servidores también respondan a
[1:35:11] ciertas IP nuevas, pues no no estén expuestos ese internet para que todos
[1:35:15] las pueda les puedan pegar ya. Esa esa también de alguna manera y
[1:35:21] ahí volvemos al tema de de cómo trabajar integrado entre el equipo de desarrollo,
[1:35:25] el equipo de ciberseguridad, el equipo de comunicaciones,
[1:35:28] trabajar en conjunto para ir mitigando esos riesgos.
[1:35:33] Ya era un paréntesis no más me había quedado pensando en eso.
[1:35:39] Eh, la gestión financiera eh acá lo importante de esto es eh saber
[1:35:46] distinguir cómo eh una iniciativa
[1:35:51] debe seguir siendo financiada a partir de los resultados o de cómo se
[1:35:56] está moviendo el mercado. Ya. controlar el presupuesto
[1:36:03] es importante. El presupuesto que está asignado a un proyecto es importante, si
[1:36:07] es super importante, pero no siempre es suficiente. un
[1:36:12] proyecto que que generalmente un proyecto que está dentro del presupuesto
[1:36:18] eh no necesariamente va a significar que sea un proyecto exitoso
[1:36:24] si es que ese proyecto eh por tiempo eh terminó demorándose más del necesario y
[1:36:32] por ende eh la razón por la cual fue aprobada en su momento gatillaba a estar
[1:36:39] en producción en en x fecha. y ahora va a salir en x + 10 días a producción y me
[1:36:45] produjo un cambio en el mercado. Ya, de hecho, yo pensaba, por ejemplo,
[1:36:50] en el efecto que tenía la telemedicina, o sea, cuando salió el tema de la
[1:36:54] telemedicina, eh, por ahí, cuando se fue el boom como
[1:36:59] en el 2020, 2021, a propósito de la de la pandemia,
[1:37:04] era un servicio que básicamente uno lo contrataba, se se compraba mucho el
[1:37:09] servicio de telemedicina por sí solo. Sin embargo, hoy día el 2026 la el
[1:37:16] servicio de telemedicina ya en el fondo cambió dado que en el también empezaron
[1:37:21] a salir muchas empresas con el servicio. También cambió el foco y ya no es un
[1:37:28] producto que por sí solo se venda, sino que viene apalancado dentro de termina
[1:37:33] hoy día lo están vendiendo como un beneficio sobre un la contratación de un
[1:37:37] producto mayor. Entonces, las empresas también tuvieron que modificar su
[1:37:42] estrategia de cómo llegar al cliente porque ya directamente con tanta oferta
[1:37:48] que había eh no estaban teniendo los clientes que esperaban tener al momento
[1:37:54] de la contratación o o al momento del diseño de la solución. ¿Ya?
[1:37:59] Y por otro lado, eh también podría darse la inversa donde un proyecto empieza a
[1:38:04] aumentar en costo, pero justamente el aumento de ese costo mirando el mercado
[1:38:10] y el beneficio futuro también puede haber aumentado. Por lo tanto,
[1:38:14] finalmente eh puede haber un proyecto al que yo
[1:38:18] necesito meterle más lucas, pero porque eh
[1:38:23] voy ahora a apostar a un segmento mayor de cliente y por lo tanto la
[1:38:28] potencialidad de ventas va a aumentar. Ya.
[1:38:33] Eh, entonces dentro de este de esta sesión
[1:38:39] eh vamos a a primero a analizar lo que es costos, reservas, eh cashfow y TCO en
[1:38:47] las iniciativas tecnológicas. Segundo, interpretar lo que es el BAC,
[1:38:52] el AC, el EB, que lo vimos un poco la la clase pasada,
[1:38:57] y el forecast sin confundir el control financiero.
[1:39:02] Eh, tercero, vamos a comparar el finding eh predictivo eh por capacidad y por
[1:39:07] etapas. Cuarto, eh eh diseñar los perfiles de
[1:39:14] beneficio, eh los dueños, las métricas y horizontes de realización
[1:39:20] y quinto, evaluar los traidos financieros, considerando riesgo, costos
[1:39:24] y delay. Ya.
[1:39:28] Eh, la pregunta de activación, lo mismo, tenemos tres proyectos,
[1:39:34] uno que está un 8% bajo costo, pero el beneficio esperado cayó en un 35%.
[1:39:44] Ya, una alternativa, un proyecto B que está 6% sobre el costo, pero el
[1:39:50] beneficio esperado aumentó en un 25% y se eh exacta el presupuesto está
[1:39:58] exactamente de acuerdo a la línea base, eh pero el GOLI no generó la adopción.
[1:40:05] Entonces, básicamente, ¿cuál es la mejor situación financiera?
[1:40:10] Eh, obviamente va a depender pues la la respuesta por sí sola. Uno no debería
[1:40:14] elegir A, B o C por sí solo. Claramente uno pensaría de que ah, la opción B
[1:40:20] podría ser la más importante porque aumentó un 25%
[1:40:26] el beneficio futuro, por lo tanto ese 6% lo puedo apalancar fácilmente.
[1:40:32] Pero a lo mejor la C también puede ser una buena alternativa porque solo
[1:40:36] depende de una gestión del cambio y en el fondo esa gestión del cambio es
[1:40:41] interna y no me genera un costo mayor. Ya, pero obviamente eh esas decisiones
[1:40:50] van a van a depender eh de que obviamente estén los actores
[1:40:55] correspondientes y exista el plan para ejecutarla. ¿Ya?
[1:41:01] Entonces, finalmente, y en resumen, eh la evaluación financiera
[1:41:06] eh madura propiamente tal tiene que conectar lo que son costos, los
[1:41:11] beneficios, la adopción y el riesgo futuro que va a tener nuestro
[1:41:17] nuestro sistema. Ya.
[1:41:23] Eh, acá tenemos tres conceptos que que ya también han aparecido en otras
[1:41:28] instancias, pero la idea es verlo un poco con la capacidad de decisión. Eh,
[1:41:33] el costo es el recurso de es el recurso consumido para producir y operar el
[1:41:39] cambio. Ya. El Franco hablaba de una aplicación que
[1:41:44] ellos tenían con un externo, pero también hay aplicaciones que uno tienen
[1:41:47] con personal interno y suele suceder eh que uno generalmente las aplicaciones
[1:41:56] que son de desarrollo interno tiende a no cuantificarlas y eso también es un
[1:42:01] error porque el no cuantificarlas eh hace que no podamos comparar el hecho
[1:42:06] de de querer eh externalizar un servicio o un desarrollo en particular.
[1:42:13] Ya la inversión, por su lado, es el recurso
[1:42:16] que decidimos comprometer esperando el retorno y la capacidad futura. Entonces,
[1:42:21] finalmente estamos comparándolo con con un RTO de lo que esperamos llevar a
[1:42:27] cabo. Y y cuál es lo importante acá, a mi juicio es que obviamente este dato
[1:42:33] necesitamos conocerlo porque también como lo vimos cuando hablamos del
[1:42:37] business case y el project charter son datos que uno
[1:42:43] debería analizar para la toma de decisiones. O sea, claramente invertir
[1:42:48] en algo que no me va a generar un retorno podría ser un criterio de
[1:42:52] priorización del que yo podría en el fondo utilizar para apalancar un
[1:42:58] proyecto u otro. Obviamente estaban las dependencias de de por medio, que
[1:43:03] también podría ser un antecente importante, ¿ya?
[1:43:09] Eh, y el valor es la contribución neta resultante para el stakeholder y la
[1:43:14] estrategia de la corporación. Ya la diferencia práctica eh tiene que ser
[1:43:20] considerada importante porque un proyecto con gasto controlado
[1:43:24] igualmente puede ser una mala inversión si es que eh el objetivo al que estoy
[1:43:29] apuntando no cuenta con una certeza. Ya. Eh, y acá generalmente cuando uno
[1:43:37] diseña productos, si no hace un arqueo o un
[1:43:44] eh arqueotipo de del segmento al que quiero apuntar, probablemente sea un
[1:43:49] producto que una vez que ya esté listo para vender, no tenga quién vendérselo,
[1:43:56] porque al ustedes han ocupado, han usado o escuchado la palabra arquetipo,
[1:44:01] ¿verdad? Sí, sí, sí, sí. ¿Ya? Entonces,
[1:44:06] finalmente, dentro de los arquetipos, dentro de los arquetipos, básicamente
[1:44:09] uno define al segmento, para el ejemplo de de los productos, uno define la la
[1:44:16] arquitectura o el cómo se comporta cierto segmento de cliente y en función
[1:44:21] del comportamiento de ese de ese segmento de cliente, yo también genero
[1:44:25] campañas de difusión, campaña de de gestión del cambio, campaña, etcétera,
[1:44:30] etcétera, etcétera, para que ojalá mi producto tenga la penetra
[1:44:34] que yo había estimado que iba a tener. Entonces,
[1:44:38] si finalmente yo yo no tengo claro ese ese arquetipo, va a producir que
[1:44:44] probablemente, independiente que yo tenga campañas de marketing, esas
[1:44:47] campañas no hayan sido diseñadas en función del segmento del cliente al que
[1:44:50] quiero apuntar. Por ejemplo, voy a apuntar al segmento adulto mayor y toda
[1:44:56] mi campaña de marketing va a ser digital.
[1:44:59] Y a lo mejor el adulto mayor, la verdad es que ocupa repo las redes sociales,
[1:45:03] ocupa repoco en los computadores y y a lo mejor ellos
[1:45:08] son más de escuchar la radio, la radio AM, no sé, pues, eh las cartas, las
[1:45:15] visitas, eh el acompañamiento uno a uno. Entonces
[1:45:19] son estrategias distintas que tiene que ir definidas dentro de la inversión,
[1:45:24] ¿ya? el TCO o costo total de la propiedad eh
[1:45:35] ya apareció cuando nosotros comparamos alternativas en la también cuando vimos
[1:45:40] el tema de priorización de proyectos. Ya. Eh, pero acá la idea es justamente
[1:45:48] poder decidir si comprar eh o construir un desarrollo de
[1:45:54] software. Ya. Eh, y y cuando uno dice comprar o construir no es solamente
[1:46:01] hasta la puesta en producción, sino que también tenemos que definir el hecho de
[1:46:07] de que a futuro eso se tiene que integrar, a lo mejor se tiene que
[1:46:11] inmigrar, a lo mejor necesita operación posa la puesta en producción y y también
[1:46:18] uno debiese evolucionar porque en función al mismo ejemplo que hablábamos
[1:46:21] de antes de de esta aplicación que que si Franco me
[1:46:27] parece que decía el caso de que una aplicación de hace muchos años que él
[1:46:30] hizo y que no había cambiado la funcionalidad, pero a lo mejor sí es
[1:46:33] necesario evolucionarla desde el punto de vista
[1:46:37] tecnológico y si yo esa esa
[1:46:42] aplicación que compré a un tercero no tiene considerado un soporte,
[1:46:49] primero voy a tener dos situaciones. una que probablemente no vaya a tener las
[1:46:53] capacidades internas si es que esa aplicación está hecha en un desarrollo
[1:46:57] que no conozco. Y segundo, que si voy a buscar al proveedor, el proveedor
[1:47:01] probablemente eh dado que no tenía un contrato de soporte, va a aprovechar de
[1:47:05] de cobrarme la vuelta y me va a salir mucho más caro. Entonces, finalmente el
[1:47:10] negocio podría decidir que no ha prioridad y se termina transformando en
[1:47:15] una en una deuda técnica. Y acá un ejemplo que a mí me hace mucho
[1:47:21] sentido que lo he escuchado harto este tema de retirar ya eh y lo conversábamos
[1:47:29] hace unas clases atrás que alguien preguntó qué tan caro era irse a la
[1:47:32] nube. Ya. Y lo más caro de irse a la nube, además de de obviamente de que no
[1:47:38] te no te ¿Cuánto se llaman, no de
[1:47:45] cuál es las palabras? no te reflejan los costos de
[1:47:51] transacciones, eh, tampoco ellos te alertan de cuáles son los costos de
[1:47:58] bajar esos datos y a producto a propósito de la ley de protección de
[1:48:01] datos personales y y de que hay países de que tienen
[1:48:06] mayor riesgo de de tratamiento de información,
[1:48:10] estos costos de salida muchas empresas ya lo han estado cotizando. Y esto se lo
[1:48:15] comento porque yo creo que le había dicho que yo participo en el comité de
[1:48:20] de ASI eh, y en el comité de la Cámara Regional de Comercio, donde participan
[1:48:26] distintas empresas y justamente hay empresas que están tratando de que toda
[1:48:31] aquella información de datos personales, traérsela a servicio son premis y dejar
[1:48:37] solamente en la nube aquellos datos que no son personales.
[1:48:43] Pero el poder traerse esa información está saliendo s super caro y no lo
[1:48:48] tenían en ningún presupuesto considerado y por ende hoy día termina siendo una
[1:48:53] piedra de tope para tomar ciertas decisiones. Entonces, esas son cosas que
[1:48:58] también hoy día deberíamos conocer. Un CRM eh hace 3 años atrás
[1:49:05] tenía ciertas condiciones que uno debía evaluar y hoy día sí debería evaluar
[1:49:10] entre otras cosas. la continuidad operativa a propósito de los ataques y
[1:49:15] la salida de datos, que significa querer cambiarme de un
[1:49:21] sale force a otra herramienta, por ejemplo.
[1:49:25] Ya. Eh,
[1:49:32] eh, la estimación presupuesto y línea base eh también cumplen objetivos
[1:49:38] distintos. Eh, la estimación es un pronóstico
[1:49:43] eh de un coste con un supuesto rango de incertidumbre.
[1:49:47] El presupuesto, sin embargo, es una autorización, es algo que ya está, pero
[1:49:53] que sigue siendo prehoto, o sea, independiente de que en el fondo
[1:50:00] esté autorizado, uno tiene que considerar el prefijo pre,
[1:50:06] porque eso obviamente va a depender de que qué ocurra al momento de que
[1:50:10] efectivamente estoy ejecutando el proyecto.
[1:50:14] Ya. Y ahí es donde está la el tema de que uno eventualmente los costos podría
[1:50:18] subirlo o podría bajarlo en función del resultado esperado.
[1:50:23] Y la línea, el costo de la línea base es la referencia aprobada contra la cual
[1:50:28] nosotros vamos midiendo el desempeño de del plan.
[1:50:33] Eh, la profundidad importante está en no convertir la autorización el presupuesto
[1:50:39] en una certeza. Vamos, ejemplo, si no sé, pues eh se
[1:50:43] aprueban 900 millones de pesos para un proyecto,
[1:50:48] no necesariamente tiene que significar que ese proyecto tiene que sí o sí
[1:50:52] costar 900 millones, porque obviamente yo podría pedir un delta
[1:50:57] si es que el escenario al momento de de la implementación cambia. Ya yo podría,
[1:51:04] hablábamos la otra vez de uno de implantar SAP, si yo dentro de de mi
[1:51:09] empresa no tengo especialista SAP, yo probablemente vaya vaya a traer a un
[1:51:14] consultor de afuera con un equipo de afuera que en el fondo también me diga
[1:51:18] cuáles son las mejores prácticas del mercado, porque hacer un montón de setas
[1:51:24] para que el SAP funcione de acuerdo a como es mi empresa, finalmente no tiene
[1:51:28] sentido contratar una herramienta de clase mundial. ideal que básicamente
[1:51:33] estandariza los procesos. Si yo lo voy a adecuar a la realidad de mi empresa y
[1:51:39] esos Z finalmente se terminan se terminan convirtiendo en dependencias
[1:51:44] porque cada vez que SAP actualiza una nueva versión yo voy a tener que ver si
[1:51:48] mis Z siguen funcionando tal cual. Sí,
[1:51:59] ya. Eh, la contingencia y la reserva de administración.
[1:52:06] Eh, las reservas eh son una forma explícita de financiar la incertidumbre.
[1:52:12] Eh, pero no todas las reservas significan lo mismo. Ya. Una reserva de
[1:52:17] contingencia está asociada a riesgos identificados y
[1:52:22] a la variabilidad que ya forma parte del proyecto.
[1:52:26] ¿A qué me refiero con esto? que esta reserva de contingencia es un valor que
[1:52:30] yo debería estimar cuando planifiqueé el proyecto y a estar declarado.
[1:52:35] Ya, o sea, yo básicamente mi proyecto sale 900,000,
[1:52:40] pero tengo un margen de más menos el 10% en función de estos riesgos que se
[1:52:45] identificaron. Por ejemplo, volviendo al caso de del
[1:52:49] caso práctico que estamos viendo, el tema de la de la biometría. O sea, yo
[1:52:54] tengo un costo asociado a la implementación por biometría, pero si me
[1:52:57] doy cuenta de que los falsos positivos son mayores a los que yo esperaba, da la
[1:53:05] longevidad de las personas que están contratando el servicio,
[1:53:09] yo podría requerir un mecanismo B de autenticación que a lo mejor se va a
[1:53:13] cubrir con esta eh reserva de contingencia.
[1:53:17] que era un riesgo que ya tenía identificado.
[1:53:19] Es como lo que hace Doc, por ejemplo, las máquinas de autentificación, que si
[1:53:23] no es por biometría lo hace el carne y identidad.
[1:53:26] Justamente, justamente. Y creo que ese ejemplo lo colocaba el otro día, o sea,
[1:53:31] uno debería hacerlo a través de eso y entendiendo que también pues el registro
[1:53:36] civil hoy día también durante lo los últimos el último año principalmente
[1:53:41] también ha mantenido hartas caídas. Entonces,
[1:53:45] eh, ¿qué proveedor? Porque uno generalmente no se conecta directamente
[1:53:48] con el registro civil, sino que contra un proveedor, ¿ya? Y esos proveedores,
[1:53:54] esto lo digo por experiencia propia, nosotros estamos con un proveedor X, eh,
[1:53:59] y ellos lo que hacen es que si el registro civil está en línea, contrastan
[1:54:04] directamente contra el registro civil, pero adicionalmente ellos tienen una
[1:54:08] base interna que van actualizando periódicamente contra el registro civil.
[1:54:13] Entonces, si el registro civil está abajo,
[1:54:16] eh se se compara contra la base que tienen ellos, que esa base tiene un
[1:54:21] desfase de un día. Entonces ahí también es un riesgo que uno tiene que declarar,
[1:54:26] ya que uno tiene que declarar y tiene que decidir si lo acepta o lo rechaza.
[1:54:32] Ya, a mí a mí en particular, por ejemplo, me
[1:54:34] [Comentario personal ajeno a la materia omitido en la copia compartida; el original se conserva en el archivo del curso.]
[1:56:00] tener esa, para efecto del mismo ejemplo, tener esto y tener igualmente
[1:56:06] las tolerancias, porque como te digo, si lo mismo si en el caso de nosotros que
[1:56:10] nosotros tenemos una alternativa que es con la
[1:56:15] con el número de serie el carnet de identidad, eh sabemos que si el registro
[1:56:19] civil se cae, tenemos un plan B que es con el mismo proveedor, pero que tiene
[1:56:25] el la información con un día de desfase. Y por ende una persona que cambia el
[1:56:29] carnet hoy día, justo hoy día, podría justamente no
[1:56:34] estar en esa base. Sí. Bueno, aquí creo que
[1:56:36] pero en el fondo miticaste el riesgo con el contacto del chip que tiene el el
[1:56:41] carnet. Claro, puede ser.
[1:56:46] Ya. Eh, se entiende la diferencia, ¿cierto?
[1:56:52] Y en el caso en el caso de la reserva de administración, básicamente eh lo que
[1:56:58] hace es cubrir incertidumbre no prevista o decisiones fuera de de la línea base,
[1:57:04] ya que en el fondo cambios mayores, eh eventos no previstos de decisiones
[1:57:11] estratégicas, ¿ya? Eh, de hecho, de hecho, muchas
[1:57:15] veces dentro de la reserva de administración están los eventos para
[1:57:19] ciertos proyectos, están los eventos de lanzamiento,
[1:57:23] no sé si la ha tocado, pero de repente hay ciertos productos que o o ciertos
[1:57:28] sistemas que están apalancados a a lanzamientos con autoridades,
[1:57:35] invitados, cenas de gala, qué sé yo.
[1:57:39] Y generalmente eso se maneja en una reserva de administración.
[1:57:45] Ya, elm conceptual, eh,
[1:57:53] que básicamente el EVM es la gestión del valor ganado, lo que nos entrega es una
[1:57:58] visión integrada del costo y el avance eh cuando existe una línea base
[1:58:03] suficientemente definida, o sea, cuando nosotros tenemos bien armado nuestro
[1:58:07] cronograma, deberíamos ser capaces de de poder generar
[1:58:12] eh la gráfica de la gestión del valor ganado. Y básicamente acá tenemos tres
[1:58:17] señales que está el plan value, eh que es cuando el valor presupuestado
[1:58:23] del trabajo debiéramos haber completado, cuánto
[1:58:28] valor del presupuesto del trabajo deberíamos haber completado a cierta
[1:58:32] fecha. Ya. Entonces, en el fondo nosotros
[1:58:36] tenemos 3 meses de avance y en la planificación nosotros dice que
[1:58:40] deberíamos haber gastado 1000 llevando 3 meses y uno lo compara contra la línea
[1:58:44] real para saber cómo vamos. Ya. Eh, LB
[1:58:50] o earnit value es cuánto valor presupuestado del trabajo realmente
[1:58:56] completamos. Ya. Y el actual cost es cuánto gastamos
[1:59:04] realmente. Entonces ahí tenemos tres señales con
[1:59:08] las que podemos analizar la eficiencia de costo y cronograma.
[1:59:12] Ya. Eh,
[1:59:17] nosotros, por ejemplo, podríamos tener una eficiencia de dinero y una
[1:59:21] eficiencia de de avance respecto al plan,
[1:59:25] pero estar construyendo algo que no genera valor, que como lo mencionábamos
[1:59:29] de antes, el producto ya dejó de ser tan vital para el segmento al que estábamos
[1:59:34] apuntando. Por eso, en el fondo, el elm
[1:59:42] responde a una pregunta específica y es, ¿cómo estamos desempeñándonos respecto
[1:59:47] al plan aprobado, no al beneficio que planificamos? ¿Sí?
[1:59:57] ¿Alguna duda? Ya.
[2:00:05] Luego tenemos el ETC, eh, que básicamente es eh el estimado a
[2:00:13] para completar, cuánto esperamos gastar para terminar el trabajo restante,
[2:00:20] el EAC, que lo que responde es a cuánto creemos que costará el proyecto completo
[2:00:26] al cierre. Ya, si se fijan, la diferencia está en
[2:00:30] que esto es para completar una tarea en específica
[2:00:33] y esto es para completar el proyecto completo.
[2:00:37] Y el back muestra la diferencia entre el presupuesto y el forecast final. ¿Ya?
[2:00:43] ¿Por qué? ¿Cuál es la diferencia entre estas dos? Básicamente uno decía, "Oye,
[2:00:46] pero es casi lo mismo completar la tarea que el proyecto completo." No, porque a
[2:00:50] lo mejor una tarea que en el fondo tuvo un retrabajo como la como el que veíamos
[2:00:56] en las láminas anteriores, tuvo un retrabajo de un 20% más, 21% más en el
[2:01:02] en el ejemplo. E
[2:01:06] significa que si yo esto 21% retrajo 22% significa probablemente que esa tarea
[2:01:14] como tuvo un retrajo de 22% probablemente me salió un si lo hice con
[2:01:19] desarrollo interno, que básicamente es el sueldo más un porcentaje,
[2:01:25] eh probablemente me sale un 22% más cara. Ya. Y esta de acá debería
[2:01:31] proyectar también el futuro en función del comportamiento de las tareas ya
[2:01:35] completadas. Entonces, en el fondo hago un forcar de nuevo en función de la
[2:01:39] experiencia de las tareas ya ejecutadas. Sí,
[2:01:44] profe, una consulta. cuando y puede ser muy muy tonto la pregunta, pero es para
[2:01:47] para tener claridad más o menos a segundo punto, cuando se refiere a
[2:01:51] retrabajo es cuando una tarea ya eh salió a producción o ya fue liderada y
[2:01:56] sobre la marcha se encontraron algunas incidencias y volvió a generar actividad
[2:02:00] sobre la No, podría ser una, pero también podría
[2:02:04] ser antes, o sea, podría ser perfectamente que yo hago una
[2:02:07] planificación donde para un módulo X considero dos etapas de certificación
[2:02:12] del equipo de Cuba y Y en realidad ese equipo de Cuba tuvo
[2:02:17] que pasar, o sea, si hubo dos etapas es porque probablemente yo consideré que la
[2:02:22] primera no iba a pasar, por lo tanto se iba a devolver al equipo de desarrollo y
[2:02:26] ahí conseguiré cierta hh para el equipo de desarrollo resolviera y pasara una
[2:02:30] segunda etapa, ¿verdad? Pero si esas dos etapas se transformaron
[2:02:34] en ocho etapas, hay sobretempo de CUA y hay sobretempo
[2:02:39] del equipo de desarrollo que probablemente me afectaron en otras
[2:02:41] tareas. Por lo tanto, hay más costos del proyecto. Lo que te lo preguntaba porque
[2:02:48] dentro de alguna de las experiencias que me ha tocado oir laboralmente, me he
[2:02:52] encontrado con esto porque generalmente los procesos de cuad es eh lograr el
[2:02:56] camino feliz, por decir de alguna manera, pero el valle oscuro nunca se
[2:02:59] recurre y quedan estas cosas. Claro. Sí, pues ahí quedan esas cosas y
[2:03:04] termin finalmente termináis eh termináis tapando el costo real del proyecto al
[2:03:10] principio porque dijiste, "No, voy todo bien porque hice solo el camino feliz
[2:03:14] para poder cumplir con los plazos y cuando salía producción y adicional a
[2:03:19] eso decidiste no seguir midiendo, se te empieza a generar un costo postpuesto en
[2:03:24] producción, ¿cachá? Y y de hecho creo que eh al
[2:03:30] principio del curso yo les mencionaba es que justamente una de las cosas de
[2:03:34] externalizar servicio para poder controlar estos costos es que
[2:03:39] ojalá los proyectos sean llaves en mano. Porque cuando uno generalmente contrata
[2:03:45] HH de una empresa de desarrollo externo y se terminan demorando el triple, ese
[2:03:51] costo a la empresa externa no le duele, se lo traspasa al cliente.
[2:03:56] lo que yo viste ahí con con los con los con los proyectos a medida, por decirlo
[2:04:00] de alguna manera, o ya en mano que finalmente ahí depende de cómo se han
[2:04:04] hecho los contratos, pero algunos de los que alcancé a conocer eh terminaron
[2:04:08] haciendo caja negra y complicaciones para para el usuario final. Y este tema
[2:04:12] eh finalmente terminó en un nuevo desarrollo, o sea, generando un nuevo
[2:04:17] costo adicional en donde tu se tuvieron que liberar todos los procesos
[2:04:21] nuevamente para poder levantar un un sistema.
[2:04:25] Justamente, justamente, Jon, a nosotros también no nos pasó eso. De hecho, por
[2:04:29] eso hemos también hemos aprendido de eso y hoy día los contrat antes, no sé, hace
[2:04:36] 7 8 años atrás un contrato de externalización de dos tr hojas.
[2:04:42] Hoy día los contratos de externalización terminan siendo como de 10 hojas más un
[2:04:46] anexo más otro anexo, ¿cachá? Cumplimiento, obligaciones, multas.
[2:04:52] Entonces, entre una de esas cosas, obviamente está el hecho que el
[2:04:55] desarrollo externo tiene que estar en tecnología que nosotros definamos, no es
[2:04:59] lo que ellos quieran. Ya en el caso que yo vi da lo mismo, el
[2:05:03] pro entregaba el servicio ni siquiera entregaba el código fuente entregaba
[2:05:07] como le decí una caja negra en estas estaban compiladas y a llegar y
[2:05:11] y levantar el servicio, pero pasa que eh después las mejoras eh no se podía hacer
[2:05:18] nada porque todo era una dependencia. Claro.
[2:05:21] Entonces, eh obviamente ahí está parte de la de la lógica de negocio que tiene
[2:05:24] la empresa que está entregando este servicio. Pero
[2:05:27] justamente por eso, justamente por eso yo creo que es importante definir los
[2:05:31] riesgos y y los apetitos, cachá, porque dependiendo de eso es lo que estamos
[2:05:35] dispuestos a asumir y desde ahí en el fondo tenemos que eh
[2:05:40] definir el contrato que va a acompañar eso,
[2:05:43] porque también, o sea, es muy probable que uno diga, "Sí, sabes que voy a
[2:05:47] aceptar una tecnología distinta. porque esto es super particular, pero
[2:05:53] entonces mi contrato sí debería tener un contrato de soporte
[2:05:57] eh de cierta cantidad de HH que incluya la mejora, que incluya las migraciones,
[2:06:03] que que incluya correcciones producto de étical hacking, etcétera, etcétera. ¿Me
[2:06:08] me explico? Sí. Entonces, esa es la forma de ir
[2:06:12] aparancando, pero tiene que quedar definido desde el inicio, porque eh
[2:06:16] también a nosotros también nos pasó de que teníamos software de tercero eh con
[2:06:20] una tecnología que no conocíamos y que a pesar de haber eh sugerido una contrato
[2:06:26] de administración, finalmente no se optaba por ese contrato
[2:06:29] de administración y terminó siendo más caro en el futuro.
[2:06:34] Entonces son experiencias que mira, finalmente hasta que no te pasa uno no
[2:06:41] no te pasa hasta que te pas claro uno no hace el cambio hasta que a
[2:06:45] uno no le pasa. Si lamentablemente es así, o sea, esto está escrito hace mucho
[2:06:50] rato que debería ser, pero en función de los costos uno tiende a
[2:06:55] decir, "No, mejor, pero ¿cuál es la probabilidad?" Pero cuando ocurre ahí
[2:07:00] uno dice, "Ya, sí, viste que era verdad, viste que y ahí uno lo hace."
[2:07:05] Sí. Y es un tema de de cuidado porque lo bueno el cliente tema de la caja negra
[2:07:10] le genera alto conflicto porque más encima es un servicio de cobranza.
[2:07:15] Claro, con mayor razón. O sea, la cobranza es superdicada.
[2:07:20] Es s super delicada cuando hablamos de muchas lucas.
[2:07:26] Ya. Eh, el forecast por escenario. Ya. Acá
[2:07:32] básicamente la idea entender que un forcecado,
[2:07:37] un solo forcecadón respecto a la información de de
[2:07:42] inversión. Ya, por eso acá básicamente lo que estamos haciendo es mostrar tres
[2:07:48] escenarios que también son escenarios propuestos
[2:07:52] donde básicamente tenemos un escenario base que representa eh lo más plausible
[2:07:59] con la evidencia actual. Ya tenemos un downside eh donde se
[2:08:05] incorpora riesgos y costos que podrían materializarse,
[2:08:09] ¿verdad? y un appsite que incorpora ahorros, productividad o oportunidades
[2:08:15] adicionales. Ya esto
[2:08:21] escenarios son los que finalmente uno después debería eh considerarlo en la
[2:08:25] planificación total del proyecto, ¿ya? Eh, no es que sean puros datos distintos
[2:08:33] en distintas planillas, sino que son informaciones que uno va tomando para ir
[2:08:37] actualizando un plan maestro de gestión de inversión.
[2:08:42] Eh, a modo de ejemplo, un appside podría ser perfectamente un ahorro a escala,
[2:08:48] ¿ya? O sea, eso se utiliza mucho. Yo no sé, en en el área de que tenemos de
[2:08:55] ciberseguridad, eh, de repente el contratar un
[2:09:01] SOC a una empresa X, un servicio de antivirus, una empresa I, una un
[2:09:07] servicio de Waffa, una empresa Z, termina incrementando los costos
[2:09:13] sin generar un beneficio de rendimiento propiamente tal. Ya. Entonces, sin
[2:09:19] embargo, uno podría decidir, ¿sabéis que voy a concentrar esto en un proveedor?
[2:09:23] Obviamente con un contrato que me asegure que ese proveedor tiene las
[2:09:27] medidas de seguridad, tiene las ciertas certificaciones, tiene un plan de
[2:09:30] contingencia que se adecúa a mi plan de continuidad de negocio y generar
[2:09:35] economía de escala. Y eso lo voy a tomar como un un
[2:09:39] antecedente para eventualmente presentarlo y que se autorice, ya porque
[2:09:45] esa decisión obviamente también tiene que que estar compliance de estar de
[2:09:51] acuerdo. Compliance lo digo porque finalmente ellos son los que están
[2:09:54] preocupados de que no haya conflictos de interés, por ejemplo. Yo me la estoy
[2:10:00] llevando a todo al proveedor porque este proveedor es Giovanni y Giovanni estuvo
[2:10:06] con clase conmigo, entonces ahora tenemos super buenas amigas, así que más
[2:10:10] encima Giovanni me va a dar una cena a fin de año todos los años.
[2:10:14] Entonces, esas cosas la la es compliance que se preocupa de que eso no ocurra y
[2:10:20] uno tiene que proponer ciertos escenario en función de lo que es éticamente
[2:10:24] correcto. Obvio, yo le coloqué un caso caricaturesco,
[2:10:29] pero uno tiene que trabajar en función de ética, pero la decisión, obviamente
[2:10:33] uno eh arma todos los escenarios posibles y se
[2:10:38] lo presenta a un comité para que ese comité tome la decisión, porque uno no
[2:10:41] puede ser juez y parte, ¿verdad? Lo mismo que por eso, obviamente está la
[2:10:45] matriz en matriz ras,
[2:10:50] ¿ya? Y ahí es donde empieza a tomar sentido también esto, o sea, quién es
[2:10:54] responsable de tomar la decisión de cada cosa.
[2:10:57] Sí. Eh, tenemos el funding adaptativo y de
[2:11:05] producto. Eh, y acá básicamente hay que entender que
[2:11:10] en un enfoque de producto o capacidad podemos financiar de manera diferente a
[2:11:15] un proyecto tradicional. En vez de aprobar, por ejemplo, todo el
[2:11:19] alcance por adelantado, nosotros podríamos decidir financiar una
[2:11:22] capacidad estable durante una horizonte de tiempo, por ejemplo, durante un
[2:11:27] trimestre. Eh, yo les colocaba, no creo que no se los mencioné, pero eh nosotros
[2:11:33] hemos hecho proyectos donde dentro del contrato dejamos establecidos hitos de
[2:11:37] pago que van en función del cumplimiento. O sea, independiente que
[2:11:41] el hito de pago número dos esté en un 100% de cumplimiento, si no
[2:11:47] se terminó el hito uno, yo no pago ni el uno ni el dos. Entonces, de alguna
[2:11:52] manera también voy asegurando el las o voy controlando la salida del flujo del
[2:11:59] dinero en función del de laplitud del proyecto, ¿ya? Y no estoy en el fondo
[2:12:06] diciendo, "¿Sabes qué? Yo te pago, eh, porque he visto proveedores que dicen,
[2:12:11] no es que yo te hago el desarrollo, pero tenéis que pagarme antes porque yo tengo
[2:12:14] que pagarle a mi gente. Pero después no lo no los pido nunca
[2:12:18] más." Ya. Entonces, eso es un poco lo que
[2:12:22] tiene que ver el tema por capacidad, ¿ya? Eh,
[2:12:29] en el caso del Outcom, en el fondo eh por objetiva simétrica guían la
[2:12:34] continuidad, o sea, en base a los resultados esperados uno va generando
[2:12:38] flujo eh un flujo adaptativo de de inversión,
[2:12:45] ¿ya? Eh, y la el costos de alguna manera
[2:12:51] tiene que volverse previsible. La idea justamente es que el costo del proyecto
[2:12:57] sea relativamente previsible, pero con la capacidad de repriorizarse
[2:13:02] en función de del trabajo que se va realizando.
[2:13:06] Lo importante es que la flexibilidad de este backlock
[2:13:12] de inversión no elimina el flujo de la responsabilidad. Entonces ahí está la
[2:13:17] importancia de que necesitamos tener outcome bien definidos y métricas que
[2:13:23] justifiquen el hecho de de pagar un desarrollo o de seguir invirtiendo en
[2:13:29] una capacidad de un proyecto que todavía no está terminado a fecha. ¿Ya?
[2:13:36] ¿Alguna duda? Ya, el state funding y opciones reales.
[2:13:49] Eh, básicamente lo que determina es eh definir qué tan útil
[2:13:57] es el lo que estoy realizando en función de un escenario de alta incertidumbre.
[2:14:03] Entonces, esto generalmente se utiliza para los proyectos que son de
[2:14:08] descubrimiento. Cuando yo tengo incertidumbre respecto al escenario y
[2:14:11] tengo que armar proyectos pilotos que me permiten ir armando escenario,
[2:14:16] eh yo en realidad lo que voy haciendo es ir generando inversión en función de
[2:14:22] cada una de estas etapas donde dependiendo del resultado que voy
[2:14:28] teniendo, decido si la siguiente etapa tiene que
[2:14:32] seguir con inversión o de plano detengo esa inversión
[2:14:37] que detenerla significa que básicamente todo eso lo transforma en gasto y eso
[2:14:42] operacionalmente llevarse una inversión a gasto tiene distinto eh tratamiento.
[2:14:47] Un gasto generalmente afecta los estados de resultado al día de hoy. Sin embargo,
[2:14:52] un proyecto que que está avanzando eh no sé, funcionó en el en el Discovery,
[2:14:58] funcionó en el piloto y e hice pago por cada uno de estos, invertí a escala y
[2:15:04] después salió a producción. Si yo en todo esto me gasté 1000
[2:15:09] millones desde el momento en que está en
[2:15:11] producción, yo podría decir, "Okay, esto es una inversión que yo lo voy a activar
[2:15:15] a 5 años. Por lo tanto, dentro de los estados resultados corporativos es algo
[2:15:20] que yo podría depreciar en 60 meses y tiene eh un impacto resultivo en el
[2:15:26] balance. Entonces, también dentro de la
[2:15:29] estrategia de los proyectos está justamente el definir, oye, este
[2:15:34] proyecto que voy a hacer o este descubrimiento que voy a hacer, ¿lo voy
[2:15:38] a activar o lo voy a tirar a gasto? Y ahí vuelvo al hecho de la importancia
[2:15:44] que tiene eh el hecho de poder cuantificar los proyectos de desarrollo
[2:15:49] interno, que también eh antes eh nosotros no lo
[2:15:53] hacíamos, pero también nos dimos cuenta de que independiente que uno esté
[2:15:57] pagando un sueldo eh HH, eh ese proyecto eh como tal se puede
[2:16:06] activar y se puede transformar en un tangible para la empresa.
[2:16:12] Sí, la comparativa eh
[2:16:22] básicamente en el predictivo eh, para el funding, eh, generalmente están las
[2:16:28] estimaciones por proyecto y alcance. En el control uno generalmente lo que
[2:16:33] hace es la evaluación de la línea base en función de la variación.
[2:16:37] En el cambio están los chain requis y en la decisión generalmente está el
[2:16:44] sponsor, ¿verdad? En el en el Ayile, eh en el
[2:16:50] funding, generalmente los presupuestos están orientados a al trabajo por equipo
[2:16:56] y horizonte. Eh, en el control uno va haciendo un
[2:17:01] boom rate o los beneficios mal los beneficios, ¿verdad? El Bull Rind
[2:17:06] finalmente es como las tareas que voy quemando, que voy cumpliendo.
[2:17:11] Eh, los cambios se manejan a través de una repriorización dentro de las
[2:17:14] capacidades, en el fondo una adecuación del backlock
[2:17:19] y la decisión está en el product y el el funding review
[2:17:25] y en el híbrido finalmente se van cambiando estas cosas. Entonces, eh,
[2:17:31] ¿qué es lo importante de esto? Obviamente que lo mismo, cada uno de los
[2:17:38] de las metodologías tienden a definir cierto objetivo.
[2:17:44] Generalmente en el Ayil se se ocupa más para controlar al equipo interno que
[2:17:49] está trabajando en el desarrollo propiamente tal, ¿ya? y que ese ese dato
[2:17:53] se podría transformar perfectamente en un insumo para un predictivo o estar
[2:17:59] conversando en línea con un sistema híbrido donde está entregando
[2:18:02] información constante. Sí.
[2:18:12] Eh, bueno, en esta cadena que ya la hemos visto varias veces, eh, acá lo
[2:18:18] importante es profundizar en quién financia cada eslabón y cuándo dejamos
[2:18:23] de medir. El proyecto suele entregar output, eh,
[2:18:28] que finalmente es una plataforma, una capacidad o una estrategia.
[2:18:33] Pero el outcom ocurre cuando el cambio cuando cambia un comportamiento, la
[2:18:38] adopción, la productividad o el proceso. El beneficio es cuando aparece un
[2:18:43] indicador de de mejora, menor costo, más venta, menor riesgo,
[2:18:47] etcétera. El valor es la contribución neta después de considerar los los
[2:18:53] costos, los riesgos y las prioridades. Y finalmente acá eh ¿qué pasa? Cuando
[2:19:02] uno va a buscar eh inversión eh y a los que están por gerencia pasa
[2:19:11] mucho que cuando uno genera un outcom una plataforma, el costo de esa
[2:19:18] plataforma en muchos casos se imputa a, no sé, ATI
[2:19:24] o si es de comercial se imputa a comercial,
[2:19:28] pero el outcom que es cambiar el comportamiento
[2:19:31] donde a lo mejor está gestión de personas, a lo mejor ese presupuesto
[2:19:35] tengo que ir a buscarlo. Si es que tengo una gerencia de persona, tengo que ir a
[2:19:39] buscarlo a lo mejor a la gerencia de persona.
[2:19:42] Eh, el beneficio a lo mejor tiene que ver con un área de marketing. Si es que
[2:19:47] el área de marketing está dentro de la gerencia comercial, bueno, será un un
[2:19:51] costo que tendrá que asumir la gerencia comercial
[2:19:55] o si hay una gerencia de marketing independiente será de esa gerencia.
[2:20:00] Pero y así sucesivamente. O sea, básicamente acá lo que lo que uno trata
[2:20:04] de hacer es que debería tratar de ojalá distribuir los costos del proyecto
[2:20:09] porque en función de esa distribución también obviamente uno distribuye las
[2:20:14] responsabilidades. Si el costo de del de la gestión del
[2:20:20] cambio eh o del beneficio esperado en función de marketing dependen de
[2:20:26] campañas. Si esas campañas no funcionan, deberían saber a quién en el fondo eh
[2:20:34] poder presionar para realizar los cambios que correspondan y y contra qué
[2:20:38] contrastar. Ya. Ahora, si no hay una estrategia dentro de nuestra empresa, no
[2:20:45] hay una distribución de costo por por gerencia o por unidad de negocio, nada
[2:20:52] de esto no sirve porque finalmente es una cuenta,
[2:20:56] es un mismo saco para todo. Sí, de hecho yo he visto en en no nos pasa a
[2:21:02] nosotros, pero he visto en otras empresas, por ejemplo, yo sé que SAM
[2:21:05] trabaja así, eh
[2:21:09] si bien son gerencias dentro de la misma empresa, cuando Ti presta servicio
[2:21:13] comercial, Ti genera una factura comercial, entonces comercial le paga a
[2:21:18] TI los servicios que les prestó porque contablemente ellos están medidos con
[2:21:28] con presupuestos por gerencia donde tienen que cumplir un presupuesto de
[2:21:32] gasto y de inversión. Entonces, con eso van supliendo
[2:21:37] eh cuando comercial de alguna manera le paga TI, con eso TI va cubriendo los
[2:21:41] costos de su personal. es plata dentro de la misma empresa,
[2:21:45] pero que contablemente se manejan en en cuentas distintas y con eso uno puede ir
[2:21:50] evaluando los comportamiento y la y y finalmente puede eh comparar si la
[2:21:56] gerencia genera o no genera valor, que es lo mismo cuando se hace la
[2:22:00] distribución de costos, cuando uno tiene muchas sucursales a lo largo del país.
[2:22:04] No sé, alguien eh uno de ustedes trabajaba en Falabela, me parece, ¿no?
[2:22:09] Si era Franco, pero si uno trabaja en Falabela
[2:22:13] hace años, hace años, hace años. Ya, pero en Falabela, hasta
[2:22:17] donde yo entiendo, tiene una distribución de costos por sucursales.
[2:22:22] Entonces, finalmente con eso también mid sucursal, no sé, que está en Kilp,
[2:22:28] ¿cuánto es la utilidad de la sucursal de virtue de Kilp versus la sucursal de
[2:22:32] Viña del Mar? Y en función de eso uno también podría decir, "Ah, sabé, la
[2:22:36] puede decir, tengo que cerrarla. o tengo que eventualmente expandirla.
[2:22:42] Entonces es lo mismo en este escenario, cuando uno va ir distribuyendo los
[2:22:46] costos es justamente para hacer una medición de qué tan de qué tanto me
[2:22:50] sirve ese mecanismo. Ya.
[2:22:57] Eh, los beneficios necesitan dueño. Ya.
[2:23:06] El el owner, el benefit owner debe tener la responsabilidad por la realización,
[2:23:16] la autoridad para modificar y también debe tener el horizonte
[2:23:22] suficiente para permanecer después de la transición de un proyecto. ¿Ya?
[2:23:27] Y y acá un poco lo que conversábamos de antes, o sea, en el fondo este horizonte
[2:23:32] a quién le debería preocupar los costos posterior la apuesta de producción
[2:23:37] debiese ser ese beneficit o que debería ser el
[2:23:45] dueño del proceso. No siempre se da. Ya debise ser la misma
[2:23:51] persona, pero son roles distintos. Ya.
[2:23:57] Franco. Y cobrarle. Eso es importante. Un caso
[2:24:01] de fracaso en Fala. Yo me acuerdo, yo no lo vi, pero me lo contaron que querían
[2:24:06] hacer una preventa, ¿no? Casi que cuando vender contra un producto que está en el
[2:24:12] buque, hicieron el desarrollo y no seó nunca.
[2:24:17] Así que ahí alguien debería responder de por qué el proyecto nos generó
[2:24:21] beneficio, no lo usa. Sí, justamente. Y de hecho eh
[2:24:26] generalmente uno tiende a esconder esos casos y sabéis que también es super mala
[2:24:31] práctica porque justamente dentro de la metodología
[2:24:35] uno de los conceptos es aprendamos de los errores.
[2:24:39] Entonces, un error de algo que no surgió efecto en producción también tiene que
[2:24:43] ser medido porque también nos va a servir en mejorar la toma de decisión a
[2:24:47] futuro y no priorizar algo que por no tener un benéficit o no se logra el
[2:24:53] objetivo que uno quiere llegar. Claro.
[2:24:59] Ya. Eh, ahora,
[2:25:04] ¿qué es lo importante de esto? que eh en rigor un PM eh eh o el rol que
[2:25:11] deberíamos cumplir cualquiera de nosotros como jefe de proyectos que
[2:25:15] estamos liderando una una iniciativa tecnológica, es que nosotros no nos
[2:25:19] deberíamos apropiar del beneficio, ¿ya? Eh, porque o si no en el fondo también
[2:25:24] nos recargamos. O sea, muchas veces he escuchado, ah, pero es que el DTI no
[2:25:28] hizo esto, el DTI no hizo esto, lo otro, pero los dueños son otro. Sí, es
[2:25:34] importante y yo creo que acá viene el punto diferenciador de cuando uno está
[2:25:39] bien preparado o no es poder aconsejar, poder acompañar, poder hacer ver las
[2:25:45] cosas. De repente uno diría, "Oye, pero ¿por qué alguien de TI saber la
[2:25:49] institución del centro de costo?" A lo mejor no, pero si lo sabes genera
[2:25:55] un valor diferenciador que finalmente marca una diferencia cuando yo tengo que
[2:25:59] contratar a A o Bona para un proyecto en
[2:26:03] particular. Ya. Entonces, siempre he dicho que los adicionales son los que
[2:26:07] van marcando la diferencia. O sea, yo, por ejemplo, en esta misma
[2:26:12] empresa que les comento, yo le destacaba al gerente general que ellos no tomaban
[2:26:19] solamente el requerimiento y lo ejecutaban, por lo menos nos pasó al
[2:26:22] principio, sino que también te asesoraban.
[2:26:24] Yo creo que eso también es un valor diferencial. O sea, no decir, "Oye, el
[2:26:28] cliente me pidió un 2 tr a un dos tr, pero si es pertinente, tú puedes
[2:26:32] decirle, ya no hagamos tres, pero hagamos cinco." O sea, yo yo valoro que
[2:26:37] que la gente que me provee servicios de ti me haga una asesoría también y no se
[2:26:42] quede solamente como un tomador de pedido.
[2:26:44] Claro, justamente. Y eso y eso un poco lo que lo que busca, bueno, un poco lo
[2:26:50] lo que yo trato de buscar eh traspasar a ustedes también. O sea, si bien se han
[2:26:56] dado cuenta, acá hemos hablado de hartas cosas que son de TI, pero hay otras
[2:27:00] cosas que probablemente no son de TI, pero sí generan un valor adicional a la
[2:27:05] empresa. Y eso es lo que finalmente, a mi juicio convierte a un buen jefe de
[2:27:13] proyecto en un excelente jefe de proyecto, ya el conocer y involucrarse
[2:27:19] en el negocio, no solamente en mi área específica y trabajar como silo.
[2:27:25] Ya. Bueno, un beneficio bien gobernado debe
[2:27:30] ser bien explícito y para eso obviamente tiene que haber un
[2:27:34] registro de los beneficios esperados. Ya. Eh, y acá es super importante eh
[2:27:41] definir eh qué cosas mejora y para quién,
[2:27:46] desde dónde y hasta dónde se realizan las evaluaciones,
[2:27:51] eh quién y cuándo está el mando de cada fase y las dependencias, obviamente,
[2:27:56] para lograr ese beneficio final. Ya. Eh, a modo de ejemplo, si nosotros dentro
[2:28:02] del caso que estamos viendo, eh, salía que la deberíamos reducir el abandono
[2:28:08] desde un 42 a un 25%. Esto no va a ser suficiente si no
[2:28:14] sabemos en qué tramos tenemos que medir. Ya
[2:28:19] tampoco va a ser suficiente si no no sabemos
[2:28:24] para lograr esa baja, qué cosa depende de la experiencia del cliente, qué cosas
[2:28:29] depende del fraude, de la biometría, eh qué cosas depende de los plazos que
[2:28:36] estamos considerando para la puesta en producción del proyecto. Ya hay
[2:28:41] distintos entes que finalmente afectan al propósito final del proyecto, porque
[2:28:48] el proyecto no es solamente sacar la plataforma, ¿verdad?
[2:28:53] Entonces, finalmente, eh y como toda la lo que hemos visto o si un beneficio
[2:28:59] tampoco tiene una línea base de lo que queremos llegar,
[2:29:03] termina siendo una aspiración. Termina siendo una aspiración que no es medible.
[2:29:08] Es un saludo a la bandera que va a sanar bonito para venderlo, pero que podría no
[2:29:14] tener ningún resultado en base al mismo ejemplo que diste, Franco, o sea,
[2:29:18] hicimos una venta de algo que no estaba ya.
[2:29:26] Eh, en esta lámina eh lo más importante es considerar
[2:29:34] la evidencia que la evidencia de beneficios debería permitir cuatro
[2:29:38] decisiones. Ya. Eh, si se dan cuenta, acá se sigue
[2:29:43] entrelazándose todo. O sea, en el fondo, la medición de un beneficio
[2:29:49] debería eh permitirme decidir si yo debo continuar con un proyecto en particular.
[2:29:56] Y para eso significa que yo seguramente me coloqué medición de beneficio en
[2:30:00] etapas tempranas del proyecto. Eh, debería permitirme acelerar cuando
[2:30:07] yo estoy diciendo, "Oye, ¿sabéis qué? Es verdad, si nosotros sacamos 15 días
[2:30:12] antes este producto, vamos a tener mayor impacto porque cambió el objetivo al que
[2:30:17] estábamos apuntando. Tendría que permitirme rediseñar o
[2:30:23] eventualmente decir, sabéis que detengamos esto porque lo vamos a tirar
[2:30:27] a producción. Va a ser solo pérdida y no vamos a generar ningún beneficio
[2:30:32] para la corporación. Ya se lo menciono porque si no cumple nada
[2:30:37] de esto siguen siendo beneficios de salud a la bandera.
[2:30:43] Ya. Y como es común tenemos esta lámina con
[2:30:49] los artefactos para la gestión eh financiera y beneficios, tanto para el
[2:30:53] predictivo, para YIL y para el sistema híbrido.
[2:31:00] Todos esos estos artefactos existen, están disponibles, va a depender de cómo
[2:31:05] lo queremos utilizar y que obviamente esa utilización no sea completar la
[2:31:09] ficha, sino que nos permita tomar decisiones
[2:31:13] en en post de la mejora del proyecto. Ya.
[2:31:17] Y por último, para cerrar, el presupuesto costo real y el forcar son
[2:31:23] señales diferentes que tenemos que entenderlas.
[2:31:26] El TCO y el cash flow amplían la visión más allá del costo de implementación.
[2:31:32] El fondo impedictivo adaptativo e híbrido comprometen recursos y formas
[2:31:37] distintas, ¿ya? Y obviamente tenemos que tener las
[2:31:42] capacidades. Eh, el proyecto debe entregar
[2:31:45] capacidades, beneficios y deben existir owners, tiempos de
[2:31:50] adopción, etcétera, ¿ya? Y la decisión financiera correcta.
[2:31:56] Mira costo futuro, valor futuro y riesgo futuro.
[2:32:04] Y tenemos el caso, nos quedan 2 minutos. Vamos a tratar de de avanzar
[2:32:11] y si lo que no no alcancemos a verlo lo resuelven ustedes. Pero básicamente acá
[2:32:15] tenemos el mismo caso que hemos estado viendo.
[2:32:19] Eh, tenemos la meta original de abandono que era el 25%.
[2:32:23] El piloto actual me dice que la tasa de abandono está en un 31%.
[2:32:27] La conversión de mejora eh de un siete, el fraude cae en un 12,
[2:32:34] el soporte operativo costará más y el benefice owner propone rediseñar el UX
[2:32:41] antes de escalar. ¿Ya? Entonces, básicamente eh si se fijan acá
[2:32:48] el widget inicial eran 900 millones. Actualmente hemos gastado o sea 510
[2:32:55] millones, pero la proyección en el fondo estima
[2:33:00] 1080 millones. O sea, en el fondo independiente que hayamos ahorrado,
[2:33:04] actualmente hayamos ahorrado, hay un incremento del costo final.
[2:33:09] El proveedor biométrico subió su tarifa. El Golif se mantiene en horizonte y el
[2:33:15] costo de salida del proveedor es alto. ¿Quién se la juega con interpretar el
[2:33:24] EAC y principal drive de custom? ¿Tienen clase a las 12:20 ustedes,
[2:33:34] ¿cierto? Sí, a las
[2:33:38] Sí, a las 11:20 empieza la siguiente clase.
[2:33:42] Ya, ya. Mira, vamos así rapidito. O sea, si
[2:33:50] nosotros vemos la parte número uno, eh, si no hacemos cambios
[2:33:57] en base a lo que se dicen la parte de los beneficios, lo que lo que sabemos
[2:34:01] que el proyecto va a salir un 20% más. de lo que está aprobado inicialmente,
[2:34:06] ¿ya? Y eso básicamente es porque hay un
[2:34:10] aumento de la tarifa del proveedor del proveedor de un 18%, ¿verdad?
[2:34:16] Y el soporte operativo costará más caro. Entonces, finalmente, cuando uno hace
[2:34:20] una interpretación debería tratar de transmitir toda esa información en un
[2:34:25] forecast de por qué llegamos a estos 1080 millones,
[2:34:29] ¿verdad? Entonces, finalmente, es decir, esto, el
[2:34:32] problema no es solamente que ya gastamos 510 millones, sino que es decidir si
[2:34:38] aprobamos el hecho de comprometer 570 millones más dado las condiciones de del
[2:34:46] proveedor biométrico y el aumento del soporte operativo.
[2:34:54] Eh, chicos, para no quitarles más tiempo, se los dejo como inquietud para
[2:34:59] que lo revisen ustedes y cualquier duda, eh, quedo atento al correo electrónico
[2:35:05] por si alguien quisiera mandarme algo o preguntarme algo respecto a este
[2:35:09] ejercicio. Ya, como les comento, como les dije, la
[2:35:14] próxima semana tenemos la presentación individual. Ya,
[2:35:19] ya, muchachos, que tengan buen fin de semana. Muchas gracias.
[2:35:23] Gracias, profesor. ¿Usted va a corregir lo del
[2:35:25] aula que quedó para ayer la entrega o para el
[2:35:29] lo revisamos ahora en la mañana, Rogelio, y creo que ya estaba para el 20
[2:35:33] estaba corregido. Ah, ya, ya listo.
[2:35:35] Se corrigió ayer en la tarde. Si, de todas maneras sigue siendo para
[2:35:39] el 27. Si le llega avisando un aviso para hoy día me lo hacen saber, pero en
[2:35:44] la mañana lo revisamos con un par de con un par de ustedes. Estaba Giovan y Iván,
[2:35:51] si no me equivoco, y me parece que ellos también ya lo ven corregido.
[2:35:55] Listo. Gracias. Ya, gracias, profe.
[2:36:01] Ya, que estén bien. Chao. Chao. Chao, profe. Fin. Igual.
