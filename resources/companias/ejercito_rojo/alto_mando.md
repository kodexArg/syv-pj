---
title: "Compañía tipo — Alto Mando, Ejército Rojo"
slug: alto_mando
nombre: Plana Mayor
faccion: ejercito_rojo
numero: 1
total: 250
conduce: Comandante
personajes: todos
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
estado: propuesta
falta_confirmar:
- las habilidades y los cursos que pide cada puesto
- el Cabo en cada escuadra de armas
- los Centinelas como guardia de la sala
escuadras:
  sala_de_guerra:
    nombre: Sala de guerra
    puestos:
    - {puesto: Comandante, rango: null, profesion: null, clave: true, requires: {require_all: [habilidad/tr/2, habilidad/md/1, titulo/lider_revolucionario]}, a_cargo: el cuerpo entero, hace: "Decide. No se le exige instrucción militar."}
    - {puesto: Subcomandante, rango: null, profesion: oficial_de_estado_mayor, clave: true, requires: {require_all: [habilidad/em/3, titulo/lider_revolucionario]}, a_cargo: la infantería, hace: "El militar de la sala. Convierte la decisión en órdenes."}
    - {puesto: Suboficial Mayor, rango: null, profesion: especialista_de_combate, clave: true, requires: {require_all: [habilidad/md/2]}, a_cargo: la disciplina y la guardia, hace: "La voz de la tropa. Dice qué puede hacer y qué no."}
    - {puesto: Subcomandante de Artillería, rango: null, profesion: especialista_de_combate, clave: true, requires: {require_all: [habilidad/md/2, titulo/lider_revolucionario]}, a_cargo: la artillería, hace: "El fuego de apoyo. Segundo militar de la sala."}
    - {puesto: Principal de Inteligencia, rango: null, profesion: inteligencia_militar, clave: true, requires: {require_all: [habilidad/im/3, entrenamiento/im/3]}, a_cargo: su equipo de inteligencia, hace: "Estudia lo que se sabe del enemigo."}
    - {puesto: Geógrafo, rango: null, profesion: erudito, clave: true, requires: {require_all: [habilidad/mo/2, entrenamiento/le/3]}, a_cargo: null, hace: "El terreno, el agua y el clima."}
    - {puesto: Matemático, rango: null, profesion: criptoanalista, clave: true, requires: {require_all: [entrenamiento/cr/3]}, a_cargo: null, hace: "La cifra y el cálculo."}
    - {puesto: Ingeniero, rango: null, profesion: ingeniero, clave: true, requires: {}, a_cargo: null, hace: "Máquinas, puentes y fortificación."}
    - {puesto: Principal de Logística, rango: null, profesion: intendente, clave: true, requires: {require_all: [entrenamiento/it/3]}, a_cargo: "Intendencia, Rancho, Arsenales y Logística", hace: "Munición, comida y movimiento."}
    - {puesto: Principal Sanitario, rango: null, profesion: medico, clave: true, requires: {}, a_cargo: Sanitarios, hace: "La salud del cuerpo: heridos, epidemias y aire tóxico."}
    - {puesto: Comisario, rango: comisario, profesion: null, clave: true, requires: {require_all: [habilidad/md/3, "no:titulo/lider_revolucionario"]}, a_cargo: Paz Interior, hace: "Vigila que los que mandan den la talla y puede desplazarlos. No manda tropa de combate."}
  cifra:
    nombre: Cifra
    responde_a: Subcomandante
    puestos:
    - {puesto: Adjunto de Cifra, rango: adjunto, profesion: criptografo, clave: true, requires: {require_all: [entrenamiento/cr/2]}}
    - {puesto: Radio Operador, cantidad: 4, rango: tecnico_voluntario, profesion: criptografo}
    - {puesto: Soldado Revolucionario, cantidad: 2, rango: soldado_revolucionario, profesion: soldado}
  inteligencia:
    nombre: Inteligencia
    responde_a: Principal de Inteligencia
    puestos:
    - {puesto: Adjunto de Inteligencia, rango: adjunto, profesion: inteligencia_militar, clave: true, requires: {require_all: [entrenamiento/im/2]}}
    - {puesto: Oficial de Inteligencia, rango: null, profesion: inteligencia_militar}
    - {puesto: Auxiliar de Inteligencia, rango: null, profesion: auxiliar_de_inteligencia_militar}
  centinelas:
    nombre: Centinelas
    responde_a: Suboficial Mayor
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, requires: {require_all: [titulo/lider_revolucionario], atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: especialista_de_combate, clave: true}
    - {puesto: Centinela, cantidad: 9, rango: soldado_revolucionario, profesion: especialista_de_combate}
  guardia_16:
    nombre: Guardia
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, requires: {require_all: [titulo/lider_revolucionario], atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Soldado Revolucionario, cantidad: 14, rango: soldado_revolucionario, profesion: soldado}
  guardia_11:
    nombre: Guardia
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, requires: {require_all: [titulo/lider_revolucionario], atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Soldado Revolucionario, cantidad: 9, rango: soldado_revolucionario, profesion: soldado}
  guardia_7:
    nombre: Guardia
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, requires: {require_all: [titulo/lider_revolucionario], atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Soldado Revolucionario, cantidad: 5, rango: soldado_revolucionario, profesion: soldado}
  radio:
    nombre: Radio
    puestos:
    - {puesto: Jefe de Radio, rango: cabo, profesion: criptografo, clave: true}
    - {puesto: Radio Operador, cantidad: 10, rango: tecnico_voluntario, profesion: criptografo}
  exploristas_11:
    nombre: Exploristas
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, requires: {require_all: [titulo/lider_revolucionario], atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Explorista, cantidad: 9, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/im/1]}}
  exploristas_7:
    nombre: Exploristas
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: null, clave: true, requires: {require_all: [titulo/lider_revolucionario], atributos: {mente: 4, alma: 5}}}
    - {puesto: Cabo, rango: cabo, profesion: soldado, clave: true}
    - {puesto: Explorista, cantidad: 5, rango: soldado_revolucionario, profesion: soldado, requires: {require_all: [habilidad/im/1]}}
  analisis_11:
    nombre: Análisis
    puestos:
    - {puesto: Jefe de Análisis, rango: cabo, profesion: inteligencia_militar, clave: true}
    - {puesto: Oficial de Inteligencia, cantidad: 4, rango: null, profesion: inteligencia_militar}
    - {puesto: Auxiliar de Inteligencia, cantidad: 6, rango: null, profesion: auxiliar_de_inteligencia_militar}
  analisis_7:
    nombre: Análisis
    puestos:
    - {puesto: Jefe de Análisis, rango: cabo, profesion: inteligencia_militar, clave: true}
    - {puesto: Oficial de Inteligencia, cantidad: 2, rango: null, profesion: inteligencia_militar}
    - {puesto: Auxiliar de Inteligencia, cantidad: 4, rango: null, profesion: auxiliar_de_inteligencia_militar}
  enlace_con_los_pueblos_11:
    nombre: Enlace con los pueblos
    puestos:
    - {puesto: Jefe de Enlace, rango: cabo, profesion: null, clave: true, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Enlace, cantidad: 5, rango: null, profesion: null, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Soldado Revolucionario, cantidad: 5, rango: soldado_revolucionario, profesion: soldado}
  enlace_con_los_pueblos_7:
    nombre: Enlace con los pueblos
    puestos:
    - {puesto: Jefe de Enlace, rango: cabo, profesion: null, clave: true, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Enlace, cantidad: 3, rango: null, profesion: null, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Soldado Revolucionario, cantidad: 3, rango: soldado_revolucionario, profesion: soldado}
pelotones:
- nombre: Mando
  conduce: Comandante
  escuadras:
  - {escuadra: sala_de_guerra, veces: 1}
  - {escuadra: cifra, veces: 1}
  - {escuadra: inteligencia, veces: 1}
  - {escuadra: centinelas, veces: 1}
- nombre: Seguridad
  conduce: Suboficial Mayor
  escuadras:
  - {escuadra: guardia_16, veces: 1}
  - {escuadra: guardia_11, veces: 2}
  - {escuadra: guardia_7, veces: 1}
- nombre: Comunicaciones
  conduce: Adjunto de Comunicaciones
  responde_a: Subcomandante
  jefe: {puesto: Adjunto de Comunicaciones, rango: adjunto, profesion: criptografo, clave: true, requires: {require_all: [entrenamiento/cr/2]}}
  escuadras:
  - {escuadra: radio, veces: 4}
- nombre: Exploración
  conduce: Adjunto de Exploración
  responde_a: Principal de Inteligencia
  jefe: {puesto: Adjunto de Exploración, rango: adjunto, profesion: soldado, clave: true, requires: {require_all: [habilidad/im/1, entrenamiento/em/2]}}
  escuadras:
  - {escuadra: exploristas_11, veces: 3}
  - {escuadra: exploristas_7, veces: 1}
- nombre: Análisis
  conduce: Adjunto de Análisis
  responde_a: Principal de Inteligencia
  jefe: {puesto: Adjunto de Análisis, rango: adjunto, profesion: inteligencia_militar, clave: true, requires: {require_all: [entrenamiento/im/2]}}
  escuadras:
  - {escuadra: analisis_11, veces: 1}
  - {escuadra: analisis_7, veces: 4}
- nombre: Paz Interior
  conduce: Adjunto de Paz Interior
  responde_a: Comisario
  jefe: {puesto: Adjunto de Paz Interior, rango: adjunto, profesion: null, clave: true, requires: {require_all: [habilidad/tr/2, entrenamiento/tr/2]}}
  escuadras:
  - {escuadra: enlace_con_los_pueblos_11, veces: 1}
  - {escuadra: enlace_con_los_pueblos_7, veces: 5}
---

# Compañía tipo — Alto Mando, Ejército Rojo

La Compañía Nro. 1 de un cuerpo del Ejército Rojo: 250 personas en seis pelotones. Manda el cuerpo entero y se cuida sola.

- **Mando**: la sala de guerra, de once asientos, con su cifra, su inteligencia y los Centinelas que la cuidan.
- **Seguridad**: cuida el Cuartel General. La conduce en persona el Suboficial Mayor, que se cuenta en la sala.
- **Comunicaciones, Exploración y Análisis**: le dan a la sala con qué decidir.
- **Paz Interior**: trata con los pueblos del sur. Responde al Comisario, no al Comandante.

**Toda la Plana Mayor tiene personaje**, también los ayudantes y la tropa.

**Líder Revolucionario** es un reconocimiento que la persona porta, no un rango. Lo exigen el Comandante y los dos Subcomandantes; el Comisario no lo es nunca; en los demás asientos es opcional. El **Jefe de Escuadra** también tiene que serlo, con buena Mente y buena Alma. No se le pide instrucción militar: a su lado va un Cabo, que es el militar de la escuadra.

Los Principales y los especialistas de la sala hicieron la carrera de su campo. Geógrafo, Matemático e Ingeniero son especialistas asignados y no tienen ayudantes. La pericia está en el equipo: el Comandante puede no tener instrucción militar. Su par es la [compañía de la Confederación](../fuerzas_armadas/alto_mando.md). Cómo se lee: [_moc-companias](../_moc-companias.md). Lo que pide cada puesto: [_puestos](../_puestos.md).
