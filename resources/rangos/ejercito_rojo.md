---
tags: ["catalogo/rangos", "rangos/ejercito_rojo", "faccion/ejercito_rojo"]
rangos:
- slug: piquetero
  nombre: Piquetero
  faccion: ejercito_rojo
  probabilidad: 34
  atributos_base:
    cuerpo: 3
    mente: 2
    alma: 3
  edad_min: 18
  edad_max: 40
  mando_default: cabo
- slug: soldado_revolucionario
  nombre: Soldado Revolucionario
  faccion: ejercito_rojo
  probabilidad: 28
  atributos_base:
    cuerpo: 4
    mente: 3
    alma: 3
  edad_min: 18
  edad_max: 40
  mando_default: cabo
- slug: tecnico_voluntario
  nombre: Técnico Voluntario
  faccion: ejercito_rojo
  probabilidad: 8
  atributos_base:
    cuerpo: 2
    mente: 5
    alma: 3
  edad_min: 18
  edad_max: 55
  mando_default: lider_revolucionario
- slug: cabo
  nombre: Cabo
  faccion: ejercito_rojo
  probabilidad: 14
  atributos_base:
    cuerpo: 4
    mente: 4
    alma: 4
  edad_min: 22
  edad_max: 45
  mando_default: lider_revolucionario
  mando: escuadra
- slug: comisario
  nombre: Comisario del Partido
  faccion: ejercito_rojo
  probabilidad: 6
  atributos_base:
    cuerpo: 3
    mente: 5
    alma: 6
  edad_min: 25
  edad_max: 55
  mando_default: lider_revolucionario
  mando: escuadra
- slug: lider_revolucionario
  nombre: Líder Revolucionario
  faccion: ejercito_rojo
  probabilidad: 10
  atributos_base:
    cuerpo: 5
    mente: 4
    alma: 6
  edad_min: 25
  edad_max: 50
  mando_default: null
  mando: peloton
---

Escalera jerárquica del **Ejército Rojo** — ejercito-rojo.

- **Técnico Voluntario**: voluntario de los grupos técnicos, a cargo de las comunicaciones. No es oficial ni tiene mando.
- **Comisario del Partido**: segundo en el orden de mando de la escuadra, por debajo del líder revolucionario.
