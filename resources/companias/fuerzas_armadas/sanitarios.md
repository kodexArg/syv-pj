---
title: "Compañía tipo — Sanitarios, Confederación Argentina"
slug: sanitarios
nombre: Sanitarios
faccion: fuerzas_armadas
numero: 3
total: 86
conduce: Teniente Sanitario
depende_de: Capellán Mayor
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
rangos_propios: []
pelotones:
- nombre: Hospital
  conduce: Teniente Sanitario
  jefe: {puesto: Teniente Sanitario, rango: teniente, profesion: medico}
  escuadras:
  - nombre: Sala
    veces: 3
    puestos:
    - {puesto: Cabo Primero, rango: cabo_primero, profesion: enfermero}
    - {puesto: Médico, cantidad: 2, rango: null, profesion: medico}
    - {puesto: Enfermero, cantidad: 8, rango: null, profesion: enfermero}
  - nombre: Capellanía
    veces: 1
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: enfermero}
    - {puesto: Capellán, cantidad: 4, rango: capellan, profesion: capellan}
    - {puesto: Enfermero, cantidad: 2, rango: null, profesion: enfermero}
- nombre: Evacuación
  conduce: Teniente de Evacuación
  jefe: {puesto: Teniente de Evacuación, rango: teniente, profesion: enfermero}
  escuadras:
  - nombre: Evacuación
    veces: 4
    puestos:
    - {puesto: Cabo Primero, rango: cabo_primero, profesion: camillero}
    - {puesto: Camillero, cantidad: 8, rango: null, profesion: camillero}
    - {puesto: Conductor, cantidad: 2, rango: null, profesion: conductor}
---

# Compañía tipo — Sanitarios, Confederación Argentina

**Sanitarios**, la Compañía Nro. 3: 86 personas. Recoge a los heridos, los atiende y los devuelve a sus escuadras.

Su par es [la del otro ejército](../ejercito_rojo/sanitarios.md). Cómo se lee: [_moc-companias](../_moc-companias.md).
