---
title: "Compañía tipo — Sanitarios, Confederación Argentina"
slug: sanitarios
nombre: Sanitarios
faccion: fuerzas_armadas
numero: 3
total: 86
conduce: Teniente Sanitario
depende_de: Capellán Mayor
personajes: claves
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
estado: propuesta
falta_confirmar:
- el tamaño y el reparto en pelotones
- las habilidades y los cursos que pide cada puesto
escuadras:
  sala:
    nombre: Sala
    puestos:
    - {puesto: Jefe de Sala, rango: cabo_primero, profesion: enfermero, clave: true}
    - {puesto: Médico, cantidad: 2, rango: null, profesion: medico, clave: true}
    - {puesto: Enfermero, cantidad: 8, rango: null, profesion: enfermero}
  capellania:
    nombre: Capellanía
    puestos:
    - {puesto: Jefe de Capellanía, rango: cabo, profesion: enfermero, clave: true}
    - {puesto: Capellán, cantidad: 4, rango: capellan, profesion: capellan, clave: true}
    - {puesto: Enfermero, cantidad: 2, rango: null, profesion: enfermero}
  evacuacion:
    nombre: Evacuación
    puestos:
    - {puesto: Jefe de Evacuación, rango: cabo_primero, profesion: camillero, clave: true}
    - {puesto: Camillero, cantidad: 8, rango: null, profesion: camillero}
    - {puesto: Conductor, cantidad: 2, rango: null, profesion: conductor}
pelotones:
- nombre: Hospital
  conduce: Teniente Sanitario
  jefe: {puesto: Teniente Sanitario, rango: teniente, profesion: medico, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - {escuadra: sala, veces: 3}
  - {escuadra: capellania, veces: 1}
- nombre: Evacuación
  conduce: Teniente de Evacuación
  jefe: {puesto: Teniente de Evacuación, rango: teniente, profesion: enfermero, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - {escuadra: evacuacion, veces: 4}
---

# Compañía tipo — Sanitarios, Confederación Argentina

**Sanitarios**, la Compañía Nro. 3: 86 personas. Recoge a los heridos, los atiende y los devuelve a sus escuadras.

Tienen personaje los dos tenientes, los jefes de sala, de capellanía y de evacuación, los médicos y los capellanes. El resto es tropa de apoyo.

Su par es [la del otro ejército](../ejercito_rojo/sanitarios.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
