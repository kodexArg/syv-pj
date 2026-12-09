---
title: MOC Escuadras
folder: resources/escuadras
description: Mapa de contenido de las escuadras tipo por facción, la matriz para generar una escuadra completa puesto por puesto.
tags:
  - entidad/guia
---

# Escuadras — Mapa de contenido

Una **escuadra tipo** es la plantilla de 16 puestos de una facción. Cada puesto fija la afiliación (rango y especialidad) y la vestimenta; el resto de la hoja se sortea como siempre. Ver [generacion-procedural.md](../../docs/generacion-procedural.md#generación-por-puesto-de-escuadra).

- [Escuadra — Fuerzas Armadas](fuerzas_armadas.md) (Confederación Argentina)
- [Escuadra — Ejército Rojo](ejercito_rojo.md)

## Cómo se lee un archivo

- **`orden`** es el lugar del puesto en el **orden de mando** de la escuadra: quién manda si cae el de arriba. No es el escalafón: el oficial criptógrafo tiene escalafón de sargento y va séptimo.
- **`cantidad`** repite el puesto: `orden: 12` con `cantidad: 5` son los puestos 12 a 16.
- **`rango`** y **`especialidad`** son slugs del catálogo de la facción. `especialidad: null` es sin especialidad.
- **`vestidura_base`** vale para todos los puestos. Cada puesto la pisa eje por eje.
- **`fija`** lista las prendas que el puesto lleva siempre. Si el puesto declara su `fija`, reemplaza la de la base.
- **`variantes`** cambian el puesto según el personaje. Cada una declara una condición `si` (hoy, solo `genero`) y pisa lo que cambie: `nombre`, `faccion`, `subfaccion`, `rango`, `especialidad` o `vestidura`. Por ejemplo, el puesto 6 de la Confederación es el capellán, pero si sale mujer es una Hermana de Batalla de la Inquisición.
- **Los demás ejes** (`cabeza`, `torso`, `cuello`) sortean una sola prenda con pesos en porcentaje. `nada` es no llevar prenda en ese eje.
