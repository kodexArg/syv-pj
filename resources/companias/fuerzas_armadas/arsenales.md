---
title: "Compañía tipo — Arsenales, Confederación Argentina"
slug: arsenales
nombre: Arsenales
faccion: fuerzas_armadas
numero: 4
total: 74
conduce: Teniente de Arsenales
depende_de: Teniente Primero
personajes: claves
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
estado: propuesta
falta_confirmar:
- el tamaño y el reparto en pelotones
- las habilidades y los cursos que pide cada puesto
escuadras:
  deposito_11:
    nombre: Depósito
    puestos:
    - {puesto: Jefe de Depósito, rango: cabo_primero, profesion: furriel, clave: true}
    - {puesto: Furriel, cantidad: 10, rango: null, profesion: furriel}
  deposito_7:
    nombre: Depósito
    puestos:
    - {puesto: Jefe de Depósito, rango: cabo, profesion: furriel, clave: true}
    - {puesto: Furriel, cantidad: 6, rango: null, profesion: furriel}
  taller_11:
    nombre: Taller
    puestos:
    - {puesto: Jefe de Taller, rango: cabo_primero, profesion: mecanico, clave: true}
    - {puesto: Mecánico, cantidad: 10, rango: null, profesion: mecanico}
  taller_7:
    nombre: Taller
    puestos:
    - {puesto: Jefe de Taller, rango: cabo, profesion: mecanico, clave: true}
    - {puesto: Mecánico, cantidad: 6, rango: null, profesion: mecanico}
pelotones:
- nombre: Depósitos
  conduce: Teniente de Arsenales
  jefe: {puesto: Teniente de Arsenales, rango: teniente, profesion: furriel, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - {escuadra: deposito_11, veces: 2}
  - {escuadra: deposito_7, veces: 2}
- nombre: Maestranza
  conduce: Teniente de Maestranza
  jefe: {puesto: Teniente de Maestranza, rango: teniente, profesion: maestro_de_oficio, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - {escuadra: taller_11, veces: 2}
  - {escuadra: taller_7, veces: 2}
---

# Compañía tipo — Arsenales, Confederación Argentina

**Arsenales**, la Compañía Nro. 4: 74 personas. Guarda la munición, el combustible y los víveres, y arregla lo que se rompe.

Tienen personaje los dos tenientes y los jefes de depósito y de taller. El resto es tropa de apoyo.

Su par es [la del otro ejército](../ejercito_rojo/arsenales.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
