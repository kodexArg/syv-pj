---
tags: ["regla", "regla/fenotipo_ascendencias"]
clave: fenotipo_ascendencias
valor:
  caucasica:
    nombre: Caucásica
    piel: { muy_clara: 90, clara: 10 }
    pelo: { rubio: 40, castano_claro: 20, castano: 25, negro: 10, pelirrojo: 5 }
  latina:
    nombre: Latina
    piel: { clara: 50, oliva: 40, morena: 10 }
    pelo: { castano: 35, negro: 65 }
  negra:
    nombre: Negra
    piel: { oliva: 30, morena: 70 }
    pelo: { negro: 100 }
---
Pesos de tono de piel y color de pelo de cada ascendencia, en la fase 2. Cada tabla suma 100. `nombre` es cómo se muestra el tag `ascendencia.<slug>`: concuerda con el sustantivo «ascendencia» (femenino), así que se lee «ascendencia caucásica» para cualquier personaje.

La ascendencia es **apariencia visible**: no toca atributos, rango, especialidad ni lealtad. Qué ascendencia le toca a cada facción lo dice [fenotipo_por_faccion](fenotipo_por_faccion.md).
