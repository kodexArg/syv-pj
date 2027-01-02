---
title: "Compañía tipo — Sanitarios, Ejército Rojo"
slug: sanitarios
nombre: Sanitarios
faccion: ejercito_rojo
numero: 3
total: 86
conduce: Adjunto Sanitario
depende_de: Principal Sanitario
personajes: claves
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
estado: propuesta
falta_confirmar:
- el tamaño y el reparto en pelotones
- las habilidades y los cursos que pide cada puesto
- los Adjuntos que la conducen
- los Cabos al frente de escuadras de 11
escuadras:
  sala:
    nombre: Sala
    puestos:
    - {puesto: Jefe de Sala, rango: cabo, profesion: enfermero, clave: true}
    - {puesto: Médico, cantidad: 2, rango: null, profesion: medico, clave: true}
    - {puesto: Enfermero, cantidad: 8, rango: null, profesion: enfermero}
  laboratorio:
    nombre: Laboratorio
    puestos:
    - {puesto: Jefe de Laboratorio, rango: cabo, profesion: enfermero, clave: true}
    - {puesto: Médico, cantidad: 2, rango: null, profesion: medico, clave: true}
    - {puesto: Enfermero, cantidad: 4, rango: null, profesion: enfermero}
  evacuacion:
    nombre: Evacuación
    puestos:
    - {puesto: Jefe de Evacuación, rango: cabo, profesion: camillero, clave: true}
    - {puesto: Camillero, cantidad: 8, rango: null, profesion: camillero}
    - {puesto: Conductor, cantidad: 2, rango: null, profesion: conductor}
pelotones:
- nombre: Salas
  conduce: Adjunto Sanitario
  jefe: {puesto: Adjunto Sanitario, rango: adjunto, profesion: medico, clave: true}
  escuadras:
  - {escuadra: sala, veces: 3}
  - {escuadra: laboratorio, veces: 1}
- nombre: Evacuación
  conduce: Adjunto de Evacuación
  jefe: {puesto: Adjunto de Evacuación, rango: adjunto, profesion: enfermero, clave: true, requires: {require_all: [entrenamiento/sa/2]}}
  escuadras:
  - {escuadra: evacuacion, veces: 4}
---

# Compañía tipo — Sanitarios, Ejército Rojo

**Sanitarios**, la Compañía Nro. 3: 86 personas. Recoge a los heridos, los atiende y los devuelve. Estudia el aire, el agua y las epidemias.

La conduce un Adjunto, que entra por formación profesional: hizo el curso de su campo. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

Tienen personaje los dos Adjuntos, los jefes de sala, de laboratorio y de evacuación, y los médicos. Donde la Confederación tiene una Capellanía, el Ejército Rojo tiene un Laboratorio. Su par es [la del otro ejército](../fuerzas_armadas/sanitarios.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
