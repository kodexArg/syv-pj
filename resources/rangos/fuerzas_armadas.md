---
tags: ["catalogo/rangos", "rangos/fuerzas_armadas", "faccion/fuerzas_armadas"]
rangos:
- slug: recluta
  nombre: Recluta
  faccion: fuerzas_armadas
  probabilidad: 30
  atributos_base:
    cuerpo: 3
    mente: 2
    alma: 2
  edad_min: 18
  edad_max: 24
  mando_default: soldado_linea
  requires:
    require_all:
    - habilidad/em/1
- slug: soldado_linea
  nombre: Soldado
  faccion: fuerzas_armadas
  probabilidad: 26
  atributos_base:
    cuerpo: 4
    mente: 3
    alma: 2
  edad_min: 19
  edad_max: 30
  mando_default: cabo
  requires:
    require_all:
    - habilidad/em/2
- slug: cabo
  nombre: Cabo
  faccion: fuerzas_armadas
  probabilidad: 18
  atributos_base:
    cuerpo: 4
    mente: 4
    alma: 4
  edad_min: 22
  edad_max: 35
  mando_default: sargento
  mando: escuadra
  requires:
    require_all:
    - habilidad/em/2
    - habilidad/md/1
- slug: cabo_primero
  nombre: Cabo Primero
  faccion: fuerzas_armadas
  probabilidad: 10
  atributos_base:
    cuerpo: 4
    mente: 4
    alma: 5
  edad_min: 24
  edad_max: 40
  mando_default: sargento
  mando: escuadra
  requires:
    require_all:
    - habilidad/em/2
    - habilidad/md/1
- slug: sargento
  nombre: Sargento
  faccion: fuerzas_armadas
  probabilidad: 14
  atributos_base:
    cuerpo: 5
    mente: 4
    alma: 5
  edad_min: 26
  edad_max: 45
  mando_default: teniente
  mando: escuadra
  requires:
    require_all:
    - habilidad/em/2
    - habilidad/md/1
- slug: oficial_criptografo
  nombre: Oficial Criptógrafo
  faccion: fuerzas_armadas
  probabilidad: 2
  atributos_base:
    cuerpo: 3
    mente: 6
    alma: 3
  edad_min: 24
  edad_max: 50
  mando_default: sargento
  requires:
    require_all:
    - habilidad/cr/2
- slug: capellan
  nombre: Capellán
  faccion: fuerzas_armadas
  probabilidad: 2
  atributos_base:
    cuerpo: 3
    mente: 4
    alma: 6
  edad_min: 28
  edad_max: 60
  mando_default: sargento
  requires:
    require_all:
    - titulo/sacerdote
    - habilidad/em/2
- slug: teniente
  nombre: Teniente
  faccion: fuerzas_armadas
  probabilidad: 8
  atributos_base:
    cuerpo: 4
    mente: 5
    alma: 5
  edad_min: 28
  edad_max: 50
  mando_default: coronel
  mando: peloton
  requires:
    require_all:
    - habilidad/em/1
    - habilidad/md/2
    atributos: {mente: 5}
- slug: coronel
  nombre: Coronel
  faccion: fuerzas_armadas
  probabilidad: 4
  atributos_base:
    cuerpo: 4
    mente: 5
    alma: 6
  edad_min: 38
  edad_max: 60
  mando_default: null
  mando: regimiento
  requires:
    require_all:
    - habilidad/em/1
    - habilidad/md/3
    atributos: {mente: 5}
- slug: teniente_primero
  nombre: Teniente Primero
  faccion: fuerzas_armadas
  probabilidad: 0
  atributos_base:
    cuerpo: 4
    mente: 5
    alma: 5
  edad_min: 30
  edad_max: 50
  mando_default: capitan
  mando: peloton
  requires:
    require_all:
    - habilidad/em/1
    - habilidad/md/2
    atributos: {mente: 5}
- slug: capitan
  nombre: Capitán
  faccion: fuerzas_armadas
  probabilidad: 0
  atributos_base:
    cuerpo: 4
    mente: 5
    alma: 6
  edad_min: 32
  edad_max: 55
  mando_default: coronel
  mando: cuerpo
  requires:
    require_all:
    - habilidad/em/1
    - habilidad/md/3
    atributos: {mente: 5}
- slug: capellan_mayor
  nombre: Capellán Mayor
  faccion: fuerzas_armadas
  probabilidad: 0
  atributos_base:
    cuerpo: 3
    mente: 5
    alma: 6
  edad_min: 35
  edad_max: 65
  mando_default: capitan
  requires:
    require_all:
    - titulo/sacerdote
    - habilidad/em/2
---

Escalera jerárquica de **Fuerzas Armadas** — fuerzas-armadas.

- **Oficial Criptógrafo**: oficial con escalafón igual al del sargento, pero sin mando. Los oficiales criptógrafos tienen prohibido tomar decisiones importantes; en la escuadra van detrás del capellán en el orden de mando.
- **Capellán**: asimilado, sin mando propio. Su lugar en la escuadra lo fija el orden de mando, no el escalafón.

**Probabilidad 0**: el rango nunca sale por sorteo. Entra provisto, por el puesto de una [compañía tipo](../companias/_moc-companias.md). Son Teniente Primero, Capitán y Capellán Mayor.
