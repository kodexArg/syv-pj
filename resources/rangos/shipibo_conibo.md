---
tags: ["catalogo/rangos", "rangos/shipibo_conibo", "faccion/shipibo_conibo"]
rangos:
- slug: aprendiz_meraya
  nombre: Aprendiz de Meraya
  faccion: shipibo_conibo
  probabilidad: 60
  atributos_base:
    cuerpo: 3
    mente: 3
    alma: 3
  edad_min: 16
  edad_max: 45
  mando_default: meraya
- slug: meraya
  nombre: Meraya
  faccion: shipibo_conibo
  probabilidad: 40
  atributos_base:
    cuerpo: 3
    mente: 3
    alma: 7
  edad_min: 30
  edad_max: 75
  mando_default: null
  mando: maloca
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Shipibo-Conibo** — shipibo-conibo.
