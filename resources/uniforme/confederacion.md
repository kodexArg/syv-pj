---
title: Uniforme — Confederación
tags:
- regla
- regla/uniforme
- faccion/fuerzas_armadas
clave: uniforme_confederacion
ejercito: Confederación
perfil:
- tag: rango/sargento
  puesto: Sargento
- tag: rango/cabo_primero
  puesto: Cabo Primero
- tag: rango/cabo
  puesto: Cabo
- tag: especialidad/oficio/estafeta
  puesto: Estafeta
- tag: especialidad/combate/apuntador
  puesto: Apuntador
- tag: rango/capellan
  puesto: Capellán
- tag: rango/hermano
  puesto: Capellán
- tag: rango/oficial_criptografo
  puesto: Criptógrafo
faccion: fuerzas_armadas
base:
  cabeza:
    Casco: 80
    Boina: 10
    Nada: 10
  calzado:
    Borceguí: 55
    Zapatos: 30
    Borceguí negro: 15
  tela:
    0: 1
  pantalon:
    Largo: 45
    Corto: 20
    Calza larga: 12
    Pescador: 8
    Calza pescadora: 8
    Bermuda: 7
  torso:
    Camisa: 85
    Remera: 15
  mangas:
    Larga: 65
    Arremangada: 25
    Corta: 10
  color_torso:
    0: 1
  poncho:
    Ninguno: 1
  chaleco:
    Táctico: 55
    Ligero: 40
    Ninguno: 5
  color_chaleco:
    0: 4
    5: 1
  espalda:
    Nada: 1
  brazo:
    Nada: 1
  ribete:
    Ninguno: 1
  cuello_clerical:
    Ninguno: 1
puestos:
  Sargento:
    cabeza:
      Boina: 60
      Gorra: 40
    torso:
      Camisa: 1
  Cabo Primero:
    cabeza:
      Casco: 50
      Gorra: 30
      Boina: 20
  Cabo:
    cabeza:
      Casco: 75
      Boina: 25
  Estafeta:
    cabeza:
      Casco: 75
      Boina: 25
  Apuntador:
    cabeza:
      Casco: 75
      Boina: 25
  Capellán:
    cabeza:
      Nada: 1
    calzado:
      Zapatos: 1
    tela:
      1: 1
    pantalon:
      Largo: 1
    torso:
      Clerical: 1
    mangas:
      Larga: 1
    color_torso:
      1: 1
    poncho:
      Ninguno: 1
    chaleco:
      Ninguno: 1
    accesorios:
      Largavistas: 0
      Reloj: 0
    espalda:
      Nada: 1
    brazo:
      Nada: 1
    ribete:
      Ninguno: 1
    cuello_clerical:
      Ninguno: 1
  Criptógrafo:
    cabeza:
      Gorra blanca: 1
    calzado:
      Borceguí negro: 1
    tela:
      8: 1
    pantalon:
      Corto: 55
      Bermuda: 45
    torso:
      Remera: 80
      Camisa: 20
    color_torso:
      8: 1
    chaleco:
      Ninguno: 1
    espalda:
      Mochila radar blanca: 1
    brazo:
      Nada: 1
    ribete:
      Borde negro: 1
    cuello_clerical:
      Ninguno: 1
reglas:
  cabeza:
  - si:
      puesto:
      - Capellán
      sexo:
      - Chica
    pesos:
      Cofia: 1
      Nada: 0
      Casco: 0
      Boina: 0
      Gorra: 0
  - si:
      puesto:
      - Capellán
      sexo:
      - Chico
    pesos:
      Nada: 1
      Cofia: 0
      Casco: 0
      Boina: 0
      Gorra: 0
  tela:
  - si:
      puesto:
      - Capellán
    solo:
    - 1
  color_torso:
  - si:
      puesto:
      - Capellán
    solo:
    - 1
  torso:
  - si:
      puesto:
      - Capellán
    solo:
    - Clerical
  calzado:
  - si:
      puesto:
      - Capellán
    solo:
    - Zapatos
  cuello_clerical:
  - si:
      puesto:
      - Capellán
      sexo:
      - Chico
    pesos:
      Alzacuello: 1
      Ninguno: 0
  - si:
      puesto:
      - Capellán
      sexo:
      - Chica
    pesos:
      Ninguno: 1
      Alzacuello: 0
  mangas:
  - si:
      puesto:
      - Soldado
      - Sargento
      - Cabo Primero
      - Cabo
      - Estafeta
      - Apuntador
      torso:
      - Remera
    solo:
    - Corta
  - si:
      puesto:
      - Criptógrafo
      torso:
      - Remera
    pesos:
      Corta: 88
      Larga: 12
  - si:
      puesto:
      - Criptógrafo
      torso:
      - Camisa
    pesos:
      Arremangada: 75
      Larga: 25
  cabeza_variante:
  - si:
      cabeza:
      - Gorra
    pesos:
      Gorra verde: 100
  - si:
      cabeza:
      - Boina
    pesos:
      Boina verde: 100
      Boina roja: 0
---
# Uniforme — Confederación

Perfil de uniforme de la Confederación: `base`, `puestos` y `reglas`. `perfil` elige el puesto cuyo uniforme lleva la hoja, por su primer tag que coincida (si ninguno, `Soldado`). Ver [pasos](pasos.md).
