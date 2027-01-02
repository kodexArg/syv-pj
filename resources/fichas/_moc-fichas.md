---
title: MOC Fichas
folder: resources/fichas
description: Dos juegos de fichas 2D e íconos vectoriales de las compañías y escuadras de la Confederación Argentina y el Ejército Rojo: uno propio y otro reglamentario del Ejército Argentino.
tags:
  - entidad/guia
---

# Fichas — Mapa de contenido

Fichas planas e íconos vectoriales de las compañías (redondas) y escuadras (cuadradas, con un cuadradito por persona en la banda inferior) para la Confederación Argentina (`fuerzas_armadas`) y el Ejército Rojo (`ejercito_rojo`).

Estas fichas son solo dibujo: **no definen la composición** de ninguna unidad. La plantilla de puestos y tamaños vive en [compañías](../companias/_moc-companias.md) y [escuadras](../escuadras/_moc-escuadras.md).

## Dos juegos convivientes

- **Juego propio** (en esta carpeta): siluetas pensadas para lectura inmediata de mesa, basadas en los siete íconos de `syv-hex-game`. Intendencia usa olla en la Confederación (`intendencia_fuerzas_armadas.svg`) y carpa en el Ejército Rojo (`intendencia_ejercito_rojo.svg`).
- **Juego reglamentario** (`reglamentario/`): opción militar basada en emblemas oficiales del Ejército Argentino (RFP-70-04-I, cap. I) y material real (Unimog 416, VCTP, TAM, MAG, Oto Melara 105/14, mula carguera, bidón de 20 l, etc.), con el mismo formato, colores y cuadraditos `tropa`. Intendencia comparte el caduceo en los dos bandos (`reglamentario/iconos/companias/intendencia.svg`). El origen de cada ícono queda registrado en [reglamentario/fuentes.json](reglamentario/fuentes.json).

## Estructura de cada juego

- [colores.json](colores.json): color de fondo e ícono por bando (compartido por los dos juegos).
- `iconos/companias/<slug>.svg` e `iconos/escuadras/<slug>.svg`: siluetas sueltas en `viewBox` cuadrado con `fill="currentColor"`.
- `companias/<bando>/<slug>.svg` y `.png`: fichas redondas de 512 px con fondo transparente.
- `escuadras/<bando>/<slug>_<tamaño>.svg` y `.png`: fichas cuadradas de 512 px. Cada cuadradito de la banda inferior es un `<rect class="tropa" data-n="k">` numerado desde `1` para poder prenderlo o apagarlo en destino.
- Láminas de revisión: [lamina_companias.png](lamina_companias.png), [lamina_escuadras.png](lamina_escuadras.png), [lamina_32px.png](lamina_32px.png) y sus pares en [reglamentario/lamina_companias.png](reglamentario/lamina_companias.png), [reglamentario/lamina_escuadras.png](reglamentario/lamina_escuadras.png) y [reglamentario/lamina_32px.png](reglamentario/lamina_32px.png).

## Cómo se regenera

Un único generador determinista arma los dos juegos a la vez:

```bash
uv run --script _tools/fichas.py
```

Para comprobar cobertura contra [compañías](../companias/_moc-companias.md), conteo de cuadraditos `tropa` y fuentes del juego reglamentario:

```bash
uv run --with pyyaml --with pytest pytest -q _tools/test_fichas.py
```
