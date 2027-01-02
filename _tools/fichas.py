#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "shapely>=2.0",
#     "cairosvg>=2.7",
#     "pillow>=10.0",
# ]
# ///
"""Genera los íconos, fichas y láminas de compañías y escuadras de SyV.

Uso:
    uv run --script _tools/fichas.py

Determinista: produce exactamente los mismos archivos en cada corrida.
No depende de ningún archivo externo a este repositorio.
"""

from __future__ import annotations

import json
import math
from math import cos, pi, sin
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont
from shapely import affinity, minimum_bounding_circle, minimum_bounding_radius
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[1]
FICHAS_DIR = ROOT / "resources" / "fichas"
COLORES_PATH = FICHAS_DIR / "colores.json"

DEFAULT_COLORES = {
    "fuerzas_armadas": {"fondo": "748A96", "icono": "0A1530"},
    "ejercito_rojo": {"fondo": "430B0C", "icono": "F2EFE8"},
}

BANDOS = ("fuerzas_armadas", "ejercito_rojo")
BANDO_TITULO = {
    "fuerzas_armadas": "Confederación Argentina",
    "ejercito_rojo": "Ejército Rojo",
}

AIRE = 0.055  # separación mínima entre piezas que se cruzan o encajan
SIZE_PX = 512


# ---------------------------------------------------------------------------
# Primitivas geométricas (en coordenadas con +Y hacia arriba, radio ~1)
# ---------------------------------------------------------------------------


def trazo(puntos, ancho, punta="round"):
    return LineString(puntos).buffer(ancho / 2, cap_style=punta, join_style="round", quad_segs=10)


def disco(x, y, r):
    return Point(x, y).buffer(r, quad_segs=14)


def anillo(x, y, r_ext, r_int):
    return disco(x, y, r_ext).difference(disco(x, y, r_int))


def arco(cx, cy, r, ang0_deg, ang1_deg, ancho, pasos=24):
    pts = [
        (
            cx + r * cos(math.radians(ang0_deg + (ang1_deg - ang0_deg) * i / pasos)),
            cy + r * sin(math.radians(ang0_deg + (ang1_deg - ang0_deg) * i / pasos)),
        )
        for i in range(pasos + 1)
    ]
    return trazo(pts, ancho, punta="round")


def cruzar(abajo, arriba, aire=AIRE):
    """`arriba` pasa por delante de `abajo` y le deja un filo de aire."""
    resto = abajo.difference(arriba.buffer(aire))
    trozos = [t for t in getattr(resto, "geoms", [resto]) if t.area > 0.015]
    return unary_union([*trozos, arriba])


def elipse(cx, cy, rx, ry):
    return affinity.scale(disco(0, 0, 1.0), rx, ry, origin=(0, 0)) if (cx == 0 and cy == 0) else affinity.translate(
        affinity.scale(disco(0, 0, 1.0), rx, ry, origin=(0, 0)), cx, cy
    )


def rect_redondeado(x0, y0, x1, y1, r):
    return box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, quad_segs=8)


# ---------------------------------------------------------------------------
# 7 siluetas portadas tal cual de syv-hex-game
# ---------------------------------------------------------------------------


def icono_infanteria():
    """Dos fusiles cruzados (portado de syv-hex-game)."""
    fusil = unary_union([
        Polygon([(-1.0, -0.17), (-1.0, 0.09), (-0.45, 0.1), (-0.38, -0.02), (-0.62, -0.06)]),
        box(-0.5, -0.02, 0.42, 0.13),
        box(0.4, 0.015, 0.96, 0.105),
        Polygon([(-0.32, 0), (-0.18, 0), (-0.25, -0.24), (-0.39, -0.24)]),
        Polygon([(-0.06, 0), (0.1, 0), (0.17, -0.3), (0.02, -0.3)]),
        box(0.84, 0.08, 0.9, 0.2),
        Polygon([(-0.3, 0.12), (-0.24, 0.2), (0.0, 0.2), (0.05, 0.12)]),
    ]).buffer(0.012)
    a = affinity.rotate(fusil, 45, origin=(0, 0))
    return cruzar(affinity.scale(a, -1, 1, origin=(0, 0)), a)


def icono_blindados():
    """Tanque de perfil (portado de syv-hex-game)."""
    oruga = LineString([(-0.68, -0.38), (0.6, -0.38)]).buffer(0.22, quad_segs=8)
    ruedas = unary_union([disco(x, -0.38, 0.105) for x in (-0.66, -0.35, -0.04, 0.27, 0.58)])
    casco = Polygon([(-0.9, -0.1), (-0.8, 0.14), (0.62, 0.14), (0.88, -0.1)])
    torre = Polygon([(-0.52, 0.2), (-0.44, 0.5), (-0.34, 0.56), (0.12, 0.56), (0.32, 0.36), (0.36, 0.2)])
    canon = unary_union([box(0.2, 0.33, 0.97, 0.42), box(0.86, 0.3, 0.99, 0.45), box(-0.3, 0.5, -0.05, 0.66)])
    return unary_union([oruga.difference(ruedas), casco, torre, box(-0.4, 0.1, 0.2, 0.22), canon])


def icono_artilleria():
    """Obús de campaña con el caño en alto (portado de syv-hex-game)."""
    tubo = affinity.rotate(
        unary_union([box(-0.34, -0.14, 0.4, 0.14), box(0.3, -0.09, 1.0, 0.09), box(0.86, -0.15, 1.02, 0.15)]),
        38,
        origin=(0, 0),
    )
    tubo = affinity.translate(tubo, -0.02, 0.02)
    mastil = Polygon([(0.0, -0.2), (-0.84, -0.7), (-0.96, -0.5), (-0.12, 0.12)])
    pala = trazo([(-0.98, -0.4), (-0.84, -0.7)], 0.14)
    escudo = affinity.rotate(box(0.1, -0.28, 0.23, 0.56), 14, origin=(0.16, 0))
    rueda = disco(0.12, -0.36, 0.37)
    llanta = rueda.difference(disco(0.12, -0.36, 0.24))
    rayos = unary_union([
        trazo([(0.12, -0.36), (0.12 + 0.3 * cos(a), -0.36 + 0.3 * sin(a))], 0.075)
        for a in (k * pi / 3 for k in range(6))
    ])
    return cruzar(
        unary_union([tubo, mastil, pala, escudo]).difference(rueda),
        unary_union([llanta, rayos, disco(0.12, -0.36, 0.1)]),
    )


def icono_reconocimiento():
    """Prismáticos (portado de syv-hex-game)."""
    def lado(s):
        cuerpo = Polygon([
            (s * 0.16, 0.62), (s * 0.46, 0.62), (s * 0.54, 0.3),
            (s * 0.84, -0.3), (s * 0.1, -0.3), (s * 0.1, 0.3),
        ]).buffer(0.03)
        return unary_union([
            cuerpo,
            box(min(s * 0.12, s * 0.5), 0.7, max(s * 0.12, s * 0.5), 0.82),
            disco(s * 0.47, -0.36, 0.41),
        ])

    lentes = unary_union([disco(s * 0.47, -0.36, 0.27) for s in (-1, 1)])
    brillo = unary_union([disco(s * 0.47, -0.36, 0.17) for s in (-1, 1)])
    luz = box(-0.045, -0.9, 0.045, 0.9)
    puente = unary_union([box(-0.2, 0.18, 0.2, 0.34), box(-0.2, -0.16, 0.2, -0.02)])
    return unary_union([unary_union([lado(-1), lado(1)]).difference(luz).difference(lentes), brillo, puente])


def icono_ingenieros():
    """Pico y pala cruzados (portado de syv-hex-game)."""
    pico = unary_union([
        trazo([(0, -0.95), (0, 0.72)], 0.13),
        Polygon([
            (-0.66, 0.42), (-0.36, 0.7), (0, 0.8), (0.36, 0.7),
            (0.66, 0.42), (0.36, 0.56), (0, 0.6), (-0.36, 0.56),
        ]).buffer(0.02),
    ])
    hoja = Polygon([
        (-0.24, 0.32), (-0.25, 0.66), (-0.14, 0.86), (0, 0.98),
        (0.14, 0.86), (0.25, 0.66), (0.24, 0.32),
    ]).buffer(0.02)
    pala = unary_union([trazo([(0, -0.8), (0, 0.4)], 0.13), hoja, trazo([(-0.17, -0.9), (0.17, -0.9)], 0.13)])
    return cruzar(affinity.rotate(pico, 40, origin=(0, 0)), affinity.rotate(pala, -40, origin=(0, 0)))


def icono_sanidad():
    """Cruz de brazos iguales (portado de syv-hex-game)."""
    return unary_union([box(-0.27, -0.78, 0.27, 0.78), box(-0.78, -0.27, 0.78, 0.27)]).buffer(0.03)


def icono_comando():
    """Estrella de cinco puntas (portado de syv-hex-game)."""
    puntas = [(r * sin(k * pi / 5), r * cos(k * pi / 5)) for k in range(10) for r in ((0.95, 0.4)[k % 2],)]
    return Polygon(puntas).buffer(0.02)


# ---------------------------------------------------------------------------
# Nuevos íconos de COMPAÑÍAS (10 siluetas nuevas; rancho e intendencia_fa comparten olla)
# ---------------------------------------------------------------------------


def icono_motorizada():
    """Vehículo blindado ligero a rueda (4x4), de perfil bajo y anguloso."""
    rueda_izq = disco(-0.54, -0.32, 0.26)
    rueda_der = disco(0.54, -0.32, 0.26)
    huecos_rueda = unary_union([disco(-0.54, -0.32, 0.115), disco(0.54, -0.32, 0.115)])
    guardabarros = unary_union([disco(-0.54, -0.32, 0.33), disco(0.54, -0.32, 0.33)])

    casco = Polygon([
        (-0.92, -0.26), (-0.96, 0.04), (-0.74, 0.34),
        (0.18, 0.34), (0.48, 0.12), (0.94, 0.04),
        (0.94, -0.24), (0.82, -0.28), (-0.82, -0.28),
    ]).buffer(0.02)
    parabrisas = Polygon([(0.06, 0.08), (0.18, 0.25), (0.40, 0.08)])
    escotilla = box(-0.56, 0.34, -0.14, 0.45).buffer(0.015)
    ventana_tras = rect_redondeado(-0.62, 0.08, -0.24, 0.23, 0.03)
    cuerpo = unary_union([casco, escotilla]).difference(guardabarros).difference(parabrisas).difference(ventana_tras)
    ruedas = unary_union([rueda_izq, rueda_der]).difference(huecos_rueda)
    return unary_union([cuerpo, ruedas])


def icono_mecanizada():
    """Blindado a oruga para tropa (APC): chasis alto para personal, SIN cañón largo."""
    oruga = LineString([(-0.66, -0.34), (0.64, -0.34)]).buffer(0.22, quad_segs=10)
    ruedas = unary_union([disco(x, -0.34, 0.105) for x in (-0.64, -0.32, 0.0, 0.32, 0.62)])
    oruga_calada = oruga.difference(ruedas)

    casco = Polygon([
        (-0.90, -0.06), (-0.84, 0.44), (0.36, 0.44),
        (0.68, 0.22), (0.90, 0.02), (0.86, -0.06),
    ]).buffer(0.02)
    # Escotilla baja de tropa y dos visores anchos (sin torreta ni cañón)
    escotilla = rect_redondeado(-0.54, 0.44, 0.08, 0.56, 0.03)
    visores = unary_union([
        rect_redondeado(-0.62, 0.14, -0.18, 0.28, 0.03),
        rect_redondeado(-0.02, 0.14, 0.38, 0.28, 0.03),
    ])
    return unary_union([oruga_calada, unary_union([casco, escotilla]).difference(visores)])


def icono_monte():
    """Vegetación cerrada (follaje ancho de monte) cruzada con un machete curvo."""
    # Tres hojas anchas de monte en abanico compacto (silueta vegetal inequívoca, sin astillas)
    hoja_c = Polygon([
        (0.0, -0.58), (-0.18, -0.18), (-0.28, 0.28), (-0.16, 0.70), (0.0, 0.92),
        (0.16, 0.70), (0.28, 0.28), (0.18, -0.18),
    ]).buffer(0.02)
    hoja_i = affinity.rotate(affinity.scale(hoja_c, 0.85, 0.84, origin=(0, -0.58)), 34, origin=(0, -0.58))
    hoja_d = affinity.rotate(affinity.scale(hoja_c, 0.85, 0.84, origin=(0, -0.58)), -34, origin=(0, -0.58))
    # Pequeña separación entre hojas para leer las tres láminas
    follaje = unary_union([hoja_i, hoja_c, hoja_d])
    follaje = affinity.rotate(follaje, 24, origin=(0, 0))
    follaje = affinity.translate(follaje, -0.06, -0.04)

    # Machete criollo ancho y curvo cruzando en diagonal limpia
    hoja_machete = Polygon([
        (-0.24, -0.07), (0.34, -0.09), (0.76, -0.02), (0.98, 0.16),
        (0.80, 0.30), (0.36, 0.23), (-0.24, 0.13),
    ]).buffer(0.015)
    mango = Polygon([
        (-0.88, -0.07), (-0.24, -0.06), (-0.24, 0.11), (-0.82, 0.10), (-0.96, 0.01),
    ]).buffer(0.02)
    guarda = rect_redondeado(-0.30, -0.18, -0.19, 0.18, 0.025)
    machete = affinity.rotate(unary_union([hoja_machete, mango, guarda]), 42, origin=(0, 0))
    return cruzar(follaje, machete, aire=0.065)


def icono_montana():
    """Picos cordilleranos con nieve/arista calada."""
    pico_izq = Polygon([(-0.96, -0.52), (-0.22, 0.74), (0.42, -0.52)]).buffer(0.02)
    pico_der = Polygon([(-0.08, -0.52), (0.42, 0.44), (0.96, -0.52)]).buffer(0.02)
    corte_nieve = trazo([(-0.52, 0.25), (-0.34, 0.10), (-0.21, 0.24), (-0.07, 0.09), (0.08, 0.24)], 0.09)
    pico_izq_calado = pico_izq.difference(corte_nieve)
    corte_der = trazo([(0.19, 0.03), (0.35, -0.08), (0.48, 0.04), (0.64, -0.08)], 0.085)
    pico_der_calado = pico_der.difference(corte_der)
    return cruzar(pico_der_calado, pico_izq_calado, aire=0.065)


def icono_aerotransportada():
    """Paracaídas militar redondo con líneas de suspensión y arnés."""
    domo = disco(0, 0.14, 0.86).intersection(box(-1.0, 0.14, 1.0, 1.1))
    festones = unary_union([disco(x, 0.06, 0.21) for x in (-0.54, 0.0, 0.54)])
    cupula = domo.difference(festones).buffer(0.015)

    base_y = -0.62
    cuerdas = unary_union([
        trazo([(-0.78, 0.18), (-0.14, base_y)], 0.088),
        trazo([(-0.27, 0.18), (-0.06, base_y)], 0.085),
        trazo([(0.27, 0.18), (0.06, base_y)], 0.085),
        trazo([(0.78, 0.18), (0.14, base_y)], 0.088),
    ])
    arnes = rect_redondeado(-0.22, -0.84, 0.22, -0.56, 0.06)
    return unary_union([cupula, cuerdas, arnes])


def icono_comandos():
    """Puñal de combate vertical, hoja ancha con acanaladura central."""
    hoja = Polygon([
        (0.0, 0.96), (0.26, 0.52), (0.27, -0.18),
        (-0.27, -0.18), (-0.26, 0.52),
    ]).buffer(0.018)
    acanaladura = rect_redondeado(-0.055, 0.00, 0.055, 0.56, 0.03)
    guarda = Polygon([
        (-0.56, -0.12), (0.56, -0.12), (0.48, -0.30), (-0.48, -0.30),
    ]).buffer(0.025)
    empunadura = rect_redondeado(-0.13, -0.78, 0.13, -0.24, 0.035)
    pomo = disco(0.0, -0.82, 0.17)
    return unary_union([hoja.difference(acanaladura), guarda, empunadura, pomo])


def icono_olla():
    """Olla de campaña con asas, tapa y vapor (Rancho rojo e Intendencia confederada)."""
    cuerpo = Polygon([
        (-0.62, 0.14), (0.62, 0.14), (0.58, -0.58),
        (0.42, -0.78), (-0.42, -0.78), (-0.58, -0.58),
    ]).buffer(0.04)
    asa_izq = anillo(-0.62, -0.08, 0.25, 0.115)
    asa_der = anillo(0.62, -0.08, 0.25, 0.115)
    olla = unary_union([cuerpo, asa_izq, asa_der])

    tapa = unary_union([
        rect_redondeado(-0.66, 0.26, 0.66, 0.41, 0.05),
        anillo(0.0, 0.46, 0.18, 0.075).intersection(box(-0.3, 0.39, 0.3, 0.8)),
    ])
    vapor1 = trazo([(-0.30, 0.56), (-0.37, 0.72), (-0.25, 0.90)], 0.10)
    vapor2 = trazo([(0.30, 0.56), (0.23, 0.72), (0.35, 0.90)], 0.10)
    return unary_union([olla, tapa, vapor1, vapor2])


def icono_intendencia_ejercito_rojo():
    """Carpa militar de campaña (Ejército Rojo: aloja, viste y equipa)."""
    carpa = Polygon([
        (0.0, 0.78), (0.90, -0.58), (-0.90, -0.58),
    ]).buffer(0.03)
    puerta = Polygon([(0.0, 0.14), (0.34, -0.64), (-0.34, -0.64)])
    palo_top = trazo([(0.0, 0.74), (0.0, 0.92)], 0.10)
    base = rect_redondeado(-0.96, -0.68, 0.96, -0.53, 0.035)
    return unary_union([carpa, palo_top, base]).difference(puerta)


def icono_arsenales():
    """Llave fija y martillo cruzados (mantenimiento y maestranza)."""
    # Llave fija (wrench) vertical antes de rotar
    mango_llave = rect_redondeado(-0.11, -0.78, 0.11, 0.56, 0.04)
    cabeza_sup = disco(0.0, 0.64, 0.28).difference(box(-0.13, 0.60, 0.13, 0.98))
    cabeza_inf = disco(0.0, -0.76, 0.22).difference(disco(0.0, -0.76, 0.095))
    llave = unary_union([mango_llave, cabeza_sup, cabeza_inf])

    # Martillo de mecánico
    mango_martillo = rect_redondeado(-0.095, -0.84, 0.095, 0.58, 0.04)
    cabeza_martillo = Polygon([
        (-0.44, 0.42), (0.34, 0.42), (0.50, 0.56), (0.34, 0.70), (-0.44, 0.70),
    ]).buffer(0.025)
    martillo = unary_union([mango_martillo, cabeza_martillo])

    return cruzar(affinity.rotate(martillo, 42, origin=(0, 0)), affinity.rotate(llave, -42, origin=(0, 0)))


def icono_logistica():
    """Camión de carga de perfil: caja alta cuadrada y cabina chata (distinto de motorizada)."""
    rueda_izq = disco(-0.50, -0.44, 0.22)
    rueda_der = disco(0.54, -0.44, 0.22)
    huecos = unary_union([disco(-0.50, -0.44, 0.095), disco(0.54, -0.44, 0.095)])
    arcos = unary_union([disco(-0.50, -0.44, 0.29), disco(0.54, -0.44, 0.29)])

    caja = rect_redondeado(-0.92, -0.18, 0.24, 0.56, 0.04)
    chasis = rect_redondeado(-0.92, -0.40, 0.88, -0.22, 0.03)
    cabina = Polygon([
        (0.32, -0.24), (0.32, 0.36), (0.72, 0.36),
        (0.88, 0.08), (0.88, -0.24),
    ]).buffer(0.025)
    ventana = Polygon([(0.44, 0.06), (0.44, 0.26), (0.68, 0.26), (0.78, 0.06)])
    cuerpo = unary_union([caja, chasis, cabina]).difference(ventana).difference(arcos)
    ruedas = unary_union([rueda_izq, rueda_der]).difference(huecos)
    return unary_union([cuerpo, ruedas])


# ---------------------------------------------------------------------------
# Nuevos íconos de ESCUADRAS (34 siluetas nuevas + tiradores = infanteria)
# ---------------------------------------------------------------------------


def icono_exploristas():
    """Rosa de los vientos / brújula de 4 puntos con aguja inclinada."""
    aro = anillo(0.0, 0.0, 0.84, 0.65)
    marcas = unary_union([
        rect_redondeado(-0.085, 0.70, 0.085, 0.96, 0.025),
        rect_redondeado(-0.085, -0.96, 0.085, -0.70, 0.025),
        rect_redondeado(0.70, -0.085, 0.96, 0.085, 0.025),
        rect_redondeado(-0.96, -0.085, -0.70, 0.085, 0.025),
    ])
    aguja_ext = Polygon([(0.0, 0.62), (0.25, 0.0), (0.0, -0.62), (-0.25, 0.0)])
    hueco_sur = Polygon([(0.0, -0.06), (0.11, -0.06), (0.0, -0.38), (-0.11, -0.06)])
    centro = disco(0.0, 0.0, 0.09)
    aguja = affinity.rotate(aguja_ext.difference(hueco_sur).difference(centro), -35, origin=(0, 0))
    return unary_union([aro, marcas, aguja])


def icono_observacion():
    """Retícula de tiro / mira telescópica (observación adelantada)."""
    aro = anillo(0.0, 0.0, 0.74, 0.56)
    trazos = unary_union([
        rect_redondeado(-0.075, 0.30, 0.075, 0.96, 0.025),
        rect_redondeado(-0.075, -0.96, 0.075, -0.30, 0.025),
        rect_redondeado(0.30, -0.075, 0.96, 0.075, 0.025),
        rect_redondeado(-0.96, -0.075, -0.30, 0.075, 0.025),
    ])
    punto = disco(0.0, 0.0, 0.14)
    return unary_union([aro, trazos, punto])


def icono_patrulla():
    """Dos pisadas de bota militar escalonadas."""
    def bota(cx, cy, espejo=1):
        # Suela delantera y taco separados por el arco
        suela = Polygon([
            (-0.18, -0.02), (0.18, -0.02), (0.23, 0.24),
            (0.18, 0.46), (0.02, 0.56), (-0.16, 0.48), (-0.22, 0.24),
        ]).buffer(0.03)
        taco = rect_redondeado(-0.18, -0.44, 0.18, -0.14, 0.06)
        huella = unary_union([suela, taco])
        if espejo < 0:
            huella = affinity.scale(huella, -1, 1, origin=(0, 0))
        return affinity.translate(huella, cx, cy)

    return unary_union([bota(-0.36, -0.18, 1), bota(0.36, 0.18, -1)])


def icono_inteligencia():
    """Ojo estilizado abierto con iris calado y pupila."""
    # Intersección de dos círculos grandes forma una almendra perfecta
    almendra = disco(0.0, -0.68, 1.18).intersection(disco(0.0, 0.68, 1.18))
    almendra = affinity.scale(almendra, 0.98, 1.04, origin=(0, 0))
    iris_hueco = disco(0.0, 0.0, 0.36)
    pupila = disco(0.0, 0.0, 0.19)
    return unary_union([almendra.difference(iris_hueco), pupila])


def icono_analisis():
    """Lupa de análisis con barras de informe centradas dentro del lente."""
    lente = anillo(-0.16, 0.18, 0.62, 0.40)
    mango = trazo([(0.24, -0.22), (0.76, -0.74)], 0.24, punta="round")
    barras = unary_union([
        rect_redondeado(-0.36, 0.00, -0.20, 0.22, 0.025),
        rect_redondeado(-0.11, 0.00, 0.05, 0.36, 0.025),
    ])
    return unary_union([lente, mango, barras])


def icono_guardia():
    """Escudo clásico de seguridad con chevrón interior calado."""
    escudo = Polygon([
        (-0.72, 0.78), (0.72, 0.78), (0.72, 0.05),
        (0.56, -0.44), (0.0, -0.88), (-0.56, -0.44), (-0.72, 0.05),
    ]).buffer(0.04)
    chevron = trazo([(-0.42, 0.16), (0.0, -0.24), (0.42, 0.16)], 0.14, punta="flat")
    return escudo.difference(chevron)


def icono_guardia_de_la_mesa():
    """Dos alabardas ceremoniales verticales custodiando el disco central de la Mesa."""
    def alabarda(x, s):
        asta = rect_redondeado(x - 0.10, -0.84, x + 0.10, 0.44, 0.035)
        punta = Polygon([
            (x, 0.94), (x + 0.22, 0.44), (x, 0.28), (x - 0.22, 0.44),
        ]).buffer(0.02)
        hacha = Polygon([
            (x, 0.44), (x + s * 0.36, 0.56), (x + s * 0.36, 0.16), (x, 0.24),
        ]).buffer(0.02)
        return unary_union([asta, punta, hacha])

    mesa = disco(0.0, -0.10, 0.38).difference(disco(0.0, -0.10, 0.17))
    return unary_union([alabarda(-0.56, -1), alabarda(0.56, 1), mesa])


def icono_centinelas():
    """Torre almenada / atalaya con aspillera vertical."""
    cuerpo = Polygon([
        (-0.48, -0.82), (0.48, -0.82), (0.40, 0.34), (-0.40, 0.34),
    ]).buffer(0.02)
    base = rect_redondeado(-0.62, -0.88, 0.62, -0.68, 0.03)
    corona = rect_redondeado(-0.56, 0.32, 0.56, 0.56, 0.02)
    almenas = unary_union([
        rect_redondeado(-0.56, 0.50, -0.26, 0.84, 0.025),
        rect_redondeado(-0.15, 0.50, 0.15, 0.84, 0.025),
        rect_redondeado(0.26, 0.50, 0.56, 0.84, 0.025),
    ])
    aspillera = rect_redondeado(-0.08, -0.34, 0.08, 0.16, 0.04)
    return unary_union([cuerpo, base, corona, almenas]).difference(aspillera)


def icono_escolta():
    """Formación de escolta: dos alas/chevrones laterales flanqueando un núcleo central."""
    ala_izq = Polygon([
        (-0.44, 0.72), (-0.94, 0.0), (-0.44, -0.72),
        (-0.18, -0.56), (-0.56, 0.0), (-0.18, 0.56),
    ]).buffer(0.025)
    ala_der = affinity.scale(ala_izq, -1, 1, origin=(0, 0))
    nucleo = Polygon([(0.0, 0.36), (0.28, 0.0), (0.0, -0.36), (-0.28, 0.0)]).buffer(0.02)
    return unary_union([ala_izq, ala_der, nucleo])


def icono_cocina():
    """Tenedor y cuchilla de rancho cruzados."""
    cuchillo = unary_union([
        rect_redondeado(-0.095, -0.84, 0.095, -0.10, 0.04),
        Polygon([
            (-0.11, -0.12), (0.19, -0.12), (0.23, 0.74), (0.03, 0.94), (-0.15, 0.74),
        ]).buffer(0.02),
    ])
    mango_ten = rect_redondeado(-0.095, -0.84, 0.095, 0.24, 0.04)
    base_ten = rect_redondeado(-0.27, 0.19, 0.27, 0.40, 0.06)
    dientes = unary_union([
        rect_redondeado(-0.27, 0.34, -0.135, 0.90, 0.04),
        rect_redondeado(-0.068, 0.34, 0.068, 0.90, 0.04),
        rect_redondeado(0.135, 0.34, 0.27, 0.90, 0.04),
    ])
    tenedor = unary_union([mango_ten, base_ten, dientes])
    return cruzar(affinity.rotate(cuchillo, -42, origin=(0, 0)), affinity.rotate(tenedor, 42, origin=(0, 0)))


def icono_raciones():
    """Lata de ración militar chata con tapa enrollándose y llave de apertura."""
    cuerpo = rect_redondeado(-0.82, -0.58, 0.66, 0.24, 0.10)
    borde_sup = rect_redondeado(-0.88, 0.12, 0.72, 0.28, 0.06)
    borde_inf = rect_redondeado(-0.88, -0.62, 0.72, -0.46, 0.06)
    # Una única ranura limpia de etiqueta/relieve para no recargar a 32px
    etiqueta = rect_redondeado(-0.56, -0.26, 0.40, -0.10, 0.03)
    # Rollo de tapa y llave grande arriba a la derecha
    rollo_tapa = disco(0.42, 0.48, 0.20)
    tirilla = trazo([(-0.46, 0.34), (0.42, 0.48)], 0.11, punta="round")
    aro_llave = anillo(0.76, 0.52, 0.22, 0.10)
    vastago_llave = rect_redondeado(0.38, 0.44, 0.62, 0.58, 0.02)
    lata = unary_union([cuerpo, borde_sup, borde_inf]).difference(etiqueta)
    return unary_union([lata, rollo_tapa, tirilla, vastago_llave, aro_llave])


def icono_reparto():
    """Zorra / carretilla de mano recia llevando un bulto grande de reparto."""
    rueda = anillo(-0.54, -0.52, 0.28, 0.115)
    bastidor = unary_union([
        trazo([(-0.76, 0.80), (-0.42, -0.38), (0.80, -0.70)], 0.16, punta="round"),
        trazo([(-0.96, 0.72), (-0.72, 0.82)], 0.16, punta="round"),
    ])
    caja = affinity.rotate(rect_redondeado(-0.36, -0.30, 0.56, 0.56, 0.06), -15, origin=(0, 0))
    caja = affinity.translate(caja, 0.16, 0.08)
    muesca = affinity.translate(
        affinity.rotate(rect_redondeado(-0.10, 0.26, 0.26, 0.44, 0.03), -15, origin=(0, 0)),
        0.16,
        0.08,
    )
    return unary_union([cruzar(bastidor, rueda, aire=0.055), caja.difference(muesca)])


def icono_sala():
    """Catre / cama de hospital de campaña con almohada y cruz encima."""
    respaldo_izq = rect_redondeado(-0.88, -0.68, -0.68, 0.28, 0.05)
    respaldo_der = rect_redondeado(0.68, -0.68, 0.88, 0.02, 0.05)
    larguero = rect_redondeado(-0.84, -0.44, 0.84, -0.18, 0.05)
    colchon = rect_redondeado(-0.64, -0.14, 0.64, 0.12, 0.08)
    almohada = elipse(-0.42, 0.22, 0.22, 0.13)
    cruz = unary_union([box(-0.11, 0.30, 0.11, 0.86), box(-0.28, 0.47, 0.28, 0.69)]).buffer(0.02)
    cruz = affinity.translate(cruz, 0.18, 0.04)
    return unary_union([respaldo_izq, respaldo_der, larguero, colchon, almohada, cruz])


def icono_evacuacion():
    """Flecha gruesa de extracción con cruz sanitaria calada en el cuerpo."""
    flecha = Polygon([
        (-0.92, 0.38), (0.04, 0.38), (0.04, 0.72),
        (0.94, 0.0), (0.04, -0.72), (0.04, -0.38), (-0.92, -0.38),
    ]).buffer(0.03)
    cruz = unary_union([
        box(-0.42, -0.26, -0.20, 0.26),
        box(-0.57, -0.11, -0.05, 0.11),
    ]).buffer(0.015)
    return flecha.difference(cruz)


def icono_deposito():
    """Tres cajones de abastecimiento apilados en pirámide (2 abajo, 1 arriba)."""
    c1 = rect_redondeado(-0.82, -0.64, -0.06, 0.04, 0.04)
    c2 = rect_redondeado(0.06, -0.64, 0.82, 0.04, 0.04)
    c3 = rect_redondeado(-0.38, 0.16, 0.38, 0.84, 0.04)
    muescas = unary_union([
        rect_redondeado(-0.58, -0.18, -0.30, -0.06, 0.025),
        rect_redondeado(0.30, -0.18, 0.58, -0.06, 0.025),
        rect_redondeado(-0.14, 0.62, 0.14, 0.74, 0.025),
    ])
    return unary_union([c1, c2, c3]).difference(muescas)


def icono_taller():
    """Engranaje macizo de 8 dientes (taller / mecánica)."""
    cuerpo = disco(0.0, 0.0, 0.68)
    dientes = []
    for k in range(8):
        d = Polygon([(-0.16, 0.58), (0.16, 0.58), (0.12, 0.92), (-0.12, 0.92)]).buffer(0.02)
        dientes.append(affinity.rotate(d, k * 45, origin=(0, 0)))
    agujero = disco(0.0, 0.0, 0.30)
    return unary_union([cuerpo, *dientes]).difference(agujero)


def icono_convoy():
    """Dos frentes de camión escalonados en columna (convoy)."""
    def frente_camion(cx, cy, s=1.0):
        cab = rect_redondeado(-0.48, -0.34, 0.48, 0.48, 0.08)
        parabrisas = rect_redondeado(-0.35, 0.06, 0.35, 0.36, 0.04)
        faros = unary_union([disco(-0.26, -0.14, 0.10), disco(0.26, -0.14, 0.10)])
        ruedas = unary_union([
            rect_redondeado(-0.46, -0.56, -0.22, -0.26, 0.05),
            rect_redondeado(0.22, -0.56, 0.46, -0.26, 0.05),
        ])
        g = unary_union([cab, ruedas]).difference(parabrisas).difference(faros)
        g = affinity.scale(g, s, s, origin=(0, 0))
        return affinity.translate(g, cx, cy)

    trasero = frente_camion(-0.28, 0.24, 0.88)
    delantero = frente_camion(0.26, -0.22, 0.92)
    return cruzar(trasero, delantero, aire=0.07)


def icono_apoyo():
    """Arma de apoyo pesada sobre trípode (ametralladora pesada de perfil)."""
    cajon = rect_redondeado(-0.56, 0.14, 0.30, 0.48, 0.05)
    cano = rect_redondeado(0.24, 0.24, 0.96, 0.40, 0.03)
    apagallamas = box(0.82, 0.20, 0.98, 0.44).buffer(0.02)
    culata = Polygon([(-0.92, 0.06), (-0.92, 0.40), (-0.50, 0.42), (-0.50, 0.14)]).buffer(0.025)
    tambor = rect_redondeado(-0.24, -0.14, 0.14, 0.18, 0.05)
    mira = rect_redondeado(-0.26, 0.44, 0.02, 0.60, 0.025)
    arma = unary_union([cajon, cano, apagallamas, culata, tambor, mira])

    pivote = disco(0.02, 0.02, 0.14)
    patas = unary_union([
        trazo([(0.02, 0.04), (-0.68, -0.78)], 0.155),
        trazo([(0.02, 0.04), (0.04, -0.76)], 0.14),
        trazo([(0.02, 0.04), (0.76, -0.78)], 0.155),
    ])
    return unary_union([arma, pivote, patas])


def icono_porteo():
    """Parihuela / carga atada sobre dos varas largas horizontales para llevar a pulso."""
    vara = rect_redondeado(-0.96, -0.44, 0.96, -0.24, 0.07)
    empunaduras = unary_union([
        rect_redondeado(-0.84, -0.54, -0.70, -0.14, 0.04),
        rect_redondeado(0.70, -0.54, 0.84, -0.14, 0.04),
    ])
    # Bulto grande y alto apoyado sobre las varas, con correas diagonales/verticales
    bulto = rect_redondeado(-0.54, -0.16, 0.54, 0.58, 0.10)
    correas = unary_union([
        box(-0.28, -0.20, -0.16, 0.62),
        box(0.16, -0.20, 0.28, 0.62),
    ])
    return unary_union([vara, empunaduras, bulto.difference(correas)])


def icono_equipo_de_asalto():
    """Granada de mano de fragmentación inclinada (palanca, anilla y cuerpo ranurado)."""
    cuerpo = elipse(-0.04, -0.16, 0.50, 0.62)
    ranuras = unary_union([
        box(-0.62, -0.02, 0.54, 0.10),
        box(-0.62, -0.38, 0.54, -0.26),
    ])
    cuerpo_calado = cuerpo.difference(ranuras)
    cuello = rect_redondeado(-0.22, 0.40, 0.14, 0.72, 0.04)
    cabezal = rect_redondeado(-0.28, 0.64, 0.26, 0.86, 0.05)
    palanca = trazo([(0.20, 0.75), (0.60, 0.50), (0.68, -0.22)], 0.14, punta="round")
    anilla = anillo(-0.48, 0.66, 0.22, 0.10)
    granada = unary_union([cuerpo_calado, cuello, cabezal, palanca, anilla])
    return affinity.rotate(granada, -18, origin=(0, 0))


def icono_tripulacion():
    """Casco de tanquista de perfil con orejera circular y antiparras en la frente."""
    # Perfil mirando a la derecha: cúpula acolchada, nuca baja y orejera
    cupula = disco(-0.06, 0.10, 0.68)
    recorte_cara = Polygon([(0.16, -0.70), (0.95, -0.70), (0.95, 0.04), (0.34, 0.04), (0.20, -0.36)])
    nuca = Polygon([(-0.72, 0.06), (-0.76, -0.58), (-0.28, -0.70), (-0.16, -0.18)]).buffer(0.05)
    # Visera / borde frontal + antiparras sobresaliendo en la frente
    antiparras = rect_redondeado(0.32, 0.10, 0.84, 0.42, 0.10)
    lente = rect_redondeado(0.48, 0.17, 0.74, 0.35, 0.05)
    # Cinta elástica de las antiparras (corte sutil en la sien) y gran auricular en la oreja
    casco = unary_union([cupula, nuca]).difference(recorte_cara)
    casco = unary_union([casco, antiparras]).difference(lente)
    # Orejera / auricular grande de intercomunicador sobre el perfil (con anillo calado)
    hueco_oreja = disco(-0.08, -0.16, 0.30)
    orejera = disco(-0.08, -0.16, 0.24).difference(disco(-0.08, -0.16, 0.10))
    # Micrófono corto hacia la derecha
    micro = trazo([(0.14, -0.26), (0.48, -0.44)], 0.10, punta="round")
    return unary_union([casco.difference(hueco_oreja), orejera, micro])


def icono_radio():
    """Antena vertical con ondas de radio a ambos lados."""
    mastil = Polygon([(-0.125, -0.84), (0.125, -0.84), (0.07, 0.44), (-0.07, 0.44)]).buffer(0.02)
    base = rect_redondeado(-0.38, -0.88, 0.38, -0.70, 0.04)
    punta = disco(0.0, 0.44, 0.165)
    ondas = unary_union([
        arco(0.0, 0.44, 0.40, -42, 42, 0.125),
        arco(0.0, 0.44, 0.72, -46, 46, 0.125),
        arco(0.0, 0.44, 0.40, 138, 222, 0.125),
        arco(0.0, 0.44, 0.72, 134, 226, 0.125),
    ])
    return unary_union([mastil, base, punta, ondas])


def icono_pieza():
    """Dos caños de cañón cruzados (pieza de artillería, distinto del obús lateral y los fusiles)."""
    cano = unary_union([
        Polygon([(-0.82, -0.15), (0.76, -0.09), (0.76, 0.09), (-0.82, 0.15)]).buffer(0.02),
        # Freno de boca ancho adelante
        rect_redondeado(0.68, -0.15, 0.92, 0.15, 0.03),
        # Aro de refuerzo central
        rect_redondeado(-0.16, -0.18, 0.02, 0.18, 0.03),
        # Cascabel / cierre redondo atrás
        disco(-0.90, 0.0, 0.13),
    ])
    a = affinity.rotate(cano, 38, origin=(0, 0))
    b = affinity.scale(a, -1, 1, origin=(0, 0))
    return cruzar(b, a, aire=0.065)


def icono_municion():
    """Tres proyectiles / obuses verticales en fila."""
    def proyectil(cx, alto=0.80):
        cuerpo = Polygon([
            (cx - 0.165, -0.78), (cx + 0.165, -0.78),
            (cx + 0.165, alto * 0.22),
            (cx + 0.12, alto * 0.65),
            (cx, alto),
            (cx - 0.12, alto * 0.65),
            (cx - 0.165, alto * 0.22),
        ]).buffer(0.015)
        banda = box(cx - 0.22, -0.58, cx + 0.22, -0.47)
        return cuerpo.difference(banda)

    return unary_union([proyectil(-0.60, 0.68), proyectil(0.0, 0.90), proyectil(0.60, 0.68)])


def icono_zapistas():
    """Cizalla cortaalambres pesada inclinada en diagonal (zapadores / brechas)."""
    def mitad(s):
        mango = trazo([(s * 0.42, -0.84), (s * 0.36, -0.34), (s * 0.08, -0.02)], 0.19, punta="round")
        mordaza = Polygon([
            (s * 0.02, -0.04), (s * 0.26, 0.14), (s * 0.40, 0.48),
            (s * 0.18, 0.88), (s * 0.06, 0.78), (s * 0.18, 0.46), (s * 0.06, 0.22),
        ]).buffer(0.025)
        return unary_union([mango, mordaza])

    pivote = disco(0.0, 0.02, 0.24)
    remache = disco(0.0, 0.02, 0.10)
    cizalla = unary_union([mitad(-1), mitad(1), pivote]).difference(remache)
    return affinity.rotate(cizalla, -36, origin=(0, 0))


def icono_mesa_de_los_siete():
    """Mesa redonda central rodeada por siete asientos iguales."""
    mesa = anillo(0.0, 0.0, 0.44, 0.20)
    asientos = [
        disco(0.72 * sin(2 * pi * k / 7), 0.72 * cos(2 * pi * k / 7), 0.18)
        for k in range(7)
    ]
    return unary_union([mesa, *asientos])


def icono_edecania_y_cifra():
    """Sobre de despacho sellado con lacre al centro."""
    sobre = rect_redondeado(-0.86, -0.56, 0.86, 0.56, 0.06)
    pliegue = trazo([(-0.86, 0.50), (0.0, -0.06), (0.86, 0.50)], 0.115, punta="flat")
    hueco_sello = disco(0.0, -0.06, 0.29)
    sello = disco(0.0, -0.06, 0.20)
    return unary_union([sobre.difference(pliegue).difference(hueco_sello), sello])


def icono_capellania():
    """Cruz latina esbelta sobre base escalonada (bien distinta de la cruz griega de sanidad)."""
    vertical = rect_redondeado(-0.145, -0.68, 0.145, 0.92, 0.02)
    travesano = rect_redondeado(-0.56, 0.26, 0.56, 0.54, 0.02)
    grada_sup = rect_redondeado(-0.36, -0.76, 0.36, -0.58, 0.02)
    grada_inf = rect_redondeado(-0.58, -0.92, 0.58, -0.72, 0.02)
    return unary_union([vertical, travesano, grada_sup, grada_inf])


def icono_sala_de_guerra():
    """Mapa táctico plegado en tres paños (acordeón) con marca de objetivo."""
    p1 = Polygon([(-0.90, -0.56), (-0.36, -0.72), (-0.36, 0.56), (-0.90, 0.72)]).buffer(0.02)
    p2 = Polygon([(-0.24, -0.72), (0.24, -0.56), (0.24, 0.72), (-0.24, 0.56)]).buffer(0.02)
    p3 = Polygon([(0.36, -0.56), (0.90, -0.72), (0.90, 0.56), (0.36, 0.72)]).buffer(0.02)
    x1 = trazo([(-0.15, 0.23), (0.15, -0.07)], 0.095, punta="flat")
    x2 = trazo([(-0.15, -0.07), (0.15, 0.23)], 0.095, punta="flat")
    p2_calado = p2.difference(unary_union([x1, x2]))
    return unary_union([p1, p2_calado, p3])


def icono_cifra():
    """Candado cerrado con ojo de cerradura (criptografía y secreto)."""
    cuerpo = rect_redondeado(-0.62, -0.82, 0.62, 0.08, 0.08)
    arco_ext = unary_union([disco(0.0, 0.34, 0.44), box(-0.44, 0.0, 0.44, 0.34)])
    arco_int = unary_union([disco(0.0, 0.34, 0.24), box(-0.24, -0.04, 0.24, 0.34)])
    grillete = arco_ext.difference(arco_int)
    cerradura = unary_union([
        disco(0.0, -0.26, 0.14),
        Polygon([(-0.07, -0.30), (0.07, -0.30), (0.11, -0.60), (-0.11, -0.60)]),
    ])
    return unary_union([cuerpo, grillete]).difference(cerradura)


def icono_enlace_con_los_pueblos():
    """Dos eslabones gruesos enlazados a 45° (vínculo / enlace)."""
    def eslabon(dx):
        ext = LineString([(-0.32, 0.0), (0.32, 0.0)]).buffer(0.32, quad_segs=12)
        inte = LineString([(-0.30, 0.0), (0.30, 0.0)]).buffer(0.15, quad_segs=12)
        return affinity.translate(ext.difference(inte), dx, 0.0)

    a = affinity.rotate(eslabon(-0.30), 42, origin=(0, 0))
    b = affinity.rotate(eslabon(0.30), 42, origin=(0, 0))
    # Entrelazado: la mitad superior de b pasa arriba y la inferior pasa abajo
    corte_sup = box(-1.2, 0.0, 1.2, 1.2)
    b_sup = b.intersection(corte_sup)
    b_inf = b.difference(corte_sup)
    parcial = cruzar(b_inf, a, aire=0.055)
    return cruzar(parcial, b_sup, aire=0.055)


def icono_barraca():
    """Barracón rectangular de techo a dos aguas con puerta y ventanas."""
    pared = rect_redondeado(-0.74, -0.66, 0.74, 0.10, 0.03)
    techo = Polygon([(-0.92, 0.04), (0.0, 0.72), (0.92, 0.04), (0.82, -0.06), (-0.82, -0.06)]).buffer(0.025)
    chimenea = rect_redondeado(0.34, 0.30, 0.56, 0.72, 0.02)
    puerta = rect_redondeado(-0.16, -0.70, 0.16, -0.10, 0.03)
    v_izq = rect_redondeado(-0.56, -0.34, -0.32, -0.10, 0.025)
    v_der = rect_redondeado(0.32, -0.34, 0.56, -0.10, 0.025)
    return unary_union([pared, techo, chimenea]).difference(unary_union([puerta, v_izq, v_der]))


def icono_pertrechos():
    """Mochila militar de campaña con tapa curva, bolsillos laterales y rollo inferior."""
    cuerpo = rect_redondeado(-0.52, -0.44, 0.52, 0.62, 0.16)
    # Corte curvo de la solapa superior (sin dos agujeros que parezcan ojos)
    corte_solapa = trazo([(-0.56, 0.22), (0.0, 0.06), (0.56, 0.22)], 0.11, punta="flat")
    # Bolsillo frontal inferior separado por corte limpio en U invertida
    bolsillo_izq = rect_redondeado(-0.82, -0.36, -0.60, 0.16, 0.08)
    bolsillo_der = rect_redondeado(0.60, -0.36, 0.82, 0.16, 0.08)
    rollo = rect_redondeado(-0.64, -0.82, 0.64, -0.52, 0.12)
    asa = anillo(0.0, 0.64, 0.24, 0.11).intersection(box(-0.3, 0.62, 0.3, 1.0))
    # Hebilla central maciza sobre la solapa
    hebilla = rect_redondeado(-0.10, -0.06, 0.10, 0.22, 0.03)
    return unary_union([cuerpo.difference(corte_solapa), hebilla, bolsillo_izq, bolsillo_der, rollo, asa])


def icono_laboratorio():
    """Matraz Erlenmeyer con nivel de líquido y dos burbujas claras."""
    cuello = rect_redondeado(-0.22, 0.26, 0.22, 0.84, 0.03)
    borde = rect_redondeado(-0.34, 0.72, 0.34, 0.90, 0.06)
    cono = Polygon([
        (-0.22, 0.30), (0.22, 0.30),
        (0.76, -0.64), (0.64, -0.84),
        (-0.64, -0.84), (-0.76, -0.64),
    ]).buffer(0.04)
    matraz = unary_union([cuello, borde, cono])

    vacio_sup = Polygon([
        (-0.10, 0.26), (0.10, 0.26),
        (0.32, -0.08), (-0.32, -0.08),
    ]).buffer(0.01)
    burbujas = unary_union([disco(-0.18, -0.44, 0.13), disco(0.18, -0.34, 0.105)])
    return matraz.difference(vacio_sup).difference(burbujas)


# ---------------------------------------------------------------------------
# Catálogo completo y pesos ópticos
# ---------------------------------------------------------------------------

ICONOS_COMPANIAS = {
    "motorizada": icono_motorizada,
    "mecanizada": icono_mecanizada,
    "monte": icono_monte,
    "montana": icono_montana,
    "aerotransportada": icono_aerotransportada,
    "comandos": icono_comandos,
    "tanques": icono_blindados,
    "exploracion": icono_reconocimiento,
    "artilleria": icono_artilleria,
    "ingenieros": icono_ingenieros,
    "alto_mando": icono_comando,
    "intendencia_fuerzas_armadas": icono_olla,
    "intendencia_ejercito_rojo": icono_intendencia_ejercito_rojo,
    "rancho": icono_olla,
    "sanitarios": icono_sanidad,
    "arsenales": icono_arsenales,
    "logistica": icono_logistica,
}

ICONOS_ESCUADRAS = {
    "exploristas": icono_exploristas,
    "inteligencia": icono_inteligencia,
    "guardia": icono_guardia,
    "raciones": icono_raciones,
    "reparto": icono_reparto,
    "cocina": icono_cocina,
    "sala": icono_sala,
    "evacuacion": icono_evacuacion,
    "deposito": icono_deposito,
    "taller": icono_taller,
    "convoy": icono_convoy,
    "tiradores": icono_infanteria,
    "apoyo": icono_apoyo,
    "patrulla": icono_patrulla,
    "porteo": icono_porteo,
    "equipo_de_asalto": icono_equipo_de_asalto,
    "tripulacion": icono_tripulacion,
    "escolta": icono_escolta,
    "radio": icono_radio,
    "pieza": icono_pieza,
    "municion": icono_municion,
    "observacion": icono_observacion,
    "zapistas": icono_zapistas,
    "mesa_de_los_siete": icono_mesa_de_los_siete,
    "edecania_y_cifra": icono_edecania_y_cifra,
    "guardia_de_la_mesa": icono_guardia_de_la_mesa,
    "capellania": icono_capellania,
    "sala_de_guerra": icono_sala_de_guerra,
    "cifra": icono_cifra,
    "centinelas": icono_centinelas,
    "analisis": icono_analisis,
    "enlace_con_los_pueblos": icono_enlace_con_los_pueblos,
    "barraca": icono_barraca,
    "pertrechos": icono_pertrechos,
    "laboratorio": icono_laboratorio,
}

# Ajuste de peso óptico (las masas llenas se ven más grandes que las caladas)
PESO = {
    "sanitarios": 0.86,
    "alto_mando": 0.94,
    "guardia": 0.90,
    "cifra": 0.90,
    "taller": 0.92,
    "deposito": 0.92,
    "edecania_y_cifra": 0.93,
    "sala_de_guerra": 0.92,
    "raciones": 0.93,
    "evacuacion": 0.93,
    "barraca": 0.92,
    "pertrechos": 0.92,
    "laboratorio": 0.92,
    "intendencia_ejercito_rojo": 0.92,
    "intendencia_fuerzas_armadas": 0.93,
    "rancho": 0.93,
    "centinelas": 0.92,
    "equipo_de_asalto": 0.93,
    "mesa_de_los_siete": 0.94,
}

# Definición de compañías (slug, etiqueta, bandos)
COMPANIAS = [
    ("motorizada", "Motorizada", ("fuerzas_armadas", "ejercito_rojo")),
    ("mecanizada", "Mecanizada", ("fuerzas_armadas", "ejercito_rojo")),
    ("monte", "Monte", ("fuerzas_armadas", "ejercito_rojo")),
    ("montana", "Montaña", ("fuerzas_armadas", "ejercito_rojo")),
    ("aerotransportada", "Aerotransportada", ("fuerzas_armadas", "ejercito_rojo")),
    ("comandos", "Comandos", ("fuerzas_armadas", "ejercito_rojo")),
    ("tanques", "Tanques", ("fuerzas_armadas", "ejercito_rojo")),
    ("exploracion", "Exploración", ("fuerzas_armadas", "ejercito_rojo")),
    ("artilleria", "Artillería", ("fuerzas_armadas", "ejercito_rojo")),
    ("ingenieros", "Ingenieros", ("fuerzas_armadas", "ejercito_rojo")),
    ("alto_mando", "Alto Mando", ("fuerzas_armadas", "ejercito_rojo")),
    ("intendencia", "Intendencia", ("fuerzas_armadas", "ejercito_rojo")),
    ("rancho", "Rancho", ("ejercito_rojo",)),
    ("sanitarios", "Sanitarios", ("fuerzas_armadas", "ejercito_rojo")),
    ("arsenales", "Arsenales", ("fuerzas_armadas", "ejercito_rojo")),
    ("logistica", "Logística", ("fuerzas_armadas", "ejercito_rojo")),
]

# Definición de escuadras: (slug, etiqueta, {bando: [tamaños]})
ESCUADRAS = [
    # Compartidas (23)
    ("tiradores", "Tiradores", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("apoyo", "Apoyo", {"fuerzas_armadas": [7, 11], "ejercito_rojo": [7, 11]}),
    ("equipo_de_asalto", "Equipo de asalto", {"fuerzas_armadas": [7], "ejercito_rojo": [7]}),
    ("tripulacion", "Tripulación", {"fuerzas_armadas": [3], "ejercito_rojo": [3]}),
    ("pieza", "Pieza", {"fuerzas_armadas": [7], "ejercito_rojo": [7]}),
    ("municion", "Munición", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("observacion", "Observación", {"fuerzas_armadas": [7], "ejercito_rojo": [7]}),
    ("zapistas", "Zapistas", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("exploristas", "Exploristas", {"fuerzas_armadas": [7, 11, 16], "ejercito_rojo": [7, 11]}),
    ("patrulla", "Patrulla", {"fuerzas_armadas": [7], "ejercito_rojo": [7]}),
    ("inteligencia", "Inteligencia", {"fuerzas_armadas": [3], "ejercito_rojo": [3]}),
    ("radio", "Radio", {"fuerzas_armadas": [7], "ejercito_rojo": [7, 11]}),
    ("guardia", "Guardia", {"fuerzas_armadas": [7, 11, 16], "ejercito_rojo": [7, 11, 16]}),
    ("escolta", "Escolta", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("cocina", "Cocina", {"fuerzas_armadas": [7], "ejercito_rojo": [7]}),
    ("raciones", "Raciones", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("reparto", "Reparto", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("porteo", "Porteo", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("sala", "Sala", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("evacuacion", "Evacuación", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    ("deposito", "Depósito", {"fuerzas_armadas": [7, 11], "ejercito_rojo": [7, 11]}),
    ("taller", "Taller", {"fuerzas_armadas": [7, 11], "ejercito_rojo": [7, 11]}),
    ("convoy", "Convoy", {"fuerzas_armadas": [11], "ejercito_rojo": [11]}),
    # Solo Confederación (4)
    ("mesa_de_los_siete", "Mesa de los siete", {"fuerzas_armadas": [7]}),
    ("edecania_y_cifra", "Edecanía y cifra", {"fuerzas_armadas": [7]}),
    ("guardia_de_la_mesa", "Guardia de la mesa", {"fuerzas_armadas": [11]}),
    ("capellania", "Capellanía", {"fuerzas_armadas": [7]}),
    # Solo Ejército Rojo (8)
    ("sala_de_guerra", "Sala de guerra", {"ejercito_rojo": [11]}),
    ("cifra", "Cifra", {"ejercito_rojo": [7]}),
    ("centinelas", "Centinelas", {"ejercito_rojo": [11]}),
    ("analisis", "Análisis", {"ejercito_rojo": [7, 11]}),
    ("enlace_con_los_pueblos", "Enlace con los pueblos", {"ejercito_rojo": [7, 11]}),
    ("barraca", "Barraca", {"ejercito_rojo": [7]}),
    ("pertrechos", "Pertrechos", {"ejercito_rojo": [11]}),
    ("laboratorio", "Laboratorio", {"ejercito_rojo": [7]}),
]


# ---------------------------------------------------------------------------
# Normalización y exportación SVG
# ---------------------------------------------------------------------------


def centrar(forma, nombre: str):
    """Centra el círculo mínimo en el origen con radio 1 (ajustado por peso óptico)."""
    c = minimum_bounding_circle(forma).centroid
    r = minimum_bounding_radius(forma)
    r /= PESO.get(nombre, 1.0)
    norm = affinity.scale(affinity.translate(forma, -c.x, -c.y), 1 / r, 1 / r, origin=(0, 0))
    return norm.simplify(0.004, preserve_topology=True)


def _fmt(v: float) -> str:
    s = f"{v:.2f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def geom_to_path_d(geom, cx: float, cy: float, escala: float) -> str:
    """Convierte Polygon/MultiPolygon (Y arriba) a path SVG (Y abajo)."""
    polys: list[Polygon] = []
    if isinstance(geom, Polygon):
        polys = [geom]
    elif isinstance(geom, MultiPolygon):
        polys = list(geom.geoms)
    else:
        for g in getattr(geom, "geoms", []):
            if isinstance(g, Polygon):
                polys.append(g)

    partes: list[str] = []

    def anillo_d(coords):
        pts = list(coords)
        if len(pts) >= 2 and pts[0] == pts[-1]:
            pts = pts[:-1]
        if len(pts) < 3:
            return ""
        cmds = [f"M{_fmt(cx + pts[0][0] * escala)},{_fmt(cy - pts[0][1] * escala)}"]
        for x, y in pts[1:]:
            cmds.append(f"L{_fmt(cx + x * escala)},{_fmt(cy - y * escala)}")
        cmds.append("Z")
        return "".join(cmds)

    for poly in polys:
        if poly.is_empty:
            continue
        ext = anillo_d(poly.exterior.coords)
        if ext:
            partes.append(ext)
        for interior in poly.interiors:
            hole = anillo_d(interior.coords)
            if hole:
                partes.append(hole)
    return " ".join(partes)


def hex_con_numeral(color: str) -> str:
    return f"#{color.lstrip('#').upper()}"


def oscurecer_hex(color: str, factor: float = 0.80) -> str:
    c = color.lstrip("#")
    r = max(0, min(255, round(int(c[0:2], 16) * factor)))
    g = max(0, min(255, round(int(c[2:4], 16) * factor)))
    b = max(0, min(255, round(int(c[4:6], 16) * factor)))
    return f"#{r:02X}{g:02X}{b:02X}"


def svg_icono_suelto(geom) -> str:
    d = geom_to_path_d(geom, cx=50.0, cy=50.0, escala=45.0)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">\n'
        f'  <path d="{d}" fill="currentColor" fill-rule="evenodd"/>\n'
        '</svg>\n'
    )


def svg_ficha_compania(geom, fondo_hex: str, icono_hex: str) -> str:
    fondo = hex_con_numeral(fondo_hex)
    borde = oscurecer_hex(fondo, 0.78)
    icono = hex_con_numeral(icono_hex)
    d = geom_to_path_d(geom, cx=256.0, cy=256.0, escala=168.0)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">\n'
        f'  <circle cx="256" cy="256" r="244" fill="{borde}"/>\n'
        f'  <circle cx="256" cy="256" r="230" fill="{fondo}"/>\n'
        f'  <path d="{d}" fill="{icono}" fill-rule="evenodd"/>\n'
        '</svg>\n'
    )


def _filas_tropas(tamano: int) -> list[int]:
    """Reparte `tamano` en filas de hasta 8 cuadraditos."""
    filas: list[int] = []
    restante = tamano
    while restante > 0:
        filas.append(min(8, restante))
        restante -= 8
    return filas


def svg_ficha_escuadra(geom, fondo_hex: str, icono_hex: str, tamano: int) -> str:
    fondo = hex_con_numeral(fondo_hex)
    borde = oscurecer_hex(fondo, 0.78)
    icono = hex_con_numeral(icono_hex)

    # Ícono arriba: posición y radio idénticos en todos los tamaños (3, 7, 11, 16)
    d = geom_to_path_d(geom, cx=256.0, cy=196.0, escala=138.0)

    # Banda inferior de cuadraditos: mismo tamaño en todas las fichas, filas de hasta 8, centradas
    lado = 38.0
    gap = 14.0
    rx = 4
    filas = _filas_tropas(tamano)
    banda_y0 = 370.0
    banda_y1 = 460.0  # alto 90 = 2*38 + 14
    alto_bloque = len(filas) * lado + (len(filas) - 1) * gap
    y_inicio = (banda_y0 + banda_y1) / 2 - alto_bloque / 2

    rects: list[str] = []
    n = 1
    for i, cant in enumerate(filas):
        ancho_fila = cant * lado + (cant - 1) * gap
        x_inicio = 256.0 - ancho_fila / 2
        y = y_inicio + i * (lado + gap)
        for j in range(cant):
            x = x_inicio + j * (lado + gap)
            rects.append(
                f'  <rect class="tropa" data-n="{n}" x="{_fmt(x)}" y="{_fmt(y)}" '
                f'width="{_fmt(lado)}" height="{_fmt(lado)}" rx="{rx}" ry="{rx}" fill="{icono}"/>'
            )
            n += 1

    rects_str = "\n".join(rects)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">\n'
        f'  <rect x="12" y="12" width="488" height="488" rx="56" ry="56" fill="{borde}"/>\n'
        f'  <rect x="24" y="24" width="464" height="464" rx="46" ry="46" fill="{fondo}"/>\n'
        f'  <path d="{d}" fill="{icono}" fill-rule="evenodd"/>\n'
        f'{rects_str}\n'
        '</svg>\n'
    )


def render_png(svg_texto: str, destino: Path, size: int = SIZE_PX) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    cairosvg.svg2png(
        bytestring=svg_texto.encode("utf-8"),
        write_to=str(destino),
        output_width=size,
        output_height=size,
    )


def render_pil(svg_texto: str, size: int) -> Image.Image:
    import io

    data = cairosvg.svg2png(
        bytestring=svg_texto.encode("utf-8"),
        output_width=size,
        output_height=size,
    )
    return Image.open(io.BytesIO(data)).convert("RGBA")


# ---------------------------------------------------------------------------
# Láminas de revisión
# ---------------------------------------------------------------------------


def _fuente(tam: int, bold: bool = False):
    rutas = (
        [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        ]
        if bold
        else [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
    )
    for r in rutas:
        if Path(r).exists():
            return ImageFont.truetype(r, tam)
    return ImageFont.load_default(size=tam)


def _centrar_texto(draw: ImageDraw.ImageDraw, cx: int, y: int, texto: str, font, color):
    bbox = draw.textbbox((0, 0), texto, font=font)
    w = bbox[2] - bbox[0]
    draw.text((cx - w // 2, y), texto, font=font, fill=color)


def armar_lamina_parejas(
    titulo: str,
    secciones: list[tuple[str, list[tuple[str, Path | None, Path | None]]]],
    destino: Path,
    cols: int = 4,
    ficha_px: int = 160,
):
    """Arma una lámina con las dos facciones enfrentadas en cada tarjeta."""
    bg = (228, 224, 214, 255)
    card_bg = (242, 239, 232, 255)
    card_border = (196, 190, 178, 255)
    ink = (28, 30, 34, 255)
    muted = (110, 108, 102, 255)

    pad_x = 40
    pad_y = 36
    header_h = 84
    sec_h = 44
    gap_ficha = 16
    card_pad = 16
    label_h = 38
    card_w = card_pad * 2 + ficha_px * 2 + gap_ficha
    card_h = card_pad * 2 + ficha_px + label_h
    gap_x = 22
    gap_y = 22

    # Calcular alto total
    total_w = pad_x * 2 + cols * card_w + (cols - 1) * gap_x
    total_h = pad_y + header_h
    for sec_titulo, items in secciones:
        if sec_titulo:
            total_h += sec_h
        filas = math.ceil(len(items) / cols)
        total_h += filas * card_h + max(0, filas - 1) * gap_y + 24
    total_h += pad_y

    img = Image.new("RGBA", (total_w, total_h), bg)
    draw = ImageDraw.Draw(img)

    f_title = _fuente(34, bold=True)
    f_sub = _fuente(18, bold=False)
    f_sec = _fuente(22, bold=True)
    f_lbl = _fuente(18, bold=True)
    f_dash = _fuente(26, bold=True)

    draw.text((pad_x, pad_y), titulo, font=f_title, fill=ink)
    draw.text(
        (pad_x, pad_y + 44),
        "Izquierda: Confederación Argentina (fuerzas_armadas)   ·   Derecha: Ejército Rojo (ejercito_rojo)",
        font=f_sub,
        fill=muted,
    )

    y = pad_y + header_h
    for sec_titulo, items in secciones:
        if sec_titulo:
            draw.text((pad_x, y + 6), sec_titulo, font=f_sec, fill=ink)
            draw.line((pad_x, y + 36, total_w - pad_x, y + 36), fill=card_border, width=2)
            y += sec_h
        for idx, (nombre, path_fa, path_er) in enumerate(items):
            col = idx % cols
            row = idx // cols
            cx0 = pad_x + col * (card_w + gap_x)
            cy0 = y + row * (card_h + gap_y)
            draw.rounded_rectangle((cx0, cy0, cx0 + card_w, cy0 + card_h), radius=14, fill=card_bg, outline=card_border, width=2)

            for slot, path in enumerate((path_fa, path_er)):
                fx = cx0 + card_pad + slot * (ficha_px + gap_ficha)
                fy = cy0 + card_pad
                if path is not None:
                    im = Image.open(path).convert("RGBA").resize((ficha_px, ficha_px), Image.Resampling.LANCZOS)
                    img.alpha_composite(im, (fx, fy))
                else:
                    # Placeholder sutil para facción sin esta ficha
                    draw.rounded_rectangle((fx + 14, fy + 14, fx + ficha_px - 14, fy + ficha_px - 14), radius=20, outline=(210, 205, 195, 255), width=2)
                    _centrar_texto(draw, fx + ficha_px // 2, fy + ficha_px // 2 - 15, "—", f_dash, (175, 170, 160, 255))

            _centrar_texto(draw, cx0 + card_w // 2, cy0 + card_pad + ficha_px + 10, nombre, f_lbl, ink)

        filas = math.ceil(len(items) / cols)
        y += filas * card_h + max(0, filas - 1) * gap_y + 24

    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, format="PNG")


def armar_lamina_32px(
    comp_items: list[tuple[str, str | None, str | None]],
    esc_items: list[tuple[str, str | None, str | None]],
    destino: Path,
):
    """Muestra todas las compañías y escuadras a 32 px reales (render directo a 32x32)."""
    bg = (228, 224, 214, 255)
    row_bg = (242, 239, 232, 255)
    border = (196, 190, 178, 255)
    ink = (28, 30, 34, 255)
    muted = (105, 102, 96, 255)

    cols = 4
    cell_w = 290
    cell_h = 46
    pad_x = 28
    pad_y = 24
    gap_x = 12
    gap_y = 8
    header_h = 62
    sec_h = 34

    secciones = [
        ("Compañías (32×32 px reales)", comp_items),
        ("Escuadras (32×32 px reales)", esc_items),
    ]

    total_w = pad_x * 2 + cols * cell_w + (cols - 1) * gap_x
    total_h = pad_y + header_h
    for _, items in secciones:
        filas = math.ceil(len(items) / cols)
        total_h += sec_h + filas * cell_h + max(0, filas - 1) * gap_y + 18
    total_h += pad_y

    img = Image.new("RGBA", (total_w, total_h), bg)
    draw = ImageDraw.Draw(img)
    f_title = _fuente(24, bold=True)
    f_sub = _fuente(13, bold=False)
    f_sec = _fuente(16, bold=True)
    f_lbl = _fuente(13, bold=False)

    draw.text((pad_x, pad_y), "Prueba de legibilidad a 32 px reales", font=f_title, fill=ink)
    draw.text((pad_x, pad_y + 32), "Cada ficha está renderizada directamente desde SVG a 32×32 px sin reescalar.", font=f_sub, fill=muted)

    y = pad_y + header_h
    for sec_titulo, items in secciones:
        draw.text((pad_x, y + 4), sec_titulo, font=f_sec, fill=ink)
        draw.line((pad_x, y + 26, total_w - pad_x, y + 26), fill=border, width=1)
        y += sec_h
        for idx, (nombre, svg_fa, svg_er) in enumerate(items):
            col = idx % cols
            row = idx // cols
            cx0 = pad_x + col * (cell_w + gap_x)
            cy0 = y + row * (cell_h + gap_y)
            draw.rounded_rectangle((cx0, cy0, cx0 + cell_w, cy0 + cell_h), radius=6, fill=row_bg, outline=border, width=1)

            for slot, svg_txt in enumerate((svg_fa, svg_er)):
                fx = cx0 + 8 + slot * 38
                fy = cy0 + (cell_h - 32) // 2
                if svg_txt is not None:
                    im32 = render_pil(svg_txt, 32)
                    img.alpha_composite(im32, (fx, fy))
                else:
                    draw.text((fx + 10, fy + 8), "—", font=f_lbl, fill=(175, 170, 160, 255))

            draw.text((cx0 + 88, cy0 + 15), nombre, font=f_lbl, fill=ink)

        filas = math.ceil(len(items) / cols)
        y += filas * cell_h + max(0, filas - 1) * gap_y + 18

    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, format="PNG")


# ---------------------------------------------------------------------------
# Ejecución principal
# ---------------------------------------------------------------------------


def cargar_colores() -> dict[str, dict[str, str]]:
    if not COLORES_PATH.exists():
        COLORES_PATH.parent.mkdir(parents=True, exist_ok=True)
        COLORES_PATH.write_text(json.dumps(DEFAULT_COLORES, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return json.loads(COLORES_PATH.read_text(encoding="utf-8"))


def generar_todo() -> None:
    colores = cargar_colores()

    # 1. Precomputar geometrías normalizadas y escribir íconos sueltos
    geoms_comp = {}
    for slug, fn in sorted(ICONOS_COMPANIAS.items()):
        geom = centrar(fn(), slug)
        geoms_comp[slug] = geom
        out = FICHAS_DIR / "iconos" / "companias" / f"{slug}.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(svg_icono_suelto(geom), encoding="utf-8")

    geoms_esc = {}
    for slug, fn in sorted(ICONOS_ESCUADRAS.items()):
        geom = centrar(fn(), slug)
        geoms_esc[slug] = geom
        out = FICHAS_DIR / "iconos" / "escuadras" / f"{slug}.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(svg_icono_suelto(geom), encoding="utf-8")

    # 2. Fichas de compañías (SVG + PNG 512 px)
    comp_lamina_items: list[tuple[str, Path | None, Path | None]] = []
    comp_32_items: list[tuple[str, str | None, str | None]] = []

    for slug, etiqueta, bandos in COMPANIAS:
        paths = {}
        svgs = {}
        for bando in BANDOS:
            if bando not in bandos:
                paths[bando] = None
                svgs[bando] = None
                continue
            icon_key = f"{slug}_{bando}" if slug == "intendencia" else slug
            geom = geoms_comp[icon_key]
            c = colores[bando]
            svg_txt = svg_ficha_compania(geom, c["fondo"], c["icono"])
            svg_path = FICHAS_DIR / "companias" / bando / f"{slug}.svg"
            png_path = FICHAS_DIR / "companias" / bando / f"{slug}.png"
            svg_path.parent.mkdir(parents=True, exist_ok=True)
            svg_path.write_text(svg_txt, encoding="utf-8")
            render_png(svg_txt, png_path, SIZE_PX)
            paths[bando] = png_path
            svgs[bando] = svg_txt

        comp_lamina_items.append((etiqueta, paths["fuerzas_armadas"], paths["ejercito_rojo"]))
        comp_32_items.append((etiqueta, svgs["fuerzas_armadas"], svgs["ejercito_rojo"]))

    # 3. Fichas de escuadras (SVG + PNG 512 px)
    esc_lamina_compartidas: list[tuple[str, Path | None, Path | None]] = []
    esc_lamina_fa: list[tuple[str, Path | None, Path | None]] = []
    esc_lamina_er: list[tuple[str, Path | None, Path | None]] = []
    esc_32_items: list[tuple[str, str | None, str | None]] = []

    for slug, etiqueta, por_bando in ESCUADRAS:
        geom = geoms_esc[slug]
        tamanos = sorted({t for ts in por_bando.values() for t in ts})
        for tam in tamanos:
            paths = {}
            svgs = {}
            for bando in BANDOS:
                if tam not in por_bando.get(bando, []):
                    paths[bando] = None
                    svgs[bando] = None
                    continue
                c = colores[bando]
                svg_txt = svg_ficha_escuadra(geom, c["fondo"], c["icono"], tam)
                svg_path = FICHAS_DIR / "escuadras" / bando / f"{slug}_{tam}.svg"
                png_path = FICHAS_DIR / "escuadras" / bando / f"{slug}_{tam}.png"
                svg_path.parent.mkdir(parents=True, exist_ok=True)
                svg_path.write_text(svg_txt, encoding="utf-8")
                render_png(svg_txt, png_path, SIZE_PX)
                paths[bando] = png_path
                svgs[bando] = svg_txt

            lbl = f"{etiqueta} ({tam})"
            item = (lbl, paths["fuerzas_armadas"], paths["ejercito_rojo"])
            if len(por_bando) == 2:
                esc_lamina_compartidas.append(item)
            elif "fuerzas_armadas" in por_bando:
                esc_lamina_fa.append(item)
            else:
                esc_lamina_er.append(item)
            esc_32_items.append((lbl, svgs["fuerzas_armadas"], svgs["ejercito_rojo"]))

    # 4. Láminas
    armar_lamina_parejas(
        "Fichas de compañías — Subordinación y Valor",
        [
            ("Combate (10)", comp_lamina_items[:10]),
            ("Cuartel General (6)", comp_lamina_items[10:]),
        ],
        FICHAS_DIR / "lamina_companias.png",
        cols=4,
        ficha_px=164,
    )
    armar_lamina_parejas(
        "Fichas de escuadras — Subordinación y Valor",
        [
            ("Comunes a los dos bandos", esc_lamina_compartidas),
            ("Solo Confederación Argentina", esc_lamina_fa),
            ("Solo Ejército Rojo", esc_lamina_er),
        ],
        FICHAS_DIR / "lamina_escuadras.png",
        cols=4,
        ficha_px=152,
    )
    armar_lamina_32px(comp_32_items, esc_32_items, FICHAS_DIR / "lamina_32px.png")


if __name__ == "__main__":
    generar_todo()
