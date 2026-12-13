# -*- coding: utf-8 -*-
"""Piezas comunes: cabecera, pie, iconos, SVG del pomelo, fotos..."""
import json
import math
import os
from urllib.parse import quote

from datos import NEGOCIO as N, SERVICIOS, RESENAS
from tamanos import TAM

DOMINIO = "https://sefiro888.github.io/toronjitagifts"  # GitHub Pages (cambiar al dominio propio cuando exista)
VERSION = "18"


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def wa(texto="¡Hola Toronjita! Quería información para una sorpresa 🍊"):
    return f"https://wa.me/{N['wa']}?text={quote(texto)}"


# ---------------------------------------------------------------------------
# Fotos
# ---------------------------------------------------------------------------
def dims(n, mx):
    w, h = TAM[n]
    k = min(1, mx / w, (mx * 2) / h)
    return round(w * k), round(h * k)


def foto(n, alt, cls="", grande=False, lazy=True, extra=""):
    d = "f" if grande else "t"
    w, h = dims(n, 1000 if grande else 520)
    lz = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="img/{d}/{n}.webp" width="{w}" height="{h}" alt="{esc(alt)}"{c}{lz}{extra}>'


# ---------------------------------------------------------------------------
# Iconos de trazo
# ---------------------------------------------------------------------------
ICONOS = {
    "globo": '<path d="M12 2.5c-3.6 0-6.3 2.9-6.3 6.6 0 4 3 7.3 6.3 7.3s6.3-3.3 6.3-7.3c0-3.7-2.7-6.6-6.3-6.6z"/><path d="M11 16.3l-.8 1.6h3.6l-.8-1.6"/><path d="M12 18c-.6 1.3.9 2-.2 3.5"/><path d="M8.7 6.6c.5-1 1.3-1.6 2.3-1.9"/>',
    "burbuja": '<circle cx="12" cy="10" r="7.5"/><path d="M9.3 11.5a2.7 2.7 0 015.4 0v2.2H9.3z"/><circle cx="12" cy="8.3" r="1.6"/><path d="M11 17.5l-.6 1.6h3.2l-.6-1.6M12 19.2v2.3"/><path d="M7.6 7.4c.4-.9 1.1-1.6 2-2"/>',
    "arco": '<path d="M3 21v-7a9 9 0 0118 0v7"/><circle cx="3.6" cy="15" r="1.6"/><circle cx="5" cy="10.6" r="1.6"/><circle cx="8.4" cy="7.2" r="1.6"/><circle cx="12" cy="6" r="1.6"/><circle cx="15.6" cy="7.2" r="1.6"/><circle cx="19" cy="10.6" r="1.6"/><circle cx="20.4" cy="15" r="1.6"/>',
    "tienda": '<path d="M4 10v10.5h16V10"/><path d="M2.8 6.5L4.5 3h15l1.7 3.5c.4 1.9-.9 3.5-2.6 3.5-1.4 0-2.4-1-2.6-2.2-.2 1.2-1.4 2.2-2.8 2.2s-2.6-1-2.8-2.2C10.2 9 9 10 7.6 10S5 9 4.8 7.8"/><path d="M9.5 20.5v-5h5v5"/>',
    "bandeja": '<path d="M2.5 17.5h19"/><path d="M4 17.5a8 8 0 0116 0"/><path d="M12 7.5v2"/><circle cx="12" cy="6.3" r="1.2"/><path d="M8 14.5c.6-1.6 1.8-2.6 3.3-3"/>',
    "corazon": '<path d="M12 20.3S3.3 14.9 3.3 8.9A4.6 4.6 0 0112 6.5a4.6 4.6 0 018.7 2.4c0 6-8.7 11.4-8.7 11.4z"/>',
    "regalo": '<rect x="3.5" y="9" width="17" height="11.5" rx="1.5"/><path d="M2.5 9h19v-3h-19z"/><path d="M12 6v14.5"/><path d="M12 6c-1.5-3.4-5.5-3.6-5.3-1.2.2 1.6 3.4 1.2 5.3 1.2zm0 0c1.5-3.4 5.5-3.6 5.3-1.2-.2 1.6-3.4 1.2-5.3 1.2z"/>',
    "calendario": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M9 15l2 2 4-4"/>',
    "check": '<path d="M4.5 12.5l4.6 4.6L19.5 6.8"/>',
    "flecha": '<path d="M4.5 12h15M13.5 6l6 6-6 6"/>',
    "abajo": '<path d="M6 9l6 6 6-6"/>',
    "tel": '<path d="M6.6 3.5h3l1.5 4.2-2 1.3a11 11 0 006 6l1.3-2 4.2 1.5v3a2 2 0 01-2.2 2A17 17 0 014.6 5.7a2 2 0 012-2.2z"/>',
    "ig": '<rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r=".6"/>',
    "fb": '<path d="M14.5 8.5h2.5v-4h-2.5c-2.5 0-4 1.8-4 4.2v2.3H8v3.8h2.5v6.7h3.8v-6.7H17l.5-3.8h-3.2V9.2c0-.4.3-.7.7-.7z"/>',
    "tt": '<path d="M14 3.5v11.2a3.3 3.3 0 11-3.3-3.3"/><path d="M14 3.5c.4 2.6 2.2 4.4 5 4.6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6l8.5 7 8.5-7"/>',
    "pin": '<path d="M12 21.5s-6.8-6.2-6.8-11.6a6.8 6.8 0 1113.6 0C18.8 15.3 12 21.5 12 21.5z"/><circle cx="12" cy="9.8" r="2.4"/>',
    "reloj": '<circle cx="12" cy="12" r="8.8"/><path d="M12 7v5.3l3.4 2"/>',
    "camion": '<path d="M2.5 6h11v10h-11zM13.5 9.5h4l3 3.5V16h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "estrella": '<path d="M12 2.8l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 16.8l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "varita": '<path d="M4 20L15.5 8.5"/><path d="M17.5 2.5v3M17.5 9.5v3M12.5 7.5h3M19.5 7.5h3M14.3 4.3l1.5 1.5M19.2 9.2l1.5 1.5M20.7 4.3l-1.5 1.5"/>',
    "lapiz": '<path d="M4 20l1-4.5L15.5 5a2.1 2.1 0 013 3L8 18.5z"/><path d="M13.5 7l3 3"/>',
    "sol": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    "mundo": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.6 5.7 3.6 9s-1.1 6.3-3.6 9c-2.5-2.7-3.6-5.7-3.6-9S9.5 5.7 12 3z"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "tijera": '<circle cx="6" cy="6.5" r="2.5"/><circle cx="6" cy="17.5" r="2.5"/><path d="M8 8l12 9M8 16l12-9"/>',
    "ojo": '<path d="M2.5 12s3.6-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.6 6.5-9.5 6.5S2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
    "hoja": '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19c3-4 6-6.5 9.5-8.5"/>',
    "paleta": '<path d="M12 3.2a8.8 8.8 0 00-.2 17.6h1.3a2 2 0 001.4-3.4 1.8 1.8 0 011.3-3.1h1.1A4.9 4.9 0 0022 9.4c0-3.4-4.5-6.2-10-6.2z"/><circle cx="7.8" cy="10" r=".8"/><circle cx="11" cy="7.2" r=".8"/><circle cx="15" cy="7.8" r=".8"/>',
    "camara": '<path d="M3 8h4l1.5-2h7L17 8h4v11H3z"/><circle cx="12" cy="13.5" r="3.5"/><path d="M5.5 10h.1"/>',
}
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 004.74 1.2c5.46 0 9.91-4.45 9.91-9.91S17.5 2 12.04 2zm0 18.15c-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 01-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 4.54 0 8.24 3.7 8.24 8.24s-3.7 8.24-8.24 8.24zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.12-.17.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-2-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.5.11-.11.25-.29.37-.43.12-.14.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.23.25-.87.85-.87 2.07s.89 2.4 1.01 2.56c.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.23-.17-.48-.29z"/></svg>'


def ico(nombre, clase="ico"):
    if nombre == "wa":
        return WA_SVG.replace("<svg ", f'<svg class="{clase}" ', 1)
    return f'<svg class="{clase}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONOS[nombre]}</svg>'



# ---------------------------------------------------------------------------
# Fotos de cabecera (alta resolución) e imágenes opcionales generadas con IA
# ---------------------------------------------------------------------------
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def foto_h(n, alt, cls="", lazy=False, extra=""):
    """Foto grande para cabeceras a pantalla completa (img/h, hasta 1800 px)."""
    w, h = TAM[n]
    k = min(1, 1800 / w, 3200 / h)
    src = f"img/h/{n}.webp" if os.path.exists(os.path.join(RAIZ, "img", "h", f"{n}.webp")) else f"img/f/{n}.webp"
    lz = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{src}" width="{round(w * k)}" height="{round(h * k)}" alt="{esc(alt)}"{c}{lz}{extra}>'


def ia(nombre):
    """Si existe img/ia/<nombre>.(webp|jpg|png) devuelve su ruta: así las imágenes
    generadas con los prompts de prompts-imagenes/ sustituyen solas a las de Instagram."""
    for ext in ("webp", "jpg", "jpeg", "png"):
        r = f"img/ia/{nombre}.{ext}"
        if os.path.exists(os.path.join(RAIZ, r)):
            return r
    return ""


def video(nombre):
    r = f"video/{nombre}.mp4"
    return r if os.path.exists(os.path.join(RAIZ, r)) else ""


# ---------------------------------------------------------------------------
# Tipografía y bloques comunes
# ---------------------------------------------------------------------------
def titulo(eyebrow, texto, mano="", lead="", centro=False, nivel="h2", claro=False):
    m = f" <em>{mano}</em>" if mano else ""
    eb = f'<p class="eti">{eyebrow}</p>' if eyebrow else ""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    c = " centro" if centro else ""
    return f'<div class="titulo rv{c}">{eb}<{nivel} class="h2">{texto}{m}</{nivel}>{ld}</div>'


def subraya(t):
    return f"<em>{t}</em>"


# ---------------------------------------------------------------------------
# El pomelo en SVG (favicon, telón, intro, sello)
# ---------------------------------------------------------------------------
def _p(r, a):
    a = math.radians(a)
    return f"{r * math.cos(a):.2f} {r * math.sin(a):.2f}"


def gajo_path(i, r0=12, r1=80, hueco=5):
    a0 = -90 + i * 45 + hueco
    a1 = a0 + 45 - 2 * hueco
    return f"M{_p(r0, a0)} L{_p(r1, a0)} A{r1} {r1} 0 0 1 {_p(r1, a1)} L{_p(r0, a1)} Z"


def brillo_path(i, r=64):
    a0 = -90 + i * 45 + 14
    a1 = a0 + 12
    return f"M{_p(r, a0)} A{r} {r} 0 0 1 {_p(r, a1)}"


def gajo_svg(xmlns=True, cls=""):
    segs = "".join(
        f'<g class="g{i}"><path d="{gajo_path(i)}" fill="url(#pulpa)" stroke="#F0124F" stroke-width="9" stroke-linejoin="round"/>'
        f'<path d="{brillo_path(i)}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"/></g>'
        for i in range(8))
    x = ' xmlns="http://www.w3.org/2000/svg"' if xmlns else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{x}{c} viewBox="-104 -104 208 208" aria-hidden="true"><defs><radialGradient id="pulpa" cx="0" cy="0" r="80" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#FF4D7D"/><stop offset="1" stop-color="#E80F4C"/></radialGradient></defs>'
            '<circle class="corteza" r="100" fill="#FFD21C"/><circle r="91" fill="#FFF1CF"/>'
            f'<g class="gajos">{segs}</g><circle r="6" fill="#FFF1CF"/></svg>')


HOJA_SVG = '<svg viewBox="0 0 60 40" aria-hidden="true"><path d="M2 30C10 8 34 0 58 6 50 30 26 40 2 30z" fill="#46F01C" stroke="#1E8A2E" stroke-width="2.4" stroke-linejoin="round"/><path d="M8 28C22 22 36 14 50 9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"/></svg>'


def sello(texto, centro_html=""):
    """Sello circular giratorio con texto alrededor y el pomelo en el centro."""
    return (f'<div class="sello" aria-hidden="true"><svg class="sello-txt" viewBox="0 0 200 200"><defs><path id="sc" d="M100 100m-78 0a78 78 0 1 1 156 0a78 78 0 1 1-156 0"/></defs>'
            f'<text><textPath href="#sc">{esc(texto)}</textPath></text></svg><span class="sello-c">{centro_html or gajo_svg(False)}</span></div>')


def estrellas(n=5):
    return '<span class="stars" aria-label="5 estrellas">' + "".join(ico("estrella", "st") for _ in range(n)) + "</span>"


# ---------------------------------------------------------------------------
# Cabecera, pie, comunes
# ---------------------------------------------------------------------------
def mega():
    items = "".join(
        f'<a href="{s["slug"]}" style="--sc:{s["color"]}"><span class="mg-foto"><img src="img/sellos/sello-{s["id"]}.webp" width="560" height="560" alt="" loading="lazy" decoding="async"></span><span class="mg-txt"><small>{i + 1:02d}</small><b>{esc(s["nombre"])}</b><span>{esc(s["resumen"][:64].rsplit(" ", 1)[0])}…</span></span></a>'
        for i, s in enumerate(SERVICIOS))
    return f'''<div class="mega" role="menu"><div class="mega-in">
  <div class="mega-grid">{items}</div>
  <a class="mega-dest" href="contacto.html">{foto(166, "", lazy=True)}<span><small>¿Tienes una idea?</small><b>Lo diseñamos <em>contigo</em></b><i>Pedir presupuesto {ico("flecha")}</i></span></a>
</div></div>'''


def redes(clase):
    return (f'<div class="{clase}">'
            f'<a class="r-ig" href="{N["ig"]}" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram">{ico("ig")}</a>'
            f'<a class="r-fb" href="{N["fb"]}" target="_blank" rel="noopener" aria-label="Facebook" title="Facebook">{ico("fb")}</a>'
            f'<a class="r-tt" href="{N["tt"]}" target="_blank" rel="noopener" aria-label="TikTok" title="TikTok">{ico("tt")}</a>'
            '</div>')


def cab_port(act=None):
    if act is None:
        return ""
    opciones = (("index.html", "A", "Cine"), ("portada-b.html", "B", "Galería"))
    links = "".join(f'<a href="{f}"{CUR_ATTR if f == act else ""} aria-label="Portada {l}: {n}"><b>{l}</b><span>{n}</span></a>' for f, l, n in opciones)
    return f'<nav class="cab-port" aria-label="Elegir portada">{links}</nav>'


CUR_ATTR = ' aria-current="page"'


def cabecera(actual="", portada=None):
    def cur(x):
        return ' aria-current="page"' if x == actual else ""
    serv_m = "".join(f'<a href="{s["slug"]}" style="--i:{i};--sc:{s["color"]}"><img src="img/sellos/sello-{s["id"]}.webp" width="560" height="560" alt="" loading="lazy" decoding="async"><span>{esc(s["nombre"])}</span></a>' for i, s in enumerate(SERVICIOS))
    return f'''<a class="salto" href="#contenido">Saltar al contenido</a>
<header class="cab">
  <div class="cab-in">
    <a class="marca" href="index.html" aria-label="Toronjita Gifts, inicio"><span class="marca-ico">{gajo_svg(False)}</span><b>Toronjita<small>gifts · vigo</small></b></a>
    <nav class="nav" aria-label="Principal">
      <a href="index.html"{cur("inicio")}>Inicio</a>
      <div class="desp"><button aria-expanded="false" aria-haspopup="true">Servicios {ico("abajo")}</button>{mega()}</div>
      <a href="fechas-especiales.html"{cur("fechas")}>Temporada</a>
      <a href="sobre-toronjita.html"{cur("sobre")}>Nuestra historia</a>
      <a href="contacto.html"{cur("contacto")}>Contacto</a>
    </nav>
    <div class="cab-acc">
      {cab_port(portada)}
      {redes("cab-redes")}
      <a class="cab-tel" href="tel:{N["tel_link"]}">{ico("tel")}<span>{N["tel"]}</span></a>
      <a class="btn btn-grad btn-sm" href="{wa()}" target="_blank" rel="noopener" data-cursor="¡Hola!">{ico("wa")}<span>Pedir sorpresa</span></a>
      <button class="burger" aria-label="Abrir menú" aria-expanded="false"><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="movil" aria-label="Menú">
  <div class="movil-in">
    <p class="eti eti-claro">Menú</p>
    <nav class="m-links">
      <a href="index.html" style="--i:0">Inicio</a>
      <a href="sobre-toronjita.html" style="--i:1">Nuestra <em>historia</em></a>
      <a href="fechas-especiales.html" style="--i:2">Temporada</a>
      <a href="contacto.html" style="--i:3">Contacto</a>
    </nav>
    <p class="eti eti-claro" style="margin-top:2rem">Servicios</p>
    <div class="m-serv">{serv_m}</div>
    <div class="m-btns"><a class="btn btn-grad" href="{wa()}" target="_blank" rel="noopener">{ico("wa")} WhatsApp</a><a class="btn btn-glass" href="tel:{N["tel_link"]}">{ico("tel")} Llamar</a></div>
    <p class="eti eti-claro" style="margin-top:2rem">Síguenos</p>
    {redes("m-redes")}
  </div>
</div>'''


def pie_redes():
    return f'''<div class="pie-redes">
  <span class="pr-l">Síguenos y escríbenos</span>
  <div class="pr-g">
    <a class="r-ig" href="{N["ig"]}" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram">{ico("ig")}</a>
    <a class="r-fb" href="{N["fb"]}" target="_blank" rel="noopener" aria-label="Facebook" title="Facebook">{ico("fb")}</a>
    <a class="r-tt" href="{N["tt"]}" target="_blank" rel="noopener" aria-label="TikTok" title="TikTok">{ico("tt")}</a>
    <a class="r-wa" href="{wa()}" target="_blank" rel="noopener" aria-label="WhatsApp" title="WhatsApp">{ico("wa")}</a>
    <a class="r-tel" href="tel:{N["tel_link"]}">{ico("tel")}<span>{N["tel"]}</span></a>
  </div>
</div>'''


ETQ_RESERVA = {"bouquets": "tu bouquet", "englobados": "tu regalo englobado", "eventos": "tu decoración",
               "negocios": "tu escaparate", "brunch": "tu bandeja", "corazon": "tu Dulce Corazón",
               "cajas": "tu caja personalizada", "fechas": "tu fecha especial"}


def invitacion(slug):
    """Mensaje corto del botón flotante según la página (texto visible, texto del WhatsApp)."""
    sid = {s["slug"]: s["id"] for s in SERVICIOS}.get(slug)
    if sid:
        return f"¿Reservamos {ETQ_RESERVA[sid]}?", f"¡Hola Toronjita! Quiero reservar {ETQ_RESERVA[sid]}"
    if slug == "contacto.html":
        return "¿Te ayudamos a reservar?", "¡Hola Toronjita! Quiero reservar mi evento"
    if slug == "fechas-especiales.html":
        return "¿Reservas ya tu fecha?", "¡Hola Toronjita! Quiero reservar una fecha especial"
    if slug == "sobre-toronjita.html":
        return "¿Hablamos de tu evento?", "¡Hola Toronjita! Quiero hablar de mi evento"
    if slug.startswith("index") or slug.startswith("portada"):
        return "¿Preparamos tu sorpresa?", "¡Hola Toronjita! Quiero preparar una sorpresa"
    return "¿Reservamos tu evento?", "¡Hola Toronjita! Quiero reservar mi evento"


def pie(slug=""):
    msg, wa_txt = invitacion(slug)
    serv ="".join(f'<li><a href="{s["slug"]}">{esc(s["nombre"])}</a></li>' for s in SERVICIOS)
    return f'''<footer class="pie">
  <div class="aurora" aria-hidden="true"></div>
  <div class="cont">
    <div class="pie-grid">
      <div class="marca-pie">
        <a class="marca" href="index.html"><span class="marca-ico">{gajo_svg(False)}</span><b>Toronjita<small>gifts · vigo</small></b></a>
        <p>Bouquets de globos, regalos englobados, decoración de eventos y sorpresas personalizadas en Vigo. Algo más que un regalo, desde {N["desde"]}.</p>
        <img class="pie-moneda" src="img/sellos/sello-moneda.webp" alt="Sello Toronjita Gifts" width="560" height="560" loading="lazy">
      </div>
      <div><h4>Servicios</h4><ul>{serv}</ul></div>
      <div><h4>Toronjita</h4><ul><li><a href="index.html">Inicio</a></li><li><a href="sobre-toronjita.html">Nuestra historia</a></li><li><a href="fechas-especiales.html">Calendario de temporada</a></li><li><a href="contacto.html">Pide presupuesto</a></li><li><a href="index.html#armar-sec">Diseña tu sorpresa</a></li><li><a href="index.html#resenas">Opiniones</a></li></ul></div>
      <div><h4>Visítanos</h4><ul class="pie-datos">
        <li>{ico("pin")}<span>{N["dir"]}<br>{N["cp"]}</span></li>
        <li>{ico("reloj")}<span>{N["horario"]}<br><small>Atención telefónica y online</small></span></li>
        <li><a href="tel:{N["tel_link"]}">{ico("tel")}<span>{N["tel"]}</span></a></li>
        <li><a href="mailto:{N["email"]}">{ico("mail")}<span>{N["email"]}</span></a></li>
      </ul></div>
    </div>
    {pie_redes()}
    <p class="pie-gigante" aria-hidden="true">Toronjita</p>
    <div class="pie-legal"><span>© <span class="anio">2026</span> Toronjita Gifts · Vigo, Galicia</span><span>Pago con Bizum · Entregas en Vigo y alrededores · Pedidos desde cualquier país</span></div>
  </div>
</footer>
<div class="flotantes">
  <a class="fab-wa" href="{wa(wa_txt)}" target="_blank" rel="noopener" aria-label="{msg} Reservar por WhatsApp"><span class="fab-wa-t"><b class="fab-wa-eti">Reserva por WhatsApp</b>{msg}</span><span class="fab-wa-ico">{ico("wa")}</span></a>
  <button class="fab arriba" aria-label="Volver arriba">{ico("abajo")}</button>
</div>
<nav class="barra-movil" aria-label="Accesos rápidos">
  <a href="tel:{N["tel_link"]}">{ico("tel")}Llamar</a>
  <a class="r-ig" href="{N["ig"]}" target="_blank" rel="noopener">{ico("ig")}Instagram</a>
  <a class="r-fb" href="{N["fb"]}" target="_blank" rel="noopener">{ico("fb")}Facebook</a>
  <a class="dest" href="index.html#armar-sec">{ico("regalo")}Mi sorpresa</a>
  <a class="r-tt" href="{N["tt"]}" target="_blank" rel="noopener">{ico("tt")}TikTok</a>
</nav>
<div class="visor" role="dialog" aria-modal="true" aria-label="Foto ampliada"><img alt=""><button class="cerrar-v" aria-label="Cerrar">×</button><button class="ant" aria-label="Anterior">‹</button><button class="sig" aria-label="Siguiente">›</button><span class="cont-v"></span></div>
<div class="cursor" aria-hidden="true"><span></span></div>
<div class="telon" aria-hidden="true">{gajo_svg(False)}</div>'''


INTRO = f'''<div class="intro" aria-hidden="true">
  <div class="intro-aurora"></div>
  <div class="intro-c">{gajo_svg(False, "intro-gajo")}<p class="intro-nombre">Toronjita<small>algo más que un regalo</small></p></div>
</div>
<script>(function(){{var q=location.search;if(q.indexOf('intro=no')>-1||(sessionStorage.getItem('tg-intro')&&q.indexOf('intro=si')<0)||matchMedia('(prefers-reduced-motion: reduce)').matches){{document.documentElement.classList.add('sin-intro')}}else{{document.documentElement.classList.add('con-intro');sessionStorage.setItem('tg-intro','1')}}}})();</script>'''


TEMPORADA_JS = """<script>
(function(){var d=new Date(),m=d.getMonth()+1,dia=d.getDate(),t;
var T=[[1,1,1,20,'Año nuevo: <a href="bouquets-de-globos.html">bouquets personalizados</a>'],
[1,21,2,14,'San Valentín: reserva tu <a href="dulce-corazon-y-chocolates.html">Dulce Corazón</a>'],
[2,15,3,19,'Día del Padre: <a href="bandejas-brunch.html">bandejas brunch para papá</a>'],
[3,20,4,20,'Pascua: <a href="fechas-especiales.html">conejitos de globo con chuches</a>'],
[4,21,5,10,'Día de la Madre: <a href="fechas-especiales.html">plazas limitadas</a>'],
[5,11,6,30,'Comuniones: <a href="decoracion-de-eventos.html">reserva tu fecha</a>'],
[7,1,9,30,'Verano: <a href="bandejas-brunch.html">tablas brunch para la piscina</a>'],
[10,1,10,31,'Halloween: <a href="escaparates-e-inauguraciones.html">escaparates de miedo</a>'],
[11,1,12,31,'Navidad: <a href="fechas-especiales.html">reservas abiertas</a> · bolitas con tu foto']];
var v=m*100+dia;for(var i=0;i<T.length;i++){var a=T[i][0]*100+T[i][1],b=T[i][2]*100+T[i][3];if(v>=a&&v<=b){t=T[i][4];break}}
document.querySelectorAll('.temporada').forEach(function(el){if(t){el.querySelector('.t-txt').innerHTML=t;el.hidden=false}});})();
</script>"""


def temporada():
    return '<p class="temporada" hidden><i aria-hidden="true"></i><span class="t-txt"></span></p>'


def schema_negocio():
    return {
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "Store"],
        "@id": DOMINIO + "/#negocio",
        "name": "Toronjita Gifts",
        "alternateName": "Toronjitagifts Globos y Regalos",
        "description": "Bouquets de globos, regalos englobados, decoración de eventos con globos, escaparates, bandejas brunch y regalos personalizados en Vigo.",
        "url": DOMINIO + "/",
        "logo": DOMINIO + "/img/logo.png",
        "image": DOMINIO + "/img/h/166.webp",
        "telephone": "+34 653 100 635",
        "email": N["email"],
        "priceRange": "€€",
        "paymentAccepted": "Bizum, efectivo",
        "address": {"@type": "PostalAddress", "streetAddress": N["dir"], "postalCode": "36203", "addressLocality": "Vigo", "addressRegion": "Pontevedra", "addressCountry": "ES"},
        "geo": {"@type": "GeoCoordinates", "latitude": N["lat"], "longitude": N["lng"]},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "20:30"}],
        "areaServed": ["Vigo", "Área de Vigo", "Galicia", "España"],
        "sameAs": [N["ig"], N["fb"], N["tt"], N["th"]],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5", "reviewCount": str(N["google_n"])},
        "review": [{"@type": "Review", "author": {"@type": "Person", "name": r["n"]}, "reviewRating": {"@type": "Rating", "ratingValue": "5"}, "reviewBody": r["t"]} for r in RESENAS[:4]],
    }


def pagina(titulo_p, desc, slug, cuerpo, actual="", schemas=None, og_img="img/og/inicio.jpg", intro=False, cls="", robots=False, portada=None):
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schemas or []))
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(titulo_p)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMINIO}/{'' if slug == 'index.html' else slug}">
<meta name="theme-color" content="#14040B">{chr(10) + '<meta name="robots" content="noindex">' if robots else ""}
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Toronjita Gifts">
<meta property="og:title" content="{esc(titulo_p)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{DOMINIO}/{'' if slug == 'index.html' else slug}">
<meta property="og:image" content="{DOMINIO}/{og_img}">
<meta property="og:image:secure_url" content="{DOMINIO}/{og_img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(titulo_p)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(titulo_p)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{DOMINIO}/{og_img}">
<link rel="icon" href="img/gajo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/logo-300.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/estilo.css?v={VERSION}">
{INTRO if intro else ""}
{sch}
</head>
<body class="{cls}" data-wa="{N["wa"]}" data-mail="{N["email"]}">
<div class="grano" aria-hidden="true"></div>
{cabecera(actual, portada)}
<main id="contenido">
{cuerpo}
</main>
{pie(slug)}
{TEMPORADA_JS}
<script src="js/app.js?v={VERSION}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------------------
# Pomelo interactivo: 8 gajos que se iluminan con el color de su servicio
# ---------------------------------------------------------------------------
def rueda_svg(pref="p"):
    """La infografía del cliente tal cual, con los 8 gajos iluminables encima (y las etiquetas pulsables)."""
    cx, cy, r0, r1, hueco = 1022, 631, 20, 205, 2.0
    # Zonas de las etiquetas de la imagen (x, y, ancho, alto en px de la imagen 2048x1152)
    zonas = [(980, 240, 310, 92), (1228, 362, 370, 88), (1325, 594, 356, 86), (1238, 830, 426, 86),
             (905, 912, 230, 146), (410, 830, 400, 86), (314, 594, 406, 86), (506, 362, 302, 88)]

    def sector(i):
        a0 = math.radians(-90 + i * 45 + hueco)
        a1 = math.radians(-90 + (i + 1) * 45 - hueco)
        pt = lambda r, a: f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}"
        return f"M{pt(r0, a0)} L{pt(r1, a0)} A{r1} {r1} 0 0 1 {pt(r1, a1)} L{pt(r0, a1)} Z"

    gs = []
    for i, sv in enumerate(SERVICIOS):
        d = sector(i)
        x, y, w, h = zonas[i]
        gs.append(
            f'<g class="gajo-s" tabindex="0" role="button" aria-pressed="false" aria-label="{esc(sv["nombre"])}" data-href="{sv["slug"]}" data-dx="0" data-dy="0" style="--sc:{sv["color"]}">'
            f'<path class="g-sombra" d="{d}"/><path class="g-luz" d="{d}"/><path class="g-borde" d="{d}"/>'
            f'<rect class="g-etq" x="{x}" y="{y}" width="{w}" height="{h}" rx="40"/>'
            '</g>')
    return ('<div class="rueda-infografia">'
            '<img class="infografia-servicios" src="img/ia/infografia-ocho-servicios.png" width="2048" height="1152" '
            'alt="Ocho servicios, una misma esencia: bouquets, regalos englobados, eventos, negocios, brunch, Dulce Corazón, cajas sorpresa y fechas especiales">'
            f'<svg class="infografia-capa" viewBox="0 0 2048 1152" role="group" aria-label="Elige un gajo">'
            f'<circle class="g-aura" cx="{cx}" cy="{cy}" r="250"/>{"".join(gs)}</svg></div>')
