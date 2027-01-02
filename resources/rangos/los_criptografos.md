---
tags: ["catalogo/rangos", "rangos/los_criptografos", "faccion/los_criptografos"]
rangos:
- slug: analista_cripto
  nombre: Analista
  faccion: los_criptografos
  probabilidad: 60
  atributos_base:
    cuerpo: 2
    mente: 4
    alma: 3
  edad_min: 20
  edad_max: 55
  mando_default: maestro_cifra
- slug: maestro_cifra
  nombre: Maestro de Cifra
  faccion: los_criptografos
  probabilidad: 40
  atributos_base:
    cuerpo: 2
    mente: 5
    alma: 5
  edad_min: 28
  edad_max: 60
  mando_default: null
  mando: seccion_cripto
  requires:
    require_all:
    - habilidad/md/1
---

Escalera jerárquica de **Los Criptógrafos** — los-criptografos.
