---
title: "Compañía tipo — Alto Mando, Ejército Rojo"
slug: alto_mando
nombre: Plana Mayor
faccion: ejercito_rojo
numero: 1
total: 250
conduce: Comandante
tags: ["catalogo/compania", "faccion/ejercito_rojo"]
rangos_propios:
- {slug: adjunto, nombre: Adjunto, requires: {require_all: [habilidad/md/2]}}
pelotones:
- nombre: Mando
  conduce: Comandante
  escuadras:
  - nombre: Sala de guerra
    veces: 1
    puestos:
    - {puesto: Comandante, rango: null, profesion: null, lider_revolucionario: exige, requires: {require_all: [habilidad/tr/2, habilidad/md/1]}, a_cargo: el cuerpo entero, hace: "Decide. No se le exige instrucción militar."}
    - {puesto: Subcomandante, rango: null, profesion: null, lider_revolucionario: exige, requires: {require_all: [habilidad/em/3, habilidad/md/3]}, a_cargo: la infantería, hace: "El militar de la sala. Convierte la decisión en órdenes."}
    - {puesto: Suboficial Mayor, rango: null, profesion: null, lider_revolucionario: opcional, requires: {require_all: [habilidad/em/3, habilidad/md/2]}, a_cargo: la disciplina y la guardia, hace: "La voz de la tropa. Dice qué puede hacer y qué no."}
    - {puesto: Subcomandante de Artillería, rango: null, profesion: null, lider_revolucionario: exige, requires: {require_all: [habilidad/em/3, habilidad/md/2]}, a_cargo: la artillería, hace: "El fuego de apoyo. Segundo militar de la sala."}
    - {puesto: Principal de Inteligencia, rango: null, profesion: null, lider_revolucionario: opcional, requires: {require_all: [habilidad/im/3]}, a_cargo: su equipo de inteligencia, hace: "Estudia lo que se sabe del enemigo."}
    - {puesto: Geógrafo, rango: null, profesion: null, lider_revolucionario: opcional, requires: {require_all: [habilidad/le/3, habilidad/mo/2]}, a_cargo: null, hace: "El terreno, el agua y el clima."}
    - {puesto: Matemático, rango: null, profesion: null, lider_revolucionario: opcional, requires: {require_all: [habilidad/cr/3]}, a_cargo: null, hace: "La cifra y el cálculo."}
    - {puesto: Ingeniero, rango: null, profesion: null, lider_revolucionario: opcional, requires: {require_all: [habilidad/tc/3]}, a_cargo: null, hace: "Máquinas, puentes y fortificación."}
    - {puesto: Principal de Logística, rango: null, profesion: null, lider_revolucionario: opcional, requires: {require_all: [habilidad/it/3]}, a_cargo: "Intendencia, Rancho, Arsenales y Logística", hace: "Munición, comida y movimiento."}
    - {puesto: Principal Sanitario, rango: null, profesion: null, lider_revolucionario: opcional, requires: {require_all: [habilidad/sa/3]}, a_cargo: Sanitarios, hace: "La salud del cuerpo: heridos, epidemias y aire tóxico."}
    - {puesto: Comisario, rango: comisario, profesion: null, lider_revolucionario: nunca, requires: {require_all: [habilidad/md/3]}, a_cargo: Paz Interior, hace: "Vigila que los que mandan den la talla y puede desplazarlos. No manda tropa de combate."}
  - nombre: Comunicaciones
    veces: 1
    responde_a: Subcomandante
    puestos:
    - {puesto: Adjunto de Comunicaciones, rango: adjunto, profesion: criptografo}
    - {puesto: Radio Operador, cantidad: 4, rango: tecnico_voluntario, profesion: criptografo}
    - {puesto: Soldado Revolucionario, cantidad: 2, rango: soldado_revolucionario, profesion: soldado}
  - nombre: Inteligencia
    veces: 1
    responde_a: Principal de Inteligencia
    puestos:
    - {puesto: Adjunto de Inteligencia, rango: adjunto, profesion: inteligencia_militar}
    - {puesto: Inteligencia militar, rango: null, profesion: inteligencia_militar}
    - {puesto: Auxiliar de inteligencia militar, rango: null, profesion: auxiliar_de_inteligencia_militar}
  - nombre: Centinelas
    veces: 1
    responde_a: Suboficial Mayor
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: especialista_de_combate, lider_revolucionario: exige, requires: {require_all: [habilidad/em/2, habilidad/md/1], atributos: {mente: 4, alma: 5}}}
    - {puesto: Centinela, cantidad: 10, rango: soldado_revolucionario, profesion: especialista_de_combate}
- nombre: Seguridad
  conduce: Suboficial Mayor
  escuadras:
  - nombre: Guardia
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: soldado, lider_revolucionario: exige, requires: {require_all: [habilidad/em/2, habilidad/md/1], atributos: {mente: 4, alma: 5}}}
    - {puesto: Soldado Revolucionario, cantidad: 15, rango: soldado_revolucionario, profesion: soldado}
  - nombre: Guardia
    veces: 2
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: soldado, lider_revolucionario: exige, requires: {require_all: [habilidad/em/2, habilidad/md/1], atributos: {mente: 4, alma: 5}}}
    - {puesto: Soldado Revolucionario, cantidad: 10, rango: soldado_revolucionario, profesion: soldado}
  - nombre: Guardia
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: soldado, lider_revolucionario: exige, requires: {require_all: [habilidad/em/2, habilidad/md/1], atributos: {mente: 4, alma: 5}}}
    - {puesto: Soldado Revolucionario, cantidad: 6, rango: soldado_revolucionario, profesion: soldado}
- nombre: Comunicaciones
  conduce: Adjunto de Comunicaciones
  responde_a: Subcomandante
  jefe: {puesto: Adjunto de Comunicaciones, rango: adjunto, profesion: criptografo}
  escuadras:
  - nombre: Radio
    veces: 4
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: criptografo}
    - {puesto: Radio Operador, cantidad: 10, rango: tecnico_voluntario, profesion: criptografo}
- nombre: Exploración
  conduce: Adjunto de Exploración
  responde_a: Principal de Inteligencia
  jefe: {puesto: Adjunto de Exploración, rango: adjunto, profesion: soldado}
  escuadras:
  - nombre: Punteros
    veces: 3
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: soldado, lider_revolucionario: exige, requires: {require_all: [habilidad/em/2, habilidad/md/1], atributos: {mente: 4, alma: 5}}}
    - {puesto: Soldado Revolucionario, cantidad: 10, rango: soldado_revolucionario, profesion: soldado}
  - nombre: Punteros
    veces: 1
    puestos:
    - {puesto: Jefe de Escuadra, rango: null, profesion: soldado, lider_revolucionario: exige, requires: {require_all: [habilidad/em/2, habilidad/md/1], atributos: {mente: 4, alma: 5}}}
    - {puesto: Soldado Revolucionario, cantidad: 6, rango: soldado_revolucionario, profesion: soldado}
- nombre: Análisis
  conduce: Adjunto de Análisis
  responde_a: Principal de Inteligencia
  jefe: {puesto: Adjunto de Análisis, rango: adjunto, profesion: inteligencia_militar}
  escuadras:
  - nombre: Análisis
    veces: 1
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: inteligencia_militar}
    - {puesto: Inteligencia militar, cantidad: 4, rango: null, profesion: inteligencia_militar}
    - {puesto: Auxiliar de inteligencia militar, cantidad: 6, rango: null, profesion: auxiliar_de_inteligencia_militar}
  - nombre: Análisis
    veces: 4
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: inteligencia_militar}
    - {puesto: Inteligencia militar, cantidad: 2, rango: null, profesion: inteligencia_militar}
    - {puesto: Auxiliar de inteligencia militar, cantidad: 4, rango: null, profesion: auxiliar_de_inteligencia_militar}
- nombre: Paz Interior
  conduce: Adjunto de Paz Interior
  responde_a: Comisario
  jefe: {puesto: Adjunto de Paz Interior, rango: adjunto, profesion: null, requires: {require_all: [habilidad/tr/2]}}
  escuadras:
  - nombre: Enlace con los pueblos
    veces: 1
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: null, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Enlace, cantidad: 5, rango: null, profesion: null, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Soldado Revolucionario, cantidad: 5, rango: soldado_revolucionario, profesion: soldado}
  - nombre: Enlace con los pueblos
    veces: 5
    puestos:
    - {puesto: Cabo, rango: cabo, profesion: null, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Enlace, cantidad: 3, rango: null, profesion: null, requires: {require_all: [habilidad/tr/2]}}
    - {puesto: Soldado Revolucionario, cantidad: 3, rango: soldado_revolucionario, profesion: soldado}
---

# Compañía tipo — Alto Mando, Ejército Rojo

La Compañía Nro. 1 de un cuerpo del Ejército Rojo: 250 personas en seis pelotones. Manda el cuerpo entero y se cuida sola.

- **Mando**: la sala de guerra, de once asientos, con sus comunicaciones, su inteligencia y los Centinelas que la cuidan.
- **Seguridad**: cuida el Cuartel General. La conduce en persona el Suboficial Mayor, que se cuenta en la sala.
- **Comunicaciones, Exploración y Análisis**: le dan a la sala con qué decidir.
- **Paz Interior**: trata con los pueblos del sur. Responde al Comisario, no al Comandante.

**Líder Revolucionario** es un reconocimiento que la persona porta, no un rango. Lo exigen el Comandante y los dos Subcomandantes; el Comisario no lo es nunca; en los demás asientos es opcional. El **Jefe de Escuadra** también tiene que serlo, con buena Mente y buena Alma. Es un puesto: su `rango` es `null` hasta que se defina.

Geógrafo, Matemático e Ingeniero son especialistas asignados y no tienen ayudantes. La pericia está en el equipo: el Comandante puede no tener instrucción militar. Su par es la [compañía de la Confederación](../fuerzas_armadas/alto_mando.md). Cómo se lee: [_moc-companias](../_moc-companias.md).
