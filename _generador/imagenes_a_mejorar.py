# -*- coding: utf-8 -*-
"""Crea imagenes-a-mejorar/: copia las fotos que usa la web y que conviene
mejorar (baja resolución o portadas de reel con texto encima), clasificadas por
prioridad, con un LEEME.md y una hoja de contactos para verlas de un vistazo.
    python -I _generador/imagenes_a_mejorar.py
"""
import glob
import os
import shutil
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos as D  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IG = os.path.join(RAIZ, "assets", "ig")
OUT = os.path.join(RAIZ, "imagenes-a-mejorar")


def usos():
    """n -> lista de sitios donde aparece, y si se ve en grande."""
    u = {}

    def add(n, donde, grande=False):
        e = u.setdefault(n, {"donde": [], "grande": False})
        if donde not in e["donde"]:
            e["donde"].append(donde)
        e["grande"] = e["grande"] or grande

    for n in D.HERO_HOME[:6]:
        add(n, "Portada · pase de fotos del hero (pantalla completa)", True)
    add(D.CIERRE, "Cierre «¿Preparamos tu sorpresa?» (pantalla completa)", True)
    for i, n in enumerate(D.FUNDADORA):
        add(n, ["Portada · proceso (marco de teléfono)", "Nuestra historia · tarjeta de la cabecera", "Nuestra historia · formación (marco de teléfono)"][i], True)
    for t, _, n, _ in D.MOMENTOS:
        add(n, f"Portada · Momentos «{t}» (tarjeta alta)", True)
    for p, _, n in D.DISTANCIA:
        add(n, f"Portada · Regalos sin fronteras ({p}) (miniatura)")
    for n in D.GALERIA_HOME:
        add(n, "Portada · galería")
    for s in D.SERVICIOS:
        nom = s["nombre"]
        add(s["hero"], f"{nom} · fondo de la cabecera (pantalla completa)", True)
        add(s["hero2"], f"{nom} · tarjeta de la cabecera y foto en arco «Qué es»", True)
        add(s["hero3"], f"{nom} · foto pequeña «Qué es»", True)
        for k, (t, _, n) in enumerate(s["opciones"]):
            add(n, f"{nom} · opción «{t}»" + (" y marco de teléfono «Cómo pedirlo»" if k == 0 else ""), k == 0)
        for n in s["galeria"]:
            add(n, f"{nom} · galería")
        for t, _, _, n in s.get("temporadas", []):
            add(n, f"{nom} · calendario «{t}» (miniatura)")
    return u


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if os.path.isdir(OUT):
        for f in glob.glob(os.path.join(OUT, "*", "*.jpg")):
            os.unlink(f)
    filas = {"1-prioridad-alta": [], "2-prioridad-media": [], "3-galerias": []}
    for n, e in sorted(usos().items()):
        src = glob.glob(os.path.join(IG, f"{n:03d}_*.jpg"))[0]
        w, h = Image.open(src).size
        reel = "_reel_" in os.path.basename(src)
        baja = w < 1000
        if not baja and not (reel and e["grande"] and w < 1200):
            continue
        if e["grande"]:
            cat = "1-prioridad-alta"
        elif any("opción" in d or "Momentos" in d or "calendario" in d for d in e["donde"]):
            cat = "2-prioridad-media"
        else:
            cat = "3-galerias"
        problema = []
        if baja:
            problema.append(f"baja resolución ({w}×{h})")
        if reel:
            problema.append("portada de reel: suele llevar texto, emojis o marca de agua encima")
        filas[cat].append((n, os.path.basename(src), w, h, problema, e["donde"]))
        d = os.path.join(OUT, cat)
        os.makedirs(d, exist_ok=True)
        shutil.copy2(src, os.path.join(d, f"{n:03d}.jpg"))

    # Hojas de contactos por carpeta
    for cat, lst in filas.items():
        if not lst:
            continue
        T, cols = 220, 6
        rows = (len(lst) + cols - 1) // cols
        hoja = Image.new("RGB", (cols * T, rows * (T + 22)), "white")
        dr = ImageDraw.Draw(hoja)
        for k, (n, _, w, h, _, _) in enumerate(lst):
            im = Image.open(os.path.join(OUT, cat, f"{n:03d}.jpg")).convert("RGB")
            im.thumbnail((T - 6, T - 6))
            x, y = (k % cols) * T, (k // cols) * (T + 22)
            hoja.paste(im, (x + (T - im.width) // 2, y + (T - im.height) // 2))
            dr.text((x + 6, y + T + 4), f"{n:03d}  -  {w}x{h} px", fill="black")
        hoja.save(os.path.join(OUT, cat, "_hoja-de-contactos.jpg"), quality=82)

    L = ["# Imágenes a mejorar · Toronjita Gifts", "",
         "Estas son las fotos que usa la web y que **no están a la altura de un diseño premium**: casi todas son portadas de reels de Instagram (unos 600 px de ancho, comprimidas y muchas con texto o emojis encima).",
         "", "Cada foto está copiada con su número (`263.jpg` = foto 263 de `assets/ig`). En cada carpeta hay una `_hoja-de-contactos.jpg` para verlas de un vistazo.", "",
         "## Qué hacer con ellas (de mejor a peor resultado)",
         "1. **Pedir la foto original al cliente** (la del móvil, sin texto): es lo ideal. Vale con que la manden por WhatsApp como *documento* para que no se comprima.",
         "2. **Repetir la foto** en el próximo encargo parecido: fondo limpio (pared lisa o el escaparate), luz de día, móvil en vertical, sin texto.",
         "3. **Mejorarla con IA**: ampliar ×2 (Upscayl, Topaz, Magnific, Krea) y quitar texto/emojis (Photoshop «Relleno generativo», Canva «Borrador mágico», Google Fotos «Borrador mágico»).",
         "", "Cuando tengas la versión buena, guárdala **con el mismo número** en `assets/ig/` (sustituyendo la del mismo número), borra `img/f/<n>.webp`, `img/t/<n>.webp` e `img/h/<n>.webp` y ejecuta:",
         "", "```", "python -I _generador/procesar_medios.py", "python -I _generador/build.py", "```", ""]
    titulos = {"1-prioridad-alta": "Prioridad alta · se ven en grande", "2-prioridad-media": "Prioridad media · tarjetas de opciones, momentos y calendario", "3-galerias": "Galerías · se ven pequeñas (mejorar si hay tiempo)"}
    for cat, lst in filas.items():
        L += [f"## {titulos[cat]} ({len(lst)} fotos) · carpeta `{cat}/`", "", "| Foto | Tamaño | Problema | Dónde aparece |", "|---|---|---|---|"]
        for n, _, w, h, prob, donde in lst:
            L.append(f"| `{n:03d}.jpg` | {w}×{h} | {'; '.join(prob)} | {'<br>'.join(donde)} |")
        L.append("")
    with open(os.path.join(OUT, "LEEME.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    for cat, lst in filas.items():
        print(cat, len(lst))


if __name__ == "__main__":
    main()
