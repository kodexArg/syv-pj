# Changelog

## [Unreleased]

- group: companias-tipo
  priority: high
  changes:
    - feat(resources/companias): compañía tipo de Alto Mando para los dos ejércitos, 120 personas en la Confederación y 250 en el Ejército Rojo
    - feat(resources/companias): Intendencia, Sanitarios, Arsenales y Logística para los dos ejércitos, y Rancho aparte en el Ejército Rojo; el Cuartel General queda completo
    - test(_tools): `test_companias` comprueba tamaños, totales, mandos y slugs
    - docs(SPINE, PRD, casos-de-uso): composición de las fuerzas, Cuartel General y organización política del Ejército Rojo

- group: profesiones-por-campo
  priority: high
  changes:
    - fix(resources/rangos): en Fuerzas Armadas el Sargento conduce una escuadra y el Teniente, un pelotón (antes, pelotón y compañía)
    - feat(resources/catalogos): la habilidad es un nivel en uno de doce campos (`habilidad/<sigla>/<n>`), el entrenamiento se anota por campo y nivel sin catálogo propio y hay cuatro títulos; las habilidades y los entrenamientos sueltos se borran
    - feat(resources/profesiones): 53 profesiones con sus requisitos; cada especialidad cita la suya y es el puesto, sin requisitos propios
    - feat(resources/rangos): los rangos piden campos, títulos y atributos mínimos; `requires` pasa a ser condición dura en rango, profesión y título
    - feat(resources/reglas): `habilidad_variacion` (igual 60, sube 25, baja 15) reemplaza a las reglas de habilidad por especialidad y de entrenamiento base por rango
    - feat(_tools/creador): Formación da lo que exigen el rango y la profesión, y sin cumplirlos no emite profesión ni especialidad
    - docs(SPINE, MODEL, API, docs): el modelo de rango, profesión y puesto; `409` con lo que falta al registrar un hito o canonizar; catálogos `/meta/profesion` y `/meta/titulo`

- group: ejemplos-2168
  priority: low
  changes:
    - docs(historial, nemesis-y-aliados): los ejemplos de la Zanja de Alsina pasan de 2024 a 2168

- group: frontera-en-silencio
  priority: medium
  changes:
    - docs(PRD, README): en 2178 la Zanja de Alsina es una frontera en silencio, salvo Bahía Blanca; la gran batalla fue en 2168

- group: zanja-de-alsina
  priority: medium
  changes:
    - docs(PRD): la Zanja de Alsina es la frontera desde 2169 y la guerra sigue; Bahía Blanca es la cuna del Ejército Rojo
    - docs(resources/facciones): el Ejército Rojo no tiene capital; Bahía Blanca fue su cuna, como Ejército del Sur

- group: piezas-vestuario
  priority: medium
  changes:
    - feat(resources/uniforme): piezas nuevas del juego — barba «Larga», bigote «Tupido», peinados «Muy largo» y «Media melena despeinada»; las dos primeras pesan 0 en el paso general y los peinados entran en `pelo_pesos` con peso mínimo (Muy largo 1 para los dos sexos, Media melena despeinada 1 para Chica) para pasar `autorizados.gd`
    - feat(resources/uniforme): el líder revolucionario lleva barba Larga, bigote Tupido y peinado Muy largo (regla `pesos`, no `solo`)
- group: vello-pelirrojos
  priority: medium
  changes:
    - feat(resources/uniforme): Confederación sin barba (salvo el capellán, con más barba que la media) y mujeres sin barba ni bigote; líder revolucionario con barba `Completa`, bigote `Sí` y peinado `Coleta` siempre (lo más largo del juego hasta que haya piezas nuevas); `vello_chica` del Ejército Rojo: barba y bigote al 1 % para las mujeres, con azar propio
    - feat(resources/reglas): `fenotipo_pelo_por_faccion` — la Confederación triplica los pelirrojos en piel muy clara y clara, con el pelo lavado
    - test(_tools): `vello_chica` y las tablas por facción nombran opciones existentes y siguen lavadas
- group: piel-heredada
  priority: medium
  changes:
    - fix(resources/reglas): `piel_tono` traduce las hojas viejas: `triguena` a oliva (2) y `oscura` a morena (3); antes salían sin tono y el juego sorteaba la piel
- group: pelo-lavado
  priority: medium
  changes:
    - feat(resources/reglas): `fenotipo_pelo` da el color de pelo según la piel: pelo lavado (seis tonos naturales, sin tinturas ni canas), promedio argentino con rubios (~9 %) y pelirrojos (~2 %) algo exagerados, rubio y pelirrojo solo en pieles claras; cifras y fuentes en la regla
    - feat(resources/reglas): `fenotipo_ascendencias` ya no lleva `pelo`; la ascendencia pondera solo la piel y las curvas de piel por ejército no cambian
    - feat(API.md): `tag=ascendencia|piel|pelo/<slug>` en `/generar` fija el fenotipo y lo imposible responde 409
- group: piel-ropa-habito
  priority: medium
  changes:
    - feat(resources/uniforme): `pieles` queda en 4 tonos (muy_clara, clara, oliva, morena); se van triguena `#9a6342` y oscura `#43281a`; `muy_oscura` apunta a morena (3)
    - feat(resources/reglas): curvas de piel por ejército vía ascendencias: Rojo con dos jorobas (45 % muy clara, 45 % oliva+morena, 10 % clara) y Confederación sesgada a lo claro con morena al 6,8 %
    - feat(resources/uniforme): el hábito de monja y sacerdote (Capellán de la Confederación) es siempre torso Clerical negro, pantalón largo negro, borceguí negro, sin chaleco ni accesorios; el resto de la ropa de la Confederación queda como la definió Cadena de Mando
- group: tags-especialidad
  priority: low
  changes:
    - fix(resources/especialidades): el tag de cada especialidad usa el mismo criterio que su slug (guion bajo): 7 especialidades (interprete_tecnico, contrabandista_maestro, explorador_arqueologico, guardiana_sagrada, chaman_pantano, exorcista_medico, sacerdotisa_orixa) y las 27 `sin_especialidad` (`especialidad/sin_especialidad`)
- group: meta-nombres
  priority: medium
  changes:
    - feat(API.md): `nombre` en cada entrada de `/meta/uniforme/paletas`; `/meta/ascendencia` (§4.6) y `/meta/especialidad` (§4.7) documentados
- group: nombres-fenotipo
  priority: low
  changes:
    - feat(resources/reglas): cada ascendencia de `fenotipo_ascendencias` lleva su `nombre` (Caucásica, Latina, Negra), en femenino porque concuerda con «ascendencia»
    - feat(resources/uniforme): `pelo_colores` y `pieles` llevan `nombre` como ya lo tenían las `telas` (Castaño oscuro, Trigueña…); creador regenerado
- group: pieles-ssot
  priority: medium
  changes:
    - docs(resources/uniforme): `pieles` es la fuente de los tonos de piel; el juego genera `PIELES` desde acá, como `telas` y `pelo_colores`
- group: nombres-fusilero-patriota
  priority: low
  changes:
    - refactor(resources/escuadras): el puesto 8 de `fuerzas_armadas` pasa de «Soldado Confederado» a «Fusilero» y el rango del puesto 12 de `ejercito_rojo` pasa a «Patriota»
    - refactor(resources/rangos): el rango de entrada del Ejército Rojo es `patriota` («Patriota»), en slug, nombre y tag `rango/patriota`; creador regenerado
- group: pieles-paletas
  priority: medium
  changes:
    - feat(resources/uniforme): `pieles` en `pasos.md`, los 6 tonos de Godot (`PIELES` de `constantes-figura.gd`) en su orden, con slug del tag `piel.*` y color hex
    - feat(API.md): `GET /meta/uniforme/paletas` devuelve `{telas, pelo_colores, pieles}` como `[{indice, slug, color}]`; las paletas entran en `R` de la huella
    - docs(_tools): el importador desde Godot queda como histórico; el YAML se edita directo
- group: huella
  priority: medium
  changes:
    - feat(API.md): `huella` (sha256 canónico) en cada entrada de `/plantel` y del plantel completo, que cambia con los datos servidos o con las reglas de uniforme y de Cadena de Mando
- group: pelirrojo
  priority: medium
  changes:
    - feat(resources/uniforme): `pelo_colores` suma pelirrojo (índice 6, `#8e3b1f`); `telas` y `pelo_colores` llevan su `color` hex, para que el juego genere sus paletas desde el SSOT
    - refactor(reglas/cadena_de_mando): sin tabla `pelo_color` a mano; el tag `pelo.*` se traduce con `pelo_colores`
- group: facetas-aspecto
  priority: high
  changes:
    - feat(API.md): `GET /personajes` con `facetas`, alias de filtro (`piel`, `pelo`, `cabeza`, `torso`, `pantalon`, `puesto`, `escuadra`, `q`) y `cursor`
    - feat(API.md): `GET /aspecto` sortea el uniforme con piezas fijas (vestir con un clic), con 409 si lo fijado es incompatible
    - feat(MODEL.md): campo derivado `aspecto`, lo que dibuja Cadena de Mando en valores de Godot
- group: uniforme-escuadras
  priority: critical
  changes:
    - feat(resources/uniforme): SSOT de las reglas de uniforme de Cadena de Mando en YAML (`pasos`, `rojo`, `confederacion`), importadas de Godot con `_tools/uniforme_desde_godot.py`; telas y colores de pelo con nombre; `perfil` de puesto por rango o especialidad
    - feat(MODEL.md): entidad `escuadra` (1–16 puestos, `filtro` de restricciones, una persona en una sola escuadra, canonizable), catálogo `ejercito`, campo `retrato`, categoría de tag `uniforme`
    - feat(API.md): `GET /personajes` paginado y filtrable, `POST /canonizar` en lote, `PUT`/`GET /personaje/{slug}/retrato`, `/ejercitos`, `/escuadras` y `/escuadra/{slug}` (asignación con 409 y canonización), `uniforme` completo en `barraca_syv_pj` y plantel canonizado desde la escuadra canonizada
    - refactor(resources/escuadras): sin `vestidura`; el uniforme sale de `resources/uniforme/`
    - test(_tools): `test_uniforme.py` chequea que perfiles y reglas nombren pasos y opciones existentes
- group: plantel-canonizado
  priority: high
  changes:
    - feat(API.md): `GET /plantel?canonizado=1` devuelve el plantel canonizado de Cadena de Mando (un titular por `numero`, `identidad.slug` lleno) y `formato=hoja` devuelve las hojas `personaje` completas
    - feat(MODEL.md): tag `cadena_de_mando.{numero}` ubica al canonizado en el plantel; invariante de titular único (gana `canonizado_en` más reciente); `apariencia` expuesta en la ficha
    - feat(reglas/cadena_de_mando): `cabeza` y `torso` salen de los tags `equipo.vestidura.*` de la hoja
- group: mocs-discoverable
  priority: high
  commit: 221a405
  changes:
    - docs(resources): MOCs de descubribilidad — índice maestro `_moc-resources` + 12 MOCs por categoría (aspectos, entrenamientos, equipos, facciones, habilidades, rasgos, roles, subfacciones, nombres, rangos, atributos, personajes)
    - docs(resources): 381 recursos catalogados, cada uno enlazado vía wikilinks desde su MOC; path-qualified donde el basename es ambiguo (p.ej. 126 links en roles con path)
    - docs(SPINE.md): enlazado desde SPINE.md; ningún recurso queda huérfano
- group: resources-adoption
  priority: critical
  commit: 7294bee
  changes:
    - feat(resources): adoptado `resources/` (catálogos, rangos, personajes) como **SSOT de datos del universo**, externalizado desde syv-pj-api
    - feat(resources/catalogos): aspectos, entrenamientos, equipo, habilidades, rasgos — estructura markdown con frontmatter per-entity en subfolders
    - feat(resources/rangos): 20 tablas de atributos base, rúbrica de alma (líderes/clero alto, rasos bajo)
    - feat(resources/personajes): 34 fichas de ejemplo — ejército rojo (29), iniciados inquisidores (2), capellán de batalla (1), 2 prueba (severo, yara)
    - feat(resources): depósitos de nombres (nombres_mujeres.yaml, nombres_varones.yaml con apodos_patrones)
    - feat(resources): nuevo `resources/reglas/` — per-key markdown (clave, valor) migrado desde YAML monolítico
    - docs: repo hecho PÚBLICO en GitHub; datos universales ya accesibles vía submodule desde syv-pj-api
- group: attributes-refactor-cuerpo-mente-alma
  priority: critical
  commit: 8e33613
  changes:
    - feat(docs/atributos.md): Físico/Mental/Táctico → Cuerpo/Mente/Alma; nombres deterministas en yaml/json (cuerpo, mente, alma); mapeo (fisico→cuerpo, tactico→mente, mental→descartado)
    - feat(docs/atributos.md): Nueva derivada fatiga_max = cuerpo + alma; moral_max = alma; iniciativa = max(cuerpo, mente, alma)
    - feat(docs/contratos.md): Nuevo campo condicion en entradas de efecto; keywords: calcular_encuentros, tiradas_activas, chequeo_miedo
    - feat(docs/contratos.md): Táctico deja de ser atributo, pasa a ser aspecto; 4 aspectos definidos (tactico, religioso, tecnico, primeros_auxilios)
    - refactor(docs): Nombres populares en prosa: Cuerpo/Mente/Alma (o Espíritu); se elimina abreviatura de 3 chars (fis/tac/men)
    - docs(SPINE.md): Atualizado con nueva nomenclatura y derivadas
    - docs(MODEL.md): Atualizado con nueva nomenclatura y derivadas
- group: initial-release
  priority: high
  commit: 903d4a1
  changes:
    - feat(root): PRD.md — especificación de producto; alcance, usuarios, valor, restricciones
    - feat(root): MODEL.md — modelo conceptual; relaciones entidad/atributo, cardinales, notación
    - feat(root): API.md — contratos de interfaz; tipos de datos, esquemas, patrones de extensión
    - feat(root): AGENTS.md — contexto de agentes y herramientas; roles, responsabilidades, herramientas
    - feat(root): README.md — punto de entrada; instrucciones de cómo usar syv-pj
    - feat(docs): hoja-personaje.md — núcleo del módulo; anatomía, campos, invariantes, ejemplos
    - feat(docs): sistema-tags.md — ontología de tags; jerarquía, reglas, casos de uso
    - feat(docs): contratos.md — contratos nombre→paquete; mecánica, registro, propiedades dinámicas
    - feat(docs): atributos-y-habilidades.md — estadísticas y atributos; rango, fórmulas, efectos
    - feat(docs): generacion-procedural.md — algoritmo de generación; distribución, siembra, ejemplos
    - feat(docs): open-close.md — principios SOLID para extensión sin modificación; patrones
    - feat(docs): grupos.md — escuadra→grupo universalizado; jerarquía, composición, alcance
    - feat(docs): diegesis-y-obsidian.md — convención de linkeo al vault; integración, queries
    - feat(docs): casos-de-uso.md — narrativas de punta a punta; personaje, diégesis, estrategia, rol, visual
