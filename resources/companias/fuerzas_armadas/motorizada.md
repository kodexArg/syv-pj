---
title: "Compañía tipo — Motorizada, Confederación Argentina"
slug: motorizada
nombre: Motorizada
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
    - {puesto: Asaltista, cantidad: 4, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Metrallista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Explorista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
    - {puesto: Motorista, rango: soldado_linea, profesion: conductor}
  - nombre: Apoyo
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Metrallista, cantidad: 4, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Motorista, rango: soldado_linea, profesion: conductor}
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
    - {puesto: Asaltista, cantidad: 4, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Metrallista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Explorista, cantidad: 2, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
    - {puesto: Motorista, rango: soldado_linea, profesion: conductor}
  - nombre: Apoyo
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Metrallista, cantidad: 4, rango: soldado_linea, profesion: soldado, requires: {require_all: [entrenamiento/em/2]}}
    - {puesto: Motorista, rango: soldado_linea, profesion: conductor}
    - {puesto: Camillero, rango: soldado_linea, profesion: camillero}
---

# Compañía tipo — Motorizada, Confederación Argentina

**Infantería Motorizada**: 82 personas en dos pelotones de tres escuadras de tiradores de 11 y una de apoyo de 7. Viaja en vehículo a rueda y baja a pelear a pie: cada escuadra de tiradores lleva su Motorista.

La conduce un teniente, jefe también de su primer pelotón. Sus jefes de escuadra son un Cabo Primero en las de tiradores y un Cabo en la de apoyo. La tropa especializada hizo el curso de su función.

Tienen personaje el Jefe de Compañía, el Jefe de Pelotón, los Jefes de Escuadra y sus Cabos. El resto es tropa: se cuenta, no se nombra.

Un cuerpo tiene varias compañías de este tipo; por eso no lleva número. Su par es [la del otro ejército](../ejercito_rojo/motorizada.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
