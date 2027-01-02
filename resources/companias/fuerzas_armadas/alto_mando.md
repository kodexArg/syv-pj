---
title: "Compañía tipo — Alto Mando, Confederación Argentina"
slug: alto_mando
nombre: Plana Mayor
faccion: fuerzas_armadas
numero: 1
total: 120
conduce: Capitán
personajes: todos
tags: ["catalogo/compania", "faccion/fuerzas_armadas"]
estado: propuesta
falta_confirmar:
- las habilidades y los cursos que pide cada puesto
escuadras:
  mesa_de_los_siete:
    nombre: Mesa de los siete
    puestos:
    - {puesto: Capitán, rango: capitan, profesion: oficial_de_estado_mayor, clave: true}
    - {puesto: Teniente Primero, rango: teniente_primero, profesion: intendente, clave: true, requires: {require_all: [entrenamiento/md/2]}}
    - {puesto: Capellán Mayor, rango: capellan_mayor, profesion: capellan, clave: true, requires: {require_all: [habilidad/md/2]}}
    - {puesto: Inquisidor, rango: canonigo, faccion: iglesia, profesion: inquisidor, clave: true}
    - {puesto: Priora, rango: priora, faccion: iglesia, profesion: hermana_de_batalla, clave: true, requires: {require_all: [habilidad/md/1]}}
    - {puesto: Criptógrafo Mayor, rango: oficial_criptografo, profesion: criptoanalista, clave: true}
    - {puesto: Teniente de Inteligencia Militar, rango: teniente, profesion: inteligencia_militar, clave: true, requires: {require_all: [habilidad/im/3, entrenamiento/md/2]}}
  edecania_y_cifra:
    nombre: Edecanía y cifra
    puestos:
    - {puesto: Teniente Edecán, rango: teniente, profesion: edecan, clave: true, requires: {require_all: [entrenamiento/md/2]}}
    - {puesto: Edecán, rango: sargento, profesion: edecan, clave: true}
    - {puesto: Ayudante Criptógrafo, cantidad: 2, rango: oficial_criptografo, profesion: criptografo}
    - {puesto: Estafeta, cantidad: 3, rango: soldado_linea, profesion: soldado}
  inteligencia:
    nombre: Inteligencia
    puestos:
    - {puesto: Oficial de Inteligencia, cantidad: 2, rango: teniente, profesion: inteligencia_militar, clave: true, requires: {require_all: [entrenamiento/md/2]}}
    - {puesto: Auxiliar de Inteligencia, rango: soldado_linea, profesion: auxiliar_de_inteligencia_militar}
  guardia_de_la_mesa:
    nombre: Guardia de la mesa
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo_primero, profesion: soldado, clave: true}
    - {puesto: Soldado, cantidad: 8, rango: soldado_linea, profesion: soldado}
    - {puesto: Hermana de Batalla, cantidad: 2, rango: hermano, faccion: iglesia, profesion: hermana_de_batalla}
  guardia_16:
    nombre: Guardia
    puestos:
    - {puesto: Jefe de Escuadra, rango: sargento, profesion: soldado, clave: true}
    - {puesto: Soldado, cantidad: 15, rango: soldado_linea, profesion: soldado}
  guardia_11:
    nombre: Guardia
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo_primero, profesion: soldado, clave: true}
    - {puesto: Soldado, cantidad: 10, rango: soldado_linea, profesion: soldado}
  guardia_7:
    nombre: Guardia
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Soldado, cantidad: 6, rango: soldado_linea, profesion: soldado}
  exploristas_16:
    nombre: Exploristas
    puestos:
    - {puesto: Jefe de Escuadra, rango: sargento, profesion: soldado, clave: true}
    - {puesto: Explorista, cantidad: 15, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
  exploristas_11:
    nombre: Exploristas
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo_primero, profesion: soldado, clave: true}
    - {puesto: Explorista, cantidad: 10, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
  exploristas_7:
    nombre: Exploristas
    puestos:
    - {puesto: Jefe de Escuadra, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Explorista, cantidad: 6, rango: soldado_linea, profesion: soldado, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
pelotones:
- nombre: Mando
  conduce: Capitán
  escuadras:
  - {escuadra: mesa_de_los_siete, veces: 1}
  - {escuadra: edecania_y_cifra, veces: 1}
  - {escuadra: inteligencia, veces: 1}
  - {escuadra: guardia_de_la_mesa, veces: 1}
- nombre: Seguridad
  conduce: Teniente de Seguridad
  jefe: {puesto: Teniente de Seguridad, rango: teniente, profesion: soldado, clave: true, requires: {require_all: [entrenamiento/md/2]}}
  escuadras:
  - {escuadra: guardia_16, veces: 1}
  - {escuadra: guardia_11, veces: 2}
  - {escuadra: guardia_7, veces: 1}
- nombre: Exploración
  conduce: Teniente de Exploración
  jefe: {puesto: Teniente de Exploración, rango: teniente, profesion: soldado, clave: true, requires: {require_all: [habilidad/im/1, entrenamiento/md/2]}}
  escuadras:
  - {escuadra: exploristas_16, veces: 1}
  - {escuadra: exploristas_11, veces: 2}
  - {escuadra: exploristas_7, veces: 1}
---

# Compañía tipo — Alto Mando, Confederación Argentina

La Compañía Nro. 1 de un cuerpo de la Confederación: 120 personas en tres pelotones. Manda el cuerpo entero y se cuida sola.

- **Mando**: la mesa de los siete, la edecanía con la cifra, inteligencia y la guardia de la mesa. Las Hermanas de Batalla responden a la Priora; los Ayudantes Criptógrafos, al Criptógrafo Mayor.
- **Seguridad**: cuida el Cuartel General.
- **Exploración**: los exploristas del Capitán.

**Toda la Plana Mayor tiene personaje**, también los ayudantes y la tropa.

La pericia está en el Capitán, instruido en estrategia: es oficial de estado mayor. Sus tenientes pasaron por la Academia Militar. Su par es la [compañía del Ejército Rojo](../ejercito_rojo/alto_mando.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
