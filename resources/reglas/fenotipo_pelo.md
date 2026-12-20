---
tags: ["regla", "regla/fenotipo_pelo"]
clave: fenotipo_pelo
valor:
  muy_clara: { negro: 10, castano_oscuro: 26, castano: 26, castano_claro: 18, rubio: 16, pelirrojo: 4 }
  clara: { negro: 18, castano_oscuro: 34, castano: 28, castano_claro: 13, rubio: 6, pelirrojo: 1 }
  oliva: { negro: 45, castano_oscuro: 38, castano: 14, castano_claro: 3 }
  morena: { negro: 75, castano_oscuro: 23, castano: 2 }
---
Color de pelo según el tono de piel, en la fase 2. Cada tabla suma 100. La fase sortea la ascendencia, después la piel con los pesos de la ascendencia ([fenotipo_ascendencias](fenotipo_ascendencias.md)) y al final el pelo con la tabla de esa piel. El pelo depende de la piel y no de la ascendencia, así que una piel nunca lleva un color que no le cuadra.

## Pelo lavado

El personaje nace con el pelo **lavado**: el color natural, sin tinturas ni colores de fantasía. Solo salen los seis tonos naturales de `pelo_colores` en [uniforme](../uniforme/pasos.md): negro, castaño oscuro, castaño, castaño claro, rubio y pelirrojo. `canoso` está en la paleta pero el fenotipo no lo sortea: las canas son de la edad, no del nacimiento. Un `pelo/<slug>` fijado al generar tiene que tener peso en la tabla de su piel; si no, la generación responde 409.

**Barba y bigote van siempre del color del pelo.** No tienen color propio: el juego y el gestor los pintan con el `pelo` de la hoja.

## Sentido común entre pelo y piel

- **Rubio y pelirrojo** solo salen con piel muy clara o clara, y sobre todo con la muy clara.
- **Piel oliva**: casi todo negro o castaño oscuro, con poco castaño y castaño claro raro.
- **Piel morena**: negro o castaño oscuro, y un castaño muy raro.

## Cifras y fuentes

Con las curvas de piel de [fenotipo_por_faccion](fenotipo_por_faccion.md), estas tablas dan:

- **Confederación** (`fuerzas_armadas`): negro 23,6 %, castaño oscuro 30,4 %, castaño 22,6 %, castaño claro 12,4 %, rubio 8,9 % y pelirrojo 2,1 %.
- **Ejército Rojo** (`ejercito_rojo`): negro 35,2 %, castaño oscuro 27,9 %, castaño 17,3 %, castaño claro 9,9 %, rubio 7,8 % y pelirrojo 1,9 %.

Es el promedio argentino: más de la mitad negro o castaño oscuro y casi un 90 % entre negros y castaños. Rubios y pelirrojos están **un poco exagerados** a propósito:

- **Rubio**: alrededor de 9 % contra un 4 a 6 % estimado en adultos argentinos.
- **Pelirrojo**: alrededor de 2 % contra un 0,5 % estimado.

Ningún censo argentino mide el color de pelo, así que la estimación real se arma con dos datos. El primero es la ascendencia genética media del país, alrededor de 65 % europea (sobre todo italiana y española), 31 % amerindia y 4 % africana, según [Avena y otros, 2012](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0034695). El segundo son las frecuencias del sur de Europa: el pelirrojo ronda el 0,5 % en Italia y España ([Wikipedia: Red hair](https://en.wikipedia.org/wiki/Red_hair)), y el rubio adulto ronda el 5 al 15 % en España y el sur de Italia. Ese último dato viene de mapas de divulgación y no de un estudio primario, así que se lee como orden de magnitud.
