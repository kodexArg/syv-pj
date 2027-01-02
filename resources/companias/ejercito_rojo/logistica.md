---
title: "Compañía tipo — Logística, Ejército Rojo"
slug: logistica
nombre: Logística
faccion: ejercito_rojo
numero: 5
total: 90
conduce: Adjunto de Logística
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
  convoy:
    nombre: Convoy
    puestos:
    - {puesto: Jefe de Convoy, rango: cabo, profesion: conductor, clave: true}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
pelotones:
- nombre: Primer convoy
  conduce: Adjunto de Logística
  jefe: {puesto: Adjunto de Logística, rango: adjunto, profesion: conductor, clave: true, requires: {require_all: [habilidad/it/2, entrenamiento/it/2]}}
  escuadras:
  - {escuadra: convoy, veces: 4}
- nombre: Segundo convoy
  conduce: Adjunto de Convoy
  jefe: {puesto: Adjunto de Convoy, rango: adjunto, profesion: conductor, clave: true, requires: {require_all: [entrenamiento/it/2]}}
  escuadras:
  - {escuadra: convoy, veces: 4}
---

# Compañía tipo — Logística, Ejército Rojo

**Logística**, la Compañía Nro. 5: 90 personas. Lleva munición y comida a las compañías, y mueve a la infantería.

La conduce un Adjunto, que entra por formación profesional: hizo el curso de su campo. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

Tienen personaje los dos Adjuntos y los jefes de convoy. Su par es [la del otro ejército](../fuerzas_armadas/logistica.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
