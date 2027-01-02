# SPINE — contrato canónico de syv-pj (interno, no es entregable de cara al usuario)

> Documento de coordinación entre redactores. Fija las decisiones que TODOS los
> archivos deben respetar al pie de la letra para que la primera versión sea
> coherente. Si un redactor cree que una decisión es errónea, la respeta igual y
> lo anota en su frontmatter `notas:`; el líder decide en la próxima iteración.

## Qué es syv-pj (norte)

`syv-pj` es el **módulo de la entidad mínima de Subordinación y Valor (SyV): el
personaje**. Documentación + reglas + especificación de diseño en **Markdown**. Es:

- **Independiente de otros sistemas de reglas** — no referencia por ejemplo a `syv-character-kit` ni a otros, no depende de él.
- **Fiel a SyV** — usa los términos, la nomenclatura y captura el espíritu del
  universo (Anatema Mecánico, voz/gesto/banderín, milicias vs. ejército regular,
  voseo sobrio). NO es un creador "universal de cualquier universo".
- **Agnóstico al USO, no al universo** — un mismo personaje homogeneizado sirve
  para: (a) historias de **Diégesis** (vinculado por tags y enlaces al resto
  del mundo), (b) **juego de estrategia** (estadísticas numéricas para combate), (c)
  **juego de rol**, (d) **generador de personajes visuales**. syv-pj clasifica,
  almacena y entrega; el consumidor decide.
- 100% Español, como última decisión de diseño y en curso.

## Idioma y estilo

- **Castellano voseo sobrio.** (NO inglés — esto corrige el
  `ORCHESTRATOR.md` sembrado, que pedía inglés/universo-agnóstico; el líder asume
  esta divergencia siguiendo la orden viva del usuario.)
- **Markdown estándar compatible con GitHub**: enlaces `[texto](ruta/relativa.md)`
  con rutas relativas que resuelven de verdad, alertas `> [!NOTE]`/`[!TIP]`/
  `[!IMPORTANT]`/`[!WARNING]`/`[!CAUTION]` y énfasis con `**negrita**`. Sin
  wikilinks `[[...]]`, sin callouts de otro tipo y sin resaltado `==así==`. Sin
  emojis salvo pedido.
- Sin versionado ni changelog dentro de los docs (lanzamiento continuo). El historial
  vive en git.

## Convenciones de identificadores (idénticas al espíritu SyV)

- **Slug de personaje** (`identidad.slug`): patente opaca `^[A-Z0-9]{8}$` (ej.
  `K9F2H3M4`). No es el nombre. Estable, inmutable, referenciable.
- **Slug de tag / entidad de catálogo**: legible, `lowercase_con_underscore`, sin
  acentos (`pistola`, `lider_de_escuadra`, `ejercito_rojo`).
- **Tags**: notación punto. Por defecto `<categoria>.<slug>` (2 segmentos); `<slug>` suelto es válido; el 3er segmento `<categoria>.<parent>.<slug>` es rareza (huérfanos subjetivos), salvo en `habilidad` y `entrenamiento`, donde es el nivel (`habilidad.em.2`). Los vínculos relacionales (`lealtad.*`/`aliado.*`/`nemesis.*`) son planos: `<categoria>.<slug>`. **NO es multiconjunto**: ante repetidos, el motor se queda con el último valor.
- **Campos YAML**: `snake_case_castellano`.
- **Azar portable**: probabilidades en **porcentaje**; modificadores sobre
  atributos/estadísticas como **delta entero** (`(+1) ALMA`); modificadores sobre
  magnitudes continuas en **porcentaje** (`-100% MOVIMIENTO`).

## La hoja de personaje — estructura canónica (NO cambiar nombres de bloques)

Siete bloques estructurales + la lista plana de tags:

```yaml
personaje:
  identidad:  { slug, nombre, sobrenombre, rol, especialidad, genero, edad }
  atributos:  { cuerpo, mente, alma }  # únicas magnitudes numéricas PERSISTIDAS
  tags:       [...]                   # lista plana, notación punto, NO multiconjunto (último valor gana)
                                      # incluye los vínculos: lealtad.* / aliado.* / nemesis.*
  historia:   str                     # prosa biográfica, congelada al canonizar
  historial:  [...]                   # hitos temporales (registro de eventos, de solo añadir)
  apariencia: { rostro, figura, presencia }   # tres párrafos descriptivos (cierre de la hoja)
  metadatos:  { creado_en, canonizado_en, ultima_actualizacion }
  extras:     object | null           # válvula de escape para clientes
```

> [!WARNING]
> **`rol` cambió de significado — no confundir**
>
> El **nuevo** `identidad.rol` es la **jerarquía legible** (ej. "Cabo Primero"), lectura humana del tag `rango/*`. El **viejo** campo `rol` (que nombraba la *especialidad*) fue renombrado a `identidad.especialidad`. Ahora conviven ambos: `rol` = jerarquía, `especialidad` = función táctica (ej. "Apuntador"). Cualquier `rol` residual en este documento o en `ORCHESTRATOR.md` que refiera a la especialidad es legado.

**Regla rectora**: todo lo que es discreto y no es identidad, atributo, prosa o
auditoría → **es tag**. Sin excepciones: los vínculos personales también.

- Atributos base `cuerpo, mente, alma` en escala `2..7` (determinísticos por rango
  en creación; mutables solo vía hito). Todo otro número (fatiga_max, moral_max,
  fza_aportada, etc.) es **derivado en caliente, no persistido** (evita desincronización).
- Los vínculos —lealtades, aliados, némesis— son **tags relacionales planos**
  (`lealtad.*`/`aliado.*`/`nemesis.*`); el slug referencia una entidad o un
  personaje. La prosa de un vínculo vive en su hito, no en el tag. Ver
  [docs/lealtad.md](docs/lealtad.md) y [docs/nemesis-y-aliados.md](docs/nemesis-y-aliados.md).
- `historial[]` es **de solo añadir**; `tipo` de hito es catálogo **sugerido, abierto**.
- Canonicidad: `es_canon` se deriva de `canonizado_en != null` (no se persiste).

## Tags — sistema

- Catálogo extensible por **curaduría, no validación**. Un tag desconocido NO
  rompe la hoja. Tres ejes de extensión sin migración: nuevos slugs, nuevas
  sub-categorías, nuevas categorías enteras.
- Cuatro campos siempre obligatorios en una entrada de catálogo: `slug`, `nombre`,
  `categoria`, `descripcion`. El resto es condicional/opcional.
- `habilidad.<sigla>.<n>` es el nivel real en un campo y `entrenamiento.<sigla>.<n>`
  el curso hecho en ese campo. La sigla va en minúscula en el tag y `n` es 1, 2 o 3; en
  prosa se abrevia `EM II`. Un solo tag por campo en cada categoría; en `entrenamiento`,
  el más alto.
- `titulo.<slug>` es un título: se tiene o no se tiene. `profesion.<slug>` es la
  profesión.
- `requires` (`require_all`/`require_any`, con prefijo `no:` para NOT, y un bloque
  opcional `atributos` de mínimos) es **condición dura** en `rango`, `profesion` y
  `titulo`: el tag se porta solo si se cumple, lo otorgue el azar, la historia o una
  mano. En el resto es documentación ejecutable.
- Una entrada `habilidad.<sigla>.<n>` o `entrenamiento.<sigla>.<n>` de un `requires` se
  cumple con nivel **mayor o igual** a `n`; las demás, con el tag exacto.
- **Etiquetas huérfanas / subjetivas**: se admite un tag comunicativo sin entrada de
  catálogo todavía (`aspecto.personal.pianista`); su referencia se completa luego
  en la historia del personaje.
- Categorías de referencia (abiertas, ilustrativas — el universo de tags es abierto e
  infinito): `faccion, subfaccion, rango, mando, estado, salud, moral, mental,
  rasgo, aspecto, habilidad, entrenamiento, titulo, profesion, efecto, equipo(.arma/.utilitario/
  .vestidura), especialidad(.oficio/.jerarquia/.narrativo/.combate)`, y las relacionales
  `lealtad, aliado, nemesis`.

## Contratos: aspecto, habilidad, efecto (eje del usuario)

Concepto unificador: un **contrato** es una palabra o frase corta (el "nombre") que,
al aplicarse, **entrega un paquete declarado**: modificadores numéricos,
penalizaciones y/o habilitaciones. El nombre es la cara legible; el efecto, la letra
chica. Ver [docs/contratos.md](docs/contratos.md).

- **aspecto** — identidad mecánicamente activa (carácter, condición, marca con peso
  mecánico). Declara `efecto` (pasivo, lista de deltas sobre el vocabulario canónico)
  o `trigger` + `trigger-action` (reactivo). Polaridad mixta. `requires` solo si
  asume una condición previa.
- **habilidad** — el nivel real en un campo. Los campos son doce y los niveles van de 1 a 3
  (I ayuda, II ejerce, III dirige). Habilita la tirada contra el `atributo_dominante`
  (`cuerpo|mente|alma`) del campo; nunca aplica modificador directo.
- **entrenamiento** — el curso hecho en un campo, que asegura un nivel. La habilidad puede
  quedar por encima o por debajo.
- **titulo** y **profesion** — contratos de requisitos: el título lo da una institución y
  puede traer niveles (`otorga`); la profesión declara lo que exige el oficio (`requires`).
- **efecto** — bloque estructurado referenciable (`efecto.*`); inline (pasivo) o
  externo (disparado por un disparador).

> [!WARNING]
> **Colisión de `rasgo` — leer**
>
> En el refactor vigente `rasgo` = **rasgo físico observable** (cicatriz, tatuaje),
> NO la identidad mecánica. La identidad mecánicamente activa es `aspecto`. (Una
> versión previa de este SPINE usaba `rasgo` al revés.)

Modelar aspecto/habilidad/efecto como variantes del mismo patrón-contrato:
`nombre legible → paquete declarado`.

## Rango, profesión y puesto

El **rango** pide lo de mandar, la **profesión** pide lo del oficio y la **especialidad**
es el puesto —lo que el personaje hace hoy—, que cita una profesión y no pide nada propio.

- Un requisito es siempre una de tres cosas: un campo con nivel, un título o un atributo
  mínimo (`cuerpo`, `mente`, `alma`; solo en casos contados). La condición religiosa no se
  mide con niveles: es un título.
- Una `especialidad` se porta solo si se porta la `profesion` que declara.
- Quién conduce qué: Cabo, Cabo Primero o Sargento, una escuadra (`MD I`); Teniente o Líder
  Revolucionario, un pelotón (`MD II`).
- Ejemplo: el Capellán pide `titulo.sacerdote` y `habilidad.em.2`. Cumplido el sacerdocio
  y el nivel de soldado, puede serlo.
- Catálogos: [campos](resources/catalogos/habilidad/_moc-habilidades.md),
  [títulos](resources/catalogos/titulo/_moc-titulos.md) y
  [profesiones](resources/profesiones/_moc-profesiones.md).

## Vocabulario canónico de atributos y estadísticas (efectos apuntan solo acá)

- Atributos base: `CUERPO`, `MENTE`, `ALMA` (claves `cuerpo`/`mente`/`alma`; en prosa
  Físico ≡ Cuerpo, Espíritu ≡ Alma). El viejo trío `FISICO/TACTICO/MENTAL` queda retirado:
  `cuerpo` ← `fis`, `mente` ← `tac`, `alma` es nuevo (Aura, liderazgo, voluntad); el viejo
  `mental` se descarta.
- Estadísticas calculadas (en caliente): `INICIATIVA`, `MORAL`, `FATIGA`, `MOVIMIENTO`,
  `ESTRESS`, `SANAR`, `PERCEPCION`. Los `efecto` de tags solo pueden modificar estas variables.
- Fórmulas: `FATIGA_max = cuerpo + alma`; `MORAL = alma`; `INICIATIVA = max(cuerpo, mente, alma)`.
  `alma` es el atributo de chequeos de miedo/voluntad.
- Un modificador de `efecto` admite `condicion: <keyword>` opcional (palabra clave persistente):
  sin ella es permanente; con ella solo cuenta cuando el motor evalúa esa palabra clave.
  Keywords iniciales: `calcular_encuentros`, `tiradas_activas`, `chequeo_miedo`.

## Diégesis (eje del usuario)

El personaje se conecta al resto del mundo SyV por **tags y enlaces**:
lealtades, facción, ubicaciones, otros personajes. La relación es lineal e
intencional — cada tag de la hoja apunta directamente a una entidad del universo.
El **lore del universo no vive en syv-pj**: vive en `syv-docs` (SSOT).
`docs/diegesis.md` es el puntero a `syv-docs` (hoy un stub; crecerá con la
convención de linkeo personaje↔universo).

## Abierto/Cerrado

El esquema extiende verticalmente sin romperse: nuevas categorías de tag, nuevos
tipos de hito, nuevos campos derivados, nuevos atributos — sin migración, sin
rupturas de compatibilidad, sin compatibilidad hacia atrás. Minimalismo: no se anticipa nada que no
haga falta todavía ("dejar la cancha preparada", no llenarla).

## Generación procedural (universalizada desde el flujo de creación SyV)

Fases: (1) identidad sorteada (nombre/género/edad de depósitos; fenotipo por facción), (2) atributos
**determinísticos por rango** desde tablas de configuración (cero azar en estadísticas),
(3) tags sorteados ponderados desde catálogo, (4) prosa por LLM (se congela al
canonizar), (5) relaciones sembradas. `(semilla, faccion, rango)` reproduce el mismo
efímero; el canonizado pierde reproducibilidad tras el primer hito.

**Formación** le da al personaje lo que exigen su rango y la profesión de su especialidad:
títulos, entrenamientos, habilidades y profesión. La habilidad real se aparta de lo que
asegura el curso según `resources/reglas/habilidad_variacion.md`, sin quedar por debajo de
lo exigido. Detalle en [docs/generacion-procedural.md](docs/generacion-procedural.md#fase-4--formación).

## Escuadras tipo (matriz de Cadena de Mando)

`syv-pj` es la **matriz generadora** de los personajes de Cadena de Mando. Se enfrentan
dos escuadras tipo de 16 puestos: la de la Confederación Argentina
(`faccion.fuerzas_armadas`) y la del Ejército Rojo (`faccion.ejercito_rojo`). Viven en
`resources/escuadras/<faccion>.md`.

- La escuadra fija la **subfacción** `ejercito_regular` (Ejército Regular, la tropa de línea,
  compartida por los dos ejércitos, probabilidad 0: nunca se sortea). Cada puesto fija **rango** y **especialidad**; el resto de la hoja se
  sortea como siempre (campo provisto como entrada). Ver
  [docs/generacion-procedural.md](docs/generacion-procedural.md#generación-por-puesto-de-escuadra).
- **Escalafón ≠ orden de mando.** El rango es el escalafón; el `orden` del puesto es la
  sucesión en el mando. El oficial criptógrafo tiene escalafón de sargento, va séptimo
  (detrás del capellán) y tiene prohibido tomar decisiones importantes.
- El orden de mando y la numeración de puestos son de la escuadra y del consumidor,
  **no de la hoja**: el esquema de la hoja no cambia. El puesto viaja como tag
  `cadena_de_mando.{numero}` (1–32): la hoja del plantel lo porta y, canonizada, ocupa ese
  puesto en `GET /plantel?canonizado=1`. Un puesto, un titular: si se repite, gana el
  `canonizado_en` más reciente.
- **Uniforme, fuente única**: las reglas de uniforme de Cadena de Mando (pasos, perfiles por
  ejército y puesto, compatibilidad de prendas) viven en `resources/uniforme/` (YAML). La API
  las porta a Python y el juego genera su GDScript desde acá: no divergen. En las hojas de
  los dos ejércitos el uniforme es tag `uniforme.{paso}.{slug}` y reemplaza a
  `equipo.vestidura.*`; el perfil de puesto sale del rango o la especialidad (`perfil`).
- **Barba, bigote y pelo por ejército**: en la Confederación la barba está mal vista y nadie la
  lleva, salvo el capellán, que la lleva más que la media; sus mujeres nunca llevan barba ni bigote, y
  sus pelirrojos superan la media (`fenotipo_pelo_por_faccion`, siempre en piel clara o muy clara). En
  el Ejército Rojo el líder lleva siempre barba y bigote al máximo y el pelo largo, y las mujeres
  llevan barba o bigote con un 1 % de chance (`vello_chica`, azar propio que no corre el resto).
- **Escuadra y ejército**: la escuadra es entidad persistida (1 a 16 puestos, restricciones
  por escuadra y por puesto, una persona en una sola escuadra, se canoniza y se congela). El
  ejército es catálogo fijo (Rojo, Confederación) y su plantel sale de su escuadra
  canonizada más reciente.
- El **fenotipo** (tags
  `ascendencia`, `piel`, `pelo`) sale del catálogo: la facción pondera la ascendencia y la
  ascendencia pondera la piel y la piel pondera el pelo (`reglas/fenotipo_por_faccion`,
  `reglas/fenotipo_ascendencias`, `reglas/fenotipo_pelo`). El pelo es lavado: tonos
  naturales sin tinturas, promedio argentino con rubios y pelirrojos algo exagerados, y
  barba y bigote del mismo color. Es solo apariencia, sin efecto mecánico. Confederación:
  latina y caucásica, más bien blanca, 9% rubios, negros como excepción (3%). Ejército
  Rojo: más variado, tendencia caucásica, con negros. Los índices de malla siguen siendo
  del render de Cadena de Mando.
- **Confederación**: uniforme todo verde militar, escarapela moderna, azul como color
  de equipo, casco por norma. Excepciones: el criptógrafo de blanco (bermuda, gorra
  blanca) y el capellán de vestido negro (a veces alzacuello).
- **Variantes por género**: un puesto puede cambiar de nombre, facción, rango,
  especialidad y uniforme según el género, que se sortea antes. Si el puesto 6 de la
  Confederación sale mujer, es una **Hermana de Batalla** (`faccion.iglesia`,
  `subfaccion.inquisicion`, `rango.hermano`): usa siempre calza blanca, polera negra y
  hábito negro, sin nada en la cabeza.
- **Ejército Rojo**: bandera siempre roja, iconografía variopinta. Camuflaje holgado
  mostaza o caqui, musculosas y chalecos; casco laxo. El líder revolucionario lleva
  poncho rojo y gorra con estrella roja. El radio operador es técnico voluntario.

## Decisiones abiertas (no escribir como cerradas hasta que el líder confirme)

- **`ventaja`**: el viejo tipo "recompensa positiva al azar sin `requires`" ya
  no es categoría propia. Propuesta a confirmar: se pliega en `aspecto`, distinguido
  por `origen`/polaridad, no por tipo. Hasta confirmar, no se escribe `ventaja` como categoría.
- **`arma`/`utilitario`/`vestidura`**: ¿siguen como subcategorías de `equipo`
  (3 segmentos) o se promueven a categorías de primer nivel (`arma.*`)?
- **Efecto → entidad `modificador`**: ¿`efecto` sigue como string-DSL (`(+1) ALMA`)
  o migra a un mapa `{variable: delta}` en una entidad de modificadores? En
  exploración.

## Inventario de archivos de la primera versión (dueños disjuntos)

- `README.md`, `PRD.md`, `MODEL.md`, `API.md`, `AGENTS.md` (raíz)
- `docs/hoja-personaje.md` (núcleo), `docs/sistema-tags.md`,
  `docs/contratos.md`, `docs/atributos.md`,
  `docs/generacion-procedural.md`, `docs/open-close.md`,
  `docs/diegesis.md`, `docs/casos-de-uso.md`

`SPINE.md` y `ORCHESTRATOR.md` NO se publican como entregables; quedan o se borran
al cierre según decida el líder.

## Referencias

- [Catálogo de recursos (mock data / guías)](resources/_moc-resources.md)
