---
tags: ["catalogo/rangos", "rangos/los_remanentes", "faccion/los_remanentes"]
rangos:
- slug: fragmento
  nombre: Fragmento
  faccion: los_remanentes
  probabilidad: 70
  atributos_base:
    cuerpo: 1
    mente: 4
    alma: 3
  edad_min: 5
  edad_max: 60
  mando_default: nucleo_consciente
- slug: nucleo_consciente
  nombre: Núcleo
  faccion: los_remanentes
  probabilidad: 30
  atributos_base:
    cuerpo: 1
    mente: 5
    alma: 5
  edad_min: 5
  edad_max: 90
  mando_default: null
  mando: enjambre
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Los Remanentes** — los-remanentes.
