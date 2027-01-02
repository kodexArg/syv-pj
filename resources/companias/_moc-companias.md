---
title: MOC Compañías
folder: resources/companias
description: Mapa de contenido de las compañías tipo por facción, la plantilla de una compañía completa con sus pelotones, sus escuadras y sus puestos.
tags:
  - entidad/guia
---

# Compañías — Mapa de contenido

Una **compañía tipo** es la plantilla de una compañía: sus pelotones, sus escuadras, sus puestos y su mando. Define puestos, nunca personas. Es el escalón que sigue a la [escuadra tipo](../escuadras/_moc-escuadras.md). Los puestos de mando llevan el mismo nombre en los dos ejércitos —Jefe de Compañía, Jefe de Pelotón, Jefe de Escuadra, Jefe de Cocina—: el puesto es el cargo, y el `rango` dice quién lo ocupa en cada uno. Un archivo por tipo, en la carpeta de su facción: `companias/<faccion>/<tipo>.md`. El mismo tipo lleva el mismo nombre de archivo en los dos ejércitos.

| Tipo | Confederación Argentina | Ejército Rojo |
|---|---|---|
| `alto_mando` | [Plana Mayor](fuerzas_armadas/alto_mando.md) | [Plana Mayor](ejercito_rojo/alto_mando.md) |
| `intendencia` | [Intendencia](fuerzas_armadas/intendencia.md) | [Intendencia](ejercito_rojo/intendencia.md) |
| `sanitarios` | [Sanitarios](fuerzas_armadas/sanitarios.md) | [Sanitarios](ejercito_rojo/sanitarios.md) |
| `arsenales` | [Arsenales](fuerzas_armadas/arsenales.md) | [Arsenales](ejercito_rojo/arsenales.md) |
| `logistica` | [Logística](fuerzas_armadas/logistica.md) | [Logística](ejercito_rojo/logistica.md) |
| `rancho` | dentro de Intendencia | [Rancho](ejercito_rojo/rancho.md) |
| `motorizada` | [Motorizada](fuerzas_armadas/motorizada.md) | [Motorizada](ejercito_rojo/motorizada.md) |
| `mecanizada` | [Mecanizada](fuerzas_armadas/mecanizada.md) | [Mecanizada](ejercito_rojo/mecanizada.md) |

Las seis primeras forman el Cuartel General y llevan número. Motorizada y Mecanizada son la infantería: un cuerpo tiene varias de cada una, y por eso no llevan número.

Lo que pide cada puesto, con su rango, su profesión, sus habilidades y sus cursos, está en [_puestos](_puestos.md).

## Cómo se lee un archivo

- **`total`** es la cantidad de personas. Un pelotón no pasa de 50.
- **`conduce`** es quién manda el pelotón; **`responde_a`**, a quién obedece. Sin `responde_a`, obedece a quien conduce el escalón de arriba.
- **`depende_de`** es el puesto de Alto Mando al que responde la compañía entera.
- **`jefe`** es una persona más, fuera de las escuadras. Falta cuando conduce alguien ya contado en otra escuadra.
- **`veces`** repite la escuadra; **`cantidad`**, el puesto.
- **`rango`** es lo que la persona manda y **`profesion`**, lo que sabe: son slugs de [rangos](../rangos/_moc-rangos.md) y [profesiones](../profesiones/_moc-profesiones.md), y lo que pide cada uno se suma. `null` es que el puesto no lo fija.
- **`faccion`** aparece cuando el rango es de otra facción: la Priora y sus Hermanas son de la Iglesia.
- **`requires`** es lo que pide el puesto además de su rango y su profesión. Una entrada `habilidad/<campo>/<n>` es el nivel real; una `entrenamiento/<campo>/<n>`, el curso hecho.
- **`clave`** marca el puesto clave: lleva nombre propio y siempre tiene personaje. Lo es quien conduce una compañía, un pelotón o una escuadra, y el especialista que no se reemplaza.
- **`personajes`** dice quiénes tienen personaje en la compañía: `todos` en la Plana Mayor, ayudantes y tropa incluidos; `claves` en las demás, donde el resto es tropa de apoyo que se cuenta y no se nombra.
- **`rangos_propios`** son rangos que la compañía usa y que todavía no están en el catálogo de rangos.
- **`lider_revolucionario`** dice si el puesto exige ese reconocimiento: `exige`, `opcional` o `nunca`.
