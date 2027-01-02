---
title: "Compañía tipo — Sanitarios, Ejército Rojo"
slug: sanitarios
nombre: Sanitarios
faccion: ejercito_rojo
numero: 3
total: 86
conduce: Adjunto Sanitario
depende_de: Principal Sanitario
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
rangos_propios:
- {slug: adjunto, nombre: Adjunto, requires: {require_all: [habilidad/md/2]}}
pelotones:
- nombre: Salas
  conduce: Adjunto Sanitario
  jefe: {puesto: Adjunto Sanitario, rango: adjunto, profesion: medico}
  escuadras:
  - nombre: Sala
    veces: 3
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: enfermero}
    - {puesto: Médico, cantidad: 2, rango: null, profesion: medico}
    - {puesto: Enfermero, cantidad: 8, rango: null, profesion: enfermero}
  - nombre: Laboratorio
    veces: 1
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: enfermero}
    - {puesto: Médico, cantidad: 2, rango: null, profesion: medico}
    - {puesto: Enfermero, cantidad: 4, rango: null, profesion: enfermero}
- nombre: Evacuación
  conduce: Adjunto de Evacuación
  jefe: {puesto: Adjunto de Evacuación, rango: adjunto, profesion: enfermero}
  escuadras:
  - nombre: Evacuación
    veces: 4
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: camillero}
    - {puesto: Camillero, cantidad: 8, rango: null, profesion: camillero}
    - {puesto: Conductor, cantidad: 2, rango: null, profesion: conductor}
---

# Compañía tipo — Sanitarios, Ejército Rojo

**Sanitarios**, la Compañía Nro. 3: 86 personas. Recoge a los heridos, los atiende y los devuelve. Estudia el aire, el agua y las epidemias.

La conduce un Adjunto, que entra por formación profesional. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

Donde la Confederación tiene una Capellanía, el Ejército Rojo tiene un Laboratorio.

Su par es [la del otro ejército](../fuerzas_armadas/sanitarios.md). Cómo se lee: [_moc-companias](../_moc-companias.md).
