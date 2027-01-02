---
title: "Compañía tipo — Mecanizada, Confederación Argentina"
slug: mecanizada
nombre: Mecanizada
faccion: fuerzas_armadas
total: 82
conduce: Jefe de Compañía
depende_de: Capitán
personajes: claves
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
rangos_propios: []
pelotones:
- nombre: Primer pelotón
  conduce: Jefe de Compañía
  jefe: {puesto: Jefe de Compañía, rango: teniente, profesion: soldado, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - nombre: Tiradores
    veces: 3
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo_primero, profesion: soldado, clave: true}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Asaltista, cantidad: 3, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Metrallista, cantidad: 3, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Explorista, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/tc/1, entrenamiento/em/2]}}
  - nombre: Apoyo
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Metrallista, cantidad: 3, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/tc/1, entrenamiento/em/2]}}
    - {puesto: Camillero, rango: soldado_linea, profesion: camillero}
- nombre: Segundo pelotón
  conduce: Jefe de Pelotón
  jefe: {puesto: Jefe de Pelotón, rango: teniente, profesion: soldado, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - nombre: Tiradores
    veces: 3
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo_primero, profesion: soldado, clave: true}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Asaltista, cantidad: 3, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Metrallista, cantidad: 3, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Explorista, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/tc/1, entrenamiento/em/2]}}
  - nombre: Apoyo
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Metrallista, cantidad: 3, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Tanquista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/tc/1, entrenamiento/em/2]}}
    - {puesto: Camillero, rango: soldado_linea, profesion: camillero}
---

# Compañía tipo — Mecanizada, Confederación Argentina

**Infantería Mecanizada**: 82 personas en dos pelotones de tres escuadras de tiradores de 11 y una de apoyo de 7. Combate desde su blindado a oruga: cada escuadra de tiradores es un vehículo con sus dos Tanquistas.

La conduce un teniente, jefe también de su primer pelotón. Sus jefes de escuadra son un Cabo Primero en las de tiradores y un Cabo en la de apoyo. La tropa especializada hizo el curso de su función.

Tienen personaje el Jefe de Compañía, el Jefe de Pelotón, los Jefes de Escuadra y sus Cabos. El resto es tropa: se cuenta, no se nombra.

Un cuerpo tiene varias compañías de este tipo; por eso no lleva número. Su par es [la del otro ejército](../ejercito_rojo/mecanizada.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
