---
title: "Compañía tipo — Intendencia, Ejército Rojo"
slug: intendencia
nombre: Intendencia
faccion: ejercito_rojo
numero: 2
total: 88
conduce: Adjunto de Intendencia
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
  barraca:
    nombre: Barraca
    puestos:
    - {puesto: Jefe de Barraca, rango: cabo, profesion: furriel, clave: true}
    - {puesto: Furriel, cantidad: 3, rango: null, profesion: furriel}
    - {puesto: Artesano, cantidad: 3, rango: null, profesion: artesano}
  pertrechos:
    nombre: Pertrechos
    puestos:
    - {puesto: Jefe de Pertrechos, rango: cabo, profesion: furriel, clave: true}
    - {puesto: Furriel, cantidad: 10, rango: null, profesion: furriel}
pelotones:
- nombre: Barracas
  conduce: Adjunto de Intendencia
  jefe: {puesto: Adjunto de Intendencia, rango: adjunto, profesion: intendente, clave: true, requires: {require_all: [entrenamiento/it/2]}}
  escuadras:
  - {escuadra: barraca, veces: 6}
- nombre: Pertrechos
  conduce: Adjunto de Pertrechos
  jefe: {puesto: Adjunto de Pertrechos, rango: adjunto, profesion: furriel, clave: true, requires: {require_all: [entrenamiento/it/2]}}
  escuadras:
  - {escuadra: pertrechos, veces: 4}
---

# Compañía tipo — Intendencia, Ejército Rojo

**Intendencia**, la Compañía Nro. 2: 88 personas. Aloja, viste y equipa al cuerpo: levanta y mantiene las barracas y reparte los pertrechos.

La conduce un Adjunto, que entra por formación profesional: hizo el curso de su campo. Sus escuadras las conduce un Cabo, también las de 11. Ser Líder Revolucionario es opcional.

Tienen personaje los dos Adjuntos y los jefes de barraca y de pertrechos. No cocina: de eso se ocupa [Rancho](rancho.md), que en el Ejército Rojo es una compañía aparte. Su par es [la del otro ejército](../fuerzas_armadas/intendencia.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
