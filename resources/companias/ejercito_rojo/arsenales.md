---
title: "Compañía tipo — Arsenales, Ejército Rojo"
slug: arsenales
nombre: Arsenales
faccion: ejercito_rojo
numero: 4
total: 74
conduce: Adjunto de Arsenales
depende_de: Principal de Logística
personajes: claves
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
rangos_propios:
- {slug: adjunto, nombre: Adjunto, requires: {require_all: [habilidad/md/2]}}
pelotones:
- nombre: Depósitos
  conduce: Adjunto de Arsenales
  jefe: {puesto: Adjunto de Arsenales, rango: adjunto, profesion: furriel, clave: true, requires: {require_all: [entrenamiento/it/2]}}
  escuadras:
  - nombre: Depósito
    veces: 2
    puestos:
    - {puesto: Jefe de Depósito, rango: cabo, profesion: furriel, clave: true}
    - {puesto: Logístico, cantidad: 10, rango: null, profesion: furriel}
  - nombre: Depósito
    veces: 2
    puestos:
    - {puesto: Jefe de Depósito, rango: cabo, profesion: furriel, clave: true}
    - {puesto: Logístico, cantidad: 6, rango: null, profesion: furriel}
- nombre: Reparaciones
  conduce: Adjunto de Reparaciones
  jefe: {puesto: Adjunto de Reparaciones, rango: adjunto, profesion: maestro_de_oficio, clave: true, requires: {require_all: [entrenamiento/tc/2]}}
  escuadras:
  - nombre: Taller
    veces: 2
    puestos:
    - {puesto: Jefe de Taller, rango: cabo, profesion: mecanico, clave: true}
    - {puesto: Mecánico, cantidad: 10, rango: null, profesion: mecanico}
  - nombre: Taller
    veces: 2
    puestos:
    - {puesto: Jefe de Taller, rango: cabo, profesion: mecanico, clave: true}
    - {puesto: Mecánico, cantidad: 6, rango: null, profesion: mecanico}
---

# Compañía tipo — Arsenales, Ejército Rojo

**Arsenales**, la Compañía Nro. 4: 74 personas. Guarda la munición, el combustible y los víveres, y arregla lo que se rompe.

La conduce un Adjunto, que entra por formación profesional: hizo el curso de su campo. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

Tienen personaje los dos Adjuntos y los jefes de depósito y de taller. Su par es [la del otro ejército](../fuerzas_armadas/arsenales.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
