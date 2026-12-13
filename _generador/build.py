# -*- coding: utf-8 -*-
"""Genera todas las páginas de Toronjita Gifts (versión 2 · premium).
    python -I _generador/build.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos import (NEGOCIO as N, SERVICIOS, RESENAS, PROCESO, MOMENTOS,  # noqa: E402
                   DISTANCIA, GALERIA_HOME, HERO_HOME, FUNDADORA, CIERRE)
from plantilla import (esc, wa, foto, foto_h, ia, video, ico, titulo, gajo_svg, sello, estrellas,  # noqa: E402
                       temporada, pagina, schema_negocio, DOMINIO, HOJA_SVG, rueda_svg, gajo_path)
from mapa import mapa_svg  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def escribir(nombre, html):
    with open(os.path.join(RAIZ, nombre), "w", encoding="utf-8") as f:
        f.write(html)
    print("·", nombre, f"{len(html) // 1024} KB")


# ---------------------------------------------------------------------------
# Bloques reutilizables
# ---------------------------------------------------------------------------
def cintas():
    a = ["Bouquets de globos", "Regalos englobados", "Decoración de eventos", "Escaparates", "Bandejas brunch", "Dulce Corazón", "Cajas sorpresa", "Comuniones", "Baby showers", "Inauguraciones"]
    b = ["Algo más que un regalo", "Hecho a mano en Vigo", "Detalles que enamoran", "Desde cualquier país", "5,0 en Google"]
    sep = '<i aria-hidden="true"><img src="img/gajo.svg" alt="" width="30" height="30"></i>'

    def pista(lst, s):
        sp = "".join(f"<span>{esc(x)}</span>{s}" for x in lst)
        return f'<div class="cinta-pista">{sp}</div><div class="cinta-pista" aria-hidden="true">{sp}</div>'
    return f'<div class="cintas" aria-hidden="true"><div class="cinta c1">{pista(a, sep)}</div><div class="cinta c2">{pista(b, "<b>✦</b>")}</div></div>'


def galeria(nums, alt_base, tope=13):
    lista = list(dict.fromkeys(nums))[:tope]
    patron = {0: "g-xl", 5: "g-alto", 8: "g-ancho", 11: "g-alto"}
    bts = "".join(
        f'<button type="button" class="{patron.get(i, "")}" data-full="img/f/{n}.webp" data-cursor="Ver" aria-label="Ampliar foto {i + 1}" style="--i:{i}">{foto(n, f"{alt_base} — creación de Toronjita Gifts {i + 1}", grande=i in patron)}</button>'
        for i, n in enumerate(lista))
    ig = (f'<a class="g-ig" href="{N["ig"]}" target="_blank" rel="noopener" data-cursor="Abrir">'
          f'<span class="g-ig-n">+400</span><span class="g-ig-t">creaciones más en <em>Instagram</em></span>'
          f'<span class="g-ig-b">{ico("ig")} @toronjitagifts</span></a>')
    return f'<div class="galeria mosaico rv">{bts}{ig}</div>'


def globos(cls="globos"):
    """Acentos de globo agrupados en el perímetro para no tapar el titular."""
    datos = [  # (left %, top %, tamaño px, color, profundidad, retardo)
        (89, 11, 72, "oro", .7, -1), (95, 21, 42, "carmesi", .5, -3), (87, 30, 52, "fucsia", .4, -5),
        (6, 79, 45, "coral", .35, -2), (14, 86, 34, "oro", .25, -4), (84, 83, 40, "rosa", .3, -6)]
    gl = "".join(
        f'<span class="globo {c}" data-prof="{d}" style="left:{x}%;top:{y}%;--t:{t}px;--d:{r}s"><i></i></span>'
        for x, y, t, c, d, r in datos)
    return f'<div class="{cls}" aria-hidden="true">{gl}</div>'


def frase_xl():
    """Tres promesas en grande, solo tipografía."""
    filas = [("01", "Cada", "detalle", "cuenta.", "Del lazo al último globo, todo se mira con lupa."),
             ("02", "Cada", "sorpresa", "se recuerda.", "Pensada para que a quien la recibe se le quede grabada."),
             ("03", "Cada", "celebración", "es única.", "Nada de plantillas: cada encargo se diseña desde cero.")]
    f = "".join(f'''<div class="fx-fila rv"><span class="fx-n">{n}</span><div><p class="fx-t">{a} {b} <em>{c}</em></p><p class="fx-s">{d}</p></div></div>''' for n, a, b, c, d in filas)
    return f'''<section class="sec frase-xl" aria-label="Nuestra filosofía">
  <div class="cont">
    <p class="eti rv">Nuestra filosofía</p>
    <div class="fx-lista">{f}</div>
    <p class="fx-pie rv"><span class="fx-linea"></span>Toronjita Gifts · Vigo · desde 2020<span class="fx-linea"></span></p>
  </div>
</section>'''


def faq_html(items):
    return '<div class="faq">' + "".join(
        f'<details class="rv"><summary><span class="fq-n">{i + 1:02d}</span>{esc(q)}<span class="mas" aria-hidden="true"></span></summary><div class="resp"><p>{esc(a)}</p></div></details>'
        for i, (q, a) in enumerate(items)) + "</div>"


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def bloque_faq(items, eti="Dudas frecuentes", t="Preguntas", m="con respuesta", sec_cls=""):
    return f'''<section class="sec {sec_cls}" id="preguntas">
  <div class="cont faq-g">
    <div class="faq-izq">{titulo(eti, t, m, "¿No encuentras lo que buscas? Escríbenos y te respondemos en el día.")}
      <a class="btn btn-osc rv" href="{wa("¡Hola Toronjita! Tengo una duda 🍊")}" target="_blank" rel="noopener">{ico("wa")} Preguntar por WhatsApp</a></div>
    {faq_html(items)}
  </div>
</section>'''


def resenas_html():
    def card(r):
        return (f'<article class="resena"><div class="r-top">{estrellas()}<span class="r-g">Google</span></div><p>“{esc(r["t"])}”</p>'
                f'<footer><span class="av" aria-hidden="true">{r["n"][0]}</span><span><b>{esc(r["n"])}</b><small>{esc(r["tema"])}</small></span></footer></article>')
    cs = "".join(card(r) for r in RESENAS)
    return f'<div class="resenas"><div class="resenas-pista">{cs}<div style="display:contents" aria-hidden="true">{cs}</div></div></div>'


def cierre(titulo_c="¿Preparamos tu", em="sorpresa?", texto="Escríbenos por WhatsApp con la ocasión, la fecha y lo que te gustaría. Te respondemos con ideas y presupuesto sin compromiso.", servicio="", n=CIERRE):
    q = f"?servicio={servicio}" if servicio else ""
    src_ia = ia("cierre")
    fondo = f'<img src="{src_ia}" alt="" loading="lazy">' if src_ia else foto_h(n, "", lazy=True)
    return f'''<section class="cierre">
  <div class="cierre-bg" aria-hidden="true">{fondo}</div>
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont cierre-in">
    {sello("Hecho a mano en Vigo ✦ Algo más que un regalo ✦ ", '<img src="img/sellos/sello-toronjita.webp" alt="" loading="lazy">')}
    <p class="eti eti-claro rv">Hablemos</p>
    <h2 class="h2 rv">{titulo_c} <em>{em}</em></h2>
    <p class="lead rv">{texto}</p>
    <div class="botones rv"><a class="btn btn-grad" href="{wa()}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")} Escribir por WhatsApp</a><a class="btn btn-glass" href="contacto.html{q}">{ico("lapiz")} Pedir presupuesto</a></div>
    <div class="cierre-datos rv"><a href="tel:{N["tel_link"]}">{ico("tel")} {N["tel"]}</a><span>{ico("reloj")} {N["horario"]}</span><span>{ico("pin")} {N["dir"]}, Vigo</span></div>
  </div>
</section>'''


def siguenos():
    redes = [
        ("ig", "Instagram", N["ig"], "@toronjitagifts", "Fotos y vídeos de nuestras creaciones"),
        ("fb", "Facebook", N["fb"], "toronjita.gifts", "Novedades y eventos"),
        ("tt", "TikTok", N["tt"], "@toronjitagiftsyglobos", "Vídeos del proceso, de cerca"),
    ]
    items = "".join(
        f'<a class="sig-card rv r-{k}" href="{u}" target="_blank" rel="noopener" style="--d:{i}">'
        f'<span class="sig-ico">{ico(k)}</span>'
        f'<span class="sig-txt"><small>{n}</small><b>{h}</b><span>{d}</span></span>'
        f'<span class="sig-go">{ico("flecha")}</span></a>'
        for i, (k, n, u, h, d) in enumerate(redes))
    return f'''<section class="sec noche sig-sec" id="siguenos">
  <div class="aurora suave" aria-hidden="true"></div>
  <div class="cont">
    <div class="cab-sec">{titulo("Síguenos", "Acompáñanos", "en redes")}</div>
    <div class="sig-grid">{items}</div>
  </div>
</section>'''


def armar():
    ocas =["Cumpleaños", "Aniversario", "Nacimiento / baby shower", "Comunión / bautizo", "San Valentín", "Día de la Madre / Padre", "Inauguración", "Recupérate pronto", "Porque sí"]
    chips_o = "".join(f'<label class="chip-o"><input type="checkbox" name="ocasion" value="{o}"><span>{o}</span></label>' for o in ocas)
    chips_q = "".join(f'<label class="chip-o"><input type="checkbox" name="que" value="{s["id"]}" data-n="{esc(s["nombre"])}"><span>{ico(s["icono"])} {esc(s["corto"])}</span></label>' for s in SERVICIOS)
    ent = "".join(f'<label class="chip-o"><input type="radio" name="entrega" value="{e}"><span>{e}</span></label>' for e in ["A domicilio en Vigo", "Recojo yo", "Montaje en el evento", "Lo encargo desde fuera"])
    return f'''<section class="sec noche" id="armar-sec">
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont">
    <div class="armar-cab">{titulo("Diseña tu sorpresa", "Cuéntanos tu idea", "en un minuto", "Marca lo que buscas y te abrimos WhatsApp con el mensaje ya escrito. Sin compromiso: te respondemos con ideas y presupuesto.")}</div>
    <div class="armar">
      <form class="armar-form rv" id="armar" onsubmit="return false">
        <div class="paso-f"><p><i>01</i> ¿Qué celebramos?</p><div class="chips">{chips_o}</div></div>
        <div class="paso-f"><p><i>02</i> ¿Qué te gustaría?</p><div class="chips">{chips_q}</div></div>
        <div class="paso-f"><p><i>03</i> ¿Cómo lo entregamos?</p><div class="chips">{ent}</div></div>
        <div class="paso-f" style="margin:0"><p><i>04</i> Los detalles</p>
          <div class="campos">
            <div class="campo"><label for="a-para">¿Para quién es?</label><input id="a-para" name="para" placeholder="Mi madre, Lucas (5 años)…"></div>
            <div class="campo"><label for="a-fecha">Fecha</label><input id="a-fecha" name="fecha" type="date"></div>
            <div class="campo"><label for="a-col">Colores o temática</label><input id="a-col" name="colores" placeholder="Rosa y dorado, Minions…"></div>
            <div class="campo"><label for="a-nom">Tu nombre</label><input id="a-nom" name="nombre" autocomplete="given-name"></div>
            <div class="campo ancho"><label for="a-idea">Tu idea (opcional)</label><textarea id="a-idea" name="idea" rows="3" placeholder="Le encantan los girasoles y el chocolate negro…"></textarea></div>
          </div>
        </div>
      </form>
      <aside class="ticket rv" aria-live="polite">
        <div class="ticket-cab"><span class="ticket-ico">{gajo_svg(False)}</span><div><small>Resumen</small><h3>Tu sorpresa</h3></div></div>
        <ul></ul>
        <a class="btn btn-wa btn-full" id="armar-enviar" href="{wa()}" target="_blank" rel="noopener">{ico("wa")} Enviar por WhatsApp</a>
        <p class="nota">Cada creación es a medida: el precio depende del tamaño y los detalles. Te enviamos presupuesto sin compromiso.</p>
      </aside>
    </div>
  </div>
</section>'''


PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'


def tlf_video(n, codigo, alt, cita, local):
    """Marco de teléfono con la portada del reel y botón de play. Al pulsar, se ve el vídeo con sonido:
    video/<local>.mp4 si existe; si no, el reel original de Instagram incrustado."""
    src = video(local)
    return f'''<div class="marco-tlf tlf-video rv" data-reel="{codigo}" data-src="{src}">
  <div class="tlf-pantalla">{foto(n, alt, grande=True)}
    <button class="tlf-play" type="button" aria-label="Reproducir el vídeo con sonido"><span class="tp-ico">{PLAY}</span><span class="tp-txt">Ver vídeo<small>con sonido</small></span></button>
  </div>
  <div class="cita">{cita}</div>
</div>'''


def hero_bg(n, alt, nombre_ia=""):
    """Fondo de cabecera: vídeo o imagen IA si existen; si no, la foto de Instagram en alta."""
    src = ia(nombre_ia) if nombre_ia else ""
    if src:
        return f'<img src="{src}" alt="{esc(alt)}" fetchpriority="high">'
    return foto_h(n, alt)


# ---------------------------------------------------------------------------
# PORTADA
# ---------------------------------------------------------------------------
NOMBRES_HERO = {166: "Arco orgánico · Celebración en Vigo", 144: "Bouquet Corona · 25 años", 205: "Ramo de flores de globo",
                271: "Tabla brunch · Vigo", 201: "Dulce Corazón", 260: "Comunión · Arco pastel", 206: "Flores cromadas · Evento", 240: "Osito englobado"}


def hero_cine():
    vid = video("portada")
    slides = []
    if ia("portada-hero"):
        slides.append(f'<figure class="slide"><img src="{ia("portada-hero")}" alt="Decoración de Toronjita Gifts" fetchpriority="high"></figure>')
    for k, n in enumerate(HERO_HOME[:6]):
        slides.append(f'<figure class="slide" data-nombre="{esc(NOMBRES_HERO.get(n, ""))}">{foto_h(n, NOMBRES_HERO.get(n, "Creación de Toronjita Gifts"), lazy=k > 0)}</figure>')
    if vid:
        slides = [f'<figure class="slide"><video src="{vid}" autoplay muted loop playsinline></video></figure>']
    dots = "".join(f'<button type="button" aria-label="Foto {i + 1}"><i></i></button>' for i in range(len(slides)))

    return f'''<section class="hero-cine" data-hero>
  <div class="slides" aria-hidden="true">{"".join(slides)}</div>
  <div class="velo" aria-hidden="true"></div>
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont hero-in">
    {temporada()}
    <h1 class="hero-h1"><span class="ln"><span>Algo más</span></span><span class="ln"><span>que un <em>regalo.</em></span></span></h1>
    <div class="hero-pie">
      <div class="hero-txt">
        <p class="lead">Bouquets de globos, regalos englobados, decoraciones y detalles <b>diseñados a mano en Vigo</b> para que celebres sin complicarte. Tú nos cuentas, nosotras hacemos la magia.</p>
        <div class="botones">
          <a class="btn btn-grad" href="{wa()}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")} Cuéntanos tu idea</a>
          <a class="btn btn-glass" href="#servicios">Ver servicios {ico("flecha")}</a>
        </div>
      </div>
      <div class="hero-lado">
        <div class="hero-nombre"><small>Ahora viendo</small><b class="hn-txt">{esc(NOMBRES_HERO[HERO_HOME[0]])}</b></div>
        <div class="hero-dots">{dots}</div>
      </div>
    </div>
    {hero_datos()}
  </div>
  {sello("Hecho a mano en Vigo ✦ Algo más que un regalo ✦ ")}
</section>'''


def hero_datos(cls="hero-datos"):
    return f'''<div class="{cls}">
      <a href="#resenas"><b>5,0</b>{estrellas()}<small>Google</small></a>
      <span><b>+400</b><small>creaciones</small></span>
      <span><b>{N["desde"]}</b><small>sorprendiendo</small></span>
      <span class="hd-scroll">Desliza <i></i></span>
    </div>'''


def botones_hero():
    return (f'<div class="botones"><a class="btn btn-grad" href="{wa()}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")} Cuéntanos tu idea</a>'
            f'<a class="btn btn-glass" href="#servicios">Ver servicios {ico("flecha")}</a></div>')


def hero_galeria():
    """B · Columnas de fotos que suben y bajan sin parar."""
    cols = [[144, 240, 271, 213, 233], [166, 205, 201, 231, 217], [260, 206, 284, 241, 214]]
    html = "".join(
        '<div class="hb-col">' + "".join(f'<figure>{foto(n, "", grande=True, lazy=False)}</figure>' for n in c * 2) + "</div>"
        for c in cols)
    return f'''<section class="hero-b" data-hero>
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont hb-in">
    <div class="hb-txt h-anim">
      {temporada()}
      <h1 class="hero-h1"><span class="ln"><span>Detalles</span></span><span class="ln"><span>que <em>enamoran.</em></span></span></h1>
      <p class="lead">Bouquets de globos, regalos englobados, decoraciones y sorpresas <b>diseñadas a mano en Vigo</b>. Tú nos cuentas para quién es; nosotras lo convertimos en algo que no se olvida.</p>
      {botones_hero()}
      {hero_datos("hero-datos hd-mini")}
    </div>
    <div class="hb-cols" aria-hidden="true">{html}</div>
  </div>
</section>'''


def hero_arco():
    """C · Marfil luminoso con una gran foto en arco y polaroids flotando."""
    fotos = [166, 144, 205, 260, 201, 240]
    slides = "".join(f'<figure class="slide">{foto_h(n, NOMBRES_HERO.get(n, ""), lazy=k > 0)}</figure>' for k, n in enumerate(fotos))
    if ia("portada-arco"):
        slides = f'<figure class="slide"><img src="{ia("portada-arco")}" alt="Decoración de Toronjita Gifts"></figure>' + slides
    return f'''<section class="hero-c" data-hero>
  <div class="hc-luz" aria-hidden="true"></div>
  <div class="cont hc-in">
    <div class="hc-txt h-anim">
      {temporada()}
      <h1 class="hero-h1"><span class="ln"><span>Algo más</span></span><span class="ln"><span>que un</span></span><span class="ln"><span><em>regalo.</em></span></span></h1>
      <p class="lead">Bouquets de globos, regalos englobados, decoraciones y detalles <b>diseñados a mano en Vigo</b> para que celebres sin complicarte.</p>
      {botones_hero()}
      {hero_datos("hero-datos hd-mini")}
    </div>
    <div class="hc-arte">
      <div class="hc-arco">{slides}</div>
      <figure class="hc-pol p1">{foto(271, "Tabla brunch")}<figcaption>Brunch sorpresa</figcaption></figure>
      <figure class="hc-pol p2">{foto(213, "Englobado I love you")}<figcaption>Englobado</figcaption></figure>
      {sello("Hecho a mano en Vigo ✦ Desde 2020 ✦ ")}
    </div>
  </div>
</section>'''


def tarjetas_rueda():
    return "".join(f'''<article class="r-card" aria-live="polite" style="--sc:{s["color"]}">
  <div class="r-fotos">{foto(s["hero"], s["nombre"], grande=True)}{foto(s["hero2"], s["nombre"])}</div>
  <div class="r-txt"><span class="r-num">{i + 1:02d} <i>/ 08</i></span><h3>{esc(s["nombre"])}</h3><p class="r-claim">{esc(s["claim"])}</p><p>{esc(s["resumen"])}</p>
  <div class="botones"><a class="btn btn-grad btn-sm" href="{s["slug"]}">Descubrir {ico("flecha")}</a><button class="r-nav r-prev" type="button" aria-label="Servicio anterior">‹</button><button class="r-nav r-next" type="button" aria-label="Servicio siguiente">›</button></div></div>
</article>''' for i, s in enumerate(SERVICIOS))


def chips_rueda():
    return "".join(f'<button type="button" class="r-chip" data-i="{i}" aria-pressed="false" style="--sc:{s["color"]}"><b>{i + 1:02d}</b><span>{esc(s["corto"])}</span></button>' for i, s in enumerate(SERVICIOS))


def fichas_combo():
    return "".join(f'''<article class="r-card ficha" aria-live="polite" style="--sc:{s["color"]}">
  <p class="f-eti"><span class="f-n">{i + 1:02d}</span><i>/ 08</i><img class="f-sello" src="img/sellos/sello-{s["id"]}.webp" alt="" width="560" height="560" loading="lazy"></p>
  <h3>{esc(s["nombre"])}</h3>
  <p class="f-claim">{esc(s["claim"])}</p>
  <div class="f-fotos">{foto(s["hero"], s["nombre"], grande=True)}{foto(s["hero2"], s["nombre"])}</div>
  <p class="f-desc">{esc(s["resumen"])}</p>
  <a class="btn btn-grad btn-sm f-btn" href="{s["slug"]}">Descubrir el servicio {ico("flecha")}</a>
</article>''' for i, s in enumerate(SERVICIOS))


def puntos_rueda():
    return '<div class="r-puntos" aria-hidden="true">' + "".join(f'<i style="--sc:{s["color"]}"></i>' for s in SERVICIOS) + '</div>'


def hero_pomelo():
    """D · El pomelo a un lado; al otro, el servicio de cada gajo."""
    return f'''<section class="hero-d" data-hero>
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont hd-in rueda-wrap">
    <div class="rueda hd-rueda">{rueda_svg("d")}</div>
    <div class="hd-txt h-anim">
      {temporada()}
      <h1 class="hero-h1"><span class="ln"><span>Ocho gajos</span></span><span class="ln"><span>de <em>alegría.</em></span></span></h1>
      <div class="rueda-panel">{tarjetas_rueda()}</div>
      {puntos_rueda()}
    </div>
  </div>
</section>'''


PORTADAS = [("index.html", "A", "Cine", hero_cine), ("portada-b.html", "B", "Galería", hero_galeria),
            ("portada-c.html", "C", "Arco", hero_arco), ("portada-d.html", "D", "Pomelo", hero_pomelo)]


def selector(actual):
    links = "".join(f'<a href="{f}"{" aria-current=\"page\"" if f == actual else ""}><b>{l}</b>{n}</a>' for f, l, n, _ in PORTADAS)
    return f'<nav class="sel-portada" aria-label="Elegir portada"><span>Portadas</span>{links}</nav>'


def portada(archivo="index.html", hero=None):
    hero_html = (hero or hero_cine)()
    manifiesto = ("Aquí no venimos solo a inflar globos con helio… eso sería demasiado fácil. "
                  "Nos gusta hacer las cosas bien hechas, con detalle y con calidad. "
                  "Porque detrás de cada sorpresa hay alguien que quiere decir te quiero, gracias o bienvenido, "
                  "y nuestro trabajo es que se entienda sin palabras.")
    color = {"bien", "hechas,", "detalle", "calidad.", "sin", "palabras."}
    palabras = "".join(f'<span class="p{" g" if w in color else ""}">{esc(w)} </span>' for w in manifiesto.split())

    # Bento de servicios
    tam = ["xl", "alto", "alto", "ancho", "", "", "ancho", "ancho"]
    bento = "".join(
        f'''<a class="b-card {tam[i]} rv" href="{s["slug"]}" style="--sc:{s["color"]}" data-cursor="Ver">
  {foto(s["hero"], s["nombre"], grande=(tam[i] in ("xl", "alto", "ancho")))}<span class="b-num">{i + 1:02d}</span>
  <span class="b-txt"><span class="b-tx"><small>{esc(s["corto"])}</small><b>{esc(s["nombre"])}</b><span class="b-claim">{esc(s["claim"])}</span></span></span>
  <span class="b-flecha">{ico("flecha")}</span>
</a>''' for i, s in enumerate(SERVICIOS))

    cards = tarjetas_rueda()

    ev = next(s for s in SERVICIOS if s["id"] == "eventos")
    momentos = "".join(
        f'<a class="momento" href="{url}" data-cursor="Ver">{foto(n, t)}<span class="n">{i + 1:02d}</span><div class="m-in"><h3>{esc(t)}</h3><p>{esc(d)}</p><span class="m-mas">Descubrir {ico("flecha")}</span></div></a>'
        for i, (t, d, n, url) in enumerate(MOMENTOS))
    pasos = "".join(f'<li class="paso rv"><span class="paso-n">{i + 1:02d}</span><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(PROCESO))
    hist = "".join(f'<div class="historia rv">{foto(n, "Regalo enviado desde " + p)}<div><b>Desde {esc(p)}</b><p>{esc(t)}</p></div></div>' for i, (p, t, n) in enumerate(DISTANCIA))

    faq = [
        ("¿Dónde estáis y cómo os encargo algo?", f"Estamos en {N['dir']}, Vigo, con atención telefónica y online de lunes a viernes de 10:00 a 20:30. La forma más rápida es escribirnos por WhatsApp al {N['tel']} contándonos la ocasión y la fecha."),
        ("¿Hacéis entregas a domicilio?", "Sí, entregamos en Vigo y alrededores: en casa, en la oficina, en un restaurante o en el hospital. También puedes recoger tu pedido."),
        ("¿Puedo encargar desde otra ciudad o país?", "Claro. Muchos clientes nos escriben desde Venezuela, Colombia, Estados Unidos u otras ciudades de España para sorprender a alguien en Vigo. Nosotras nos encargamos de todo."),
        ("¿Con cuánta antelación debo pedir?", "Para regalos, con unos días es ideal; para eventos y comuniones, cuanto antes mejor. En fechas como San Valentín o el Día de la Madre las plazas son limitadas. Aun así, si es de última hora, escríbenos: si podemos, lo hacemos."),
        ("¿Cuánto cuesta?", "Cada creación es a medida, así que el precio depende del tamaño, los materiales y la personalización. Cuéntanos tu idea y tu presupuesto y te proponemos opciones sin compromiso."),
        ("¿Cómo puedo pagar?", "Puedes pagar con Bizum. Para encargos desde fuera de España te indicamos otras opciones."),
    ]

    cuerpo = f'''
{hero_html}
{selector(archivo)}
{cintas()}

<section class="sec noche mani" id="manifiesto">
  <div class="aurora suave" aria-hidden="true"></div>
  <div class="cont">
    <p class="eti eti-claro rv">Nuestra forma de trabajar</p>
    <p class="texto-lee">{palabras}</p>
    <div class="cifras">
      <div class="cifra rv"><b data-n="5.0">5,0</b><span>en Google · 11 opiniones</span></div>
      <div class="cifra rv"><b data-n="400" data-pre="+">+400</b><span>creaciones publicadas</span></div>
      <div class="cifra rv"><b data-n="2200" data-pre="+">+2.200</b><span>personas nos siguen</span></div>
      <div class="cifra rv"><b data-n="8">8</b><span>servicios, un mismo cariño</span></div>
    </div>
  </div>
</section>

{"" if hero is hero_pomelo else f'''<section class="sec noche rueda-sec" id="gajos">
  <div class="aurora suave" aria-hidden="true"></div>
  <div class="cont">
    <p class="eti rv rueda-eti">Toca cada gajo del pomelo</p>
    <div class="rueda-wrap rueda-combo rv">
      <div class="rueda combo-img">{rueda_svg()}</div>
      <div class="r-chips" role="group" aria-label="Elegir servicio">{chips_rueda()}</div>
      <div class="rueda-lado combo-panel">
        <div class="rueda-panel">{fichas_combo()}</div>
        <div class="combo-pie">{puntos_rueda()}<div class="combo-nav"><button class="r-nav r-prev" type="button" aria-label="Servicio anterior">‹</button><button class="r-nav r-next" type="button" aria-label="Servicio siguiente">›</button></div></div>
      </div>
    </div>
  </div>
</section>'''}

<section class="sec" id="servicios">
  <div class="cont">
    <div class="cab-sec">{titulo("Servicios", "Elige tu", "sorpresa")}<p class="lead rv">Cada gajo es una forma distinta de decir <b>pensé en ti</b>. Entra en el que más te guste o combínalos en un solo encargo.</p></div>
    <div class="bento">{bento}</div>
  </div>
</section>

{frase_xl()}

<section class="sec crema esp">
  <div class="cont esp-g">
    <div class="esp-fotos rv">
      <div class="arco-foto">{foto(ev["hero"], "Arco orgánico de globos de Toronjita Gifts", grande=True)}</div>
      <div class="esp-mini m1">{foto(ev["hero2"], "Decoración de comunión")}</div>
      <div class="esp-mini m2">{foto(ev["hero3"], "Mesa decorada con globos")}</div>
      <span class="esp-badge"><b>5,0</b>en Google</span>
    </div>
    <div>
      {titulo("Nuestra especialidad", "Decoración de eventos", "que deja huella", "Comuniones, bautizos, bodas de oro, baby showers e inauguraciones. Diseñamos el espacio completo: arco orgánico, photocall, mesa dulce y centros a juego.")}
      <ul class="esp-lista">
        <li class="rv"><span>{ico("arco")}</span><div><b>Arcos y guirnaldas orgánicas</b><p>El fondo de todas las fotos, en tus colores.</p></div></li>
        <li class="rv"><span>{ico("estrella")}</span><div><b>Photocall y mesa dulce</b><p>Un rincón para recordar, con nombre y fecha.</p></div></li>
        <li class="rv"><span>{ico("camion")}</span><div><b>Montaje y recogida</b><p>Llegamos antes, lo dejamos perfecto y nos vamos.</p></div></li>
      </ul>
      <div class="botones rv"><a class="btn btn-osc" href="{ev["slug"]}">Ver decoración de eventos {ico("flecha")}</a><a class="enlace" href="contacto.html?servicio=eventos">Reservar fecha</a></div>
    </div>
  </div>
</section>

<section class="horiz noche" aria-labelledby="t-momentos">
  <div class="horiz-pin">
    <div class="aurora suave" aria-hidden="true"></div>
    <div class="cont horiz-cab">
      <div class="titulo"><p class="eti eti-claro">Para cada momento</p><h2 class="h2" id="t-momentos">¿Qué celebramos <em>hoy?</em></h2></div>
      <div class="barra-prog" aria-hidden="true"><i></i></div>
    </div>
    <div class="horiz-pista">{momentos}</div>
  </div>
</section>

<section class="sec" id="proceso">
  <div class="cont proceso">
    <div class="proceso-izq">
      {titulo("Lo que no se ve", "Detrás de cada", "sorpresa", "Personalizar no es solo poner un nombre: es invertir tiempo, creatividad y cariño en algo único para una persona única.")}
      {tlf_video(FUNDADORA[0], "DZZ9LmqKZoI", "La fundadora de Toronjita Gifts explicando el trabajo que hay detrás de cada regalo", "“Lo que parece un regalo <b>sencillito</b> suele llevar horas de trabajo detrás. Pero cuando veo la cara de quien lo recibe, merece la pena.”", "fundadora")}
    </div>
    <ol class="pasos">{pasos}</ol>
  </div>
</section>

{armar()}

<section class="sec noche dist-sec" id="distancia">
  <div class="cont dist">
    <div>
      {titulo("Regalos sin fronteras", "La distancia", "no es barrera", "¿Vives lejos? Encárganos la sorpresa desde cualquier país y la entregamos en Vigo como si estuvieras allí.")}
      <div class="historias">{hist}</div>
    </div>
    <div class="mapa rv">{mapa_svg()}<p class="mapa-pie">{ico('regalo')} Rutas reales de regalos que han llegado a Vigo</p></div>
  </div>
</section>

<section class="sec" id="resenas">
  <div class="cont cab-sec">
    {titulo("Lo que dicen", "Clientes", "que repiten", "Nuestras mejores ideas salen de escucharos. Opiniones reales de Google.")}
    <a class="google-sello rv" href="{N["maps"]}" target="_blank" rel="noopener"><span class="gg" aria-hidden="true">G</span><span><b>5,0</b> {estrellas()}<small>{N["google_n"]} opiniones en Google</small></span></a>
  </div>
  {resenas_html()}
</section>

<section class="sec crema" id="galeria">
  <div class="cont">
    <div class="cab-sec">{titulo("Recién salidas del taller", "Inspírate", "con lo último")}<p class="lead rv">Una pequeña selección de nuestras más de 400 creaciones. Toca cualquier foto para verla en grande.</p></div>
    {galeria(GALERIA_HOME, "Creación de Toronjita Gifts en Vigo")}
  </div>
</section>

{siguenos()}
{bloque_faq(faq)}
{cierre()}
'''
    escribir(archivo, pagina(
        "Toronjita Gifts · Bouquets de globos, regalos y decoraciones en Vigo",
        "Bouquets de globos personalizados, regalos englobados, decoración de eventos, escaparates, bandejas brunch y sorpresas a medida en Vigo. 5,0 en Google. Entregas a domicilio.",
        archivo, cuerpo, "inicio", [schema_negocio(), faq_schema(faq)], intro=True, cls="portada", robots=archivo != "index.html"))


# ---------------------------------------------------------------------------
# CABECERA DE CINE PARA PÁGINAS INTERIORES
# ---------------------------------------------------------------------------
def s_hero(migas, eti, h1, em, texto, botones, n_bg, n_card=None, nombre_ia="", sc="var(--pomelo)", alt="", extra="", sello_img=""):
    card = ""
    if n_card is not None:
        card = f'<div class="sh-card rv">{foto(n_card, alt)}<span>{extra}</span></div>'
    if sello_img:
        card = f'<div class="sh-lado">{card}<img class="sh-sello" src="{sello_img}" alt="" width="560" height="560" fetchpriority="high"></div>'
    mg = "".join(f'<li><a href="{u}">{t}</a></li>' if u else f'<li aria-current="page">{t}</li>' for t, u in migas)
    return f'''<section class="s-hero" style="--sc:{sc}">
  <div class="sh-bg" aria-hidden="true">{hero_bg(n_bg, alt, nombre_ia)}</div>
  <div class="velo" aria-hidden="true"></div>
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont sh-in">
    <div class="sh-txt">
      <nav class="migas" aria-label="Migas de pan"><ol>{mg}</ol></nav>
      <p class="eti eti-claro">{eti}</p>
      <h1 class="sh-h1">{h1} <em>{em}</em></h1>
      <p class="lead">{texto}</p>
      <div class="botones">{botones}</div>
    </div>
    {card}
  </div>
  <div class="cont sh-datos"><span><b>5,0</b>{estrellas()}<small>en Google</small></span><span>{ico("camion")}<small>Entregas en Vigo<br>y alrededores</small></span><span>{ico("mundo")}<small>Pedidos desde<br>cualquier país</small></span>{temporada()}</div>
</section>'''


# ---------------------------------------------------------------------------
# PÁGINAS DE SERVICIO
# ---------------------------------------------------------------------------
DET_ICONOS = {
    "bouquets": ["globo", "tijera", "estrella", "camion"],
    "englobados": ["burbuja", "lapiz", "varita", "corazon"],
    "eventos": ["ojo", "sol", "paleta", "arco"],
    "negocios": ["tienda", "reloj", "camara", "calendario"],
    "brunch": ["regalo", "hoja", "paleta", "camion"],
    "corazon": ["tijera", "regalo", "calendario", "reloj"],
    "cajas": ["lapiz", "regalo", "globo", "camion"],
    "fechas": ["calendario", "camion", "chat", "estrella"],
}
MESES = {"San Valentín": "1,2", "Día del Padre": "3", "Pascua": "3,4", "Día de la Madre": "4,5", "Comuniones": "5,6", "Halloween": "10", "Navidad": "11,12"}


def servicio(s, idx):
    sc = s["color"]
    secciones = [("que-es", "Qué es"), ("opciones", "Opciones")]
    if s.get("temporadas"):
        secciones.append(("calendario", "Calendario"))
    secciones += [("detalles", "Detalles"), ("galeria", "Galería")]
    if s.get("casos"):
        secciones.append(("casos", "Trabajos"))
    secciones.append(("preguntas", "Preguntas"))
    subnav = "".join(f'<a href="#{a}">{t}</a>' for a, t in secciones)

    p1, p2 = s["intro"]
    opciones = "".join(
        f'<article class="opcion tilt rv"><div class="op-foto">{foto(n, t)}<span>{i + 1:02d}</span></div><div class="op-txt"><h3>{esc(t)}</h3><p>{esc(d)}</p><a class="op-mas" href="{wa("¡Hola Toronjita! Me interesa: " + s["nombre"] + " · " + t + " 🍊")}" target="_blank" rel="noopener">Lo quiero {ico("flecha")}</a></div></article>'
        for i, (t, d, n) in enumerate(s["opciones"]))
    detalles = "".join(
        f'<article class="detalle rv" style="--i:{i};--sc:{sc}"><span class="ico-d">{ico(DET_ICONOS[s["id"]][i])}</span><small>{i + 1:02d}</small><h3>{esc(t)}</h3><p>{esc(d)}</p></article>'
        for i, (t, d) in enumerate(s["detalles"]))

    bloque_temp = ""
    if s.get("temporadas"):
        filas = "".join(
            f'<div class="temp rv" data-meses="{MESES.get(t, "")}">{foto(n, t)}<div><small>{esc(c)}</small><h3>{esc(t)}</h3><p>{esc(d)}</p></div><span class="estado">Reserva con tiempo</span></div>'
            for t, c, d, n in s["temporadas"])
        bloque_temp = f'''<section class="sec" id="calendario">
  <div class="cont">{titulo("Calendario Toronjita", "Un año", "lleno de sorpresas", "Estas son las fechas en las que más se nos llenan las manos. Apunta la tuya y reserva con antelación.")}
  <div class="temporadas">{filas}</div></div>
</section>'''

    bloque_casos = ""
    if s.get("casos"):
        cs = "".join(f'<article class="caso rv"><span class="caso-n">{i + 1:02d}</span><h3>{esc(t)}</h3><small>{ico("pin")} {esc(l)}</small><p>{esc(d)}</p></article>' for i, (t, l, d) in enumerate(s["casos"]))
        bloque_casos = f'''<section class="sec" id="casos"><div class="cont">{titulo("Trabajos reales", "Han confiado", "en nosotras", "Algunos de los lugares y celebraciones que hemos tenido el honor de decorar.")}<div class="casos">{cs}</div></div></section>'''

    r = RESENAS[s["resena"]]
    rel = [SERVICIOS[(idx + k) % len(SERVICIOS)] for k in (1, 2, 3)]
    rels = "".join(f'<a class="b-card rv" href="{x["slug"]}" style="--sc:{x["color"]}" data-cursor="Ver">{foto(x["hero"], x["nombre"])}<span class="b-num">{SERVICIOS.index(x) + 1:02d}</span><span class="b-txt"><span class="b-tx"><small>{esc(x["corto"])}</small><b>{esc(x["nombre"])}</b><span class="b-claim">{esc(x["claim"])}</span></span></span><span class="b-flecha">{ico("flecha")}</span></a>' for x in rel)

    pasos_c = [("Escríbenos", "Por WhatsApp o teléfono: ocasión, fecha y tu idea (si tienes fotos de inspiración, mejor).", "chat", "WhatsApp o teléfono"),
               ("Diseñamos", "Te proponemos colores, tamaños y detalles, y te pasamos presupuesto sin compromiso.", "varita", "Presupuesto sin compromiso"),
               ("Confirmas", "Reservas tu fecha con Bizum y nosotras nos ponemos manos a la obra.", "calendario", "Reserva con Bizum"),
               ("¡Sorpresa!", "Lo entregamos, lo recoges o lo montamos en el lugar. Tú solo disfruta.", "regalo", "Entrega · recogida · montaje")]
    mini_pasos = "".join(f'<li class="pt rv"><span class="pt-ico">{ico(ic)}</span><div class="pt-card"><span class="pt-n">Paso {i + 1:02d}</span><h3>{t}</h3><p>{d}</p><span class="pt-chip">{ch}</span></div></li>' for i, (t, d, ic, ch) in enumerate(pasos_c))

    botones = (f'<a class="btn btn-grad" href="{wa("¡Hola Toronjita! Me interesa: " + s["nombre"] + " 🍊")}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")} Pedir por WhatsApp</a>'
               f'<a class="btn btn-glass" href="#opciones">Ver opciones {ico("flecha")}</a>')
    cuerpo = f'''
{s_hero([("Inicio", "index.html"), ("Servicios", "index.html#servicios"), (esc(s["nombre"]), "")], f"Servicio {idx + 1:02d} / 08 · Vigo", esc(s["titulo_h1"]), esc(s["script"]), esc(s["resumen"]), botones, s["hero"], s["hero2"], "hero-" + s["id"], sc, s["nombre"] + " de Toronjita Gifts en Vigo", esc(s["claim"]), f"img/sellos/sello-{s['id']}.webp")}
<nav class="sub-nav" aria-label="En esta página"><div class="sub-nav-in">{subnav}</div></nav>

<section class="sec" id="que-es" style="--sc:{sc}">
  <div class="cont intro-s">
    <div class="intro-izq">
      <div class="presenta rv"><img class="presenta-sello" src="img/sellos/sello-{s["id"]}.webp" alt="" width="560" height="560" loading="lazy"><div><p class="eti">Qué es</p><span class="presenta-n">Servicio {idx + 1:02d} / 08</span></div></div>
      <p class="frase rv">“{esc(s["claim"])}”</p>
      <div class="txt rv"><p>{esc(p1)}</p><p>{esc(p2)}</p>
        <a class="enlace" href="contacto.html?servicio={s["id"]}">Pedir presupuesto sin compromiso {ico("flecha")}</a></div>
    </div>
    <div class="intro-fotos rv">
      <div class="if-a">{foto(s["hero2"], s["nombre"], grande=True)}</div>
      <div class="if-b">{foto(s["hero3"], s["nombre"])}</div>
    </div>
  </div>
</section>

<section class="sec crema" id="opciones" style="--sc:{sc}">
  <div class="cont">
    <div class="cab-sec">{titulo("Elige tu estilo", "Opciones", "para todos los gustos")}<p class="lead rv">Las propuestas que más nos piden. Todas se adaptan en colores, tamaño, texto y temática.</p></div>
    <div class="opciones">{opciones}</div>
  </div>
</section>
{bloque_temp}
<section class="sec noche" id="detalles" style="--sc:{sc}">
  <div class="aurora suave" aria-hidden="true"></div>
  <div class="cont">
    <div class="cab-sec">{titulo("La diferencia Toronjita", "Detalles que", "marcan la diferencia")}<p class="lead rv">Lo que no se ve a simple vista, pero se nota en cada foto.</p></div>
    <div class="detalles">{detalles}</div>
  </div>
</section>

<section class="sec" id="como-pedirlo" style="--sc:{sc}">
  <div class="cont proceso">
    <div class="proceso-izq">{titulo("Cómo pedirlo", "Así de fácil:", "cuatro pasos", "Sin formularios largos: nos cuentas tu idea y de lo demás nos encargamos nosotras.")}
      <div class="chat-tlf rv" aria-hidden="true">
        <div class="chat-cab"><span class="chat-av">{ico("regalo")}</span><span><b>Toronjita Gifts</b><small>en línea</small></span></div>
        <div class="chat-cuerpo">
          <div class="bur yo">¡Hola Toronjita! Me interesa: {esc(s["nombre"])} 🍊</div>
          <div class="bur yo bur-foto">{foto(s["opciones"][0][2], s["opciones"][0][0])}<span>Algo así, para el sábado 🎈</span></div>
          <div class="bur ellas">¡Hola! 💛 Cuéntanos la ocasión, la fecha y los colores, y te preparamos propuesta.</div>
        </div>
      </div>
      <div class="cita-n rv">“{esc(r["t"][:120].rsplit(" ", 1)[0])}…” <b>— {esc(r["n"])}</b></div>
      <div class="proceso-btns rv"><a class="btn btn-grad" href="{wa("¡Hola Toronjita! Me interesa: " + s["nombre"] + " 🍊")}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")} Empezar por WhatsApp</a></div>
    </div>
    <ol class="pasos-t">{mini_pasos}</ol>
  </div>
</section>

<section class="sec crema" id="galeria">
  <div class="cont">
    <div class="cab-sec">{titulo("Recién salidas del taller", "Inspírate", "con lo último")}<p class="lead rv">Una pequeña selección de nuestras más de 400 creaciones. Toca cualquier foto para verla en grande.</p></div>
    {galeria(GALERIA_HOME, "Creación de Toronjita Gifts en Vigo")}
  </div>
</section>

{bloque_faq(faq)}
{cierre()}
'''
    escribir(archivo, pagina(
        "Toronjita Gifts · Bouquets de globos, regalos y decoraciones en Vigo",
        "Bouquets de globos personalizados, regalos englobados, decoración de eventos, escaparates, bandejas brunch y sorpresas a medida en Vigo. 5,0 en Google. Entregas a domicilio.",
        archivo, cuerpo, "inicio", [schema_negocio(), faq_schema(faq)], intro=True, cls="portada", robots=archivo != "index.html"))


# ---------------------------------------------------------------------------
# CABECERA DE CINE PARA PÁGINAS INTERIORES
# ---------------------------------------------------------------------------
def s_hero(migas, eti, h1, em, texto, botones, n_bg, n_card=None, nombre_ia="", sc="var(--pomelo)", alt="", extra="", sello_img=""):
    card = ""
    if nombre_ia and ia(nombre_ia):
        sello_img = ""  # con imagen de cabecera propia no se tapa con tarjeta ni sello
    elif n_card is not None:
        card = f'<div class="sh-card rv">{foto(n_card, alt)}<span>{extra}</span></div>'
    if sello_img:
        card = f'<div class="sh-lado">{card}<img class="sh-sello" src="{sello_img}" alt="" width="560" height="560" fetchpriority="high"></div>'
    mg = "".join(f'<li><a href="{u}">{t}</a></li>' if u else f'<li aria-current="page">{t}</li>' for t, u in migas)
    return f'''<section class="s-hero" style="--sc:{sc}">
  <div class="sh-bg" aria-hidden="true">{hero_bg(n_bg, alt, nombre_ia)}</div>
  <div class="velo" aria-hidden="true"></div>
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont sh-in">
    <div class="sh-txt">
      <nav class="migas" aria-label="Migas de pan"><ol>{mg}</ol></nav>
      <p class="eti eti-claro">{eti}</p>
      <h1 class="sh-h1">{h1} <em>{em}</em></h1>
      <p class="lead">{texto}</p>
      <div class="botones">{botones}</div>
    </div>
    {card}
  </div>
  <div class="cont sh-datos"><span><b>5,0</b>{estrellas()}<small>en Google</small></span><span>{ico("camion")}<small>Entregas en Vigo<br>y alrededores</small></span><span>{ico("mundo")}<small>Pedidos desde<br>cualquier país</small></span>{temporada()}</div>
</section>'''


# ---------------------------------------------------------------------------
# PÁGINAS DE SERVICIO
# ---------------------------------------------------------------------------
DET_ICONOS = {
    "bouquets": ["globo", "tijera", "estrella", "camion"],
    "englobados": ["burbuja", "lapiz", "varita", "corazon"],
    "eventos": ["ojo", "sol", "paleta", "arco"],
    "negocios": ["tienda", "reloj", "camara", "calendario"],
    "brunch": ["regalo", "hoja", "paleta", "camion"],
    "corazon": ["tijera", "regalo", "calendario", "reloj"],
    "cajas": ["lapiz", "regalo", "globo", "camion"],
    "fechas": ["calendario", "camion", "chat", "estrella"],
}
MESES = {"San Valentín": "1,2", "Día del Padre": "3", "Pascua": "3,4", "Día de la Madre": "4,5", "Comuniones": "5,6", "Halloween": "10", "Navidad": "11,12"}


def servicio(s, idx):
    sc = s["color"]
    secciones = [("que-es", "Qué es"), ("opciones", "Opciones")]
    if s.get("temporadas"):
        secciones.append(("calendario", "Calendario"))
    secciones += [("detalles", "Detalles"), ("galeria", "Galería")]
    if s.get("casos"):
        secciones.append(("casos", "Trabajos"))
    secciones.append(("preguntas", "Preguntas"))
    subnav = "".join(f'<a href="#{a}">{t}</a>' for a, t in secciones)

    p1, p2 = s["intro"]
    opciones = "".join(
        f'<article class="opcion tilt rv"><div class="op-foto">{foto(n, t)}<span>{i + 1:02d}</span></div><div class="op-txt"><h3>{esc(t)}</h3><p>{esc(d)}</p><a class="op-mas" href="{wa("¡Hola Toronjita! Me interesa: " + s["nombre"] + " · " + t + " 🍊")}" target="_blank" rel="noopener">Lo quiero {ico("flecha")}</a></div></article>'
        for i, (t, d, n) in enumerate(s["opciones"]))
    detalles = "".join(
        f'<article class="detalle rv" style="--i:{i};--sc:{sc}"><span class="ico-d">{ico(DET_ICONOS[s["id"]][i])}</span><small>{i + 1:02d}</small><h3>{esc(t)}</h3><p>{esc(d)}</p></article>'
        for i, (t, d) in enumerate(s["detalles"]))

    bloque_temp = ""
    if s.get("temporadas"):
        filas = "".join(
            f'<div class="temp rv" data-meses="{MESES.get(t, "")}">{foto(n, t)}<div><small>{esc(c)}</small><h3>{esc(t)}</h3><p>{esc(d)}</p></div><span class="estado">Reserva con tiempo</span></div>'
            for t, c, d, n in s["temporadas"])
        bloque_temp = f'''<section class="sec" id="calendario">
  <div class="cont">{titulo("Calendario Toronjita", "Un año", "lleno de sorpresas", "Estas son las fechas en las que más se nos llenan las manos. Apunta la tuya y reserva con antelación.")}
  <div class="temporadas">{filas}</div></div>
</section>'''

    bloque_casos = ""
    if s.get("casos"):
        cs = "".join(f'<article class="caso rv"><span class="caso-n">{i + 1:02d}</span><h3>{esc(t)}</h3><small>{ico("pin")} {esc(l)}</small><p>{esc(d)}</p></article>' for i, (t, l, d) in enumerate(s["casos"]))
        bloque_casos = f'''<section class="sec" id="casos"><div class="cont">{titulo("Trabajos reales", "Han confiado", "en nosotras", "Algunos de los lugares y celebraciones que hemos tenido el honor de decorar.")}<div class="casos">{cs}</div></div></section>'''

    r = RESENAS[s["resena"]]
    rel = [SERVICIOS[(idx + k) % len(SERVICIOS)] for k in (1, 2, 3)]
    rels = "".join(f'<a class="b-card rv" href="{x["slug"]}" style="--sc:{x["color"]}" data-cursor="Ver">{foto(x["hero"], x["nombre"])}<span class="b-num">{SERVICIOS.index(x) + 1:02d}</span><span class="b-txt"><span class="b-tx"><small>{esc(x["corto"])}</small><b>{esc(x["nombre"])}</b><span class="b-claim">{esc(x["claim"])}</span></span></span><span class="b-flecha">{ico("flecha")}</span></a>' for x in rel)

    pasos_c = [("Escríbenos", "Por WhatsApp o teléfono: ocasión, fecha y tu idea (si tienes fotos de inspiración, mejor).", "chat", "WhatsApp o teléfono"),
               ("Diseñamos", "Te proponemos colores, tamaños y detalles, y te pasamos presupuesto sin compromiso.", "varita", "Presupuesto sin compromiso"),
               ("Confirmas", "Reservas tu fecha con Bizum y nosotras nos ponemos manos a la obra.", "calendario", "Reserva con Bizum"),
               ("¡Sorpresa!", "Lo entregamos, lo recoges o lo montamos en el lugar. Tú solo disfruta.", "regalo", "Entrega · recogida · montaje")]
    mini_pasos = "".join(f'<li class="pt rv"><span class="pt-ico">{ico(ic)}</span><div class="pt-card"><span class="pt-n">Paso {i + 1:02d}</span><h3>{t}</h3><p>{d}</p><span class="pt-chip">{ch}</span></div></li>' for i, (t, d, ic, ch) in enumerate(pasos_c))

    botones = (f'<a class="btn btn-grad" href="{wa("¡Hola Toronjita! Me interesa: " + s["nombre"] + " 🍊")}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")} Pedir por WhatsApp</a>'
               f'<a class="btn btn-glass" href="#opciones">Ver opciones {ico("flecha")}</a>')
    cuerpo = f'''
{s_hero([("Inicio", "index.html"), ("Servicios", "index.html#servicios"), (esc(s["nombre"]), "")], f"Servicio {idx + 1:02d} / 08 · Vigo", esc(s["titulo_h1"]), esc(s["script"]), esc(s["resumen"]), botones, s["hero"], s["hero2"], "hero-" + s["id"], sc, s["nombre"] + " de Toronjita Gifts en Vigo", esc(s["claim"]), f"img/sellos/sello-{s['id']}.webp")}
<nav class="sub-nav" aria-label="En esta página"><div class="sub-nav-in">{subnav}</div></nav>

<section class="sec" id="que-es" style="--sc:{sc}">
  <div class="cont intro-s">
    <div class="intro-izq">
      <div class="presenta rv"><img class="presenta-sello" src="img/sellos/sello-{s["id"]}.webp" alt="" width="560" height="560" loading="lazy"><div><p class="eti">Qué es</p><span class="presenta-n">Servicio {idx + 1:02d} / 08</span></div></div>
      <p class="frase rv">“{esc(s["claim"])}”</p>
      <div class="txt rv"><p>{esc(p1)}</p><p>{esc(p2)}</p>
        <a class="enlace" href="contacto.html?servicio={s["id"]}">Pedir presupuesto sin compromiso {ico("flecha")}</a></div>
    </div>
    <div class="intro-fotos rv">
      <div class="if-a">{foto(s["hero2"], s["nombre"], grande=True)}</div>
      <div class="if-b">{foto(s["hero3"], s["nombre"])}</div>
    </div>
  </div>
</section>

<section class="sec crema" id="opciones" style="--sc:{sc}">
  <div class="cont">
    <div class="cab-sec">{titulo("Elige tu estilo", "Opciones", "para todos los gustos")}<p class="lead rv">Las propuestas que más nos piden. Todas se adaptan en colores, tamaño, texto y temática.</p></div>
    <div class="opciones">{opciones}</div>
  </div>
</section>
{bloque_temp}
<section class="sec noche" id="detalles" style="--sc:{sc}">
  <div class="aurora suave" aria-hidden="true"></div>
  <div class="cont">
    <div class="cab-sec">{titulo("La diferencia Toronjita", "Detalles que", "marcan la diferencia")}<p class="lead rv">Lo que no se ve a simple vista, pero se nota en cada foto.</p></div>
    <div class="detalles">{detalles}</div>
  </div>
</section>

<section class="sec" id="como-pedirlo" style="--sc:{sc}">
  <div class="cont proceso">
    <div class="proceso-izq">{titulo("Cómo pedirlo", "Así de fácil:", "cuatro pasos", "Sin formularios largos: nos cuentas tu idea y de lo demás nos encargamos nosotras.")}
      <div class="chat-tlf rv" aria-hidden="true">
        <div class="chat-cab"><span class="chat-av">{ico("regalo")}</span><span><b>Toronjita Gifts</b><small>en línea</small></span></div>
        <div class="chat-cuerpo">
          <div class="bur yo">¡Hola Toronjita! Me interesa: {esc(s["nombre"])} 🍊</div>
          <div class="bur yo bur-foto">{foto(s["opciones"][0][2], s["opciones"][0][0])}<span>Algo así, para el sábado 🎈</span></div>
          <div class="bur ellas">¡Hola! 💛 Cuéntanos la ocasión, la fecha y los colores, y te preparamos propuesta.</div>
        </div>
      </div>
      <div class="cita-n rv">“{esc(r["t"][:120].rsplit(" ", 1)[0])}…” <b>— {esc(r["n"])}</b></div>
      <div class="proceso-btns rv"><a class="btn btn-grad" href="{wa("¡Hola Toronjita! Me interesa: " + s["nombre"] + " 🍊")}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")} Empezar por WhatsApp</a></div>
    </div>
    <ol class="pasos-t">{mini_pasos}</ol>
  </div>
</section>

<section class="sec crema" id="galeria" style="--sc:{sc}">
  <div class="cont">
    <div class="cab-sec">{titulo("Galería", "Hecho por", "Toronjita")}<p class="lead rv">Fotos reales de encargos para nuestros clientes. Toca para ampliar.</p></div>
    {galeria(s["galeria"], s["nombre"])}
  </div>
</section>
{bloque_casos}
<section class="testi" style="--sc:{sc}">
  <div class="cont testi-in rv">
    <span class="testi-q" aria-hidden="true">“</span>
    <blockquote>{esc(r["t"])}</blockquote>
    <cite>{estrellas()} <b>{esc(r["n"])}</b> · {esc(r["tema"])} · Google</cite>
  </div>
</section>

{bloque_faq(s["faq"], "Preguntas frecuentes", esc(s["nombre"]), "sin dudas")}

<section class="sec crema" style="--sc:{sc}">
  <div class="cont">
    {titulo("Sigue explorando", "Otros gajos", "que te pueden gustar")}
    <div class="relacionados">{rels}</div>
  </div>
</section>
{cierre("¿Te", "animas?", "Cuéntanos para quién es y qué te gustaría. Te respondemos con ideas, fotos de referencia y presupuesto sin compromiso.", s["id"], s["hero2"])}
'''
    sch_srv = {"@context": "https://schema.org", "@type": "Service", "name": s["nombre"], "serviceType": s["nombre"],
               "description": s["resumen"], "provider": {"@id": DOMINIO + "/#negocio"}, "areaServed": "Vigo",
               "url": f"{DOMINIO}/{s['slug']}", "image": f"{DOMINIO}/img/h/{s['hero']}.webp"}
    sch_mig = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": DOMINIO + "/"},
        {"@type": "ListItem", "position": 2, "name": s["nombre"], "item": f"{DOMINIO}/{s['slug']}"}]}
    actual = "fechas" if s["id"] == "fechas" else ""
    escribir(s["slug"], pagina(
        f"{s['nombre']} en Vigo · Toronjita Gifts",
        f"{s['resumen']} Pide presupuesto por WhatsApp al {N['tel']}.",
        s["slug"], cuerpo, actual, [schema_negocio(), sch_srv, sch_mig, faq_schema(s["faq"])], f"img/h/{s['hero']}.webp"))


# ---------------------------------------------------------------------------
# SOBRE TORONJITA
# ---------------------------------------------------------------------------
def sobre():
    hitos = [
        ("2020", "Nace Toronjita", "En plena época atípica, empezamos a crear Surprise Box, renitos de chocolate y bouquets de globos para que nadie se quedara sin celebrar. Las primeras entregas recorren la Gran Vía y la Travesía de Vigo.", 405),
        ("2021", "Regalos que cruzan océanos", "Llegan los primeros encargos desde Venezuela, Colombia y Estados Unidos. Colaboramos con talleres de personalización para crear tazas, copas y cajas a medida.", 343),
        ("2021", "Nuestra tienda en Vigo", "Damos el salto a nuestro espacio en Vigo para seguir creando “momentos de alegría” con más sorpresas y novedades.", 355),
        ("2023", "Temporada de comuniones", "Decoramos comuniones en el Pazo da Escola, el Hotel Pazo Los Escudos y el Restaurante Rocamar de Baiona, y celebramos bodas de oro en el Attica 21 Samil.", 260),
        ("2024", "Más técnica, más arte", "Bodas de oro en el Hotel Mondariz Balneario, flores en distorsión, globos burbuja y figuras: nos formamos constantemente para dominar nuevas técnicas.", 205),
        ("2026", "Vigo nos abre sus puertas", "Inauguración de Tostón Bistró en Vialia, aniversarios de negocios locales, la Xuntanza Maristas y una columna solidaria con la bandera de Galicia por Venezuela.", 87),
    ]
    hit = "".join(f'<div class="hito rv"><b class="hito-a">{a}</b><div class="hito-c">{foto(n, t)}<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div></div>' for a, t, d, n in hitos)
    valores = [("estrella", "Detalle", "Si vamos a hacerlo, lo hacemos bien: cada lazo, cada globo y cada letra cuentan."),
               ("chat", "Escucha", "Las mejores ideas salen de lo que nos cuentas de esa persona tan especial."),
               ("mundo", "Cercanía", "De Venezuela a Galicia: sabemos lo que es querer estar y no poder. Por eso cuidamos cada envío."),
               ("corazon", "Comunidad", "Apoyamos a los emprendedores y negocios de Vigo, y sumamos en causas solidarias.")]
    vals = "".join(f'<article class="detalle rv" style="--i:{i}"><span class="ico-d">{ico(e)}</span><small>{i + 1:02d}</small><h3>{t}</h3><p>{d}</p></article>' for i, (e, t, d) in enumerate(valores))
    botones = f'<a class="btn btn-grad" href="#historia">Conócenos {ico("flecha")}</a><a class="btn btn-glass" href="{N["ig"]}" target="_blank" rel="noopener">{ico("ig")} @toronjitagifts</a>'
    cuerpo = f'''
{s_hero([("Inicio", "index.html"), ("Nuestra historia", "")], "Nuestra historia · desde 2020", "Toronjita:", "dulce, ácida y con mucho corazón", "Toronja es el nombre que en Venezuela le damos al pomelo. Como él, nuestras sorpresas tienen color, frescura y un punto que no se olvida.", botones, 260, FUNDADORA[1], "hero-sobre", "var(--pomelo)", "La fundadora de Toronjita Gifts", "Hecho a mano en Vigo", "img/sellos/sello-toronjita.webp")}

<section class="sec" id="historia">
  <div class="cont intro-s">
    <div class="intro-izq">
      <div class="presenta rv"><img class="presenta-sello" src="img/sellos/sello-toronjita.webp" alt="" width="560" height="560" loading="lazy"><div><p class="eti">Quién está detrás</p><span class="presenta-n">Desde 2020 · Vigo</span></div></div>
      <p class="frase rv">“Soy <em>millonaria en creatividad</em>… y me encanta compartirla.”</p>
      <div class="txt rv">
        <p>Detrás de Toronjita hay una mujer emprendedora con raíces venezolanas y corazón gallego que un día decidió convertir su manera de querer a los demás en su oficio. Escucha, apunta cada detalle, boceta, prueba y vuelve a probar. Y disfruta como nadie viendo la cara de quien abre su sorpresa.</p>
        <p>Lo que empezó con unas cajas sorpresa y unos bouquets de globos es hoy un pequeño taller en Vigo donde se crean decoraciones para comuniones y bodas de oro, escaparates para negocios, bandejas brunch, regalos englobados y el famoso Dulce Corazón.</p>
        <p>También creemos en la comunidad: apoyamos a los emprendedores de Vigo y, cuando hace falta, ponemos nuestro trabajo al servicio de causas solidarias, como la columna con la bandera de Galicia que donamos para ayudar a las víctimas del terremoto en Venezuela.</p>
      </div>
    </div>
    <div class="intro-fotos rv">
      <div class="if-a">{foto(87, "Decoración Xuntanza Maristas", grande=True)}</div>
      <div class="if-b">{foto(64, "Columna solidaria con la bandera de Galicia")}</div>
    </div>
  </div>
</section>

<section class="sec crema">
  <div class="cont">
    <div class="cab-sec">{titulo("Paso a paso", "Nuestro", "camino")}<p class="lead rv">De unas cajas sorpresa en 2020 a decorar pazos, hoteles e inauguraciones en toda la ría.</p></div>
    <div class="linea-t">{hit}</div>
  </div>
</section>

<section class="sec noche">
  <div class="aurora suave" aria-hidden="true"></div>
  <div class="cont">
    <div class="cab-sec">{titulo("Lo que nos mueve", "Nuestros", "valores")}<p class="lead rv">Cuatro ideas que están en cada encargo, sea un globo o un evento entero.</p></div>
    <div class="detalles">{vals}</div>
  </div>
</section>

<section class="sec">
  <div class="cont proceso">
    <div class="proceso-izq">{titulo("Formación constante", "Un globo es más", "que un globo", "Hay estudio, práctica, técnica y muchas horas aprendiendo formas y proporciones. Elegimos los materiales adecuados, aplicamos técnicas de montaje seguras y nos anticipamos al clima.")}
      {tlf_video(FUNDADORA[2], "DZdXEXHKWv2", "La fundadora de Toronjita explicando el proceso de un regalo personalizado", "“Personalizar no es solo poner un nombre. Es invertir <b>tiempo, creatividad y cariño</b>.”", "fundadora-2")}</div>
    <ul class="pasos">
      <li class="paso rv"><span class="paso-n">{ico("sol")}</span><div><h3>Sol y calor</h3><p>El calor expande los globos y puede reventarlos en menos de una hora. Elegimos materiales y horarios para evitarlo.</p></div></li>
      <li class="paso rv"><span class="paso-n">{ico("hoja")}</span><div><h3>Viento</h3><p>Estructuras y anclajes pensados para exteriores, como en la preboda de O Peirao de Alcabre.</p></div></li>
      <li class="paso rv"><span class="paso-n">{ico("varita")}</span><div><h3>Nuevas técnicas</h3><p>Flores en distorsión, guirnaldas orgánicas, figuras, nubes y estrellas: siempre aprendiendo.</p></div></li>
      <li class="paso rv"><span class="paso-n">{ico("check")}</span><div><h3>Revisión final</h3><p>Cada lazo y cada globo se repasa antes de salir del taller. Si no es perfecto, no sale.</p></div></li>
    </ul>
  </div>
</section>

<section class="sec crema" id="resenas">
  <div class="cont cab-sec">{titulo("Opiniones", "Lo mejor", "de nuestro trabajo", "Que nos recomendéis es nuestro mejor premio.")}
    <a class="google-sello rv" href="{N["maps"]}" target="_blank" rel="noopener"><span class="gg" aria-hidden="true">G</span><span><b>5,0</b> {estrellas()}<small>{N["google_n"]} opiniones en Google</small></span></a></div>
  {resenas_html()}
</section>
{cierre()}
'''
    escribir("sobre-toronjita.html", pagina(
        "Nuestra historia · Toronjita Gifts, globos y regalos en Vigo",
        "Conoce Toronjita Gifts: un taller de sorpresas personalizadas en Vigo con raíces venezolanas y corazón gallego. Desde 2020 creando algo más que regalos.",
        "sobre-toronjita.html", cuerpo, "sobre", [schema_negocio()], "img/h/260.webp"))


# ---------------------------------------------------------------------------
# CONTACTO
# ---------------------------------------------------------------------------
def contacto():
    opts = "".join(f'<option value="{s["id"]}">{esc(s["nombre"])}</option>' for s in SERVICIOS) + '<option value="otro">Otra idea</option>'
    faq = [("¿Cuál es la forma más rápida de pedir?", f"WhatsApp al {N['tel']}. Cuéntanos ocasión, fecha y lo que te gustaría, y te respondemos con ideas y presupuesto."),
           ("¿Tenéis tienda abierta al público?", f"Trabajamos bajo pedido con atención telefónica y online. Estamos en {N['dir']} ({N['zona']}). Escríbenos antes de venir para recoger tu pedido."),
           ("¿Cómo se paga?", "Con Bizum. Para reservar fecha de eventos se pide una señal; te lo explicamos con el presupuesto."),
           ("¿Hacéis envíos fuera de Vigo?", "Entregamos en Vigo y alrededores y hemos enviado regalos a otros puntos de España. Pregúntanos por tu destino.")]
    botones = f'<a class="btn btn-grad" href="{wa()}" target="_blank" rel="noopener">{ico("wa")} WhatsApp directo</a><a class="btn btn-glass" href="tel:{N["tel_link"]}">{ico("tel")} {N["tel"]}</a>'
    cuerpo = f'''
{s_hero([("Inicio", "index.html"), ("Contacto", "")], "Contacto y presupuesto", "Hablemos de", "tu sorpresa", "Rellena el formulario y te abrimos WhatsApp (o tu correo) con el mensaje ya escrito. O llámanos: te atendemos de lunes a viernes de 10:00 a 20:30.", botones, 206, None, "hero-contacto", "var(--pomelo)", "Flores de globo cromadas de Toronjita Gifts", "", "img/sellos/sello-moneda.webp")}

<section class="sec crema">
  <div class="cont contacto-g">
    <form class="armar-form claro rv" id="form-contacto">
      <p class="eti">Formulario</p>
      <h2 class="h2" style="font-size:clamp(36px,3.6vw,54px)">Pide tu <em>presupuesto</em></h2>
      <div class="campos">
        <div class="campo"><label for="c-nombre">Nombre</label><input id="c-nombre" name="nombre" required autocomplete="name"></div>
        <div class="campo"><label for="c-tel">Teléfono</label><input id="c-tel" name="tel" type="tel" autocomplete="tel"></div>
        <div class="campo"><label for="c-serv">¿Qué te interesa?</label><select id="c-serv" name="servicio">{opts}</select></div>
        <div class="campo"><label for="c-fecha">Fecha</label><input id="c-fecha" name="fecha" type="date"></div>
        <div class="campo ancho"><label for="c-lugar">Lugar de entrega o del evento</label><input id="c-lugar" name="lugar" placeholder="Vigo centro, restaurante en Baiona, desde Caracas para Vigo…"></div>
        <div class="campo ancho"><label for="c-msg">Cuéntanos tu idea</label><textarea id="c-msg" name="mensaje" rows="5" placeholder="Para quién es, qué le gusta, colores, número de invitados…"></textarea></div>
      </div>
      <div class="botones" style="margin-top:1.4rem"><button class="btn btn-wa" type="submit" value="wa">{ico("wa")} Enviar por WhatsApp</button><button class="btn btn-linea" type="submit" value="mail">{ico("mail")} Enviar por email</button></div>
      <p class="nota">No guardamos tus datos: el mensaje se abre en tu WhatsApp o tu correo para que lo envíes tú.</p>
    </form>
    <div class="contacto-der">
      <div class="tarjeta-c rv">
        <div class="fila-c"><span class="ic">{ico("wa")}</span><div><b>WhatsApp y teléfono</b><a href="{wa()}" target="_blank" rel="noopener">{N["tel"]}</a></div></div>
        <div class="fila-c"><span class="ic">{ico("mail")}</span><div><b>Email</b><a href="mailto:{N["email"]}">{N["email"]}</a></div></div>
        <div class="fila-c"><span class="ic">{ico("pin")}</span><div><b>Dónde estamos</b>{N["dir"]}, {N["cp"]}<br><a href="{N["maps"]}" target="_blank" rel="noopener">Cómo llegar</a></div></div>
        <div class="fila-c"><span class="ic">{ico("reloj")}</span><div><b>Horario</b>{N["horario"]}<br><small>Atención telefónica y online</small></div></div>
        <div class="fila-c"><span class="ic">{ico("ig")}</span><div><b>Redes</b><a href="{N["ig"]}" target="_blank" rel="noopener">Instagram</a> · <a href="{N["fb"]}" target="_blank" rel="noopener">Facebook</a> · <a href="{N["tt"]}" target="_blank" rel="noopener">TikTok</a></div></div>
      </div>
      <div class="mapa-g rv"><iframe title="Mapa: Toronjita Gifts en Vigo" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={N["lat"]},{N["lng"]}&z=16&output=embed"></iframe></div>
    </div>
  </div>
</section>

{bloque_faq(faq, "Antes de escribir", "Preguntas", "rápidas")}
'''
    escribir("contacto.html", pagina(
        "Contacto y presupuesto · Toronjita Gifts Vigo",
        f"Pide presupuesto de bouquets de globos, decoraciones y regalos personalizados en Vigo. WhatsApp {N['tel']}. {N['dir']}, Vigo. L–V 10:00–20:30.",
        "contacto.html", cuerpo, "contacto", [schema_negocio(), faq_schema(faq)]))


def assets():
    with open(os.path.join(RAIZ, "img", "gajo.svg"), "w", encoding="utf-8") as f:
        f.write(gajo_svg(True))
    with open(os.path.join(RAIZ, "img", "hoja.svg"), "w", encoding="utf-8") as f:
        f.write(HOJA_SVG.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ""))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    assets()
    for f, _, _, h in PORTADAS:
        portada(f, h)
    for i, s in enumerate(SERVICIOS):
        servicio(s, i)
    sobre()
    contacto()
