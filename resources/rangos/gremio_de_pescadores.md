---
tags: ["catalogo/rangos", "rangos/gremio_de_pescadores", "faccion/gremio_de_pescadores"]
rangos:
- slug: grumete
  nombre: Grumete
  faccion: gremio_de_pescadores
  probabilidad: 45
  atributos_base:
    cuerpo: 3
    mente: 2
    alma: 2
  edad_min: 14
  edad_max: 25
  mando_default: marinero
- slug: marinero
  nombre: Marinero
  faccion: gremio_de_pescadores
  probabilidad: 35
  atributos_base:
    cuerpo: 4
    mente: 3
    alma: 2
  edad_min: 18
  edad_max: 55
  mando_default: capitan
- slug: capitan
  nombre: Capitán
  faccion: gremio_de_pescadores
  probabilidad: 20
  atributos_base:
    cuerpo: 3
    mente: 4
    alma: 6
  edad_min: 30
  edad_max: 65
  mando_default: null
  mando: barco
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Gremio de Pescadores** — zona-militar-eclesiastica.
