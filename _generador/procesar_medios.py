# -*- coding: utf-8 -*-
"""Genera img/f/<n>.webp (máx. 1000 px) e img/t/<n>.webp (máx. 520 px)
para todas las fotos de Instagram que usa la web (según datos.py)."""
import glob
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import datos as D  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IG = os.path.join(RAIZ, "assets", "ig")


def usados():
    s = set(D.GALERIA_HOME + D.HERO_HOME + D.FUNDADORA + [D.CIERRE] + D.EXTRA)
    for _, _, n, _ in D.MOMENTOS:
        s.add(n)
    for _, _, n in D.DISTANCIA:
        s.add(n)
    for sv in D.SERVICIOS:
        s.update([sv["hero"], sv["hero2"], sv["hero3"]])
        s.update(sv["galeria"])
        s.update(o[2] for o in sv["opciones"])
        s.update(t[3] for t in sv.get("temporadas", []))
    return sorted(s)


def grandes():
    """Fotos que se ven a pantalla completa: cabeceras de cine."""
    return sorted(set(D.HERO_HOME + [D.CIERRE] + [sv["hero"] for sv in D.SERVICIOS] + [sv["hero2"] for sv in D.SERVICIOS]))


def main():
    for d in ("f", "t", "h"):
        os.makedirs(os.path.join(RAIZ, "img", d), exist_ok=True)
    tam = {}
    for n in usados():
        src = glob.glob(os.path.join(IG, f"{n:03d}_*.jpg"))[0]
        im = Image.open(src).convert("RGB")
        tam[n] = im.size
        for d, mx, q in (("f", 1000, 80), ("t", 520, 74)):
            out = os.path.join(RAIZ, "img", d, f"{n}.webp")
            if os.path.exists(out):
                continue
            c = im.copy()
            c.thumbnail((mx, mx * 2), Image.LANCZOS)
            c.save(out, "WEBP", quality=q, method=6)
        if n in grandes():
            out = os.path.join(RAIZ, "img", "h", f"{n}.webp")
            if not os.path.exists(out):
                c = im.copy()
                c.thumbnail((1800, 3200), Image.LANCZOS)
                c.save(out, "WEBP", quality=74, method=6)
    with open(os.path.join(os.path.dirname(__file__), "tamanos.py"), "w", encoding="utf-8") as f:
        f.write("TAM = " + repr(tam) + "\n")
    print(len(tam), "fotos")


if __name__ == "__main__":
    main()
