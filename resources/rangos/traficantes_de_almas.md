---
tags: ["catalogo/rangos", "rangos/traficantes_de_almas", "faccion/traficantes_de_almas"]
rangos:
- slug: captador
  nombre: Captador
  faccion: traficantes_de_almas
  probabilidad: 70
  atributos_base:
    cuerpo: 3
    mente: 3
    alma: 2
  edad_min: 20
  edad_max: 55
  mando_default: tratante
- slug: tratante
  nombre: Tratante
  faccion: traficantes_de_almas
  probabilidad: 30
  atributos_base:
    cuerpo: 3
    mente: 4
    alma: 4
  edad_min: 28
  edad_max: 60
  mando_default: null
  mando: red_trata
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Traficantes de Almas** — traficantes-de-almas.
