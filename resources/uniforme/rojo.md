---
title: Uniforme — Ejército Rojo
tags:
- regla
- regla/uniforme
- faccion/ejercito_rojo
clave: uniforme_rojo
ejercito: Rojo
perfil:
- tag: rango/lider_revolucionario
  puesto: Sargento
- tag: rango/comisario
  puesto: Cabo Primero
- tag: rango/cabo
  puesto: Cabo
- tag: especialidad/oficio/logistica
  puesto: Estafeta
- tag: especialidad/combate/artillero
  puesto: Apuntador
- tag: especialidad/oficio/medico
  puesto: Capellán
- tag: rango/tecnico_voluntario
  puesto: Criptógrafo
faccion: ejercito_rojo
base:
  cabeza:
    Casco: 40
    Gorra: 25
    Boina: 20
    Nada: 15
  calzado:
    Borceguí: 75
    Borceguí negro: 25
  tela:
    0: 4
    1: 3
    2: 0
    3: 0
    4: 0
    5: 3
    6: 0
    7: 0
    8: 0
  pantalon:
    Largo: 1
  torso:
    Camisa: 80
    Remera: 20
  color_torso:
    0: 4
    1: 3
    2: 0
    3: 0
    4: 0
    5: 3
    6: 0
    7: 0
    8: 0
  poncho:
    Ninguno: 65
    Negro: 15
    Negro bordes rojos: 12
    Rojo bordes negros: 8
  chaleco:
    Táctico: 70
    Ligero: 25
    Ninguno: 5
  color_chaleco:
    0: 3
    1: 4
    2: 0
    3: 0
    4: 0
    5: 2
    6: 0
    7: 0
    8: 0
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
    barba:
      Larga: 1
    bigote:
      Tupido: 1
    cabeza:
      Boina: 1
    calzado:
      Borceguí negro: 1
    tela:
      1: 1
    pantalon:
      Largo: 1
    torso:
      Camisa: 1
    color_torso:
      1: 1
    poncho:
      Rojo bordes negros: 1
    chaleco:
      Ninguno: 1
    espalda:
      Nada: 1
    brazo:
      Nada: 1
  Capellán:
    cabeza:
      Casco médico frontal: 50
      Casco médico lateral: 50
    torso:
      Camisa: 1
    poncho:
      Ninguno: 1
    chaleco:
      Ligero: 60
      Táctico: 40
      Ninguno: 0
    espalda:
      Nada: 1
    brazo:
      Brazalete médico: 1
  Criptógrafo:
    cabeza:
      Casco: 55
      Gorra: 30
      Boina: 15
    torso:
      Camisa: 1
    poncho:
      Ninguno: 1
    chaleco:
      Ligero: 50
      Táctico: 50
      Ninguno: 0
    espalda:
      Mochila radio camuflada: 1
    brazo:
      Nada: 1
reglas:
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
  - si:
      puesto:
      - Sargento
      cabeza:
      - Boina
    pesos:
      Boina roja: 100
      Boina verde: 0
  peinado:
  - si:
      puesto:
      - Sargento
    pesos:
      Muy largo: 100
      Pelado: 0
      Muy corto: 0
      Muy corto 2: 0
      Muy corto 3: 0
      Princesa: 0
      Rodete: 0
      Coleta: 0
      Afro: 0
      Media melena despeinada: 0
vello_chica:
  barba:
    Ninguna: 297
    Suave: 1
    Completa: 1
    Candado suave: 1
  bigote:
    'No': 99
    Sí: 1
---
# Uniforme — Ejército Rojo

Perfil de uniforme del Ejército Rojo: `base`, `puestos` y `reglas`. El líder revolucionario (perfil `Sargento`) lleva siempre barba y bigote al máximo y el pelo largo (barba `Larga`, bigote `Tupido` y peinado `Muy largo`). `vello_chica` da barba (1 %) y bigote (1 %) a las mujeres, con un azar propio (`<semilla>:vello`) para no correr el resto del sorteo. `perfil` elige el puesto cuyo uniforme lleva la hoja, por su primer tag que coincida (si ninguno, `Soldado`). Ver [pasos](pasos.md).
