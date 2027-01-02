---
title: "Compañía tipo — Rancho, Ejército Rojo"
slug: rancho
nombre: Rancho
faccion: ejercito_rojo
numero: 6
total: 88
conduce: Adjunto de Rancho
depende_de: Principal de Logística
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
rangos_propios:
- {slug: adjunto, nombre: Adjunto, requires: {require_all: [habilidad/md/2]}}
pelotones:
- nombre: Cocinas
  conduce: Adjunto de Rancho
  jefe: {puesto: Adjunto de Rancho, rango: adjunto, profesion: ranchero}
  escuadras:
  - nombre: Cocina
    veces: 6
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: ranchero}
    - {puesto: Ranchero, cantidad: 6, rango: null, profesion: ranchero}
- nombre: Raciones
  conduce: Adjunto de Raciones
  jefe: {puesto: Adjunto de Raciones, rango: adjunto, profesion: ranchero}
  escuadras:
  - nombre: Raciones
    veces: 3
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: ranchero}
    - {puesto: Ranchero, cantidad: 10, rango: null, profesion: ranchero}
  - nombre: Reparto
    veces: 1
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: conductor}
    - {puesto: Conductor, cantidad: 10, rango: null, profesion: conductor}
---

# Compañía tipo — Rancho, Ejército Rojo

**Rancho**, la Compañía Nro. 6: 88 personas. Cocina para el Cuartel General y la reserva, y arma la ración de todo el cuerpo.

La conduce un Adjunto, que entra por formación profesional. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

No tiene par: en la Confederación, el rancho es parte de [Intendencia](../fuerzas_armadas/intendencia.md). Cómo se lee: [_moc-companias](../_moc-companias.md).
