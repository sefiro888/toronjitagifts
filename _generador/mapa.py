# -*- coding: utf-8 -*-
"""Mapa de puntos (Américas + Europa + África) con las rutas de los regalos hacia Vigo.
Proyección equirectangular recortada: longitud -135..25, latitud 72..-56."""
import math

LON0, LON1, LAT0, LAT1 = -118, 12, 58, -8
W = 1000
H = round(W * (LAT0 - LAT1) / (LON1 - LON0))
PASO = 1.6

CONTINENTES = [
    # Norteamérica
    [(-168, 66), (-140, 70), (-115, 72), (-95, 72), (-80, 68), (-62, 60), (-55, 50), (-67, 45), (-70, 42), (-76, 35), (-81, 31), (-80, 25),
     (-83, 29), (-90, 30), (-97, 26), (-97, 21), (-92, 18), (-87, 21), (-88, 15), (-83, 10), (-79, 8), (-82, 8), (-86, 12), (-92, 15),
     (-98, 16), (-105, 20), (-110, 24), (-114, 30), (-117, 33), (-121, 36), (-124, 41), (-124, 48), (-130, 55), (-140, 60), (-152, 58), (-165, 60)],
    # Groenlandia
    [(-55, 60), (-45, 60), (-20, 70), (-20, 80), (-60, 80), (-70, 77)],
    # Cuba / Caribe (aprox.)
    [(-85, 22), (-80, 23.2), (-74, 20), (-77, 19.8), (-82, 21.5)],
    # Sudamérica
    [(-80, 8), (-77, 9), (-72, 12), (-62, 11), (-52, 5), (-50, 0), (-44, -2), (-35, -5), (-35, -9), (-39, -15), (-41, -22), (-48, -26),
     (-53, -34), (-58, -38), (-63, -41), (-65, -47), (-69, -52), (-73, -50), (-74, -40), (-72, -30), (-70, -18), (-76, -14), (-81, -6), (-80, -1), (-78, 3)],
    # Europa
    [(-9.5, 37), (-6, 36), (-2, 36.7), (0.5, 39), (3, 42), (7, 43.5), (12, 44), (18, 40), (26, 40), (26, 70), (14, 68), (5, 62), (10, 57.5),
     (8, 55), (5, 53), (2, 51), (-4.5, 48.5), (-1.5, 46), (-1.5, 43.5), (-9, 43.5)],
    # Gran Bretaña e Irlanda
    [(-5.5, 50), (1.5, 51), (0, 53), (-2, 56), (-5, 58.5), (-6, 56), (-3, 54), (-5, 52)],
    [(-10, 51.5), (-6, 52), (-6, 55), (-8, 55.3), (-10, 54)],
    # Islandia
    [(-24, 64), (-14, 64.5), (-14, 66), (-22, 66.5)],
    # África
    [(-17, 21), (-13, 27), (-9.5, 30), (-6, 35.8), (10, 37), (20, 32), (32, 31), (40, 15), (51, 11), (40, -15), (32, -28), (20, -35),
     (18, -34), (12, -17), (9, -1), (9, 4), (-8, 4.5), (-13, 8), (-17, 14)],
]

# Origen de los envíos (historias reales) y destino
ORIGENES = [("EE. UU.", -84, 36, "a"), ("Venezuela", -66.9, 10.5, "b"), ("Colombia", -74.1, 4.7, "b"), ("Madrid", -3.7, 40.4, "d")]
VIGO = (-8.72, 42.24)


def xy(lon, lat):
    return (lon - LON0) / (LON1 - LON0) * W, (LAT0 - lat) / (LAT0 - LAT1) * H


def dentro(x, y, poly):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi:
            c = not c
        j = i
    return c


def mapa_svg():
    puntos = []
    lat = LAT0 - PASO / 2
    while lat > LAT1:
        lon = LON0 + PASO / 2
        while lon < LON1:
            if any(dentro(lon, lat, p) for p in CONTINENTES):
                x, y = xy(lon, lat)
                puntos.append(f"M{x:.0f} {y:.0f}h0")
            lon += PASO
        lat -= PASO
    vx, vy = xy(*VIGO)
    rutas, marcas = [], []
    for k, (nombre, lon, la, pos) in enumerate(ORIGENES):
        x, y = xy(lon, la)
        dist = math.hypot(vx - x, vy - y)
        cx, cy = (x + vx) / 2, min(y, vy) - dist * .32
        d = f"M{x:.1f} {y:.1f} Q{cx:.1f} {cy:.1f} {vx:.1f} {vy:.1f}"
        rutas.append(f'<path id="ruta{k}" class="ruta" d="{d}" style="--d:{k * .5}s"/>'
                     f'<circle class="viajero" r="8"><animateMotion dur="{3.2 + k * .4:.1f}s" begin="{k * .7:.1f}s" repeatCount="indefinite" rotate="auto"><mpath href="#ruta{k}"/></animateMotion></circle>')
        tx = {"a": (x - 20, y - 22, "end"), "b": (x - 22, y + 10, "end"), "d": (x + 14, y + 52, "middle")}[pos]
        marcas.append(f'<circle class="origen" cx="{x:.1f}" cy="{y:.1f}" r="10"/><circle class="origen-onda" cx="{x:.1f}" cy="{y:.1f}" r="10" style="animation-delay:{k * .4}s"/>'
                      f'<text class="m-etq" x="{tx[0]:.1f}" y="{tx[1]:.1f}" text-anchor="{tx[2]}">{nombre}</text>')
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Mapa con regalos enviados a Vigo desde Estados Unidos, Venezuela, Colombia y Madrid">'
            '<defs><linearGradient id="ga" x1="0" x2="1"><stop offset="0" stop-color="#FF3D8B"/><stop offset=".55" stop-color="#FF6A3D"/><stop offset="1" stop-color="#FFD21C"/></linearGradient>'
            '<radialGradient id="gv"><stop offset="0" stop-color="#FFD21C" stop-opacity=".55"/><stop offset="1" stop-color="#FFD21C" stop-opacity="0"/></radialGradient></defs>'
            f'<path class="tierra" d="{"".join(puntos)}"/>'
            f'{"".join(rutas)}{"".join(marcas)}'
            f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="70" fill="url(#gv)"/><circle class="vigo-onda" cx="{vx:.1f}" cy="{vy:.1f}" r="15"/><circle class="vigo" cx="{vx:.1f}" cy="{vy:.1f}" r="14"/>'
            f'<text class="m-vigo" x="{vx - 22:.1f}" y="{vy - 30:.1f}" text-anchor="end">Vigo</text></svg>')
