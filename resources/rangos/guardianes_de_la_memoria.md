---
tags: ["catalogo/rangos", "rangos/guardianes_de_la_memoria", "faccion/guardianes_de_la_memoria"]
rangos:
- slug: archivista_jr
  nombre: Archivista
  faccion: guardianes_de_la_memoria
  probabilidad: 62
  atributos_base:
    cuerpo: 2
    mente: 3
    alma: 3
  edad_min: 25
  edad_max: 65
  mando_default: custodio_memoria
- slug: custodio_memoria
  nombre: Custodio
  faccion: guardianes_de_la_memoria
  probabilidad: 38
  atributos_base:
    cuerpo: 2
    mente: 3
    alma: 5
  edad_min: 35
  edad_max: 75
  mando_default: null
  mando: camara_archivos
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Guardianes de la Memoria** — guardianes-de-la-memoria.
