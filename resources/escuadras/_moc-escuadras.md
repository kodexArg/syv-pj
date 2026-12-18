---
title: MOC Escuadras
folder: resources/escuadras
description: Mapa de contenido de las escuadras tipo por facción, la matriz para generar una escuadra completa puesto por puesto.
tags:
  - entidad/guia
---

# Escuadras — Mapa de contenido

Una **escuadra tipo** es la plantilla de 16 puestos de una facción. Cada puesto fija la afiliación (rango y especialidad); el resto de la hoja se sortea como siempre. El uniforme sale de las reglas de [uniforme](../uniforme/pasos.md), según el ejército y el rango o la especialidad. Es la plantilla para crear una escuadra con `POST /escuadras?desde=<slug>` (ver [API.md §6](../../API.md)). Ver [generacion-procedural.md](../../docs/generacion-procedural.md#generación-por-puesto-de-escuadra).

- [Escuadra — Fuerzas Armadas](fuerzas_armadas.md) (Confederación Argentina)
- [Escuadra — Ejército Rojo](ejercito_rojo.md)

## Cómo se lee un archivo

- **`orden`** es el lugar del puesto en el **orden de mando** de la escuadra: quién manda si cae el de arriba. No es el escalafón: el oficial criptógrafo tiene escalafón de sargento y va séptimo.
- **`cantidad`** repite el puesto: `orden: 12` con `cantidad: 5` son los puestos 12 a 16.
- **`rango`** y **`especialidad`** son slugs del catálogo de la facción. `especialidad: null` es sin especialidad.
- **`variantes`** cambian el puesto según el personaje. Cada una declara una condición `si` (hoy, solo `genero`) y pisa lo que cambie: `nombre`, `faccion`, `subfaccion`, `rango` o `especialidad`. Por ejemplo, el puesto 6 de la Confederación es el capellán, pero si sale mujer es una Hermana de Batalla de la Inquisición.
