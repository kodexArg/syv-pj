---
tags: ["regla", "regla/fenotipo_ascendencias"]
clave: fenotipo_ascendencias
valor:
  caucasica:
    nombre: Caucásica
    piel: { muy_clara: 30, clara: 50, oliva: 20 }
    pelo: { rubio: 40, castano_claro: 20, castano: 25, negro: 10, pelirrojo: 5 }
  latina:
    nombre: Latina
    piel: { clara: 15, oliva: 25, triguena: 40, morena: 20 }
    pelo: { castano: 35, negro: 65 }
  negra:
    nombre: Negra
    piel: { morena: 20, oscura: 50, muy_oscura: 30 }
    pelo: { negro: 100 }
---
Pesos de tono de piel y color de pelo de cada ascendencia, en la fase 2. Cada tabla suma 100. `nombre` es cómo se muestra el tag `ascendencia.<slug>`: concuerda con el sustantivo «ascendencia» (femenino), así que se lee «ascendencia caucásica» para cualquier personaje.

La ascendencia es **apariencia visible**: no toca atributos, rango, especialidad ni lealtad. Qué ascendencia le toca a cada facción lo dice [fenotipo_por_faccion](fenotipo_por_faccion.md).
