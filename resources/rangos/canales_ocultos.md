---
tags: ["catalogo/rangos", "rangos/canales_ocultos", "faccion/canales_ocultos"]
rangos:
- slug: informante
  nombre: Informante
  faccion: canales_ocultos
  probabilidad: 68
  atributos_base:
    cuerpo: 3
    mente: 4
    alma: 2
  edad_min: 18
  edad_max: 60
  mando_default: corredor_secretos
- slug: corredor_secretos
  nombre: Corredor
  faccion: canales_ocultos
  probabilidad: 32
  atributos_base:
    cuerpo: 2
    mente: 4
    alma: 6
  edad_min: 25
  edad_max: 65
  mando_default: null
  mando: red_canales
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Canales Ocultos** — canales-ocultos.
