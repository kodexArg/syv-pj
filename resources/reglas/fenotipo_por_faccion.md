---
tags: ["regla", "regla/fenotipo_por_faccion"]
clave: fenotipo_por_faccion
valor:
  fuerzas_armadas: { caucasica: 50, latina: 48, negra: 2 }
  ejercito_rojo: { caucasica: 50, latina: 35, negra: 15 }
---
Pesos de ascendencia por facción, en la fase 2. Cada tabla suma 100. Una facción sin entrada no recibe fenotipo: queda librada al render.

- **Confederación** (`fuerzas_armadas`): orientación latina y caucásica, más bien blanca. Un 20% sale rubio (50% caucásica × 40% de rubios caucásicos). Un personaje negro es un caso excepcional (2%).
- **Ejército Rojo** (`ejercito_rojo`): más variado, con tendencia caucásica y una presencia real de personajes negros.

Los tonos y colores de cada ascendencia viven en [fenotipo_ascendencias](fenotipo_ascendencias.md).
