---
title: "Compañía tipo — Logística, Confederación Argentina"
slug: logistica
nombre: Logística
faccion: fuerzas_armadas
numero: 5
total: 90
conduce: Teniente de Logística
depende_de: Teniente Primero
personajes: claves
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
rangos_propios: []
pelotones:
- nombre: Primer convoy
  conduce: Teniente de Logística
  jefe: {puesto: Teniente de Logística, rango: teniente, profesion: conductor, clave: true, requires: {require_all: [habilidad/it/2, entrenamiento/md/2]}}
  escuadras:
  - nombre: Convoy
    veces: 4
    puestos:
    - {puesto: Jefe de Convoy, rango: cabo_primero, profesion: conductor, clave: true}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
- nombre: Segundo convoy
  conduce: Teniente de Convoy
  jefe: {puesto: Teniente de Convoy, rango: teniente, profesion: conductor, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - nombre: Convoy
    veces: 4
    puestos:
    - {puesto: Jefe de Convoy, rango: cabo_primero, profesion: conductor, clave: true}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
---

# Compañía tipo — Logística, Confederación Argentina

**Logística**, la Compañía Nro. 5: 90 personas. Lleva la munición y la comida a las compañías, y mueve a la infantería.

Tienen personaje los dos tenientes y los jefes de convoy. El resto es tropa de apoyo.

Su par es [la del otro ejército](../ejercito_rojo/logistica.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
