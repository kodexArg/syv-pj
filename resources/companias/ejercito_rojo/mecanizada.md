---
title: "Compañía tipo — Mecanizada, Ejército Rojo"
slug: mecanizada
nombre: Mecanizada
faccion: ejercito_rojo
total: 82
conduce: Jefe de Compañía
depende_de: Subcomandante
personajes: claves
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
rangos_propios:
- {slug: adjunto, nombre: Adjunto, requires: {require_all: [habilidad/md/2]}}
pelotones:
- nombre: Primer pelotón
  conduce: Jefe de Compañía
  jefe: {puesto: Jefe de Compañía, rango: null, profesion: null, clave: true, lider_revolucionario: exige, requires: {require_all: [habilidad/md/2], atributos: {mente: 5, alma: 5}}}
  escuadras:
  - nombre: Tiradores
    veces: 3
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, lider_revolucionario: exige, requires: {atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Asaltista, cantidad: 3, rango: soldado_revolucionario, profesion: soldado}
    - {puesto: Metrallista, cantidad: 3, rango: soldado_revolucionario, profesion: soldado}
    - {puesto: Explorista, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/im/1]}}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/tc/1]}}
  - nombre: Apoyo
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, lider_revolucionario: exige, requires: {atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Metrallista, cantidad: 2, rango: soldado_revolucionario, profesion: soldado}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/tc/1]}}
    - {puesto: Camillero, rango: soldado_revolucionario, profesion: camillero}
- nombre: Segundo pelotón
  conduce: Jefe de Pelotón
  jefe: {puesto: Jefe de Pelotón, rango: adjunto, profesion: especialista_de_combate, clave: true, requires: {require_all: [entrenamiento/em/3]}}
  escuadras:
  - nombre: Tiradores
    veces: 3
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, lider_revolucionario: exige, requires: {atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Asaltista, cantidad: 3, rango: soldado_revolucionario, profesion: soldado}
    - {puesto: Metrallista, cantidad: 3, rango: soldado_revolucionario, profesion: soldado}
    - {puesto: Explorista, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/im/1]}}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/tc/1]}}
  - nombre: Apoyo
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, lider_revolucionario: exige, requires: {atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Metrallista, cantidad: 2, rango: soldado_revolucionario, profesion: soldado}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/tc/1]}}
    - {puesto: Camillero, rango: soldado_revolucionario, profesion: camillero}
---

# Compañía tipo — Mecanizada, Ejército Rojo

**Infantería Mecanizada**: 82 personas en dos pelotones de tres escuadras de tiradores de 11 y una de apoyo de 7. Combate desde su blindado a oruga: cada escuadra de tiradores es un vehículo con sus dos Tanquistas.

La conduce un Líder Revolucionario, al que no se le pide instrucción militar. El militar de la compañía es el Jefe de Pelotón, un Adjunto con formación de combate. Cada Jefe de Escuadra es Líder Revolucionario, de buena Mente y buena Alma; a su lado va un Cabo, que es el militar de la escuadra.

Tienen personaje el Jefe de Compañía, el Jefe de Pelotón, los Jefes de Escuadra y sus Cabos. El resto es tropa: se cuenta, no se nombra.

Un cuerpo tiene varias compañías de este tipo; por eso no lleva número. Su par es [la del otro ejército](../fuerzas_armadas/mecanizada.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
