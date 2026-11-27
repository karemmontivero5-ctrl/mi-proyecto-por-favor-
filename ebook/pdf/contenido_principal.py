# -*- coding: utf-8 -*-
"""Contenido del ebook principal «Un día a la vez» (trato: tú).
Formato de párrafos: texto simple; **negrita** permitida. Listas: líneas que empiezan con "- "."""

TITULO = "Un día a la vez"
SUBTITULO = "Constancia, no perfección"
LEMA = "Cuidarte no es un castigo, es un mimo"
MARCA = "Método Constante"

INTRO = {
    "titulo": "Esto no es otra dieta",
    "parrafos": [
        "Si tienes este libro en tus manos, probablemente ya lo intentaste antes. Empezaste un lunes con todas las ganas: comida perfecta, gimnasio, agua, ocho horas de sueño. Y en algún momento, el miércoles o la segunda semana, algo se cortó. Un día cansado, una invitación, un mal momento. Y con eso, todo se vino abajo.",
        "Quiero decirte algo desde la primera página: **no te falta fuerza de voluntad. Te sobra exigencia.** Nos enseñaron que cuidarnos es cambiar todo de golpe, aguantar, prohibirnos cosas y castigarnos cuando fallamos. Ese camino no se sostiene. No para ti, ni para nadie.",
        "Este libro propone lo contrario: pasos chiquitos, todos los días, y un plan claro para volver cada vez que te caigas. Porque te vas a caer. Todos nos caemos. La diferencia no está en no fallar nunca, sino en saber volver.",
        "Acá no vas a encontrar alimentos prohibidos, ni conteo de calorías, ni rutinas imposibles. Vas a encontrar una forma más amable de cuidarte: en tu mente, en tu comida, en tu cuerpo y en tu constancia. Un día a la vez.",
    ],
}

COMO_USAR = {
    "titulo": "Cómo usar este libro",
    "parrafos": [
        "El libro tiene **14 capítulos en 4 partes**, más un **plan de 21 días** al final para arrancar. Puedes leerlo de corrido o de a un capítulo por día. Lo importante no es la velocidad, es que lo apliques.",
        "Cada capítulo trae:",
    ],
    "lista": [
        "**Frase para hoy:** una idea corta para llevar en la cabeza durante el día.",
        "**Recordatorio:** lo más importante del capítulo, en pocas palabras.",
        "**Mini reto:** una acción simple y concreta. Si lo haces, el capítulo cumplió su trabajo.",
        "**Tu mimo:** un pequeño gesto de cuidado para ti. Porque cuidarte también es disfrutar.",
    ],
    "cierre": "Usa el **Tracker de constancia** (tu primer regalo) para marcar cada día que cumples tu mini reto. Ver la racha crecer es uno de los motores más potentes que existen.",
}

PARTES = [
    {"num": "I", "titulo": "La mente primero", "lema": "Donde empieza todo"},
    {"num": "II", "titulo": "Comer sano sin complicarte", "lema": "Sin dietas estrictas"},
    {"num": "III", "titulo": "Moverte", "lema": "En casa o en el gym"},
    {"num": "IV", "titulo": "La constancia como estilo de vida", "lema": "Un día a la vez"},
]

CAPITULOS = [
    # ---------------- PARTE I ----------------
    {"parte": 0, "titulo": "Cuando estás en una etapa triste",
     "frase": "Estar mal no es estar roto. Es estar en proceso.",
     "parrafos": [
        "A veces queremos cuidarnos justo cuando menos energía tenemos. Después de una separación, una pérdida, un cambio grande o una temporada de mucho estrés, lo último que nos sale es pensar en comer mejor o salir a caminar. Y encima nos culpamos por eso.",
        "Lo primero es reconocer dónde estás, sin juzgarte. Estar en una etapa triste no es una falla de carácter. Es una parte de la vida. Y en esos momentos, la meta no es transformarte: es **sostenerte**. Comer algo nutritivo, dormir un poco mejor, salir al sol diez minutos. Eso ya es muchísimo.",
        "Cuando estamos tristes, la mente nos dice: «¿para qué?». Por eso, en esta etapa no esperes tener ganas. Las ganas suelen venir después de la acción, no antes. Un paso chiquito, hecho aunque no tengas ganas, es una forma de decirte: **todavía me importo**.",
        "Y algo muy importante: este libro te acompaña, pero no reemplaza la ayuda profesional. Si la tristeza dura varias semanas, si te cuesta levantarte, dejaste de disfrutar lo que antes te gustaba o sientes que no puedes con esto, **habla con un profesional de la salud mental**. Pedir ayuda es un acto de valentía, no de debilidad.",
     ],
     "alerta": "Si en algún momento tienes pensamientos de hacerte daño, busca ayuda de inmediato: comunícate con los servicios de emergencia o con la línea de ayuda en crisis de tu país, o habla ya mismo con alguien de confianza.",
     "recordatorio": "En una etapa difícil, la meta no es transformarte: es sostenerte, un paso chiquito a la vez.",
     "reto": "Escribe 3 cosas que hiciste hoy, aunque te parezcan mínimas: levantarte, tomar agua, responder un mensaje. Todas cuentan.",
     "mimo": "Abre una ventana, respira hondo cinco veces y deja que entre la luz."},

    {"parte": 0, "titulo": "La motivación se va, los hábitos se quedan",
     "frase": "La motivación te hace empezar. El hábito te hace seguir.",
     "parrafos": [
        "La motivación es como una ola: llega fuerte, te levanta y después se va. Si todo tu plan depende de tener ganas, el plan se termina el día que las ganas se van. Y siempre se van.",
        "Los hábitos funcionan distinto. Un hábito es algo que haces casi sin pensarlo, porque ya es parte de tu día: como lavarte los dientes. No te preguntas si tienes ganas de lavarte los dientes. Simplemente lo haces.",
        "La buena noticia es que los hábitos se construyen. Y se construyen con tres cosas: **algo que te lo recuerde** (una señal), **algo fácil de hacer** (la acción) y **algo que te haga sentir bien después** (la recompensa).",
        "Por ejemplo: «Después de servirme el café (señal), tomo un vaso de agua (acción) y marco una cruz en mi tracker (recompensa)». Así de simple. Cuanto más fácil sea la acción, más probable es que la repitas.",
        "Por eso, en este libro no vamos a buscar la motivación perfecta. Vamos a diseñar hábitos tan chiquitos que puedas hacerlos incluso en tu peor día.",
     ],
     "recordatorio": "No esperes tener ganas. Diseña hábitos tan fáciles que puedas hacerlos sin ellas.",
     "reto": "Elige UN solo hábito para esta semana y escríbelo así: «Después de ______, voy a ______».",
     "mimo": "Prepárate tu bebida favorita y tómala sin pantallas, con calma."},

    {"parte": 0, "titulo": "El poder de empezar pequeño",
     "frase": "Pequeño, pero todos los días.",
     "parrafos": [
        "Cuando queremos cambiar, solemos pensar en grande: «voy a entrenar una hora por día», «no como más harinas». Suena poderoso, pero es frágil. El primer día que no puedas cumplirlo, sentirás que fallaste.",
        "Te propongo la **regla de los 2 minutos**: cualquier hábito nuevo tiene que empezar con una versión que lleve dos minutos o menos. ¿Quieres entrenar? Ponte la ropa de ejercicio y haz una sentadilla. ¿Quieres comer mejor? Agrega una fruta al desayuno. ¿Quieres leer? Lee una página.",
        "Parece demasiado poco, ¿no? Esa es la idea. Lo que estás entrenando no es el músculo ni la dieta: es **la costumbre de aparecer**. Primero te vuelves una persona que aparece todos los días. Después, agrandar el hábito es fácil.",
        "Muchas veces, una vez que empiezas los dos minutos, sigues un rato más. Y si no, igual cumpliste. Ese «igual cumplí» es oro: protege tu racha y tu confianza.",
     ],
     "recordatorio": "Los primeros días no se trata de cuánto haces, sino de no cortar la cadena.",
     "reto": "Haz hoy la versión de 2 minutos de tu hábito. Nada más. Y márcalo en tu tracker.",
     "mimo": "Ponte tu canción favorita mientras haces tu mini reto."},

    {"parte": 0, "titulo": "Qué hacer el día que fallas",
     "frase": "Un mal día no borra tu progreso.",
     "parrafos": [
        "Hablemos claro: vas a fallar. Va a haber días con cumpleaños, cansancio, un antojo enorme o simplemente cero ganas. Eso no es el problema. El problema es lo que pensamos después: «ya fue, arruiné todo, arranco el lunes».",
        "Ese pensamiento es el que realmente corta los hábitos. No el error, sino el abandono que viene después. Por eso, la regla más importante de este libro es: **nunca falles dos veces seguidas**.",
        "Si hoy no hiciste tu mini reto, mañana es sagrado. No tienes que compensar, ni hacer el doble, ni castigarte. Solo volver a la versión más chiquita de tu hábito.",
        "Te ayuda mucho tener un **plan de vuelta** escrito antes de necesitarlo. Por ejemplo: «Si un día como de más, en la próxima comida armo un plato equilibrado y sigo». «Si no entreno, al día siguiente camino diez minutos». Cuando ya sabes qué hacer, no hay drama: hay un siguiente paso.",
        "Y háblate como le hablarías a alguien que quieres. Si esa persona te contara que tuvo un mal día, no le dirías que es un desastre. Le dirías: «no pasa nada, mañana sigues». Date ese mismo trato.",
     ],
     "recordatorio": "Nunca falles dos veces seguidas. Mañana no compensas: solo vuelves.",
     "reto": "Escribe tu plan de vuelta: «Si un día ______, al día siguiente voy a ______».",
     "mimo": "Escríbete una nota amable y pégala donde la veas: «Hoy también cuenta»."},

    # ---------------- PARTE II ----------------
    {"parte": 1, "titulo": "Qué es realmente comer sano",
     "frase": "Comer sano no es comer poco. Es comer mejor.",
     "parrafos": [
        "Hay tanta información sobre alimentación que es fácil confundirse. Un día el enemigo es el pan, otro día la fruta, otro el huevo. Así, comer se vuelve una fuente de culpa en vez de algo que nos nutre y nos da placer.",
        "Comer sano, de verdad, es bastante más simple: **comer mayormente alimentos naturales o poco procesados**, con variedad, en cantidades que te sacien, y dejando lugar para disfrutar.",
        "Comer sano no es comer poco. Si pasas hambre, tarde o temprano el cuerpo te lo va a cobrar con antojos intensos. Tampoco es prohibirte alimentos: lo prohibido se vuelve más deseado.",
        "Una buena guía es pensar en **sumar antes que en restar**. En vez de «no puedo comer esto», pregúntate: «¿qué puedo agregar a esta comida?». Una verdura, una fruta, una fuente de proteína, un vaso de agua. Cuando sumas lo bueno, lo otro se acomoda solo.",
        "Y recuerda: lo que haces la mayor parte del tiempo pesa mucho más que lo que haces de vez en cuando. Una porción de torta en un cumpleaños no define tu salud. Tus hábitos de todos los días, sí.",
     ],
     "recordatorio": "Suma antes de restar: agrega lo bueno y deja que lo demás se acomode.",
     "reto": "Agrega una fruta o una verdura a una de tus comidas de hoy.",
     "mimo": "Come una comida hoy con calma, sin pantallas, saboreando cada bocado."},

    {"parte": 1, "titulo": "Adiós a las dietas estrictas: el método del plato",
     "frase": "Si no lo puedes sostener un año, no es para ti.",
     "parrafos": [
        "Las dietas estrictas suelen funcionar un tiempo y después se abandonan, porque nadie puede vivir para siempre con hambre o con una lista de prohibidos. Por eso te propongo algo que puedas usar toda la vida: **el método del plato**.",
        "Imagina tu plato dividido así:",
     ],
     "lista": [
        "**La mitad: verduras** de colores variados, crudas o cocidas.",
        "**Un cuarto: proteína**, como huevo, pollo, pescado, carne magra, legumbres o queso.",
        "**Un cuarto: carbohidratos**, mejor si son integrales: arroz, papa, batata, fideos, pan o quinoa.",
        "**Un toque de grasa buena**, como aceite de oliva, palta o frutos secos.",
     ],
     "parrafos2": [
        "No necesitas balanza ni contar nada. Solo mirar tu plato. Este modelo se basa en guías de alimentación saludable reconocidas y funciona para casi cualquier comida: un guiso, una ensalada completa, un wok o una tarta con ensalada.",
        "¿Y si un día no sale perfecto? No pasa nada. El objetivo no es la perfección: es que la mayoría de tus platos se parezcan a este. Si tienes una condición de salud o necesidades especiales, consulta con un nutricionista para adaptarlo a ti.",
     ],
     "recordatorio": "Mitad verduras, un cuarto proteína, un cuarto carbohidratos. Sin balanza, sin culpa.",
     "reto": "Arma hoy un plato con el método del plato y sácale una foto.",
     "mimo": "Sírvete en tu plato más lindo. Comer bien también entra por los ojos."},

    {"parte": 1, "titulo": "Antojos, ansiedad y comida emocional",
     "frase": "Pregúntate: ¿tengo hambre o tengo un sentimiento?",
     "parrafos": [
        "Todos comemos por emoción alguna vez: para festejar, para consolarnos, por aburrimiento o por cansancio. No está mal. El problema aparece cuando la comida se vuelve la única forma de manejar lo que sentimos.",
        "Hay una diferencia útil entre los dos tipos de hambre. El **hambre física** aparece de a poco, se calma con casi cualquier comida y te sacia. El **hambre emocional** llega de golpe, pide algo específico (casi siempre dulce o salado) y muchas veces deja culpa.",
        "Cuando sientas un antojo fuerte, prueba la **pausa de 10 minutos**: toma un vaso de agua, respira y pregúntate qué estás sintiendo. ¿Cansancio? ¿Ansiedad? ¿Soledad? ¿Aburrimiento? A veces, nombrarlo ya baja la intensidad.",
        "Si después de los 10 minutos igual lo quieres, cómelo. Sin culpa, con calma, disfrutándolo. Prohibírtelo suele terminar en comer más después. Lo importante es que sea una elección, no un impulso automático.",
        "Y ten a mano otras formas de cuidarte cuando aparezca la emoción: llamar a alguien, salir a caminar, darte una ducha, escribir lo que sientes. La comida puede ser una de tus herramientas, pero no la única.",
     ],
     "recordatorio": "Antes del antojo, una pausa de 10 minutos y una pregunta: ¿qué estoy sintiendo?",
     "reto": "La próxima vez que tengas un antojo fuerte, espera 10 minutos, toma agua y anota qué sentías.",
     "mimo": "Date una ducha tibia y larga, sin apuro."},

    {"parte": 1, "titulo": "Ideas fáciles para cada comida",
     "frase": "Lo simple también nutre.",
     "parrafos": [
        "No necesitas recetas complicadas para comer bien. Estas ideas siguen el método del plato y se preparan con ingredientes de todos los días. En el **Recetario express** tienes 20 recetas paso a paso.",
     ],
     "bloques": [
        ("Desayunos", ["Yogur natural con fruta y avena.", "Tostadas integrales con huevo revuelto y tomate.", "Licuado de banana, leche o bebida vegetal y un puñado de avena.", "Tostada con queso untable y palta."]),
        ("Almuerzos", ["Ensalada completa: hojas, tomate, huevo duro, garbanzos y aceite de oliva.", "Pollo al horno con calabaza y una porción de arroz.", "Tarta de verduras con ensalada fresca.", "Wok de verduras con fideos y carne o tofu."]),
        ("Cenas", ["Tortilla de verduras con ensalada.", "Pescado al horno con brócoli y papa.", "Sopa casera de verduras con legumbres.", "Hamburguesas caseras de lentejas con ensalada."]),
        ("Snacks", ["Una fruta con un puñado de frutos secos.", "Palitos de zanahoria con hummus.", "Yogur natural con semillas.", "Un huevo duro."]),
     ],
     "recordatorio": "Ten siempre a mano 2 o 3 comidas fáciles que te gusten. Son tu salvavidas los días cansados.",
     "reto": "Elige 2 ideas de esta lista para probar esta semana y anota los ingredientes en tu lista del súper.",
     "mimo": "Cocina con música y sin apuro, como si fuera un pequeño ritual."},

    # ---------------- PARTE III ----------------
    {"parte": 2, "titulo": "No necesitas amar el gym para empezar",
     "frase": "El mejor ejercicio es el que vas a repetir.",
     "parrafos": [
        "Si el gimnasio te intimida, te aburre o simplemente no te gusta, tengo una buena noticia: **no lo necesitas para empezar a moverte**. El movimiento que más beneficio te da es el que puedes sostener en el tiempo.",
        "Caminar, bailar en tu casa, andar en bicicleta, subir escaleras, hacer una rutina corta en la sala, nadar. Todo cuenta. Como referencia, la Organización Mundial de la Salud recomienda que los adultos acumulen al menos 150 minutos de actividad moderada por semana. Pero no tienes que llegar ahí el primer día: cada minuto suma.",
        "Elige tu movimiento con dos preguntas: **¿lo disfruto, o al menos no lo odio?** y **¿lo puedo hacer sin mucha logística?** Si la respuesta es sí, ese es tu punto de partida.",
        "Y si algún día quieres probar el gimnasio, perfecto. En el próximo capítulo tienes una rutina para casa y otra para el gym. Lo importante es empezar por algo que te haga sentir bien, no por lo que «se supone» que deberías hacer.",
     ],
     "recordatorio": "Todo movimiento cuenta. Empieza por el que puedas repetir.",
     "reto": "Camina 10 minutos hoy. Puede ser a la vuelta de tu casa, en una pausa o mientras hablas por teléfono.",
     "mimo": "Sal a caminar con tu música o tu podcast favorito."},

    {"parte": 2, "titulo": "Rutina para principiantes",
     "frase": "Tu único rival es quien eras ayer.",
     "parrafos": [
        "Estas rutinas son para empezar desde cero. Hazlas 2 o 3 veces por semana, con un día de descanso en el medio. Antes de empezar, si tienes alguna condición de salud, lesión, embarazo o hace mucho que no te mueves, **consulta con tu médico**.",
        "Empieza siempre con 3 a 5 minutos de entrada en calor: caminar en el lugar, mover los brazos en círculos, girar suavemente los hombros y la cadera.",
     ],
     "bloques": [
        ("Rutina en casa (2 vueltas)", ["Sentadilla a la silla: 10 repeticiones.", "Flexiones apoyando las manos en la pared o en la mesada: 8 a 10.", "Puente de glúteos, boca arriba: 12.", "Plancha con las rodillas apoyadas: 15 a 20 segundos.", "Descanso: 1 minuto entre vueltas."]),
        ("Rutina en el gym (2 vueltas)", ["Prensa de piernas: 10 a 12 repeticiones, con peso liviano.", "Remo en máquina: 10 a 12.", "Press de pecho en máquina: 10 a 12.", "Cinta o bicicleta: 10 minutos a ritmo cómodo.", "Pide ayuda a un profesor del gym para ajustar las máquinas."]),
     ],
     "parrafos2": [
        "Haz los movimientos lentos y controlados. Deberías poder hablar mientras entrenas. Si algo te duele (dolor, no esfuerzo), para. Cada semana puedes sumar una o dos repeticiones. En el regalo **Rutina de 4 semanas** tienes la progresión completa.",
     ],
     "recordatorio": "Lento, controlado y sin dolor. Cada semana, un poquito más.",
     "reto": "Haz la rutina del día 1, aunque sea una sola vuelta.",
     "mimo": "Después de entrenar, estírate 3 minutos y agradécele a tu cuerpo."},

    {"parte": 2, "titulo": "Descanso, sueño y agua",
     "frase": "Descansar también es avanzar.",
     "parrafos": [
        "Solemos pensar en la comida y el ejercicio, y nos olvidamos de dos pilares enormes: el sueño y el agua.",
        "Cuando dormimos poco, el cuerpo pide más energía rápida (sí, ese antojo de dulce), tenemos menos ganas de movernos y nos cuesta más manejar las emociones. Para la mayoría de los adultos se recomiendan **entre 7 y 9 horas de sueño**.",
        "Algunas ideas que ayudan: acostarte y levantarte más o menos a la misma hora, dejar las pantallas 30 minutos antes de dormir, tener la habitación oscura y fresca, y evitar el café por la tarde.",
        "Con el agua, la idea es simple: **toma agua a lo largo del día** y ten siempre una botella cerca. Muchas veces confundimos sed con hambre. La cantidad que necesitas depende de tu cuerpo, el clima y tu actividad; si tienes alguna condición de salud, consulta con tu médico.",
        "Descansar no es perder el tiempo. Es lo que permite que todo lo demás funcione.",
     ],
     "recordatorio": "Dormir bien y tomar agua no son detalles: son la base de todo lo demás.",
     "reto": "Esta noche, deja las pantallas 30 minutos antes de dormir.",
     "mimo": "Prepárate un té de hierbas y lee unas páginas de algo que te guste antes de dormir."},

    # ---------------- PARTE IV ----------------
    {"parte": 3, "titulo": "Cómo armar tu sistema semanal",
     "frase": "No esperes ganas. Ten un plan.",
     "parrafos": [
        "Las metas te dicen a dónde quieres llegar. Los sistemas te dicen qué hacer hoy. Y lo que hace la diferencia son los sistemas.",
        "Una vez por semana (por ejemplo, el domingo), tómate 15 minutos para planificar. Con el **Planificador semanal** de tus regalos es muy fácil:",
     ],
     "lista": [
        "**Comidas:** elige 3 o 4 comidas base para la semana, siguiendo el método del plato.",
        "**Compras:** arma tu lista del súper a partir de esas comidas.",
        "**Movimiento:** decide qué días y a qué hora te vas a mover. Anótalo como una cita.",
        "**Tu hábito:** confirma cuál es el mini hábito de la semana.",
        "**Tu mimo:** agenda también algo lindo para ti.",
     ],
     "parrafos2": [
        "Si puedes, cocina algo el domingo para tener comida lista algunos días. Cuando llegas con cansancio y ya hay algo sano preparado, la decisión se toma sola.",
        "Y no te olvides: el plan está para ayudarte, no para castigarte. Si la semana se complica, ajústalo. Un plan flexible que cumples vale más que uno perfecto que abandonas.",
     ],
     "recordatorio": "15 minutos de plan el domingo te ahorran 7 días de improvisar.",
     "reto": "Completa tu planificador para esta semana: comidas, compras, movimiento y un mimo.",
     "mimo": "Agenda una cita contigo: un café, un paseo o un rato de lectura."},

    {"parte": 3, "titulo": "Medir el progreso más allá de la balanza",
     "frase": "El progreso no siempre se ve en el espejo. Se siente.",
     "parrafos": [
        "La balanza es solo un número, y además engañoso: varía por el agua, las hormonas, la sal o la hora del día. Si solo miras ese número, es fácil desanimarte justo cuando estás avanzando.",
        "Te propongo mirar otras señales, que muchas veces cambian antes:",
     ],
     "lista": [
        "¿Tienes más energía durante el día?",
        "¿Duermes mejor?",
        "¿Te cuesta menos subir escaleras o caminar?",
        "¿Comes con menos culpa y más tranquilidad?",
        "¿Te sientes mejor con tu ropa?",
        "¿Cuántos días seguidos lleva tu racha?",
     ],
     "parrafos2": [
        "Una vez por semana, responde estas preguntas en una libreta o en tu diario. Vas a ver cómo, de a poco, la lista se llena de pequeñas victorias.",
        "El cambio real casi nunca es espectacular de un día para el otro. Es silencioso, acumulado, y un día te das cuenta de que ya eres otra persona.",
     ],
     "recordatorio": "Mide cómo te sientes, no solo cuánto pesas.",
     "reto": "Anota 3 cambios que notaste estas semanas, además del peso.",
     "mimo": "Ponte esa ropa que te hace sentir bien, aunque no haya ningún motivo especial."},

    {"parte": 3, "titulo": "Tu nuevo yo: identidad y amor propio",
     "frase": "No te cuidas porque te odias. Te cuidas porque te quieres.",
     "parrafos": [
        "Durante mucho tiempo, cuidarnos fue sinónimo de castigarnos: «tengo que bajar esto», «no puedo comer aquello», «tengo que entrenar porque me veo mal». Desde ese lugar, nada dura mucho.",
        "El cambio más profundo de este método no está en la comida ni en el ejercicio. Está en **cómo te ves a ti**. Cada vez que haces tu mini reto, estás votando por una nueva identidad: la de una persona que se cuida.",
        "Por eso, en vez de «quiero bajar de peso», prueba decir: «soy una persona que se cuida». En vez de «tengo que entrenar», «soy alguien que se mueve». No es magia: es que cuando cambias cómo te defines, tus decisiones empiezan a seguir esa definición.",
        "Y trátate con amor en el camino. Celebra lo chiquito. Perdónate rápido. Cuidarte no es un castigo por cómo estás hoy: es un regalo para la persona que vas a ser mañana. **Cuidarte es un mimo.**",
     ],
     "recordatorio": "Cada mini reto es un voto por la persona que quieres ser.",
     "reto": "Completa la frase y escríbela donde la veas todos los días: «Soy una persona que ______».",
     "mimo": "Regálate algo que te haga bien: una flor, un libro, un rato para ti."},
]

PLAN_21 = {
    "titulo": "Tu plan de 21 días para arrancar",
    "intro": "Este plan te ayuda a arrancar, no a hacerlo todo perfecto. Cada día tiene un solo mini reto. Márcalo en tu tracker cuando lo cumplas. Si un día no puedes, recuerda la regla: nunca falles dos veces seguidas. Y cuando termines el día 21… sigues. Un día a la vez.",
    "semanas": [
        ("Semana 1 · La mente primero", [
            "Lee la introducción y los capítulos 1 y 2. Escribe 3 cosas que hiciste hoy.",
            "Elige tu primer hábito: «Después de ______, voy a ______».",
            "Haz tu hábito en su versión de 2 minutos.",
            "Repite tu hábito de 2 minutos y márcalo en el tracker.",
            "Escribe tu plan de vuelta para el día que falles.",
            "Haz tu hábito y anota cómo te sentiste después.",
            "Repasa tu semana: ¿cuántos días marcaste? Celebra cada uno.",
        ]),
        ("Semana 2 · Comer mejor", [
            "Lee los capítulos 5 y 6. Agrega una fruta o verdura a una comida.",
            "Arma un plato con el método del plato.",
            "Toma un vaso de agua antes de cada comida.",
            "Practica la pausa de 10 minutos ante un antojo.",
            "Elige 2 recetas fáciles y arma tu lista del súper.",
            "Cocina una de las recetas que elegiste.",
            "Come una comida con calma, sin pantallas, disfrutándola.",
        ]),
        ("Semana 3 · Moverte y sostenerlo", [
            "Lee el capítulo 9. Camina 10 minutos.",
            "Haz una vuelta de la rutina para principiantes.",
            "Deja las pantallas 30 minutos antes de dormir.",
            "Camina 15 minutos o haz dos vueltas de la rutina.",
            "Completa tu planificador para la semana que viene.",
            "Anota 3 cambios que notaste, además del peso.",
            "Escribe: «Soy una persona que ______». ¡Terminaste tus 21 días!",
        ]),
    ],
}

CARTA = {
    "titulo": "Carta para el día que quieras rendirte",
    "parrafos": [
        "Si estás leyendo esto, quizás hoy fue uno de esos días. De los que pesan. De los que te hacen pensar que no vale la pena, que siempre te pasa lo mismo, que mejor empezar el lunes.",
        "Quiero que sepas algo: **un mal día no borra todo lo que hiciste**. Cada mini reto cumplido sigue ahí. Cada vez que elegiste cuidarte sigue contando.",
        "No tienes que compensar nada mañana. No tienes que hacer el doble. Solo tienes que dar un paso chiquito, el más chiquito que puedas. Tomar un vaso de agua. Caminar cinco minutos. Escribir una línea.",
        "No tienes que hacerlo perfecto. Solo tienes que volver.",
        "Un día a la vez. Hoy también cuenta.",
    ],
    "firma": "Con cariño, Método Constante",
}

AVISO = ("Este libro tiene fines informativos y motivacionales. No reemplaza la consulta con médicos, "
         "nutricionistas, profesionales del ejercicio ni de la salud mental. Ante cualquier condición de salud, "
         "embarazo, lesión o duda, consulta con un profesional antes de cambiar tu alimentación o tu actividad física.")
