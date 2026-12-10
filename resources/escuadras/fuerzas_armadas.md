---
title: Escuadra — Fuerzas Armadas
slug: fuerzas_armadas
faccion: fuerzas_armadas
subfaccion: ejercito_regular
tags: ["catalogo/escuadra", "faccion/fuerzas_armadas"]
vestidura_base:
  fija: [uniforme_linea, escarapela]
  cabeza: { casco: 80, boina: 10, nada: 10 }
puestos:
- orden: 1
  nombre: Sargento
  rango: sargento
  especialidad: especialidad/combate/lider
  vestidura:
    cabeza: { gorra: 100 }
- orden: 2
  nombre: Cabo Primero
  rango: cabo_primero
  especialidad: especialidad/combate/fusilero
  vestidura:
    cabeza: { gorra: 50, boina: 50 }
- orden: 3
  nombre: Cabo Apuntador
  rango: cabo
  especialidad: especialidad/combate/apuntador
- orden: 4
  nombre: Estafeta
  rango: soldado_linea
  especialidad: especialidad/oficio/estafeta
- orden: 5
  nombre: Apuntador
  rango: soldado_linea
  especialidad: especialidad/combate/apuntador
- orden: 6
  nombre: Capellán
  rango: capellan
  especialidad: especialidad/oficio/capellan
  vestidura:
    fija: [vestido_clerical]
    cabeza: { nada: 100 }
    cuello: { alzacuello: 50, nada: 50 }
  variantes:
  - si: { genero: femenino }
    nombre: Hermana de Batalla
    faccion: iglesia
    subfaccion: inquisicion
    rango: hermano
    especialidad: especialidad/combate/hermana_de_batalla
    vestidura:
      fija: [calza_blanca, polera_negra, habito_negro]
      cabeza: { nada: 100 }
- orden: 7
  nombre: Oficial Criptógrafo
  rango: oficial_criptografo
  especialidad: especialidad/oficio/criptografo
  vestidura:
    fija: [uniforme_blanco]
    cabeza: { gorra_blanca: 100 }
- orden: 8
  cantidad: 2
  nombre: Soldado Confederado
  rango: soldado_linea
  especialidad: especialidad/combate/fusilero
- orden: 10
  cantidad: 2
  nombre: Batidor
  rango: soldado_linea
  especialidad: especialidad/combate/batidor
- orden: 12
  cantidad: 5
  nombre: Colimba
  rango: recluta
  especialidad: null
---

# Escuadra — Fuerzas Armadas

La escuadra tipo de la **Confederación Argentina**: 16 puestos conducidos por un sargento. En esencia y en apariencia son soldados, de uniforme todo verde militar y con la escarapela moderna como simbología. El color de equipo es el azul.

- **El sargento** lleva gorra; **el cabo primero**, gorra o boina. El resto, casco por norma.
- **El oficial criptógrafo** tiene escalafón de sargento, pero va séptimo en el orden de mando, detrás del capellán: los oficiales criptógrafos tienen prohibido tomar decisiones importantes. Viste todo de blanco, por lo general con bermuda, y gorra blanca.
- **El capellán** lleva un vestido todo negro y, a veces, un alzacuello blanco.
- **Si el puesto 6 sale mujer, es una Hermana de Batalla** de la Sagrada Inquisición Argentina, agregada a la escuadra. Usa siempre calza blanca, polera negra y hábito negro. No lleva nada en la cabeza.

Facción: [fuerzas_armadas](../facciones/fuerzas_armadas.md). Rangos: [rangos/fuerzas_armadas.md](../rangos/fuerzas_armadas.md).
