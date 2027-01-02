---
title: "Compañía tipo — Alto Mando, Confederación Argentina"
slug: alto_mando
nombre: Comando y Servicios
faccion: fuerzas_armadas
numero: 1
total: 120
conduce: Capitán
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
rangos_propios:
- {slug: teniente_primero, nombre: Teniente Primero, requires: {require_all: [habilidad/em/1, habilidad/md/2], atributos: {mente: 5}}}
- {slug: capitan, nombre: Capitán, requires: {require_all: [habilidad/em/1, habilidad/md/3], atributos: {mente: 5}}}
- {slug: capellan_mayor, nombre: Capellán Mayor, requires: {require_all: [titulo/sacerdote, habilidad/em/2]}}
- {slug: priora, nombre: Priora, faccion: iglesia, requires: {require_all: [titulo/hermana_de_batalla], atributos: {mente: 5, alma: 7}}}
pelotones:
- nombre: Mando
  conduce: Capitán
  escuadras:
  - nombre: Mesa de los siete
    veces: 1
    puestos:
    - {puesto: Capitán, rango: capitan, profesion: null}
    - {puesto: Teniente Primero, rango: teniente_primero, profesion: furriel}
    - {puesto: Capellán Mayor, rango: capellan_mayor, profesion: capellan}
    - {puesto: Inquisidor, rango: canonigo, faccion: iglesia, profesion: inquisidor}
    - {puesto: Priora, rango: priora, faccion: iglesia, profesion: hermana_de_batalla}
    - {puesto: Criptógrafo Mayor, rango: oficial_criptografo, profesion: criptografo}
    - {puesto: Teniente de Inteligencia Militar, rango: teniente, profesion: inteligencia_militar}
  - nombre: Edecanía y cifra
    veces: 1
    puestos:
    - {puesto: Teniente Edecán, rango: teniente, profesion: edecan}
    - {puesto: Edecán, rango: sargento, profesion: edecan}
    - {puesto: Ayudante Criptógrafo, cantidad: 2, rango: oficial_criptografo, profesion: criptografo}
    - {puesto: Estafeta, cantidad: 3, rango: soldado_linea, profesion: soldado}
  - nombre: Inteligencia
    veces: 1
    puestos:
    - {puesto: Oficial de Inteligencia, cantidad: 2, rango: teniente, profesion: inteligencia_militar}
    - {puesto: Auxiliar, rango: soldado_linea, profesion: auxiliar_de_inteligencia_militar}
  - nombre: Guardia de la mesa
    veces: 1
    puestos:
    - {puesto: Cabo Primero, rango: cabo_primero, profesion: soldado}
    - {puesto: Soldado, cantidad: 8, rango: soldado_linea, profesion: soldado}
    - {puesto: Hermana de Batalla, cantidad: 2, rango: hermano, faccion: iglesia, profesion: hermana_de_batalla}
- nombre: Seguridad
  conduce: Teniente de Seguridad
  jefe: {puesto: Teniente de Seguridad, rango: teniente, profesion: soldado}
  escuadras:
  - nombre: Guardia
    veces: 1
    puestos:
    - {puesto: Sargento, rango: sargento, profesion: soldado}
    - {puesto: Soldado, cantidad: 15, rango: soldado_linea, profesion: soldado}
  - nombre: Guardia
    veces: 2
    puestos:
    - {puesto: Cabo Primero, rango: cabo_primero, profesion: soldado}
    - {puesto: Soldado, cantidad: 10, rango: soldado_linea, profesion: soldado}
  - nombre: Guardia
    veces: 1
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: soldado}
    - {puesto: Soldado, cantidad: 6, rango: soldado_linea, profesion: soldado}
- nombre: Exploración
  conduce: Teniente de Exploración
  jefe: {puesto: Teniente de Exploración, rango: teniente, profesion: soldado}
  escuadras:
  - nombre: Batidores
    veces: 1
    puestos:
    - {puesto: Sargento, rango: sargento, profesion: soldado}
    - {puesto: Soldado, cantidad: 15, rango: soldado_linea, profesion: soldado}
  - nombre: Batidores
    veces: 2
    puestos:
    - {puesto: Cabo Primero, rango: cabo_primero, profesion: soldado}
    - {puesto: Soldado, cantidad: 10, rango: soldado_linea, profesion: soldado}
  - nombre: Batidores
    veces: 1
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: soldado}
    - {puesto: Soldado, cantidad: 6, rango: soldado_linea, profesion: soldado}
---

# Compañía tipo — Alto Mando, Confederación Argentina

La Compañía Nro. 1 de un cuerpo de la Confederación: 120 personas en tres pelotones. Manda el cuerpo entero y se cuida sola.

- **Mando**: la mesa de los siete, la edecanía con la cifra, inteligencia y la guardia de la mesa. Las Hermanas de Batalla responden a la Priora; los Ayudantes Criptógrafos, al Criptógrafo Mayor.
- **Seguridad**: cuida el Cuartel General.
- **Exploración**: los batidores del Capitán.

La pericia está en el Capitán, instruido en estrategia. Su par es la [compañía del Ejército Rojo](../ejercito_rojo/alto_mando.md). Cómo se lee: [_moc-companias](../_moc-companias.md).
