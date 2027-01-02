---
title: "Compañía tipo — Transporte, Confederación Argentina"
slug: transporte
nombre: Transporte
faccion: fuerzas_armadas
numero: 5
total: 90
conduce: Teniente de Transporte
depende_de: Teniente de Logística
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
rangos_propios: []
pelotones:
- nombre: Primer convoy
  conduce: Teniente de Transporte
  jefe: {puesto: Teniente de Transporte, rango: teniente, profesion: conductor}
  escuadras:
  - nombre: Convoy
    veces: 4
    puestos:
    - {puesto: Cabo Primero, rango: cabo_primero, profesion: conductor}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
- nombre: Segundo convoy
  conduce: Teniente de Segundo convoy
  jefe: {puesto: Teniente de Segundo convoy, rango: teniente, profesion: conductor}
  escuadras:
  - nombre: Convoy
    veces: 4
    puestos:
    - {puesto: Cabo Primero, rango: cabo_primero, profesion: conductor}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
---

# Compañía tipo — Transporte, Confederación Argentina

**Transporte**, la Compañía Nro. 5: 90 personas. Lleva la munición y la comida a las compañías, y mueve a la infantería.

Su par es [la del otro ejército](../ejercito_rojo/transporte.md). Cómo se lee: [_moc-companias](../_moc-companias.md).
