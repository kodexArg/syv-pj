---
title: "Compañía tipo — Transporte, Ejército Rojo"
slug: transporte
nombre: Los Camiones
faccion: ejercito_rojo
numero: 5
total: 90
conduce: Adjunto de Transporte
depende_de: Principal de Logística
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
rangos_propios:
- {slug: adjunto, nombre: Adjunto, requires: {require_all: [habilidad/md/2]}}
pelotones:
- nombre: Primer convoy
  conduce: Adjunto de Transporte
  jefe: {puesto: Adjunto de Transporte, rango: adjunto, profesion: conductor}
  escuadras:
  - nombre: Convoy
    veces: 4
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: conductor}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
- nombre: Segundo convoy
  conduce: Adjunto de Segundo convoy
  jefe: {puesto: Adjunto de Segundo convoy, rango: adjunto, profesion: conductor}
  escuadras:
  - nombre: Convoy
    veces: 4
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: conductor}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
---

# Compañía tipo — Transporte, Ejército Rojo

**Los Camiones**, la Compañía Nro. 5: 90 personas. Lleva munición y comida a las compañías, y mueve a la infantería.

La conduce un Adjunto, que entra por formación profesional. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

Su par es [la del otro ejército](../fuerzas_armadas/transporte.md). Cómo se lee: [_moc-companias](../_moc-companias.md).
