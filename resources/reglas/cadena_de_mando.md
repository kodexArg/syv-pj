---
tags: ["regla", "regla/cadena_de_mando"]
clave: cadena_de_mando
valor:
  version: 1
  contrato: barraca_syv_pj
  ejercitos:
    - { faccion: ejercito_rojo, nombre: Rojo, slug: rojo, desde: 1 }
    - { faccion: fuerzas_armadas, nombre: Confederación, slug: confederacion, desde: 17 }
  sexo:
    femenino: { sexo: Chica, plantilla: eva }
    masculino: { sexo: Chico, plantilla: peron }
  rostro: Del modelo
  piel_tono: { muy_clara: 0, clara: 1, oliva: 2, triguena: 2, morena: 3, oscura: 3, muy_oscura: 3 }
  mano: { fusil: FAL, fusil_recluta: FAL }
  pelo: { pasos: [peinado, barba, bigote] }
---
Tabla de exportación al esquema de personaje de **Cadena de Mando** (`GET /plantel`, ver [API.md §2.1](../../API.md)). Traduce la hoja de `syv-pj` al vocabulario de Godot. La respuesta lleva `version` y `contrato` arriba y los personajes en `personajes`.

- **`ejercitos`**: los dos ejércitos del juego. Numeran las identidades: Rojo ocupa 1–16 y Confederación 17–32, en el orden de los puestos de su escuadra. `slug` es la clave de `GET /ejercitos`.
- **`sexo`**: el plantel solo sortea los géneros de esta tabla, con los pesos de [genero_pesos](genero_pesos.md).
- **`piel_tono`**: el índice de `pieles` de [uniforme](../uniforme/pasos.md), de claro a oscuro. Las hojas viejas con `triguena` van a oliva (2) y las de `oscura` o `muy_oscura`, a morena (3), así ninguna queda sin tono.
- **Color de pelo**: el tag `pelo.*` se traduce con `pelo_colores` de [uniforme](../uniforme/pasos.md): negro 0, castaño oscuro 1, castaño 2, castaño claro 3, rubio 4, canoso 5 y pelirrojo 6.
- **`uniforme`**: sale de los tags `uniforme.<paso>.<slug>` de la hoja, traducidos de vuelta al valor de Godot con las reglas de [uniforme](../uniforme/pasos.md). Va completo, para que el juego lo aplique sin volver a sortear.
- **`pelo`**: los pasos de `pelo.pasos` (`peinado`, `barba` y `bigote`) salen de `uniforme` y viajan en `pelo`, junto al color: `pelo.peinado`, `pelo.barba` y `pelo.bigote`. Barba y bigote solo existen para `Chico` y usan el mismo color de pelo. En `aspecto` (plano) van como `peinado`, `barba` y `bigote`.
- **`mano`** sale del arma.
- **Puesto**: el número sale de la escuadra canonizada del ejército (`numero = desde + orden − 1`) o, sin escuadra, del tag `cadena_de_mando.{numero}` de la hoja.

Un dato sin entrada en la tabla no se exporta. El cliente completa ese campo con su propia semilla.
