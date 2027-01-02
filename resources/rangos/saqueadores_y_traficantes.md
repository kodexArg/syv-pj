---
tags: ["catalogo/rangos", "rangos/saqueadores_y_traficantes", "faccion/saqueadores_y_traficantes"]
rangos:
- slug: buscavidas
  nombre: Buscavidas
  faccion: saqueadores_y_traficantes
  probabilidad: 65
  atributos_base:
    cuerpo: 4
    mente: 3
    alma: 2
  edad_min: 18
  edad_max: 55
  mando_default: capataz
- slug: capataz
  nombre: Capataz
  faccion: saqueadores_y_traficantes
  probabilidad: 35
  atributos_base:
    cuerpo: 4
    mente: 4
    alma: 5
  edad_min: 25
  edad_max: 60
  mando_default: null
  mando: cuadrilla
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Saqueadores y Traficantes** — saqueadores-y-traficantes.
