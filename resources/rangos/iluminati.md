---
tags: ["catalogo/rangos", "rangos/iluminati", "faccion/iluminati"]
rangos:
- slug: adepto
  nombre: Adepto
  faccion: iluminati
  probabilidad: 72
  atributos_base:
    cuerpo: 2
    mente: 4
    alma: 3
  edad_min: 25
  edad_max: 65
  mando_default: iluminado
- slug: iluminado
  nombre: Iluminado
  faccion: iluminati
  probabilidad: 28
  atributos_base:
    cuerpo: 2
    mente: 4
    alma: 6
  edad_min: 40
  edad_max: 80
  mando_default: null
  mando: circulo_interno
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Iluminati** — [iluminati]().
