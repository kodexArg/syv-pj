---
title: MODEL — syv-pj
tags:
  - syv/pj/model
aliases:
  - MODEL
  - Contrato de persistencia
---

# MODEL — syv-pj

> [!NOTE]
> **Contrato de Persistencia**
>
> Define las entidades, tipos de campo, reglas de mutabilidad y derivados que cualquier capa de persistencia (relacional, documental, KV) debe poder representar para servir [API.md](API.md) sin pérdida.
>
> Si una operación HTTP devuelve un campo, este documento lo tipifica. Si una operación lo muta, este documento fija la regla. **Sincronía absoluta con [API.md](API.md).**
>
> No prescribe tecnología. Castellano rioplatense, `snake_case_castellano`, tags en notación barra.

---

## Entidades

Cuatro entidades persistidas: `personaje`, `tag_catalogo`, `faccion` y `escuadra`. Un catálogo fijo: `ejercito`. Una colección embebida: `hito`. Habilidades, entrenamientos, títulos, profesiones, aspectos, rasgos, equipo y los **vínculos** (lealtades, aliados, némesis) son **tags** y viven como entradas de `tag_catalogo` o como referencias relacionales en `personaje.tags[]`.

---

## 1. `personaje`

Resource principal. Servido por `GET /personaje/{slug}`, mutado por `POST /personaje/{slug}/evento`, creado por `POST /canonizar`.

| Campo | Tipo | Mutable | Notas |
|---|---|---|---|
| `identidad.slug` | `str` `^[A-Z0-9]{8}$` \| `null` | fijado una vez | PK. `null` en efímeros. Asignada por el servidor al canonizar. |
| `identidad.nombre` | `str` | inmutable | Legible. No único. |
| `identidad.sobrenombre` | `str \| null` | mutable (sin hito) | `null` si no aplica. Ej. `"Flor"`. |
| `identidad.rol` | `str \| null` | mutable vía hito `ascenso` / `cambio_rango` | Jerarquía legible (cómo se lo nombra por su lugar en la cadena de mando). Ej. `"Cabo Primero"`. Lectura humana del tag `rango/*`. `null` si no aplica. **No confundir con el viejo campo `rol` (legado), que nombraba la especialidad.** |
| `identidad.especialidad` | `str \| null` | mutable vía hito `ascenso` / `cambio_especialidad` | Lectura humana del puesto, el tag `especialidad/*` (lo que *hace* hoy: apuntador, fusilero, médico, inquisidor…). Ej. `"Apuntador"`. `null` si no tiene; la vocación de pertenencia la da el `rango`. Narrativo. |
| `identidad.genero` | `str` | inmutable | Catálogo abierto: `masculino \| femenino \| no_binario \| otro`. |
| `identidad.edad` | `int` | mutable (sin hito) | Decisión narrativa. |
| `atributos.cuerpo` | `int` (2..7) | vía hito `triple_cero` / `mejora_atributo` | Escala 2..7. En prosa: Físico. (← viejo `fis`.) |
| `atributos.mente` | `int` (2..7) | vía hito `triple_cero` / `mejora_atributo` | Escala 2..7. Puntería, reflejos, lectura táctica. (← viejo `tac`.) |
| `atributos.alma` | `int` (2..7) | vía hito `triple_cero` / `mejora_atributo` | Escala 2..7. Aura, liderazgo, voluntad, temple. En prosa: Espíritu. (← viejo `men`.) |
| `apariencia.rostro` | `str \| null` | mutable (sin hito) | Párrafo descriptivo: la cara en primer plano (facciones, mirada, piel, pelo, gesto). Prosa agnóstica, ~40–80 palabras. |
| `apariencia.figura` | `str \| null` | mutable (sin hito) | Párrafo descriptivo: cuerpo entero y porte — cómo se para, cómo *lleva* lo que viste (nunca **qué** lleva: eso son tags). Prosa agnóstica, ~40–80 palabras. |
| `apariencia.presencia` | `str \| null` | mutable (sin hito) | Párrafo descriptivo: cómo ocupa el espacio, la luz, la impresión que deja. Prosa agnóstica, ~40–80 palabras. |
| `tags[]` | `list<str>` (no multiconjunto) | vía hito `agregar_tag` / `quitar_tag` | Notación barra `<categoria>[/<subcategoria>]/<slug>`. NO admite repetidos: ante un repetido gana el último valor. Incluye los vínculos relacionales `lealtad/*` / `aliado/*` / `nemesis/*` (ver §1.2). |
| `historia` | `str` | inmutable tras canonizar | 120–200 palabras. Congelada al canonizar. |
| `historial[]` | `list<hito>` (embebida) | de solo añadir vía `POST /evento` | Ver §1.1. |
| `metadatos.creado_en` | `str` ISO-8601 | inmutable | |
| `metadatos.canonizado_en` | `str` ISO-8601 \| `null` | fijado una vez | `null` en efímeros. |
| `metadatos.ultima_actualizacion` | `str` ISO-8601 | actualiza con cada hito | |
| `retrato` | `str \| null` | vía `PUT /personaje/{slug}/retrato` | Ruta del retrato servido por la API (`/personaje/{slug}/retrato`). `null` si no tiene foto. La imagen vive en el almacén de objetos de la API. |
| `extras` | `object \| null` | libre | Válvula de escape. La API no inspecciona. |

> [!NOTE]
> **`apariencia` es un objeto de tres párrafos, no una lista**
>
> `apariencia` = `{ rostro, figura, presencia }` (tres párrafos de prosa agnóstica). Reemplaza la vieja `apariencia: list<str>` de descriptores atómicos (derogada). Persistido; NO entra al índice invertido de tags. Ver [hoja-personaje > §2.5 — Apariencia: tres párrafos descriptivos](docs/hoja-personaje.md#25--apariencia-tres-párrafos-descriptivos) y `docs/apariencia.md`. Se expone en `GET /personaje` y `GET /personaje/{slug}`; vale `null` mientras la prosa no la genere. La migración lista→objeto se hace con script determinista + test (ver invariantes §6).

### Campos derivados — computados al servir, no persistidos

- `es_canon` — `canonizado_en != null`.
- `fatiga_max` = `cuerpo + alma`.
- `moral_max` = `alma`.
- `fza_aportada` — desde tags `especialidad/combate/*` (`heroe: 3`, `lider: 2`, valor por defecto `1`).
- `filiacion` — desde tags `rango/*` + `faccion/*`.
- `aspecto` — lo que dibuja Cadena de Mando, en valores e índices de Godot: `sexo`, `plantilla`, `piel` (tono 0–5), `color_pelo` (0–6, ver `pelo_colores`), `peinado`, los pasos del uniforme (`cabeza`, `cabeza_variante`, `calzado`, `tela`, `pantalon`, `torso`, `color_torso`, `mangas`, `escote`, `poncho`, `chaleco`, `color_chaleco`, `espalda`, `brazo`, `ribete`, `cuello_clerical`, `hombros`, `accesorios`) y `mano`. Sale de los tags con [reglas/cadena_de_mando](resources/reglas/cadena_de_mando.md) y [uniforme](resources/uniforme/pasos.md); es lo mismo que exporta `barraca_syv_pj`. Un paso sin valor no aparece. `null` fuera de los ejércitos del juego. No confundir con `apariencia`, la prosa.

Aparecen en la respuesta de `GET /personaje` y `GET /personaje/{slug}` junto con los campos persistidos. Se recomputan en cada lectura; el cliente no los muta directamente.

### 1.1. `hito` (embebido en `personaje.historial[]`)

| Campo | Tipo | Notas |
|---|---|---|
| `fecha` | `str` ISO-8601 | |
| `tipo` | `str` | Catálogo abierto sugerido. Ver [docs/historial.md](docs/historial.md). |
| `actores` | `list<str>` (patentes `^[A-Z0-9]{8}$`) | Personajes involucrados en el evento. Por defecto `[]`. Sin integridad referencial (ver §6). |
| `descripcion` | `str` | Obligatorio. |
| `encuentro` | `str \| null` | Patente de batalla/encuentro externo; referencia narrativa. |
| `metadata` | `object` | Libre. Convención: `{ atributo, delta, valor_anterior, valor_nuevo }` para mejoras; `{ categoria, valor }` para agregar/quitar tag. A futuro puede portar adjuntos. |

Tipos de hito sugeridos (catálogo abierto): `combate`, `ascenso`, `cambio_especialidad`, `triple_cero`, `mejora_atributo`, `agregar_tag`, `quitar_tag`, `formacion_lealtad`, `identificacion_nemesis`, `licencia`, `desercion`, `muerte`.

### 1.2. Vínculos relacionales (tags `lealtad/*` / `aliado/*` / `nemesis/*`)

Los vínculos del personaje **no son una colección aparte**: son **tags relacionales** dentro de `personaje.tags[]`, en forma plana `<categoria>/<slug>`.

| Categoría | Significado | Destino del `<slug>` |
|---|---|---|
| `lealtad` | Adhesión institucional o personal vigente. | Facción, subfacción, grupo, religión o personaje (patente). |
| `aliado` | Alianza personal vigente. | Personaje (patente), facción, subfacción o grupo. |
| `nemesis` | Enemistad vigente, sin restricción de bando. | Ídem `aliado`. |

- El `<slug>` es una **referencia**: patente `^[A-Z0-9]{8}$` para personajes, slug legible de catálogo para entidades. Sin imposición de integridad referencial (ver §6).
- La **prosa** del vínculo (cómo se formó) vive en el `hito` que lo introdujo (`formacion_lealtad` / `identificacion_nemesis`), no en el tag. La fecha del vínculo es la `fecha` de ese hito.
- Se agregan/quitan como cualquier tag. Detalle en [docs/lealtad.md](docs/lealtad.md) y [docs/nemesis-y-aliados.md](docs/nemesis-y-aliados.md).

---

## 2. `tag_catalogo`

Catálogo curado de tags. Servido por `GET /meta/{categoria}`. El catálogo se siembra desde archivos de definición al arrancar el servidor.

| Campo | Tipo | Obligatorio | Notas |
|---|---|---|---|
| `slug` | `str` minúsculas + guion bajo | sí | Último segmento del tag. Sin acentos. |
| `nombre` | `str` | sí | Nombre legible para humanos. |
| `categoria` | `str` | sí | Primer segmento del tag en notación barra. |
| `subcategoria` | `str \| null` | condicional | Obligatorio si `categoria ∈ {equipo, especialidad}`. Segmento intermedio. |
| `descripcion` | `str` | sí | 1–3 frases. |
| `origen` | `str` | no (por defecto `emergente`) | Catálogo: `canon \| emergente \| custom`. |
| `efecto` | `str \| list<str> \| null` | condicional | Obligatorio si `categoria = rasgo` (sin `trigger`) o `categoria = efecto`. Modificadores sobre vocabulario canónico. Ver [docs/atributos.md](docs/atributos.md). |
| `trigger` | `object \| null` | no | `{ evento, condicion, probabilidad?, trigger_action[] }`. Efectos reactivos. |
| `requires` | `object \| null` | si `categoria = profesion` | `{ require_all[], require_any[], atributos{} }`. Prefijo `"no:"` para NOT. `atributos` son mínimos de `cuerpo`, `mente` o `alma`. Una entrada `habilidad/<sigla>/<n>` o `entrenamiento/<sigla>/<n>` se cumple con nivel mayor o igual a `n`. Condición dura en `rango`, `profesion` y `titulo`; documentación ejecutable en el resto. |
| `excluye` | `list<str> \| null` | no | Tags incompatibles. |
| `peso` | `int` (0..50) | si `categoria = equipo` | Unidad: kg. |
| `peso_narrativo` | `int` (1..5) | no | Pista al sorteador procedural. |
| `atributo_dominante` | `str` \| `null` | si `categoria = habilidad` | `cuerpo \| mente \| alma`. |
| `sigla` | `str` | si `categoria = habilidad` | Sigla del campo en mayúscula (`EM`). En el tag va en minúscula. |
| `niveles` | `object` | si `categoria = habilidad` | Nombre legible de los niveles `1`, `2` y `3`. |
| `abarca` | `list<str>` | no | En `habilidad`: saberes que cubre el campo. |
| `lo_da` | `str` | si `categoria = titulo` | Institución que otorga el título. |
| `otorga` | `list<str>` | no | En `titulo`: niveles (`habilidad/<sigla>/<n>`) que vienen con él. |
| `profesion` | `str` | si `categoria = especialidad`, salvo `sin_especialidad` | Tag `profesion/<slug>` que el puesto exige. |
| `escuela` | `str \| null` | no | En `profesion`: nombre de la escuela sin la que no se ejerce. Cuando existe, `requires` pide además el `entrenamiento` del mismo campo y nivel. |
| `puestos` | `list<str>` | no | En `profesion`: nombres con que se la ve ejercer. |
| `tags_relacionados` | `list<str>` | no | Informativo. |
| `metadatos` | `object` | no | `{ creado_en, ultima_actualizacion }`. |

**Clave primaria sugerida**: tag completo en notación barra como cadena, o tupla `(categoria, subcategoria, slug)`.

**Índice operativo**: índice invertido `tag_full → set<personaje.slug>` reconstruido desde `personaje.tags[]`.

**Categorías de referencia** (abiertas — enumeradas en [docs/sistema-tags.md](docs/sistema-tags.md)): `faccion`, `subfaccion`, `rango`, `mando`, `estado`, `salud`, `moral`, `mental`, `rasgo`, `aspecto`, `habilidad` (`.{sigla}.{n}`), `entrenamiento` (`.{sigla}.{n}`), `titulo`, `profesion`, `ascendencia`, `piel`, `pelo`, `efecto`, `equipo` (`.arma` / `.utilitario` / `.vestidura`), `especialidad` (`.oficio` / `.jerarquia` / `.narrativo` / `.combate`), `cadena_de_mando` (puesto en el plantel, ver §6), `uniforme` (`.{paso}`, uniforme de Cadena de Mando), y las relacionales `lealtad`, `aliado`, `nemesis`.

---

## 3. `faccion`

| Campo | Tipo | Notas |
|---|---|---|
| `slug` | `str` minúscula + guion bajo | PK. |
| `nombre` | `str` | Legible. |
| `descripcion` | `str` | Descriptor de lore corto. |
| `militarizada` | `bool` | Es un cuerpo armado: su gente porta armas aunque su especialidad no sea de combate. Ausente es `false`. Vale también en `subfaccion`, que hereda la de su facción padre. |

Servido por `GET /meta/facciones`. Catálogo abierto, referenciado por la tabla de rangos.

### 3.1. Relación `faccion` ↔ `subfaccion` (asimetría deliberada)

`faccion` y `subfaccion` no son simétricas:

| Aspecto | `faccion` | `subfaccion` |
|---|---|---|
| Naturaleza | Entidad de primera clase (esta §3). | Categoría de `tag_catalogo` (§2). |
| Cardinalidad | Abierto-emergente. | Abierto-emergente. |
| Ruta | `GET /meta/facciones` (dedicado). | `GET /meta/subfaccion` (genérico `/meta/{categoria}`). |
| Referencia desde otras entidades | Tabla de rangos. | Ninguna. Solo aparece en `personaje.tags[]`. |
| Membresía sobre personaje | Tag `faccion/{slug}` + `lealtad/{slug}`. | Tag `subfaccion/{slug}` + `lealtad/{slug}`. |

`faccion` ancla la geometría operativa del juego (los rangos canónicos están definidos por facción; las batallas tienen bandos). Necesita identidad estable y ruta dedicada. `subfaccion` agrupa narrativamente — un tercio, una célula, un sindicato armado — y el catálogo crece por curaduría a demanda.

**Dualidad entidad+tag**: `faccion` es entidad persistida y existe además como namespace de tag para expresar membresía declarativa sobre `personaje.tags[]`. El slug del tag coincide con la clave primaria de la entidad.

---

## 4. `escuadra`

Grupo de 1 a 16 puestos de un ejército. Se arma en borrador, se le asignan personajes canonizados y se canoniza. Servida por `GET /escuadra/{slug}`, creada por `POST /escuadras`.

| Campo | Tipo | Mutable | Notas |
|---|---|---|---|
| `slug` | `str` `^[A-Z0-9]{8}$` | fijado al crear | PK. Patente asignada por el servidor. |
| `nombre` | `str` | hasta canonizar | Legible. No único. |
| `ejercito` | `str` | hasta canonizar | Slug de `ejercito` (§5). |
| `restricciones` | `filtro` | hasta canonizar | Las cumple todo personaje asignado a la escuadra. |
| `puestos[]` | `list<puesto>` (1..16) | hasta canonizar | Ordenados por `orden`. |
| `puestos[].orden` | `int` (1..16) | hasta canonizar | Único en la escuadra. Orden de mando; fija el `numero` en el plantel. |
| `puestos[].nombre` | `str` | hasta canonizar | Nombre del puesto (`Sargento`, `Colimba`). |
| `puestos[].rango` | `str \| null` | hasta canonizar | Slug de rango exigido; `null` acepta cualquiera. |
| `puestos[].especialidad` | `str \| null` | hasta canonizar | Tag de especialidad exigido; `null` acepta cualquiera. |
| `puestos[].restricciones` | `filtro` | hasta canonizar | Propias del puesto, además de las de la escuadra. |
| `puestos[].personaje` | `str \| null` | hasta canonizar | Patente del canonizado asignado; `null` es vacante. |
| `metadatos.creado_en` | `str` ISO-8601 | inmutable | |
| `metadatos.canonizado_en` | `str` ISO-8601 \| `null` | fijado una vez | `null` en borrador. |
| `metadatos.ultima_actualizacion` | `str` ISO-8601 | con cada cambio | |

### 4.1. `filtro`

Objeto con las mismas claves que los parámetros de `GET /personajes` (ver [API.md §1](API.md#get-personajes)), todas opcionales: `faccion`, `rango`, `genero`, `edad_min`, `edad_max`, `cuerpo_min`, `cuerpo_max`, `mente_min`, `mente_max`, `alma_min`, `alma_max`, `foto` y `tags` (lista, Y lógico). `{}` no restringe nada. Un personaje cumple el filtro si cumple todas sus claves.

### 4.2. Reglas de asignación

- El personaje existe y está canonizado.
- Cumple `restricciones` de la escuadra y del puesto, y el `rango` y la `especialidad` del puesto si están fijados.
- Su facción es la del ejército, salvo que `restricciones` del puesto fije otra `faccion` (así entra una Hermana de Batalla de `faccion/iglesia` en la Confederación).
- **Una persona está en una sola escuadra**, borrador o canonizada.

Una asignación que no cumple devuelve `409` con el motivo.

---

## 5. `ejercito`

Catálogo fijo, no editable: los ejércitos de Cadena de Mando, definidos en [reglas/cadena_de_mando](resources/reglas/cadena_de_mando.md). Servido por `GET /ejercitos`.

| Campo | Tipo | Notas |
|---|---|---|
| `slug` | `str` | `rojo` o `confederacion`. |
| `nombre` | `str` | `Rojo` o `Confederación`, como en el contrato `barraca_syv_pj`. |
| `faccion` | `str` | Slug de facción (`ejercito_rojo`, `fuerzas_armadas`). |
| `desde` | `int` | Primer `numero` del ejército en el plantel. |
| `escuadras` | `list<str>` | Patentes de sus escuadras canonizadas, de la más reciente a la más vieja. |

---

## 6. Invariantes globales

- **`historial[]` es de solo añadir.** No hay reversión de hito.
- **Efímeros no se persisten.** Un personaje generado pero no canonizado nunca toca la base de datos.
- **Canonización es idempotente con semilla.** La tupla `(semilla, faccion, rango)` actúa como clave única; reintentos no crean duplicados. Sin semilla, cada `POST /canonizar` genera un personaje nuevo.
- **Una escuadra canonizada no cambia.** Sus puestos y asignaciones quedan congelados; el plantel de un ejército sale de su escuadra canonizada más reciente.
- **Un puesto de Cadena de Mando tiene un solo titular.** El tag `cadena_de_mando/{numero}` ubica al canonizado en el plantel. Si varios canonizados portan el mismo número, el titular es el de `canonizado_en` más reciente; los demás conservan el tag como registro.
- **Tags fuera de catálogo se aceptan.** Cualquier valor en `personaje.tags[]` que no exista en `tag_catalogo` es legal — se persiste tal cual. La curaduría del catálogo se hace por proceso, no por constraint.
- **`requires` es condición dura en `rango`, `profesion` y `titulo`.** El personaje porta el tag solo si cumple el requisito, lo otorgue el azar, la historia o una mano. Una `especialidad` se porta solo si se porta la `profesion` que declara.
- **Las referencias de los tags relacionales (`lealtad/*`/`aliado/*`/`nemesis/*`) y de `historial[].actores[]` no son referencias de integridad.** Se aceptan referencias colgadas; la consistencia referencial no es responsabilidad de la capa de persistencia.
- **Idioma de los datos**: castellano rioplatense. Tags en minúscula + guion bajo, sin acentos. Campos YAML en `snake_case_castellano`.
- **`extras` es opaco.** La API lo acepta, almacena y devuelve tal cual, sin inspeccionar ni validar su contenido.
- **Todo refactor de esquema va con script determinista + test.** Cualquier cambio de forma de una entidad (campo agregado/renombrado/migrado, lista→objeto como `apariencia`) se aplica a los datos existentes con un script Python determinista e idempotente, acompañado de un test que verifica que todos los personajes del roster migran sin pérdida. El test verde es la condición de merge. Ver [hoja-personaje > §9 — Regla de refactor de esquema](docs/hoja-personaje.md#9--regla-de-refactor-de-esquema).
