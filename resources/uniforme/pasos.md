---
title: Uniforme — pasos del sorteo
tags:
- regla
- regla/uniforme
clave: uniforme_pasos
telas:
- indice: 0
  slug: verde_oliva
  nombre: Verde oliva
  color: '#5a5f3a'
- indice: 1
  slug: negro
  nombre: Negro
  color: '#26262a'
- indice: 2
  slug: caqui
  nombre: Caqui
  color: '#a89674'
- indice: 3
  slug: marron
  nombre: Marrón
  color: '#7a5c3e'
- indice: 4
  slug: mostaza
  nombre: Mostaza
  color: '#a07a45'
- indice: 5
  slug: gris_verdoso
  nombre: Gris verdoso
  color: '#6b7060'
- indice: 6
  slug: gris
  nombre: Gris
  color: '#6e7075'
- indice: 7
  slug: azul_marino
  nombre: Azul marino
  color: '#1f2a44'
- indice: 8
  slug: blanco
  nombre: Blanco
  color: '#edede6'
pelo_colores:
- indice: 0
  slug: negro
  nombre: Negro
  color: '#1c1612'
- indice: 1
  slug: castano_oscuro
  nombre: Castaño oscuro
  color: '#3b2a1e'
- indice: 2
  slug: castano
  nombre: Castaño
  color: '#6b4a2f'
- indice: 3
  slug: castano_claro
  nombre: Castaño claro
  color: '#a7774a'
- indice: 4
  slug: rubio
  nombre: Rubio
  color: '#d9b77c'
- indice: 5
  slug: canoso
  nombre: Canoso
  color: '#8a8a8a'
- indice: 6
  slug: pelirrojo
  nombre: Pelirrojo
  color: '#8e3b1f'
pieles:
- indice: 0
  slug: muy_clara
  nombre: Muy clara
  color: '#f1d3b8'
- indice: 1
  slug: clara
  nombre: Clara
  color: '#e0b48f'
- indice: 2
  slug: oliva
  nombre: Oliva
  color: '#c68a62'
- indice: 3
  slug: triguena
  nombre: Trigueña
  color: '#9a6342'
- indice: 4
  slug: morena
  nombre: Morena
  color: '#6b4129'
- indice: 5
  slug: oscura
  nombre: Oscura
  color: '#43281a'
pelo_pesos:
  Chica: &id001
    Pelado: 8
    Muy corto: 4
    Muy corto 2: 4
    Muy corto 3: 4
    Princesa: 13
    Rodete: 25
    Coleta: 17
    Afro: 25
  Chico: &id002
    Pelado: 23
    Muy corto: 18
    Muy corto 2: 9
    Muy corto 3: 9
    Princesa: 0
    Rodete: 5
    Coleta: 9
    Afro: 27
insignia_por_puesto:
  Sargento: Sargento
  Cabo Primero: Cabo Primero
  Cabo: Cabo
  Criptógrafo: Sargento
puestos_genericos:
  Soldado: {}
  Sargento:
    cabeza:
      Casco: 50
      Gorra: 30
      Boina: 20
    pantalon:
      Largo: 100
    accesorios:
      Largavistas: 3
      Reloj: 10
  Cabo Primero:
    cabeza:
      Casco: 40
      Gorra: 30
      Boina: 30
    pantalon:
      Largo: 100
    accesorios:
      Largavistas: 10
      Reloj: 8
  Cabo:
    cabeza:
      Casco: 65
      Gorra: 35
    pantalon:
      Largo: 100
  Criptógrafo:
    cabeza:
      Gorra blanca: 100
    torso:
      Remera: 100
    accesorios:
      Largavistas: 0
      Reloj: 25
puesto_por_numero:
  1: Sargento
  2: Cabo Primero
  3: Cabo
  4: Estafeta
  5: Apuntador
  6: Capellán
  7: Criptógrafo
pasos:
- nombre: cabeza
  opciones:
    Nada: 15
    Casco: 45
    Casco médico frontal: 0
    Casco médico lateral: 0
    Gorra: 20
    Gorra blanca: 0
    Boina: 20
    Cofia: 0
- nombre: cabeza_variante
  si:
    cabeza:
    - Gorra
    - Boina
  opciones:
    Gorra verde: 0
    Boina verde: 0
    Boina roja: 0
  reglas:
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
- nombre: cabeza_reves
  si:
    cabeza:
    - Gorra
  opciones:
    Normal: 100
    Al revés: 0
- nombre: peinado
  reglas:
  - si:
      sexo:
      - Chica
    pesos: *id001
  - si:
      sexo:
      - Chico
    pesos: *id002
  opciones:
    Pelado: 1
    Muy corto: 1
    Muy corto 2: 1
    Muy corto 3: 1
    Princesa: 1
    Rodete: 1
    Coleta: 1
    Afro: 1
- nombre: barba
  si:
    sexo:
    - Chico
  opciones:
    Ninguna: 1
    Suave: 1
    Completa: 1
    Candado suave: 1
- nombre: bigote
  si:
    sexo:
    - Chico
  opciones:
    'No': 1
    Sí: 1
- nombre: calzado
  opciones:
    Borceguí: 75
    Borceguí negro: 25
    Borceguí oliva: 0
    Borceguí verde: 0
    Borceguí marrón: 0
    Zapatos: 0
    Descalzo: 0
- nombre: tela
  opciones:
    0: 4
    1: 3
    2: 0
    3: 0
    4: 0
    5: 3
    6: 0
    7: 0
    8: 0
- nombre: pantalon
  opciones:
    Largo: 100
    Pescador: 0
    Bermuda: 0
    Corto: 0
    Muy corto: 0
    Muy corto con minicalza: 0
    Calza larga: 0
    Calza pescadora: 0
    Minicalza: 0
  reglas:
  - si:
      cabeza:
      - Gorra
      - Gorra blanca
      - Boina
      - Cofia
    prohibe:
    - Calza larga
    - Calza pescadora
    - Minicalza
- nombre: torso
  opciones:
    Remera: 20
    Musculosa: 0
    Top: 0
    Camisa: 80
    Polera: 0
    Clerical: 0
    Marinera: 0
  sin_pieza:
  - Polera
  - Marinera
  reglas:
  - si:
      pantalon:
      - Bermuda
    prohibe:
    - Camisa
- nombre: color_torso
  opciones:
    0: 4
    1: 3
    2: 0
    3: 0
    4: 0
    5: 3
    6: 0
    7: 0
    8: 0
- nombre: mangas
  opciones:
    Corta: 25
    Arremangada: 30
    Larga: 45
    Sin mangas: 0
  reglas:
  - si:
      torso:
      - Remera
    solo:
    - Corta
    - Larga
  - si:
      torso:
      - Clerical
    solo:
    - Larga
  - si:
      torso:
      - Camisa
    solo:
    - Arremangada
    - Larga
  - si:
      torso:
      - Polera
    solo:
    - Larga
  - si:
      torso:
      - Marinera
    solo:
    - Corta
  - si:
      torso:
      - Musculosa
      - Top
    solo:
    - Sin mangas
- nombre: escote
  opciones:
    Cuello redondo: 1
    Escote en V: 0
    Escote amplio: 0
  si:
    torso:
    - Remera
    mangas:
    - Corta
- nombre: poncho
  opciones:
    Ninguno: 100
    Rojo bordes negros: 0
    Negro bordes rojos: 0
    Negro: 0
- nombre: chaleco
  opciones:
    Táctico: 70
    Ligero: 25
    Ninguno: 5
  reglas:
  - si:
      poncho:
      - Rojo bordes negros
      - Negro bordes rojos
      - Negro
    solo:
    - Ninguno
- nombre: color_chaleco
  si:
    chaleco:
    - Táctico
    - Ligero
  opciones:
    0: 3
    1: 4
    2: 0
    3: 0
    4: 0
    5: 2
    6: 0
    7: 0
    8: 0
- nombre: espalda
  opciones:
    Nada: 100
    Mochila radar blanca: 0
    Mochila radio camuflada: 0
- nombre: brazo
  opciones:
    Nada: 100
    Brazalete médico: 0
- nombre: ribete
  opciones:
    Ninguno: 100
    Borde negro: 0
- nombre: cuello_clerical
  opciones:
    Ninguno: 100
    Alzacuello: 0
- nombre: hombros
  tipo: por_puesto
  defecto: Ninguna
- nombre: accesorios
  tipo: lista
  opciones:
    Largavistas: 0
    Reloj: 8
  sin_pieza:
  - Largavistas
  - Reloj
  reglas:
  - si:
      mangas:
      - Arremangada
      - Larga
    prohibe:
    - Reloj
---
# Uniforme — pasos del sorteo

Fuente única de las reglas de uniforme de **Cadena de Mando**. La API (`syv-pj-api`) y el juego (`cadena-de-mando`, que genera su GDScript desde acá) sortean con estas mismas reglas.

- **`pasos`** se recorren en orden. Cada paso sortea una opción con sus pesos. Un paso con `si` solo corre si las decisiones previas cumplen la condición.
- **El perfil** del ejército (`base`, y encima el del `puesto`) reemplaza los pesos del paso. Sin ejército conocido rigen los `puestos_genericos`.
- **`reglas`** del paso y del ejército se aplican después, en orden: `pesos` pisa pesos, `prohibe` pone en 0 y `solo` deja en 0 todo lo demás.
- **Todo en 0**: cae en la primera opción con pieza (fuera de `sin_pieza`).
- **`lista`** sortea cada opción por separado, con su peso como porcentaje.
- **`por_puesto`** toma `insignia_por_puesto`, con `defecto` si el puesto no figura.
- **Telas, color de pelo y piel** son índices de Godot; `telas`, `pelo_colores` y `pieles` les dan nombre y color (`#rrggbb`), y el juego genera sus paletas desde acá. `pelo_colores` traduce también el tag `pelo.*` de la hoja. `pieles` es la fuente de los tonos de piel del juego, de claro a oscuro: un tono se cambia acá. El tag `piel.*` se traduce con `piel_tono` de [reglas/cadena_de_mando](../reglas/cadena_de_mando.md) (`muy_oscura` también es 5); sin plantel, el juego sortea el tono desde la media del equipo. La hoja guarda cada decisión como tag `uniforme.<paso>.<slug>`.

- **Barba y bigote** son dos pasos independientes que solo corren para `Chico`: las mujeres nunca llevan barba ni bigote. `barba` es `Ninguna`, `Suave` (de pocos días), `Completa` o `Candado suave`; `bigote` es `No` o `Sí`. Los pesos son iguales y ningún perfil de ejército ni de puesto los toca, así que las 8 combinaciones salen con 1/8 cada una («sin barba» es `Ninguna` + `No`). No tienen paleta: se pintan con el color de pelo del personaje (`pelo_colores`).

Fuera del uniforme: `piel`, `pelo` (color) y el sexo salen del fenotipo de la hoja; `rostro` y `equipo` son del render del juego.
