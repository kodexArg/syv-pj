---
title: API — syv-pj
tags:
  - syv/pj/api
aliases:
  - API
  - Contrato HTTP
---

# API — syv-pj

> [!NOTE]
> **Fuente de Verdad del Contrato HTTP**
>
> Cualquier mención a rutas en [PRD.md](PRD.md), `docs/*` o datos de ejemplo se resuelve contra este archivo. Si una ruta no figura acá, no existe en el contrato.
>
> Los tipos de campo y reglas de mutabilidad viven en [MODEL.md](MODEL.md). **Sincronía absoluta con [MODEL.md](MODEL.md).**
>
> Convenciones de carga: ver [docs/hoja-personaje.md](docs/hoja-personaje.md) y [docs/sistema-tags.md](docs/sistema-tags.md). Castellano rioplatense, `snake_case_castellano`.

---

## Convención `GET /meta/{categoria}` — catálogos dinámicos

`GET /meta/{categoria}` devuelve el catálogo curado de esa categoría de tag. La estructura de cada entrada es la definida en [docs/sistema-tags.md](docs/sistema-tags.md).

Las categorías curadas de referencia (`aspecto`, `habilidad`, `titulo`, `profesion`, `equipo`, `especialidad`, etc.) se detallan en [docs/sistema-tags.md](docs/sistema-tags.md#3--categorías-de-referencia). Categorías nuevas se exponen automáticamente bajo `/meta/{categoria}` desde que existen — no requieren entrada en este archivo.

Para sub-categorías: `GET /meta/equipo/arma`, `GET /meta/especialidad/oficio`, etc. La ruta y el tag interno comparten la **misma notación de barras**: `/meta/equipo/arma` carga el catálogo del tag `equipo/arma`. (Los `campos=` de poda siguen usando puntos —`identidad.slug`—, porque direccionan el árbol de la respuesta, no tags.)

**Casos que NO siguen la convención genérica** (la carga difiere o agrega datos derivados):

- `GET /meta/facciones` — facciones con descriptor de lore corto (ver §4.1).
- `GET /meta/rangos` — rangos con tabla determinística de atributos por facción (ver §4.2).
- `GET /meta/tipos_hito` — enumeración sugerida de tipos de hito; catálogo abierto (ver §4.3).
- `GET /meta/encuentro/nuevo` — generador de patente de encuentro, no un catálogo (ver §5.1).
- `GET /meta/uniforme/paletas` — paletas de color de Cadena de Mando, leídas de [uniforme](resources/uniforme/pasos.md) (ver §4.5).
- `GET /meta/ascendencia` — ascendencias con su nombre, desde [fenotipo_ascendencias](resources/reglas/fenotipo_ascendencias.md) (ver §4.6).
- `GET /meta/especialidad` — especialidades de todos los pools, desde `resources/especialidades/` (ver §4.7).
- `GET /meta/profesion` — profesiones con sus requisitos, desde `resources/profesiones/` (ver §4.8).
- `GET /meta/titulo` — títulos, desde `resources/catalogos/titulo/` (ver §4.9).

---

## 1. Personajes

### `GET /personaje`

Genera un personaje **efímero**. Parámetros opcionales vía cadena de consulta:

| Parámetro | Tipo | Notas |
|---|---|---|
| `faccion` | `str` | Slug de facción. |
| `rango` | `str` | Slug de rango. |
| `semilla` | `str` | Semilla para reproducibilidad. `(semilla, faccion, rango)` reproduce el mismo efímero. |
| `campos` | `str` CSV de rutas de punto | Poda la respuesta. Ej: `campos=identidad.slug,atributos.cuerpo`. |
| `tag` | `str` (repetible) | Filtrado en Y lógico. El efímero debe portar todos los tags exigidos. OR no está soportado — el cliente lo resuelve con N llamadas + unión. |

Devuelve un `personaje` con:
- `identidad.slug: null` (los efímeros no tienen slug hasta canonizarse).
- `historial: []` (sin tags de vínculo `aliado/*` / `nemesis/*` todavía).
- `metadatos.canonizado_en: null`.
- Tag mínimo `estado/disponible`.

Si la combinación de tags exigidos es inviable, devuelve **409**.

Incluye los campos derivados (`es_canon`, `fatiga_max`, `moral_max`, `fza_aportada`, `filiacion`) calculados en tiempo real.

### `GET /personajes`

Lista los personajes **canonizados** (los efímeros no se persisten), paginada y filtrable. Es la lista de personas disponibles del gestor. Todos los parámetros son opcionales y se combinan en Y lógico:

| Parámetro | Tipo | Notas |
|---|---|---|
| `faccion` | `str` | Slug de facción. |
| `ejercito` | `str` | Slug de ejército (`rojo`, `confederacion`); equivale a su `faccion`. |
| `rango` | `str` | Slug de rango. |
| `genero` | `str` | `masculino`, `femenino`, etc. |
| `edad_min`, `edad_max` | `int` | Inclusivos. |
| `cuerpo_min`, `cuerpo_max`, `mente_min`, `mente_max`, `alma_min`, `alma_max` | `int` | Inclusivos. |
| `tag` | `str` (repetible) | El personaje porta todos. Sirve para piel, pelo, equipo y uniforme (`tag=uniforme/torso/camisa&tag=pelo/rubio`). |
| `foto` | `0` \| `1` | Con o sin `retrato`. |
| `asignado` | `0` \| `1` | En alguna escuadra o libre (ver §6). |
| `escuadra` | `str` | Patente de la escuadra donde está asignado. |
| `puesto` | `str` | Puesto de uniforme de Cadena de Mando (`Sargento`, `Cabo Primero`, `Cabo`, `Estafeta`, `Apuntador`, `Capellán`, `Criptógrafo`, `Soldado`), según el `perfil` de [uniforme](resources/uniforme/rojo.md). |
| `piel`, `pelo` | `str` | Slug del tag (`piel=clara` es `tag=piel/clara`). |
| `cabeza`, `torso`, `pantalon` | `str` | Valor de Godot (`Boina`) o su slug (`boina`); es `tag=uniforme/<paso>/<slug>`. |
| `q` | `str` | Texto, sin distinguir mayúsculas ni acentos, en nombre, sobrenombre o patente. |
| `pagina` | `int` | Desde `1`. Por defecto `1`. |
| `por_pagina` | `int` | Por defecto `50`, máximo `200`. |
| `cursor` | `str` | Opcional, en lugar de `pagina`: el `cursor_siguiente` de la respuesta anterior. |

Respuesta, ordenada por `canonizado_en` de la más reciente a la más vieja:

```json
{
  "total": 132, "pagina": 1, "por_pagina": 50, "cursor_siguiente": "50",
  "personajes": [ { "identidad": { "slug": "K9F2H3M4" } } ],
  "facetas": {
    "ejercito": { "rojo": 70, "confederacion": 62 },
    "puesto": { "Soldado": 100, "Sargento": 8 },
    "rango": { "cabo": 16 },
    "piel": { "clara": 40 }, "pelo": { "rubio": 12 },
    "cabeza": { "Casco": 60, "Boina": 30 }, "torso": { "Camisa": 90 }, "pantalon": { "Largo": 132 },
    "escuadra": { "libre": 100, "K2M4P6Q8": 16 }
  }
}
```

- Cada entrada es la ficha completa de `GET /personaje/{slug}`.
- `facetas` cuenta, para cada campo, los valores del conjunto filtrado entero (antes de paginar). Un personaje sin valor en un campo no suma en ese campo.
- `cursor_siguiente` es `null` en la última página.
- `422` si un parámetro numérico no es entero, si `por_pagina` pasa de `200` o si `cursor` no es válido.

### `GET /personaje/{slug}`

Devuelve la ficha vigente del personaje con `identidad.slug` exacto. 404 si no existe. Acepta `campos=` (rutas de punto CSV) para podar la respuesta. Incluye los campos derivados definidos en [MODEL.md §1](MODEL.md#1-personaje).

### `GET /aspecto`

Sortea un uniforme de Cadena de Mando con las reglas del juego ([uniforme](resources/uniforme/pasos.md)), con piezas fijas: «vestir con un clic». Lo no fijado se sortea compatible con lo fijado.

| Parámetro | Tipo | Notas |
|---|---|---|
| `ejercito` | `str` | Obligatorio: `rojo` o `confederacion`. |
| `puesto` | `str` | Puesto de uniforme (ver `GET /personajes`). Por defecto `Soldado`. |
| `sexo` | `str` | `Chica` o `Chico`. Sin él se sortea. |
| `semilla` | `int` | Reproduce el sorteo. Sin ella, al azar. |
| `fijo` | `str` (repetible) | `<paso>:<valor>` con el valor de Godot: `fijo=cabeza:Boina&fijo=torso:Camisa`. |

Respuesta:

```json
{
  "semilla": 7, "ejercito": "confederacion", "puesto": "Sargento", "sexo": "Chico",
  "aspecto": { "cabeza": "Boina", "cabeza_variante": "Boina verde", "torso": "Camisa", "mangas": "Larga", "peinado": "Pelado", "hombros": "Sargento", "accesorios": [] },
  "tags": ["uniforme/cabeza/boina", "uniforme/cabeza_variante/boina_verde"]
}
```

- `aspecto` tiene los pasos del uniforme (sin `piel`, `color_pelo` ni `mano`, que son de la persona).
- `tags` son los `uniforme.*` de ese sorteo: el gestor los pone en la hoja, en lugar de los suyos, antes de `POST /canonizar`.
- **404** si `ejercito` o `puesto` no existen; **422** si un `fijo` nombra un paso o un valor que no existen; **409** si lo fijado es incompatible con las reglas o con el perfil del puesto.

### `PUT /personaje/{slug}/retrato`

Sube la foto del personaje. Cuerpo: la imagen cruda, con `Content-Type` `image/png`, `image/jpeg` o `image/webp`, hasta 5 MB. La API la guarda en su almacén de objetos, fija `retrato` en `/personaje/{slug}/retrato` y devuelve la ficha. Reemplaza la foto anterior.

- **404** si el slug no existe.
- **415** si el tipo no es una imagen admitida; **413** si pasa de 5 MB.

### `GET /personaje/{slug}/retrato`

Devuelve la imagen del retrato con su `Content-Type`. **404** si el slug no existe o no tiene foto.

### `GET /personaje/{slug}/historial`

Devuelve solo `historial[]` del personaje. Sin paginación en v1.

### `GET /personaje/{slug}/workflow`

Devuelve el **workflow de ComfyUI** (formato API-JSON, listo para `POST /prompt`)
que genera el retrato del personaje canonico. 404 si el slug no existe.

Determinista: la `semilla` del personaje fija el `seed` del sampler; los `tags`
del personaje fijan el `lora_stack`; no hay aleatoriedad en la composicion del
workflow. El campo `prompt` de cada nodo `CLIPTextEncode` es un ensamblado
determinista de tres bloques fijos (estilo comun, personaje, cierre comun) mas
un cuerpo especifico al personaje (identidad + LoRAs + vestimenta) — ver
`docs/prompt-imagen.md` para el detalle del template.

Respuesta: `application/json`, el grafo de nodos ComfyUI verbatim (claves
numericas de nodo → `class_type`/`inputs`), no envuelto en el contrato
`personaje` existente.

### `POST /personaje/{slug}/evento`

Registra un hito sobre un personaje canonizado. Cuerpo: una entrada de `hito` (estructura en [docs/historial.md](docs/historial.md)).

Efecto: añade el hito, aplica su efecto sobre los campos vigentes, actualiza `metadatos.ultima_actualizacion`, devuelve la ficha actualizada.

- **404** si el slug no existe.
- **409** si el personaje es un personaje de ejemplo inmutable.
- **409** si un hito `agregar_tag`, `quitar_tag`, `ascenso` o `cambio_especialidad` dejaría un `rango`, una `profesion` o un `titulo` sin su [`requires`](docs/sistema-tags.md#64-sistema-requires). La respuesta dice qué falta y el hito no se registra.

Tipos de hito y sus efectos sobre la ficha:

| Tipo | Efecto sobre la ficha |
|---|---|
| `agregar_tag` | Añade `metadata.valor` a `tags[]`; si ya existe, gana el último valor (no se duplica). |
| `quitar_tag` | Elimina `metadata.valor` de `tags[]`. |
| `mejora_atributo` | Incrementa `atributos.{metadata.atributo}` en `metadata.delta`. |
| `triple_cero` | Modifica `atributos.{metadata.atributo}` según la regla del triple-cero. |
| `ascenso` / `cambio_especialidad` | Actualiza `identidad.especialidad`. |
| `formacion_lealtad` | Añade el tag `aliado.<ref>` (o `lealtad.<ref>`) a `tags[]`; la prosa del vínculo viaja en `descripcion`. |
| `identificacion_nemesis` | Añade el tag `nemesis.<ref>` a `tags[]`; la prosa del vínculo viaja en `descripcion`. |
| Otros tipos | Solo añaden el hito. Los efectos colaterales son responsabilidad del cliente. |

> [!NOTE]
> **`actores[]` y `encuentro` se registran tal cual**
>
> Ningún tipo de hito deriva efectos de `actores[]` ni de `encuentro`: se persisten en el hito sin tocar la ficha vigente. Alimentan la línea de tiempo y el grafo de Diégesis (ver [docs/historial.md §4](docs/historial.md)).

### `POST /canonizar`

Persiste un personaje efímero como canonizado. Cuerpo: la carga del efímero (resultado de `GET /personaje`).

Efecto: asigna `identidad.slug` (patente `^[A-Z0-9]{8}$` generada en el servidor), congela `historia`, fija `metadatos.canonizado_en` con la marca de tiempo actual. Devuelve la ficha canonizada.

Idempotente por `(semilla, faccion, rango)`: si ya existe un canonizado con esa combinación, devuelve el existente sin crear duplicado.

**409** con lo que falta si la hoja porta un `rango`, una `profesion` o un `titulo` sin su [`requires`](docs/sistema-tags.md#64-sistema-requires); no se guarda.

**En lote.** El cuerpo también puede ser una lista de efímeros (hasta `100`). Devuelve la lista de fichas canonizadas en el mismo orden, con la misma idempotencia por cada una. Así el gestor genera N personas disponibles de una vez. Un lote se guarda entero o no se guarda: si una hoja da `409`, no se canoniza ninguna.

Una hoja de `GET /plantel?formato=hoja` se canoniza tal cual: su tag `cadena_de_mando.{numero}` la ubica en el plantel canonizado (ver §2.1).

---

## 2. Generación procedural

### `GET /generar`

Equivalente semántico de `GET /personaje` con énfasis en el flujo completo de generación. Acepta los mismos parámetros (`faccion`, `rango`, `semilla`, `campos`, `tag`).

Internamente ejecuta las cuatro fases de generación procedural documentadas en [docs/generacion-procedural.md](docs/generacion-procedural.md):

1. Identidad sorteada (nombre, género, edad desde depósitos).
2. Atributos determinísticos por rango desde tabla de configuración.
3. Tags sorteados ponderados desde catálogo.
4. Prosa generada por LLM (120–200 palabras).

Devuelve la misma carga que `GET /personaje`: un efímero listo para ser canonizado con `POST /canonizar`.

`tag=ascendencia/<slug>`, `tag=piel/<slug>` y `tag=pelo/<slug>` fijan el fenotipo en vez de sortearlo; lo no fijado se sortea compatible con lo fijado. El pelo es lavado ([fenotipo_pelo](resources/reglas/fenotipo_pelo.md)): un pelo sin peso en la tabla de su piel (una tintura, `canoso`, rubio con piel morena) o una piel que la ascendencia no da responde `409`.

### 2.1. `GET /plantel`

Genera de una sola vez el plantel de **Cadena de Mando**: los 16 puestos de un ejército o los 32 de los dos. Devuelve cada personaje en el esquema que consume Godot, sin índices de Godot. La traducción de tags vive en [reglas/cadena_de_mando](resources/reglas/cadena_de_mando.md).

**Parámetros:**

- `ejercito` (opcional): `Rojo` o `Confederación`. Sin este parámetro devuelve los 32 personajes.
- `semilla` (opcional, entero): fija todo el plantel. Cada personaje recibe su propia `semilla`, derivada de esta y de su `numero`.
- `canonizado` (opcional, `1`): en vez de generar, devuelve el plantel **canonizado**: un personaje por `numero`, con `identidad.slug` lleno. Un puesto vacante no aparece. Ignora `semilla`.
- `formato` (opcional): `barraca` (por defecto) o `hoja`. Con `hoja` devuelve las hojas `personaje` completas (las de `GET /personaje/{slug}`) en lugar del esquema de Godot.

**Respuesta:** el contrato `barraca_syv_pj`, con los personajes ordenados por `numero`.

```json
{
  "version": 1,
  "contrato": "barraca_syv_pj",
  "personajes": [
    {
      "semilla": 12345,
      "identidad": { "numero": 17, "ejercito": "Confederación", "puesto": 1, "nombre": "Sargento", "slug": null },
      "cuerpo": { "sexo": "Chica", "plantilla": "eva" },
      "piel": { "tono": 2 },
      "rostro": "Del modelo",
      "pelo": { "color": 3, "peinado": "Rodete" },
      "uniforme": {
        "cabeza": "Gorra", "cabeza_variante": "Gorra verde",
        "calzado": "Borceguí", "tela": 0, "pantalon": "Largo",
        "torso": "Camisa", "color_torso": 0, "mangas": "Arremangada",
        "poncho": "Ninguno", "chaleco": "Táctico", "color_chaleco": 0,
        "espalda": "Nada", "brazo": "Nada", "ribete": "Ninguno", "cuello_clerical": "Ninguno",
        "hombros": "Sargento", "accesorios": ["Reloj"], "mano": "FAL"
      }
    }
  ]
}
```

- `identidad.numero`: Rojo ocupa 1–16 y Confederación 17–32. `identidad.puesto` es la posición dentro de su escuadra (1–16) y `identidad.nombre` es el nombre del puesto.
- `uniforme` va **completo**, con los valores de Godot de cada paso de las reglas de [uniforme](resources/uniforme/pasos.md); el juego lo aplica sin volver a sortear. Sale de los tags `uniforme.*` de la hoja. Un paso que no corrió (por su `si`) no aparece.
- `identidad.slug` vale `null` salvo en un personaje canonizado.
- Un campo sin traducción en la tabla no aparece. El cliente lo completa de forma determinista con `semilla` en su Barraca local. Nunca se exportan pelucas.
- Fuera del navegador, el cliente se autentica con un Service Token de Cloudflare Access (`CF-Access-Client-Id` y `CF-Access-Client-Secret`).

Devuelve `404` si `ejercito` no es `Rojo` ni `Confederación`, y `422` si `formato` no es `barraca` ni `hoja`.

**Hoja de un puesto.** Con `formato=hoja` la respuesta es `{ "version": 1, "contrato": "hoja", "huella": "…", "personajes": [<personaje>] }`, ordenada por `numero`. Cada hoja porta:

- el tag `cadena_de_mando.{numero}`, que la ubica en el plantel;
- su uniforme como tags `uniforme.{paso}.{slug}`, sorteado con las reglas de Cadena de Mando (en lugar de `equipo.vestidura.*`);
- su `semilla` de puesto en `extras.semilla`, para que `POST /canonizar` sea idempotente.

Así el gestor muestra la hoja y la canoniza con `POST /canonizar` sin traducir nada. La traducción a `barraca_syv_pj` sale solo de la hoja: el plantel generado y el canonizado exportan igual.

**Plantel canonizado.** `GET /plantel?canonizado=1` sale, por ejército, de su **escuadra canonizada más reciente** (§6): cada puesto con personaje da `numero = desde + orden − 1`, e `identidad.nombre` es el nombre del puesto. Un ejército sin escuadra canonizada cae a los canonizados que portan `cadena_de_mando.{numero}`; si varios portan el mismo número, gana el de `canonizado_en` más reciente (ver [MODEL.md §6](MODEL.md#6-invariantes-globales)). Es lo que lee el juego al arrancar un mapa; `GET /personaje/{slug}` le da la ficha completa de cada carta.

**Huella.** Cada respuesta de `/plantel` lleva `huella` arriba y en cada entrada de `personajes`, en los dos formatos. Sirve para que un cliente guarde una copia cocinada y la rehaga solo si algo cambió:

- `R` es el sha256 del contenido de las reglas que alimentan el aspecto y el plantel: los archivos de [uniforme](resources/uniforme/pasos.md) (incluidas las paletas de telas, pelo y piel) y [reglas/cadena_de_mando](resources/reglas/cadena_de_mando.md), por nombre. No se expone.
- La `huella` de una entrada es el sha256, en hexadecimal, de `canon({"reglas": R, "personaje": <la entrada tal como se sirve, sin huella>})`. En `formato=hoja` la entrada es la ficha, con su `aspecto`.
- La `huella` de arriba es el sha256 de `canon({"reglas": R, "huellas": [<huellas de las entradas, en orden de numero>]})`.
- `canon` es JSON en UTF-8, con las claves ordenadas, separadores `,` y `:` sin espacios y sin escapar lo que no es ASCII.

Cambia si cambia cualquier dato servido (aunque `metadatos.ultima_actualizacion` no cambie, como cuando cambia el aspecto por una regla) o el contenido de esas reglas. Un puesto vacante no aparece, y su falta también cambia la `huella` del plantel. Ejemplo:

```json
{ "version": 1, "contrato": "hoja", "huella": "9f2c…", "personajes": [ { "identidad": { "slug": "K9F2H3M4" }, "aspecto": { "cabeza": "Boina" }, "huella": "3ab1…" } ] }
```

---

## 3. Canonización

### `POST /canonizar`

Ver §1 — la ruta vive bajo personajes porque la canonización es el acto de persistir un personaje.

---

## 4. Catálogos `/meta/*`

### 4.1. `GET /meta/facciones`

Devuelve las facciones canónicas. Cada entrada:

```yaml
slug: str
nombre: str
descripcion: str        # descriptor de lore corto
```

### 4.2. `GET /meta/rangos`

Devuelve los rangos operativos con su tabla determinística de atributos base por facción. Cada entrada:

```yaml
slug: str
nombre: str
faccion: str            # slug de facción; rangos son específicos de facción
atributos_base:
  cuerpo: int
  mente: int
  alma: int
mando_default: str      # slug de rango inmediato superior
requires: object | null # lo que exige portar el rango (ver docs/sistema-tags.md §6.4)
```

### 4.3. `GET /meta/tipos_hito`

Devuelve la enumeración sugerida de tipos de hito. Lista abierta — el servidor la sirve, el cliente puede usar tipos fuera de esta lista.

### 4.4. `GET /meta/{categoria}`

Ver convención genérica al inicio de este documento. Devuelve las entradas de `tag_catalogo` para esa categoría.


### 4.5. `GET /meta/uniforme/paletas`

Devuelve las paletas de color de Cadena de Mando, tal como están en [uniforme](resources/uniforme/pasos.md): los índices que usan `aspecto`, `barraca_syv_pj` y el juego, con su nombre y su color. Solo lectura, sin parámetros.

```json
{
  "telas": [ { "indice": 0, "slug": "verde_oliva", "nombre": "Verde oliva", "color": "#5a5f3a" } ],
  "pelo_colores": [ { "indice": 6, "slug": "pelirrojo", "nombre": "Pelirrojo", "color": "#8e3b1f" } ],
  "pieles": [ { "indice": 0, "slug": "muy_clara", "nombre": "Muy clara", "color": "#f1d3b8" } ]
}
```

Cada lista va ordenada por `indice`, con todas sus entradas: `{indice, slug, nombre, color}`. `slug` es el nombre estable (en `pieles` y `pelo_colores`, el del tag `piel.*` o `pelo.*`); `nombre` es cómo se muestra; `color` es `#rrggbb`.

### 4.6. `GET /meta/ascendencia`

Devuelve las ascendencias de [fenotipo_ascendencias](resources/reglas/fenotipo_ascendencias.md), en su orden: `[{ slug, nombre, tags }]`, con `tags: ["ascendencia/<slug>"]`.

```json
[ { "slug": "caucasica", "nombre": "Caucásica", "tags": ["ascendencia/caucasica"] } ]
```

### 4.7. `GET /meta/especialidad`

Devuelve una entrada por archivo de `resources/especialidades/<pool>/`, ordenada por pool y por archivo: su frontmatter tal cual (`slug`, `nombre`, `probabilidad`, `profesion`, `tags`; las entradas `sin_especialidad` no llevan `profesion`). Una especialidad que existe en varios pools aparece una vez por pool; `tags` incluye su `pool.<pool>`. `GET /meta/especialidad/<subcategoria>` (`combate`, `oficio`, …) filtra por el tag `especialidad.<subcategoria>`.

### 4.8. `GET /meta/profesion`

Devuelve una entrada por profesión de `resources/profesiones/`, con su frontmatter: `slug`, `nombre`, `requires`, `escuela`, `puestos` y `tags`.

### 4.9. `GET /meta/titulo`

Devuelve una entrada por título de `resources/catalogos/titulo/`, con su frontmatter: `slug`, `nombre`, `categoria`, `descripcion`, `lo_da`, `tags` y, si los tiene, `otorga` y `requires`.

---

## 5. Encuentro (entidad implícita)

### 5.1. `GET /meta/encuentro/nuevo`

Genera y devuelve una patente opaca de encuentro, referenciable desde el campo `encuentro` de un hito de `personaje.historial[]` (ver [docs/historial.md](docs/historial.md)).

Respuesta:

```yaml
patente: str            # ^[A-Z0-9]{8}$; único contra patentes ya vistas
```

Sin parámetros. Sin efectos colaterales: `syv-pj` no persiste la patente en una tabla de encuentros; solo garantiza no repetirla. El motor de batalla que consume esta API es responsable de modelar el encuentro como entidad si lo necesita.

---

## 6. Escuadras y ejércitos

Entidades en [MODEL.md §4](MODEL.md#4-escuadra) y [§5](MODEL.md#5-ejercito).

### 6.1. `GET /ejercitos`

Devuelve los ejércitos de Cadena de Mando con sus escuadras canonizadas: `[{ slug, nombre, faccion, desde, escuadras }]`.

### 6.2. `GET /escuadras`

Lista las escuadras, de la más reciente a la más vieja. Filtros opcionales: `ejercito` (slug) y `canonizada` (`0` | `1`).

### 6.3. `POST /escuadras`

Crea una escuadra en borrador y devuelve la escuadra con su `slug`. Cuerpo: `{ nombre, ejercito, restricciones, puestos }` (los `puestos` sin `personaje`, o con asignaciones que se validan como en §6.6).

Con `?desde=<slug>` copia los puestos de una [escuadra tipo](resources/escuadras/_moc-escuadras.md) (`ejercito_rojo`, `fuerzas_armadas`); el cuerpo es opcional y puede traer `nombre` y `restricciones`.

- **422** si no tiene entre 1 y 16 puestos, si un `orden` se repite o sale de 1..16, o si `ejercito` no existe.
- **404** si la escuadra tipo de `desde` no existe.

### 6.4. `GET /escuadra/{slug}`

La escuadra. **404** si no existe.

### 6.5. `PUT /escuadra/{slug}` y `DELETE /escuadra/{slug}`

`PUT` reemplaza `nombre`, `ejercito`, `restricciones` y `puestos` (mismo cuerpo que §6.3; las asignaciones se revalidan). `DELETE` la borra y libera a sus personajes.

- **404** si no existe; **409** si está canonizada.

### 6.6. `PUT /escuadra/{slug}/puesto/{orden}`

Asigna o libera un puesto. Cuerpo: `{ "personaje": "<patente>" }` o `{ "personaje": null }`. Devuelve la escuadra.

- **404** si la escuadra o el puesto no existen.
- **409** con el motivo (`detail`) si la escuadra está canonizada, si el personaje no existe, si ya está en otra escuadra o si no cumple las [reglas de asignación](MODEL.md#42-reglas-de-asignación).

### 6.7. `POST /escuadra/{slug}/canonizar`

Congela la escuadra: fija `metadatos.canonizado_en` y devuelve la escuadra. Las vacantes se permiten. Idempotente: canonizar una escuadra ya canonizada la devuelve sin cambios. **404** si no existe.

---

## 7. Tabla plana de endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/personaje` | Genera un personaje efímero |
| GET | `/personajes` | Lista paginada y filtrable de canonizados |
| GET | `/personaje/{slug}` | Ficha vigente del canonizado |
| GET | `/aspecto` | Sortea un uniforme con piezas fijas |
| PUT | `/personaje/{slug}/retrato` | Sube la foto |
| GET | `/personaje/{slug}/retrato` | Sirve la foto |
| GET | `/personaje/{slug}/historial` | Historial del canonizado |
| POST | `/personaje/{slug}/evento` | Registra un hito |
| POST | `/canonizar` | Persiste un efímero (o una lista) como canonizado |
| GET | `/generar` | Flujo completo de generación procedural |
| GET | `/plantel` | Plantel de Cadena de Mando (generado o canonizado) en el esquema de Godot o como hojas |
| GET | `/ejercitos` | Ejércitos de Cadena de Mando y sus escuadras canonizadas |
| GET | `/escuadras` | Lista de escuadras |
| POST | `/escuadras` | Crea una escuadra en borrador |
| GET | `/escuadra/{slug}` | Una escuadra |
| PUT | `/escuadra/{slug}` | Reemplaza una escuadra en borrador |
| DELETE | `/escuadra/{slug}` | Borra una escuadra en borrador |
| PUT | `/escuadra/{slug}/puesto/{orden}` | Asigna o libera un puesto |
| POST | `/escuadra/{slug}/canonizar` | Congela la escuadra |
| GET | `/meta/{categoria}` | Catálogo de una categoría de tag |
| GET | `/meta/facciones` | Facciones canónicas con lore |
| GET | `/meta/rangos` | Rangos con tabla determinística de atributos |
| GET | `/meta/profesion` | Profesiones con sus requisitos |
| GET | `/meta/titulo` | Títulos y quién los da |
| GET | `/meta/tipos_hito` | Enumeración sugerida de tipos de hito |
| GET | `/meta/encuentro/nuevo` | Genera patente de encuentro |
| GET | `/meta/uniforme/paletas` | Paletas de color de Cadena de Mando (telas, pelo, piel) |

Catálogo completo de casos de uso en [docs/casos-de-uso.md](docs/casos-de-uso.md).
