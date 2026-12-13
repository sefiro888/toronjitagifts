# -*- coding: utf-8 -*-
"""Datos de Toronjita Gifts: negocio, servicios, reseñas y fotos.
Las fotos se nombran por su número en assets/ig (000-422). procesar_medios.py
genera img/f/<n>.webp (grande) e img/t/<n>.webp (miniatura)."""

NEGOCIO = {
    "nombre": "Toronjita Gifts",
    "lema": "Algo más que un regalo",
    "tel": "653 100 635",
    "tel_link": "+34653100635",
    "wa": "34653100635",
    "email": "toronjitagifts@gmail.com",
    "dir": "Rúa Padre Don Rúa, 3",
    "cp": "36203 Vigo, Pontevedra",
    "zona": "Plaza de España · Casablanca",
    "horario": "Lunes a viernes · 10:00 – 20:30",
    "horario_corto": "L–V 10:00–20:30",
    "ig": "https://www.instagram.com/toronjitagifts/",
    "fb": "https://www.facebook.com/toronjita.gifts/",
    "tt": "https://www.tiktok.com/@toronjitagiftsyglobos",
    "th": "https://www.threads.com/@toronjitagifts",
    "maps": "https://www.google.com/maps/search/?api=1&query=Toronjitagifts+Globos+y+Regalos+Vigo",
    "lat": 42.2320557,
    "lng": -8.7191018,
    "google_nota": "5,0",
    "google_n": 11,
    "seguidores": "2.200",
    "creaciones": 423,
    "desde": 2020,
}

# ---------------------------------------------------------------------------
# Reseñas reales de Google (nombres acortados)
# ---------------------------------------------------------------------------
RESENAS = [
    {"n": "Maite D.", "t": "Mil gracias. Trato impecable, ideas y sugerencias perfectas. Entrega en tiempo y forma. Súper recomendable.", "tema": "Bouquet Minions · aniversario de bodas"},
    {"n": "Lobelly", "t": "Siempre han acertado con los detalles. Esta vez les pedí que fueran parte de una sorpresa y la verdad, 10 de 10: muy atentos con todo y lograron el cometido.", "tema": "Pedida de madrina"},
    {"n": "Edward C.", "t": "Gran trabajo a la hora de elaborar un set de temática Minions para un aniversario. Resultado maravilloso, trato muy cordial y atento durante todo el proceso.", "tema": "Set temático"},
    {"n": "Mónica J.", "t": "Gracias por entender lo que quería. Pedí una taza con el mapa de Venezuela, chuches venezolanas y globos y fue más espectacular de lo que imaginé.", "tema": "Regalo personalizado"},
    {"n": "Ferymar O.", "t": "Encantada con mi arreglo, tal cual como lo pedí. La recomendaría al 100 %, la atención es espectacular. Todo perfecto.", "tema": "Regalo temático Lakers"},
    {"n": "Carla B.", "t": "Súper atentos: aun siendo de última hora me atendió súper bien. Responsables, puedes confiar.", "tema": "Encargo urgente"},
    {"n": "Carolina H.", "t": "Excelente, la recomiendo al 100 %. Todo lo que hace es precioso. Te deseo muchísimos éxitos.", "tema": "Detalle de cumpleaños"},
    {"n": "Lis R.", "t": "Buena calidad y cumple con el objetivo. ¡Gracias por alegrar las fechas importantes!", "tema": "Fechas especiales"},
    {"n": "Mónica V.", "t": "Muy lindos los detalles de cada regalo.", "tema": "Regalos"},
]

# ---------------------------------------------------------------------------
# Proceso real (lo cuenta ella en su serie "Lo que no se ve")
# ---------------------------------------------------------------------------
PROCESO = [
    ("Planificación", "Me cuentas para quién es, qué le gusta, la fecha y el presupuesto. Si hace falta, te propongo ideas."),
    ("Diseño", "Boceto colores, tamaños, textos y tipografías. Preparo los archivos de vinilo para personalizar."),
    ("Modificaciones", "Ajustamos juntas lo que quieras: un color, una frase, un detalle más. Hasta que sea justo lo que imaginabas."),
    ("Materiales", "Selecciono globos de látex premium, foil y burbuja, flores, chocolates, cajas y todo lo que lleve tu sorpresa."),
    ("Producción", "Corto, vinilo, inflo y modelo. Aquí está la técnica: que los números no se giren, que el helio aguante, que todo cuadre."),
    ("Montaje", "Ensamblo la pieza o la monto en el lugar del evento, teniendo en cuenta sol, viento y espacio."),
    ("Revisión final", "Repaso cada lazo y cada globo antes de entregarlo. Y después, lo mejor: ver la cara de quien lo recibe."),
]

# ---------------------------------------------------------------------------
# Ocasiones (carrusel horizontal "Momentos")
# ---------------------------------------------------------------------------
MOMENTOS = [
    ("Cumpleaños", "Números gigantes, nombre y colores favoritos. Del primer añito a los 100.", 217, "bouquets-de-globos.html"),
    ("Nacimientos", "Bienvenidas con osito, globo aerostático o ropita englobada.", 214, "regalos-englobados.html"),
    ("Comuniones y bautizos", "Pedestales, centros de mesa, arcos y recuerdos a juego.", 260, "decoracion-de-eventos.html"),
    ("Aniversarios", "Bodas de oro, dos meses juntos o 25 años: cada historia merece su detalle.", 45, "cajas-y-regalos-personalizados.html"),
    ("Enamorados", "Dulce Corazón, rosas y chocolates para decir te quiero sin palabras.", 213, "dulce-corazon-y-chocolates.html"),
    ("Desayunos sorpresa", "Una bandeja brunch en la puerta: el mejor comienzo de día.", 294, "bandejas-brunch.html"),
    ("Inauguraciones", "Columnas y escaparates que hacen que la calle se pare a mirar.", 89, "escaparates-e-inauguraciones.html"),
    ("Fechas del año", "Día de la Madre, del Padre, Pascua, Halloween y Navidad.", 211, "fechas-especiales.html"),
]

# ---------------------------------------------------------------------------
# Envíos a distancia (historias reales de sus publicaciones)
# ---------------------------------------------------------------------------
DISTANCIA = [
    ("EE. UU.", "Un abuelo piloto dio la bienvenida a su nieta París, recién nacida en Vigo, con un bouquet personalizado.", 86),
    ("Venezuela", "Un padre envió desde Caracas un regalo a su pequeña en Galicia, “porque la distancia no es barrera”.", 265),
    ("Colombia", "Luis Felipe hizo llegar un presente de amor a la señora Mery en España, otra vez.", 223),
    ("EE. UU.", "Una hija abrió el mes de las flores con un ramo para su madre en Vigo.", 343),
]

# ---------------------------------------------------------------------------
# Servicios: 8 gajos del pomelo
# ---------------------------------------------------------------------------
SERVICIOS = [
    {
        "id": "bouquets",
        "slug": "bouquets-de-globos.html",
        "nombre": "Bouquets de globos",
        "corto": "Bouquets",
        "icono": "globo",
        "color": "#FF2D62",
        "claim": "No es un globo con helio. Es una forma de decir: pensé en ti.",
        "resumen": "Ramos de globos personalizados con nombre, edad y colores. Con helio o con base, con flores en distorsión o globo burbuja.",
        "hero": 144, "hero2": 141, "hero3": 233,
        "titulo_h1": "Bouquets de globos",
        "script": "que hablan por ti",
        "intro": [
            "Un bouquet de globos convierte cualquier rincón en el protagonista de la celebración. Pero no hablamos de unos globitos hinchados: cada pieza se diseña para una persona concreta, con su nombre, su edad, sus colores favoritos y ese guiño que solo entiende ella.",
            "Trabajamos con globos de látex premium, foil y globos burbuja que personalizamos con vinilo de alta precisión. Los números se unen y se fijan para que la edad nunca se gire ni se lea al revés, los adornamos con lazos y flores de globo y los dejamos listos para sorprender, decorar y salir guapísimos en todas las fotos.",
        ],
        "opciones": [
            ("Bouquet con números", "Números gigantes metalizados unidos entre sí para que la edad se lea siempre bien orientada, sobre una base orgánica de globos.", 55),
            ("Globo burbuja personalizado", "Globo transparente con nombre, frase o fecha en vinilo, rodeado de globos de colores y detalles a juego.", 54),
            ("Bouquet Premium con flores", "Nuestra pieza más exclusiva: globo burbuja con flores gigantes en distorsión. El factor WOW para un cumpleaños inolvidable.", 244),
            ("Ramillete de helio", "Racimo de globos con helio para regalar, perfecto para nacimientos, aniversarios o simplemente para alegrar el día.", 76),
            ("Temáticos", "Minions, Spiderman, dinosaurios, safari, Halloween, fútbol o los Lakers: si le apasiona, lo convertimos en globos.", 79),
            ("Mini bouquets de mesa", "Pequeños centros para mesas dulces y banquetes que dan color sin quitar protagonismo a la tarta.", 10),
        ],
        "detalles": [
            ("Los números no se giran", "Unimos los dos dígitos y los fijamos: la edad queda junta, bien orientada y bonita en todas las fotos."),
            ("Vinilo de alta precisión", "Nombres, fechas y frases cortadas a medida, con la tipografía que elijas."),
            ("Látex premium", "Colores más intensos, acabados satinados o cromados y mayor duración."),
            ("Fácil de transportar", "Un bouquet decora cualquier sitio: casa, restaurante, oficina o la habitación del hospital."),
        ],
        "galeria": [9, 21, 30, 31, 39, 40, 56, 78, 80, 115, 142, 143, 144, 184, 231, 243, 245, 279, 280, 291, 39, 32],
        "faq": [
            ("¿Cuánto dura un bouquet con helio?", "Depende del tipo de globo: los de foil y burbuja aguantan varios días e incluso semanas; el látex con helio luce perfecto el día del evento y los siguientes. Te explicamos los cuidados al entregarlo (lejos del sol directo, la calefacción y los objetos punzantes)."),
            ("¿Puedo elegir colores, nombre y frase?", "Claro, es lo que lo hace único. Según disponibilidad de colores te proponemos combinaciones y tú decides el texto, la tipografía y los detalles."),
            ("¿Con cuánta antelación lo pido?", "Lo ideal es con unos días, sobre todo en fechas señaladas como el Día de la Madre o San Valentín, donde las plazas se agotan. Aun así, escríbenos aunque sea de última hora: si podemos, lo hacemos."),
            ("¿Lo lleváis a domicilio?", "Sí, entregamos en Vigo y alrededores, en casa, en la oficina, en un restaurante o donde quieras dar la sorpresa. También puedes recogerlo."),
            ("¿Puedo encargarlo desde otro país?", "Sí. Muchos clientes nos escriben desde Venezuela, Colombia o Estados Unidos para sorprender a alguien en Vigo. Pagas cómodamente y nosotros nos encargamos de todo."),
            ("¿Hacéis bouquets sin helio?", "Sí, con base: aguantan más, no se vuelan y son perfectos para decorar una mesa o un rincón durante días."),
        ],
        "resena": 0,
    },
    {
        "id": "englobados",
        "slug": "regalos-englobados.html",
        "nombre": "Regalos englobados",
        "corto": "Englobados",
        "icono": "burbuja",
        "color": "#FF5CA8",
        "claim": "Tu regalo, dentro de un globo transparente. Primero sorprende, luego se abre.",
        "resumen": "Peluches, ropita de bebé, flores o chocolates introducidos dentro de un globo burbuja decorado. Pura magia para nacimientos y baby showers.",
        "hero": 240, "hero2": 241, "hero3": 214,
        "titulo_h1": "Regalos englobados",
        "script": "pura magia",
        "intro": [
            "El regalo englobado es esa sorpresa que se queda mirando todo el mundo: un globo transparente con el regalo dentro, decorado con globos, lazos y el nombre de quien lo recibe. Primero emociona por fuera; después, al abrirlo, sigue sorprendiendo.",
            "Podemos englobar casi cualquier cosa: un peluche, la primera ropita del bebé que eligió la abuela, flores, chocolates, un detalle de comunión o la pregunta más importante: ¿quieres ser mi novio? Tú nos traes la idea (o el regalo) y nosotras hacemos la magia.",
        ],
        "opciones": [
            ("Bienvenida al bebé", "Osito, chupete gigante de globo y el nombre del recién nacido. El regalo estrella de nacimientos y baby showers.", 75),
            ("Englobado de ropita", "Nos traes la ropita o el regalo que elegiste y lo convertimos en una pieza única para el bebé.", 67),
            ("Primera Comunión", "Globo burbuja con detalles en blanco, dorado o el color de la celebración, con su nombre.", 77),
            ("Globo aerostático", "Cesta con peluche o chuches y globo burbuja: una bienvenida que vuela sola.", 59),
            ("¿Quieres ser mi novio/a?", "La pregunta escrita en el globo y la sorpresa dentro. Imposible decir que no.", 61),
            ("Para cualquier ocasión", "Cumpleaños, aniversarios, despedidas o recuperación: englobamos lo que quieras.", 240),
        ],
        "detalles": [
            ("Englobamos tu regalo", "Puedes traernos tu propio regalo o dejar que lo elijamos según la ocasión."),
            ("Personalizado con vinilo", "Nombre, fecha de nacimiento o frase, en el color que combine."),
            ("Decoración a juego", "Base, lazos y flores de globo con los colores de la celebración."),
            ("Recuerdo para siempre", "Muchas familias guardan el globo como recuerdo del primer día."),
        ],
        "galeria": [68, 153, 154, 155, 181, 213, 215, 242, 307, 309, 336, 341, 66, 86, 240, 214],
        "faq": [
            ("¿Qué se puede englobar?", "Peluches, ropita de bebé, flores, chocolates, juguetes pequeños, botellas, figuras… Si cabe por la boquilla del globo burbuja, casi seguro que se puede. Pregúntanos por tu idea."),
            ("¿Puedo llevaros mi propio regalo?", "Sí. Nos lo traes, lo englobamos y lo decoramos con los colores que elijas. Es una forma preciosa de presentar un regalo que ya compraste."),
            ("¿Se puede sacar el regalo después?", "Sí, el globo se abre por arriba. Hay quien lo saca enseguida y quien lo deja dentro como decoración."),
            ("¿Cuánto dura el globo?", "El globo burbuja es resistente y mantiene la forma durante bastante tiempo si se guarda lejos del sol y de fuentes de calor."),
            ("¿Lo entregáis en el hospital?", "Sí, hemos llevado detalles al Hospital Álvaro Cunqueiro. Consulta antes las normas de la planta (algunas no permiten globos de látex)."),
        ],
        "resena": 1,
    },
    {
        "id": "eventos",
        "slug": "decoracion-de-eventos.html",
        "nombre": "Decoración de eventos",
        "corto": "Eventos",
        "icono": "arco",
        "color": "#4BE81E",
        "claim": "Arcos, guirnaldas orgánicas y mesas dulces que hacen que todo el mundo saque el móvil.",
        "resumen": "Cumpleaños, comuniones, bautizos, baby showers, bodas de oro, prebodas y reencuentros. Diseño, montaje y desmontaje en Vigo y alrededores.",
        "hero": 166, "hero2": 260, "hero3": 278,
        "titulo_h1": "Decoración de eventos",
        "script": "con globos",
        "intro": [
            "Una decoración con globos bien hecha cambia por completo un salón, un jardín o un restaurante. Diseñamos ambientes con guirnaldas orgánicas, arcos, columnas, photocalls, pedestales de bienvenida, centros de mesa y mesas dulces adaptados a tu temática y a tu estilo.",
            "Detrás de cada montaje hay técnica y mucha preparación. Antes de empezar analizamos el lugar, la hora del evento, la exposición al sol, el viento y la temperatura, porque el calor puede reventar globos en menos de una hora. Por eso nos formamos constantemente: para elegir los materiales adecuados y que tu decoración luzca de principio a fin.",
        ],
        "opciones": [
            ("Arcos y guirnaldas orgánicas", "Composiciones con globos de varios tamaños, flores y hojas que enmarcan la mesa, la entrada o el photocall.", 260),
            ("Photocall y fondos", "Aros, paneles, luces y cortinas con globos para que todas las fotos del día salgan de revista.", 190),
            ("Columnas y pedestales", "Pedestales de bienvenida personalizados y columnas para entradas, escenarios y pasillos.", 268),
            ("Mesa dulce y centros", "Centros de mesa con globos, mini bouquets y detalles para la mesa dulce y el banquete.", 274),
            ("Comuniones y bautizos", "Pedestales con su nombre, carrito de recuerdos, centros y arcos en tonos suaves.", 270),
            ("Al aire libre", "Prebodas, jardines y terrazas: diseño pensado para el sol, el viento y el entorno.", 49),
        ],
        "detalles": [
            ("Estudiamos el espacio", "Medidas, accesos, horario y luz. Nada se improvisa el día del evento."),
            ("Preparadas para exteriores", "Materiales y técnicas de montaje seguras frente a sol, viento y calor."),
            ("Tu temática, tu paleta", "Safari, selva, campestre, elegante, infantil… y tus colores exactos."),
            ("Montaje y desmontaje", "Llegamos, montamos y, si lo necesitas, volvemos a recogerlo todo."),
        ],
        "galeria": [87, 22, 70, 135, 137, 139, 165, 166, 167, 180, 191, 194, 252, 253, 259, 262, 267, 269, 272, 275, 276, 278, 285, 236, 50, 43],
        "casos": [
            ("Bodas de oro de Puri y José", "Hotel Mondariz Balneario", "Decoración completa con mesa dulce para 50 años de amor."),
            ("Bodas de oro", "Hotel Attica 21 Samil", "Celebración de los padres de Patri, con vistas a la ría."),
            ("Primera Comunión de Alicia", "Restaurante Rocamar, Baiona", "Arco orgánico, pedestales y mesa en rosa y verde."),
            ("Comunión de Sofía Valentina", "Hotel Pazo Los Escudos", "Pedestal de bienvenida, centros de mesa y carrito de recuerdos."),
            ("Comunión de Marta", "Pazo da Escola", "Decoración en jardín en rosa, blanco y oro."),
            ("Preboda de Diana y Adrián", "O Peirao de Alcabre", "Montaje exterior junto al mar, adaptado al sol del verano."),
            ("Xuntanza Maristas · 25 años", "Vigo", "Guirnalda orgánica elegante en granate, oro y blanco."),
        ],
        "faq": [
            ("¿Con cuánta antelación reservo la fecha?", "Para comuniones, bodas y eventos grandes, cuanto antes mejor: la temporada de comuniones se llena rápido. Para cumpleaños, con una o dos semanas suele bastar. Escríbenos y te confirmamos disponibilidad."),
            ("¿Os desplazáis fuera de Vigo?", "Sí, trabajamos en Vigo y alrededores: Baiona, Mondariz, Samil, Alcabre, Nigrán, Redondela… Consúltanos tu ubicación y te indicamos si hay suplemento por desplazamiento."),
            ("¿Se puede decorar al aire libre en verano?", "Sí, pero hay que planificarlo bien. Elegimos materiales y horarios de montaje según el sol, el viento y la temperatura para que la decoración aguante todo el evento."),
            ("¿Cómo funciona el presupuesto?", "Nos cuentas fecha, lugar, número de invitados, temática y colores (si tienes fotos de inspiración, mejor). Con eso te preparamos un diseño y un presupuesto sin compromiso."),
            ("¿Os encargáis de la mesa dulce?", "Decoramos la mesa dulce con globos, mini bouquets, pedestales y detalles personalizados. Pregúntanos qué elementos necesitas."),
            ("¿Hacéis el desmontaje?", "Sí, si lo necesitas volvemos al terminar el evento para recogerlo todo."),
        ],
        "resena": 2,
    },
    {
        "id": "negocios",
        "slug": "escaparates-e-inauguraciones.html",
        "nombre": "Escaparates e inauguraciones",
        "corto": "Negocios",
        "icono": "tienda",
        "color": "#FFC21A",
        "claim": "¿Quieres que tu escaparate haga que todo el mundo se pare a mirar? Hagamos que hablen de ti.",
        "resumen": "Escaparatismo con globos para tiendas, cafeterías y restaurantes, aperturas, aniversarios de marca y campañas de Halloween o Navidad.",
        "hero": 145, "hero2": 167, "hero3": 89,
        "titulo_h1": "Escaparates e inauguraciones",
        "script": "para negocios",
        "intro": [
            "Un local con una buena ambientación se nota desde la acera. Diseñamos escaparates, fachadas y entradas con globos para tiendas, cafeterías, restaurantes y empresas de Vigo, pensadas para atraer miradas, generar fotos y, sobre todo, clientes.",
            "Acompañamos inauguraciones, aniversarios de marca y campañas de temporada: la calabaza bailarina de Halloween, telarañas y murciélagos para tu vitrina, photocalls navideños o columnas con los colores de tu marca. Te preparamos un diseño a medida y un presupuesto sin compromiso.",
        ],
        "opciones": [
            ("Inauguraciones", "Columnas y arcos con los colores y el nombre de tu marca para un gran comienzo.", 179),
            ("Escaparates de temporada", "Halloween, Navidad, San Valentín, rebajas… tu vitrina, la más comentada de la calle.", 14),
            ("Figuras gigantes", "Calabaza bailarina, arañas, personajes y figuras de globo que reciben a tus clientes.", 12),
            ("Aniversarios de marca", "Celebra tus años con tu equipo y tus clientes como se merece.", 146),
            ("Photocall corporativo", "Fondos con globos y luces para eventos de empresa y redes sociales.", 208),
            ("Eventos solidarios", "Decoraciones con mensaje, como la columna con la bandera de Galicia que donamos para una iniciativa benéfica.", 64),
        ],
        "detalles": [
            ("Diseño con tu marca", "Colores corporativos, logotipo en vinilo y estilo de tu local."),
            ("Montaje fuera de horario", "Instalamos cuando mejor le venga a tu negocio para no molestar a tus clientes."),
            ("Pensado para redes", "Rincones fotografiables que tus clientes comparten (y te etiquetan)."),
            ("Campañas todo el año", "Te avisamos de cada temporada para que tu escaparate nunca se quede atrás."),
        ],
        "galeria": [89, 13, 14, 12, 145, 146, 177, 178, 193, 234, 227, 64, 65, 63, 209, 208],
        "casos": [
            ("Tostón Bistró", "CC Vialia, Vigo", "Columnas de globos en negro, blanco y amarillo para su inauguración."),
            ("Pan para todos", "Vigo", "Decoración para celebrar su 10.º aniversario."),
            ("Rosendo Brunch", "Vigo", "Columnas con su nombre para el primer aniversario."),
            ("Sensus by Ana", "Vigo", "Primer aniversario de una joven emprendedora."),
            ("Alium", "Vigo", "Arco en naranja, negro y blanco para su entrada."),
            ("Gallery Selfie Vigo", "Vigo", "Decoración para los 50 de Antonio."),
        ],
        "faq": [
            ("¿Cuánto dura un escaparate de globos?", "Depende de la ubicación (sol directo, calefacción) y de los materiales. En interior, bien elegidos, lucen perfectos durante días o semanas. Te asesoramos para que la campaña dure lo que necesitas."),
            ("¿Podéis incluir nuestro logotipo?", "Sí, personalizamos globos con vinilo con tu logotipo, nombre o mensaje promocional."),
            ("¿Montáis fuera del horario comercial?", "Sí, nos adaptamos para instalar antes de abrir o después de cerrar."),
            ("¿Hacéis facturas para empresa?", "Sí, trabajamos con negocios y empresas. Pídenos presupuesto con los datos de tu local."),
            ("¿Qué necesitáis para el presupuesto?", "Fotos o medidas del escaparate o espacio, la fecha, los colores de tu marca y la idea o campaña. Con eso preparamos un diseño a medida."),
        ],
        "resena": 5,
    },
    {
        "id": "brunch",
        "slug": "bandejas-brunch.html",
        "nombre": "Bandejas brunch y desayunos",
        "corto": "Brunch",
        "icono": "bandeja",
        "color": "#FF7A2E",
        "claim": "Si empiezas el día así… ya ganaste el día.",
        "resumen": "Tablas dulces y saladas con quesos, embutidos, fruta y chocolates, presentadas como regalo. Todas llevan tarjeta y globo personalizado de obsequio.",
        "hero": 271, "hero2": 284, "hero3": 250,
        "titulo_h1": "Bandejas brunch",
        "script": "y desayunos sorpresa",
        "intro": [
            "¿Te imaginas empezar el día recibiendo una bandeja así? Nuestras bandejas brunch combinan lo mejor de lo dulce y lo salado: quesos, embutidos, frutas frescas, frutos secos, chocolates y pequeños caprichos, colocados con mimo para que entren por los ojos antes que por la boca.",
            "Son el regalo perfecto para un cumpleaños, un aniversario, el Día de la Madre o del Padre, o simplemente para compartir con amigos en la piscina, la playa o el campo. Y un detalle de la casa: todas llevan de obsequio una tarjeta y un globo personalizado.",
        ],
        "opciones": [
            ("Bandeja pequeña", "Para disfrutarla sin compartir con nadie: ideal para mamá, papá o un capricho propio.", 37),
            ("Bandeja para compartir", "El equilibrio perfecto entre dulce y salado para un plan con amigos.", 82),
            ("Desayuno sorpresa", "Bollería, fruta, zumo y detalles para empezar el día de alguien especial.", 53),
            ("Tablas de verano", "Para llevar a la piscina, la playa o el campo. Te la llevamos donde quieras.", 25),
            ("Brunch de cumpleaños", "Con globo de la edad, tarjeta y velas: una celebración en una bandeja.", 81),
            ("Recupérate pronto", "Fruta fresca, frutos secos y bombones sin azúcar con globos que alegran la habitación.", 112),
        ],
        "detalles": [
            ("Tarjeta y globo de regalo", "Todas las bandejas incluyen tarjeta y globo personalizado sin coste extra."),
            ("Producto fresco", "Montamos cada bandeja el mismo día de la entrega."),
            ("A tu gusto", "Dinos si hay alergias, si es sin azúcar o si le encanta algo en especial."),
            ("Entrega a domicilio", "Llevamos tu bandeja por todo Vigo, a primera hora si es un desayuno."),
        ],
        "galeria": [24, 25, 26, 81, 82, 83, 108, 110, 123, 124, 125, 136, 198, 199, 200, 250, 271, 282, 283, 294, 36, 90],
        "faq": [
            ("¿Qué lleva una bandeja brunch?", "Una selección dulce y salada: quesos, embutidos, frutas de temporada, frutos secos, chocolates, galletas y otros caprichos. La composición varía según el tamaño y lo que prefieras."),
            ("¿Podéis adaptarla a alergias o sin azúcar?", "Sí, avísanos al hacer el pedido. Ya hemos preparado cajas con bombones sin azúcar, por ejemplo."),
            ("¿A qué hora la entregáis?", "Acordamos contigo la franja. Para desayunos sorpresa intentamos que llegue a primera hora."),
            ("¿Con cuánta antelación la pido?", "Lo ideal es pedirla con antelación, sobre todo en fechas como el Día de la Madre, del Padre o San Valentín."),
            ("¿El globo y la tarjeta tienen coste?", "No, todas las bandejas llevan de obsequio una tarjeta y un globo personalizado."),
        ],
        "resena": 7,
    },
    {
        "id": "corazon",
        "slug": "dulce-corazon-y-chocolates.html",
        "nombre": "Dulce Corazón y chocolates",
        "corto": "Dulce Corazón",
        "icono": "corazon",
        "color": "#FF1744",
        "claim": "Nuestro producto más pedido. Para decir te quiero con un chasquido de dedos.",
        "resumen": "Corazones de chocolates con rosas, ramos de bombones y cestas para expresar amor, cariño y gratitud en cualquier ocasión.",
        "hero": 201, "hero2": 205, "hero3": 74,
        "titulo_h1": "Dulce Corazón",
        "script": "el más pedido",
        "intro": [
            "El Dulce Corazón es, desde hace años, nuestro producto más pedido: un corazón elaborado con chocolates y delicadas rosas rojas, perfecto para expresar amor, cariño o gratitud. Un regalo dulce, elegante y lleno de detalles que siempre arranca una sonrisa.",
            "Puedes completarlo con lo que quieras: copas, una botella de vino o cava, un peluche, un globo con mensaje… Y si buscas otro formato, también hacemos ramos de chocolates, cestas de rosas y bombones, y combinaciones para aniversarios, cumpleaños o para pedir perdón.",
        ],
        "opciones": [
            ("Dulce Corazón clásico", "Corazón de chocolates con rosas rojas y lazo. El original.", 74),
            ("Corazón con globo", "Con globo de corazón personalizado con vuestra frase: “Dos meses juntos merecen algo más”.", 35),
            ("Ramo de chocolates", "Un ramo para conquistar, ideal para acompañar una tarjeta regalo.", 34),
            ("Rosas, cava y chocolate", "Cesta de rosas con botella y bombones para aniversarios y celebraciones.", 223),
            ("Caja de rosas y bombones", "Corazón con rosas eternas y bombones dorados: elegante y para siempre.", 356),
            ("Ramo eclipse", "Rosas, chocolates y globo burbuja en un ramo que hace que nadie pueda mirar hacia otro lado.", 47),
        ],
        "detalles": [
            ("Hecho a mano", "Cada corazón se monta pieza a pieza, chocolate a chocolate."),
            ("Añade lo que quieras", "Copas, vino, cava, peluche, aceitunas… lo personalizamos contigo."),
            ("Para cualquier ocasión", "San Valentín, aniversario, cumpleaños o para decir lo siento."),
            ("Pedido en un momento", "Escríbenos por WhatsApp y lo tienes listo para entregar en Vigo."),
        ],
        "galeria": [74, 33, 34, 35, 72, 126, 201, 202, 203, 304, 356, 47, 128, 223, 238, 293, 29, 52],
        "faq": [
            ("¿Qué chocolates lleva?", "Combinamos bombones y chocolatinas de marcas conocidas (Raffaello, Kinder, Ferrero, KitKat…) según el diseño. Si tiene una favorita, dínoslo."),
            ("¿Las rosas son naturales?", "Trabajamos con rosas naturales y también con rosas eternas o de jabón según el modelo. Te indicamos las opciones al hacer el pedido."),
            ("¿Puedo añadir una botella o copas?", "Sí, podemos incluir vino, cava, copas personalizadas o cualquier detalle extra."),
            ("¿Lo enviáis fuera de Vigo?", "Hemos enviado regalos a A Coruña y otros puntos de España. Pregúntanos por tu destino."),
            ("¿Cuánto tiempo antes lo encargo?", "Con un día suele ser suficiente; en San Valentín te recomendamos reservar con más antelación."),
        ],
        "resena": 4,
    },
    {
        "id": "cajas",
        "slug": "cajas-y-regalos-personalizados.html",
        "nombre": "Cajas y regalos personalizados",
        "corto": "Cajas sorpresa",
        "icono": "regalo",
        "color": "#2FD36B",
        "claim": "Personalizar no es solo poner un nombre. Es crear algo único para una persona única.",
        "resumen": "Surprise Box, Gift Box y Wood Box a medida, tazas, botellas y copas personalizadas, regalos temáticos y detalles para preboda, amistad o perdón.",
        "hero": 188, "hero2": 264, "hero3": 186,
        "titulo_h1": "Cajas y regalos",
        "script": "personalizados",
        "intro": [
            "Cuando ves un regalo personalizado terminado, solo ves el resultado. Lo que no se ve son las horas de diseño, las pruebas, los cambios y la preparación de cada material. Nuestras cajas sorpresa se crean desde cero escuchando todo lo que nos cuentas de esa persona: lo que le gusta, su color favorito, sus manías y sus pasiones.",
            "La gracia está en abrirla: la sorpresa no es solo recibirla, sino ir descubriendo cada detalle uno a uno. Tazas, botellas y copas grabadas, chuches de su país, la camiseta de su equipo, una sartén con todo lo necesario para estrenarla… Si lo puedes imaginar, lo podemos meter en una caja.",
        ],
        "opciones": [
            ("Surprise Box", "Caja que se abre y despliega mensajes, fotos y detalles. La sorpresa empieza al destaparla.", 28),
            ("Wood Box y cestas", "Cajas de madera y cestas con flores, bombones, vino, cava o lo que quieras.", 52),
            ("Regalos temáticos", "Baloncesto, fútbol, series o su país: una caja que es puro él o ella.", 91),
            ("Bodas y prebodas", "Nombres y fecha del “sí, quiero”, copas grabadas o el kit para estrenar la sartén.", 46),
            ("Amistad y perdón", "Cajas “Gracias por vuestra amistad” o “10 razones para que me perdones”.", 29),
            ("Tazas, copas y botellas", "Personalización con nombre, frase o diseño para acompañar cualquier regalo.", 266),
        ],
        "detalles": [
            ("Diseño desde cero", "Te enseñamos la propuesta y ajustamos hasta que sea justo lo que querías."),
            ("Llenas o vacías", "Puedes pedir solo la caja personalizada y llenarla tú."),
            ("Globo a juego", "Añade un globo personalizado para rematar la sorpresa."),
            ("A domicilio", "Llegamos hasta la puerta de quien lo recibe, en Vigo y alrededores."),
        ],
        "galeria": [45, 91, 28, 27, 29, 36, 46, 60, 62, 73, 186, 188, 246, 247, 248, 264, 266, 121, 169, 52, 157, 162],
        "faq": [
            ("¿Cómo encargo una caja personalizada?", "Escríbenos por WhatsApp contándonos para quién es, la ocasión, qué le gusta y tu presupuesto. Te enviamos una propuesta y la ajustamos contigo."),
            ("¿Puedo poner fotos y mensajes?", "Sí, incluimos fotos, tarjetas, sobres con mensajes y textos personalizados dentro y fuera de la caja."),
            ("¿Personalizáis tazas, copas y botellas?", "Sí, con nombre, frase, fecha o diseño. Son el complemento perfecto para aniversarios y bodas."),
            ("¿Y si quiero meter mis propios objetos?", "Perfecto: nos los traes y los integramos en la presentación."),
            ("¿Cuánto tarda?", "Depende de la personalización. Para cajas sencillas, un par de días; para piezas con muchos detalles, mejor con algo más de margen."),
        ],
        "resena": 3,
    },
    {
        "id": "fechas",
        "slug": "fechas-especiales.html",
        "nombre": "Fechas especiales",
        "corto": "Fechas",
        "icono": "calendario",
        "color": "#FF9A1F",
        "claim": "Cada fecha del calendario tiene su sorpresa. Reserva con tiempo: las plazas vuelan.",
        "resumen": "San Valentín, Día del Padre, Pascua, Día de la Madre, comuniones, Halloween y Navidad: colecciones de temporada con reserva anticipada.",
        "hero": 209, "hero2": 132, "hero3": 3,
        "titulo_h1": "Fechas especiales",
        "script": "todo el año",
        "intro": [
            "Hay fechas que no se pueden olvidar, y para cada una preparamos una colección especial. Bolitas navideñas con tu foto favorita, conejos de Pascua de globo rellenos de chuches, regalos de Día de la Madre con globo personalizado, osito y bombones, bouquets de Halloween para los peques en vez de caramelos…",
            "Son nuestras semanas de más trabajo, así que abrimos reservas con antelación y las plazas son limitadas. Si ya sabes a quién quieres sorprender, escríbenos pronto y te guardamos tu detalle.",
        ],
        "temporadas": [
            ("San Valentín", "14 de febrero", "Dulce Corazón, rosas, ositos y globos de corazón para decir te quiero.", 306),
            ("Día del Padre", "19 de marzo", "Bandejas brunch, cubos con cervezas y globos con su nombre.", 121),
            ("Pascua", "marzo · abril", "Conejitos de globo rellenos de chuches. Siempre un éxito.", 111),
            ("Día de la Madre", "primer domingo de mayo", "Globo personalizado, osito, vela aromática, bombones y la Promo Estrella de 85 cm.", 99),
            ("Comuniones", "abril · junio", "Pedestales, centros y regalos englobados con su nombre.", 77),
            ("Halloween", "31 de octubre", "Bouquets de brujas y calaveras, regalos de miedo y escaparates.", 16),
            ("Navidad", "diciembre", "Bolitas navideñas con tu foto, photocall navideño y renos de chocolate.", 3),
        ],
        "opciones": [
            ("Bolita navideña con foto", "Convierte esa fotografía que tanto quieres en una bolita para el árbol. Un recuerdo para cada Navidad.", 3),
            ("Promo Día de la Madre", "Bouquet mediano de 85 cm con la frase que elijas: “Mamá, eres mi estrella favorita”.", 106),
            ("Conejos de Pascua", "Conejitos de globo rellenos de chuches para regalar originalidad a los peques.", 113),
            ("Bouquet de Halloween", "¡Abracadabra! Sorprende a tu peque con un bouquet de brujas en vez de chuches.", 16),
            ("Regalo Día del Padre", "Caja “Te queremos papá” con sus cervezas, snacks y globos.", 121),
            ("San Valentín", "Ositos, corazones y chocolates: los detalles que más se piden en febrero.", 306),
        ],
        "detalles": [
            ("Reservas anticipadas", "Abrimos reservas semanas antes. Las plazas son limitadas."),
            ("Recogida o entrega", "Puedes recogerlo o te lo llevamos a domicilio en Vigo."),
            ("Mensaje a elegir", "Te proponemos frases o escribimos la tuya en el globo."),
            ("Colecciones nuevas", "Cada temporada estrenamos diseños: síguenos para no perdértelos."),
        ],
        "galeria": [3, 5, 207, 208, 209, 210, 211, 212, 93, 94, 95, 96, 97, 98, 100, 101, 113, 138, 140, 15, 16, 17, 117, 118],
        "faq": [
            ("¿Cuándo abrís reservas de cada temporada?", "Normalmente unas semanas antes de cada fecha. Lo anunciamos en Instagram; si nos escribes por WhatsApp te avisamos en cuanto abramos."),
            ("¿Puedo cambiar los colores del diseño de temporada?", "Sí, según disponibilidad. Te ofrecemos las combinaciones posibles."),
            ("¿Entregáis el mismo día de la fecha?", "Sí, organizamos rutas de entrega por Vigo para que llegue el día señalado. Reserva con tiempo para asegurarte franja."),
            ("¿Las bolitas navideñas llevan cualquier foto?", "Sí, nos envías la foto por WhatsApp y la convertimos en tu bolita personalizada."),
        ],
        "resena": 6,
    },
]

SERV_POR_ID = {s["id"]: s for s in SERVICIOS}

# Fotos para la galería general de la portada (las mejores, variadas)
GALERIA_HOME = [263, 105, 87, 24, 84, 74, 89, 22, 45, 41, 59, 244, 260, 190, 91, 3, 270, 82, 233, 14, 166, 75, 213, 49]

# Collage del hero de la portada (burbujas)
HERO_HOME = [166, 144, 205, 271, 201, 260, 206, 240]
# Fotos para la portada premium (alta resolución)
CIERRE = 167
# Otras fotos sueltas (línea de tiempo, sobre)
EXTRA = [405, 355, 343, 64, 87, 206, 166]

# Foto de la fundadora (portadas de su serie "Lo que no se ve")
FUNDADORA = [1, 2, 0]
