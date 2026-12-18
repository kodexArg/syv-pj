---
tags: ["regla", "regla/cadena_de_mando"]
clave: cadena_de_mando
valor:
  version: 1
  contrato: barraca_syv_pj
  ejercitos:
    - { faccion: ejercito_rojo, nombre: Rojo, desde: 1 }
    - { faccion: fuerzas_armadas, nombre: Confederación, desde: 17 }
  sexo:
    femenino: { sexo: Chica, plantilla: eva }
    masculino: { sexo: Chico, plantilla: peron }
  rostro: Del modelo
  piel_tono: { muy_clara: 0, clara: 1, oliva: 2, triguena: 3, morena: 4, oscura: 5, muy_oscura: 5 }
  pelo_color: { negro: 0, castano: 2, castano_claro: 3, rubio: 4 }
  cabeza: { nada: Nada, casco: Casco, boina: Boina, gorra: Gorra, gorra_blanca: Gorra, gorra_estrella_roja: Gorra }
  torso: { musculosa: Musculosa, polera_negra: Polera, vestido_clerical: Clerical }
  hombros: { sargento: Sargento }
  mano: { fusil: FAL, fusil_recluta: FAL }
---
Tabla de exportación al esquema de personaje de **Cadena de Mando** (`GET /plantel`, ver [API.md §2.1](../../API.md)). Traduce los tags de `syv-pj` al vocabulario de Godot. La respuesta lleva `version` y `contrato` arriba y los personajes en `personajes`. Las claves `ejercitos`, `sexo`, `rostro`, `piel_tono`, `pelo_color`, `cabeza`, `torso`, `hombros` y `mano` siguen los campos del esquema.

- **`ejercitos`**: numeración de identidades. Rojo ocupa 1–16 y Confederación 17–32, en el orden de los puestos de su [escuadra](../escuadras/_moc-escuadras.md).
- **`sexo`**: el plantel solo sortea los géneros de esta tabla, con los pesos de [genero_pesos](genero_pesos.md).
- **`piel_tono`** y **`pelo_color`**: escala `0..5` de Godot, de claro a oscuro. `pelo_color` usa la paleta negro 0, castaño oscuro 1, castaño 2, castaño claro 3, rubio 4 y canoso 5.
- **`cabeza`** y **`torso`**: salen de los tags `equipo.vestidura.*` de la hoja, que en el plantel son la `vestidura` de la escuadra (la del puesto reemplaza a la base, eje por eje). Sin prenda de cabeza en la tabla, la cabeza es `nada`.
- **Puesto**: cada hoja del plantel porta el tag `cadena_de_mando.{numero}`; de él salen `ejercito`, `puesto` y `nombre`. Al canonizarla, el tag ubica al canonizado en el plantel canonizado.
- **`hombros`** sale del rango y **`mano`** del arma.

Un tag sin entrada en la tabla no se exporta. El cliente completa ese campo con su propia semilla.
