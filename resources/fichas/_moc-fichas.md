---
title: MOC Fichas
folder: resources/fichas
description: Fichas 2D e íconos vectoriales de las compañías y escuadras de la Confederación Argentina y el Ejército Rojo.
tags:
  - entidad/guia
---

# Fichas — Mapa de contenido

Fichas planas e íconos vectoriales de las compañías (redondas) y escuadras (cuadradas, con un cuadradito por persona en la banda inferior) para la Confederación Argentina (`fuerzas_armadas`) y el Ejército Rojo (`ejercito_rojo`).

Estas fichas son solo dibujo: **no definen la composición** de ninguna unidad. La plantilla de puestos y tamaños vive en [compañías](../companias/_moc-companias.md) y [escuadras](../escuadras/_moc-escuadras.md).

## Qué hay acá

- [colores.json](colores.json): color de fondo e ícono por bando.
- `iconos/companias/<slug>.svg` e `iconos/escuadras/<slug>.svg`: siluetas sueltas en `viewBox` cuadrado con `fill="currentColor"`. Para Intendencia hay una por bando (`intendencia_fuerzas_armadas.svg` e `intendencia_ejercito_rojo.svg`).
- `companias/<bando>/<slug>.svg` y `.png`: fichas redondas de 512 px con fondo transparente.
- `escuadras/<bando>/<slug>_<tamaño>.svg` y `.png`: fichas cuadradas de 512 px. Cada cuadradito de la banda inferior es un `<rect class="tropa" data-n="k">` numerado desde `1` para poder prenderlo o apagarlo en destino.
- [lamina_companias.png](lamina_companias.png), [lamina_escuadras.png](lamina_escuadras.png) y [lamina_32px.png](lamina_32px.png): láminas de revisión con los dos bandos enfrentados y prueba a 32 px reales.

## Cómo se regenera

Todo sale del mismo generador determinista:

```bash
uv run --script _tools/fichas.py
```

Para comprobar cobertura contra [compañías](../companias/_moc-companias.md) y conteo de cuadraditos `tropa`:

```bash
uv run --with pyyaml --with pytest pytest -q _tools/test_fichas.py
```
