---
tags: ["catalogo/rangos", "rangos/los_hackers", "faccion/los_hackers"]
rangos:
- slug: script
  nombre: Iniciado
  faccion: los_hackers
  probabilidad: 64
  atributos_base:
    cuerpo: 2
    mente: 4
    alma: 2
  edad_min: 16
  edad_max: 40
  mando_default: cifrador
- slug: cifrador
  nombre: Cifrador
  faccion: los_hackers
  probabilidad: 36
  atributos_base:
    cuerpo: 2
    mente: 4
    alma: 5
  edad_min: 20
  edad_max: 50
  mando_default: null
  mando: nodo_clandestino
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Los Hackers** — los-hackers.
