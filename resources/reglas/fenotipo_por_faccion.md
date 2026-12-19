---
tags: ["regla", "regla/fenotipo_por_faccion"]
clave: fenotipo_por_faccion
valor:
  fuerzas_armadas: { caucasica: 50, latina: 47, negra: 3 }
  ejercito_rojo: { caucasica: 50, latina: 10, negra: 40 }
---
Pesos de ascendencia por facción, en la fase 2. Cada tabla suma 100. Una facción sin entrada no recibe fenotipo: queda librada al render.

- **Confederación** (`fuerzas_armadas`): curva de tonos sesgada a lo claro, sin cola invisible: con [fenotipo_ascendencias](fenotipo_ascendencias.md) da muy clara 45 %, clara 28,5 %, oliva 19,7 % y morena 6,8 %. Un personaje de ascendencia negra es raro (3 %), pero la morena no es una rareza. Un 20 % sale rubio (50 % caucásica × 40 % de rubios caucásicos).
- **Ejército Rojo** (`ejercito_rojo`): dos jorobas en la escala: muy clara 45 %, oliva y morena 45 % entre las dos (16 % y 29 %), y clara 10 %.

Los tonos y colores de cada ascendencia viven en [fenotipo_ascendencias](fenotipo_ascendencias.md).
