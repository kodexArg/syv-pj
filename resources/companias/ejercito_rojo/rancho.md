---
title: "Compañía tipo — Rancho, Ejército Rojo"
slug: rancho
nombre: Rancho
faccion: ejercito_rojo
numero: 6
total: 88
conduce: Adjunto de Rancho
depende_de: Principal de Logística
personajes: claves
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
estado: propuesta
falta_confirmar:
- el tamaño y el reparto en pelotones
- las habilidades y los cursos que pide cada puesto
- los Adjuntos que la conducen
- los Cabos al frente de escuadras de 11
escuadras:
  cocina:
    nombre: Cocina
    puestos:
    - {puesto: Jefe de Cocina, rango: cabo, profesion: ranchero, clave: true}
    - {puesto: Ranchero, cantidad: 6, rango: null, profesion: ranchero}
  raciones:
    nombre: Raciones
    puestos:
    - {puesto: Jefe de Raciones, rango: cabo, profesion: ranchero, clave: true}
    - {puesto: Ranchero, cantidad: 10, rango: null, profesion: ranchero}
  reparto:
    nombre: Reparto
    puestos:
    - {puesto: Jefe de Reparto, rango: cabo, profesion: conductor, clave: true}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
pelotones:
- nombre: Cocinas
  conduce: Adjunto de Rancho
  jefe: {puesto: Adjunto de Rancho, rango: adjunto, profesion: intendente, clave: true, requires: {require_all: [entrenamiento/it/2]}}
  escuadras:
  - {escuadra: cocina, veces: 6}
- nombre: Raciones
  conduce: Adjunto de Raciones
  jefe: {puesto: Adjunto de Raciones, rango: adjunto, profesion: ranchero, clave: true, requires: {require_all: [entrenamiento/it/2]}}
  escuadras:
  - {escuadra: raciones, veces: 3}
  - {escuadra: reparto, veces: 1}
---

# Compañía tipo — Rancho, Ejército Rojo

**Rancho**, la Compañía Nro. 6: 88 personas. Cocina para el Cuartel General y la reserva, y arma la ración de todo el cuerpo.

La conduce un Adjunto, que entra por formación profesional: hizo el curso de su campo. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

Tienen personaje los dos Adjuntos y los jefes de cocina, de raciones y de reparto. No tiene par: en la Confederación, el rancho es parte de [Intendencia](../fuerzas_armadas/intendencia.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
