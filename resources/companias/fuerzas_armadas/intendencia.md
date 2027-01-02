---
title: "Compañía tipo — Intendencia, Confederación Argentina"
slug: intendencia
nombre: Intendencia
faccion: fuerzas_armadas
numero: 2
total: 88
conduce: Teniente de Intendencia
depende_de: Capellán Mayor
personajes: claves
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
estado: propuesta
falta_confirmar:
- el tamaño y el reparto en pelotones
- las habilidades y los cursos que pide cada puesto
escuadras:
  cocina:
    nombre: Cocina
    puestos:
    - {puesto: Jefe de Cocina, rango: cabo, profesion: ranchero, clave: true}
    - {puesto: Ranchero, cantidad: 6, rango: null, profesion: ranchero}
  raciones:
    nombre: Raciones
    puestos:
    - {puesto: Jefe de Raciones, rango: cabo_primero, profesion: ranchero, clave: true}
    - {puesto: Ranchero, cantidad: 10, rango: null, profesion: ranchero}
  reparto:
    nombre: Reparto
    puestos:
    - {puesto: Jefe de Reparto, rango: cabo_primero, profesion: conductor, clave: true}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
pelotones:
- nombre: Cocinas
  conduce: Teniente de Intendencia
  jefe: {puesto: Teniente de Intendencia, rango: teniente, profesion: intendente, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - {escuadra: cocina, veces: 6}
- nombre: Raciones
  conduce: Teniente de Raciones
  jefe: {puesto: Teniente de Raciones, rango: teniente, profesion: ranchero, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - {escuadra: raciones, veces: 3}
  - {escuadra: reparto, veces: 1}
---

# Compañía tipo — Intendencia, Confederación Argentina

**Intendencia**, la Compañía Nro. 2: 88 personas. Da de comer caliente al Cuartel General y a la reserva, y arma la ración de todo el ejército.

Tienen personaje los dos tenientes y los jefes de cocina, de raciones y de reparto. El resto es tropa de apoyo: se cuenta, no se nombra.

Su par es [la del otro ejército](../ejercito_rojo/intendencia.md); la cocina roja está en [Rancho](../ejercito_rojo/rancho.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
