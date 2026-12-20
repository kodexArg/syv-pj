---
tags: ["regla", "regla/fenotipo_ascendencias"]
clave: fenotipo_ascendencias
valor:
  caucasica:
    nombre: Caucásica
    piel: { muy_clara: 90, clara: 10 }
  latina:
    nombre: Latina
    piel: { clara: 50, oliva: 40, morena: 10 }
  negra:
    nombre: Negra
    piel: { oliva: 30, morena: 70 }
---
Pesos de tono de piel de cada ascendencia, en la fase 2. Cada tabla suma 100. El color de pelo sale de la piel, no de la ascendencia: lo dice [fenotipo_pelo](fenotipo_pelo.md). `nombre` es cómo se muestra el tag `ascendencia.<slug>`: concuerda con el sustantivo «ascendencia» (femenino), así que se lee «ascendencia caucásica» para cualquier personaje.

La ascendencia es **apariencia visible**: no toca atributos, rango, especialidad ni lealtad. Qué ascendencia le toca a cada facción lo dice [fenotipo_por_faccion](fenotipo_por_faccion.md).
