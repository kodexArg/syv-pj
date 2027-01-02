---
title: Aspectos, Habilidades y Efectos como Contratos
tags:
  - syv/pj/docs
  - syv/contratos
  - syv/habilidades
  - syv/atributos
aliases:
  - Contratos
  - Habilidades
  - Rasgos y Ventajas
  - rasgos-y-ventajas
---
# Aspectos, Habilidades y Efectos como Contratos

> [!NOTE]
> **Concepto central**
>
> Un **contrato** es la información que vive **detrás** de ciertos tags. El [tag](sistema-tags.md) es el **link** —un puntero que puede o no llevar algo detrás—; el contrato es ese algo: un **paquete declarado** de modificadores numéricos, habilitadores de tirada, efectos referenciables y/o requisitos. El nombre es la cara legible; el paquete es la letra chica. Cinco categorías traen contrato siempre: **`aspecto`**, **`habilidad`**, **`efecto`**, **`titulo`** y **`profesion`**.

> [!WARNING]
> **Vocabulario unificado**
>
> *ventaja* y *destreza* **ya no existen como categorías**: *ventaja* → **`aspecto`** de origen narrativo (§5.4), *destreza* → **`habilidad`**. De *rasgo*, lo que tenía **peso mecánico** (identidad con efecto) pasó a **`aspecto`**; el *rasgo* **puramente cosmético** —cicatriz, tatuaje, constitución, sin efecto— sigue siendo categoría propia, un tag sin contrato (ver [sistema-tags §3](sistema-tags.md#3--categorías-de-referencia)). Si encontrás `ventaja.*` o `destreza.*` en una hoja vieja, son legado a migrar.

---

## §1 — Tag y contrato: el link y la información

Un [tag](sistema-tags.md) es un **link**: un identificador discreto que se posa sobre el personaje y apunta a algo. Como todo link, puede llevar información detrás **o no llevarla** — un tag huérfano como `aspecto/personal/pianista` afirma el hecho sin describir su alcance hasta que alguien escriba su referencia en el catálogo.

Un **contrato** es esa información: la entrada de catálogo (`tags/<categoria>/<slug>.yaml`) que vive detrás del link. **No todos los tags tienen contrato.** `rango/sargento`, `faccion/confederados`, `lealtad/ejercito_rojo` o `aliado/K9F2H3M4` son tags puros —clasificatorios o relacionales—, sin paquete mecánico. Pero los tags de cinco categorías traen contrato **siempre**:

| | Tag | Contrato |
|---|---|---|
| Qué es | un link discreto sobre el personaje | la información detrás del link |
| ¿Siempre presente? | sí — es la unidad atómica del esquema | no — solo bajo `aspecto/*`, `habilidad/*`, `efecto.*`, `titulo/*`, `profesion/*` |
| Dónde vive | en `tags[]` de la [hoja](hoja-personaje.md) | en el catálogo `tags/<categoria>/<slug>.yaml` |
| Qué entrega | la afirmación de un hecho | un **paquete**: modificadores, habilitadores, efectos, requisitos |

> [!TIP]
> **Lo que no trae contrato sigue siendo tag**
>
> `rango/*`, `faccion/*`, `lealtad/*`, `aliado/*`, `nemesis/*` no declaran paquete mecánico: son links puros (ver [sistema-tags](sistema-tags.md), [nemesis-y-aliados.md](nemesis-y-aliados.md), [lealtad.md](lealtad.md)). El `rango` puede declarar `requires` (ver [sistema-tags §6.4](sistema-tags.md#64-sistema-requires)). Y un contrato puede, además del paquete, **referenciar información adicional** —incluso prosa: quién sabe lo que el contrato escriba detrás del tag.

---

## §2 — Por qué "contrato": misma data, no importa quién lo active

Se llaman **contratos** porque cumplen una promesa fija: entregan **siempre los mismos datos**, sin importar quién los porte. Si `efecto.inmune_al_miedo` vuelve inmune al miedo, lo hace idéntico tanto si el portador es un **dron de guerra** como un **inquisidor**. El contrato no negocia con el personaje: declara un paquete y lo cumple igual sobre toda hoja.

De ahí se sigue lo central: **aspecto, habilidad y efecto son mecánicamente la misma clase de objeto.** No tienen diferencia funcional — los tres son contratos que entregan datos extraíbles. Lo que los separa es el **papel semántico**, no el motor:

| Tipo | Papel semántico | Qué entrega |
|---|---|---|
| `aspecto` | identidad mecánicamente activa | modificadores (pasivos) o un disparador |
| `habilidad` | nivel en un campo | acceso a un chequeo, con su nivel |
| `efecto` | bloque referenciable | modificadores, aplicados por referencia o inline |

> [!IMPORTANT]
> **Agnóstico al sistema**
>
> No sabemos —ni nos importa todavía— cómo se implementará el motor. El contrato vive en la capa de **dominio**: promete data portable. Cómo cada cliente la consume (motor de juego, motor de batalla, generador visual) es problema del cliente, no del contrato. Ver [casos-de-uso.md](casos-de-uso.md).

---

## §3 — El contrato como entidad: sin relación, un pool que crece

El contrato es una **entidad** de relación **varios-a-varios** con los personajes — es decir, en la práctica, **sin relación**. Cualquier contrato puede posarse sobre cualquier personaje; no hay tabla de pertenencia ni dueño. Un `aspecto/veterano_de_campo` no "pertenece" a nadie: está definido una vez y queda disponible para todas las hojas.

Los contratos definidos se acumulan en un **pool** del que el generador y el curador van tirando (ver [Fase 4](generacion-procedural.md#fase-4--formación)). El pool crece **abierto/cerrado, incrementalmente**: agregar un contrato nuevo nunca rompe los existentes ni exige migración. Un `aspecto/*` más en el catálogo es, simplemente, una opción más en el sorteo.

---

## §4 — El patrón-contrato

Todo contrato sigue la misma estructura lógica:

```
nombre legible  →  paquete declarado
```

El **nombre** es el identificador humano del contrato — la etiqueta que el motor, el narrador y el jugador ven. Corto, evocador y estable.

El **paquete** es lo que ese nombre promete mecánicamente: modificadores sobre el vocabulario canónico, habilitadores de tirada o efectos referenciables. Puede ser positivo, negativo o mixto.

Este patrón tiene tres variantes según el **tipo de contrato:**

| Tipo | Naturaleza | Efecto | `requires` | Polaridad |
|---|---|---|---|---|
| `aspecto` | Identidad mecánicamente activa | pasivo o disparado | condicional (salvo origen narrativo) | mixta |
| `habilidad` | Habilitador de tirada | ninguno directo | no declara | neutra |
| `efecto` | Bloque referenciable | pasivo o externo | no aplica | mixta |
| `titulo` | Lo que da una institución | puede traer niveles (`otorga`) | condicional, duro | neutra |
| `profesion` | Oficio | ninguno directo | obligatorio, duro | neutra |

La categoría en el tag sigue el mismo patrón: `aspecto/vanguardia`, `habilidad/em/2`, `efecto.panico_momentaneo`.

### 4.1. El paquete: `efecto[]` estructurado

El paquete de modificadores es una **lista**. Cada modificador es un objeto con tres datos **separados y extraíbles**: qué variable afecta, cuánto, y opcionalmente por qué.

```yaml
efecto:
  - objetivo: stat.iniciativa          # QUÉ variable afecta (notación punto)
    mod: +2                            # CUÁNTO (delta entero, con signo)
  - objetivo: stat.moral
    mod: +1
    nota: "Su sola presencia levanta a los de al lado."   # opcional: el porqué
```

- **`objetivo`** — la variable canónica afectada, en notación punto (ver §4.2). `attr.*` para atributos base, `stat.*` para estadísticas calculadas.
- **`mod`** — modificador como **delta entero** con signo (`+2`, `-1`).
- **`pct`** — modificador como **porcentaje** con signo, sin el símbolo `%` (`-100` = ×0). Para magnitudes continuas:

```yaml
efecto:
  - objetivo: stat.movimiento
    pct: -100                          # inmoviliza (MOVIMIENTO × 0)
```

  Cada modificador lleva `mod` **o** `pct`, nunca ambos.
- **`condicion`** — opcional. Palabra clave persistente (slug) que restringe *cuándo* cuenta el modificador. Sin `condicion`, el modificador siempre está activo; con ella, solo se suma cuando el motor evalúa esa palabra clave. Ver §4.3 y [atributos §3.5](atributos.md#35-bonificador-condicional-condicion).
- **`nota`** — opcional. Descripción subjetiva de *este* modificador. No confundir con la `descripcion` del contrato, que describe el contrato entero.

> [!WARNING]
> **Por qué estructurado y no string**
>
> La forma vieja `"(+2) INICIATIVA"` empaquetaba valor y objetivo en una sola cadena: no era extraíble sin parsear. La forma estructurada **separa el valor (`mod`/`pct`) del objetivo (`objetivo`) y de la nota (`nota`)** — cada dato sale directo, sin regex. Si encontrás `"(+N) VARIABLE"` en una hoja vieja, es legado a migrar.

### 4.2. Vocabulario canónico de objetivos

`objetivo` solo apunta a estas variables. La mecánica de cada una vive en [atributos](atributos.md).

**Atributos base** (`attr.*`, persistidos):

| `objetivo`    | Variable | Clave de hoja |
| ------------- | -------- | ------------- |
| `attr.cuerpo` | CUERPO   | `cuerpo`      |
| `attr.mente`  | MENTE    | `mente`       |
| `attr.alma`   | ALMA     | `alma`        |

**Estadísticas calculadas** (`stat.*`, derivadas al servir):

| `objetivo` | Variable |
|---|---|
| `stat.iniciativa` | INICIATIVA |
| `stat.moral` | MORAL |
| `stat.fatiga` | FATIGA |
| `stat.movimiento` | MOVIMIENTO |
| `stat.estress` | ESTRESS |
| `stat.sanar` | SANAR |
| `stat.percepcion` | PERCEPCION |

El conjunto es **abierto**: si [atributos](atributos.md) suma una variable nueva, basta nombrarla con su prefijo (`attr.*` / `stat.*`) y el sistema de efectos la procesa sin migración.

### 4.3. Modificadores condicionales (`condicion`)

Un modificador puede llevar un campo opcional `condicion: <keyword_slug>` — una **palabra clave persistente** que restringe el momento de juego en el que cuenta. Sin `condicion` el modificador es permanente; con ella, el motor solo lo suma cuando evalúa esa palabra clave.

```yaml
efecto:
  - objetivo: stat.percepcion
    mod: +1                        # permanente
  - objetivo: stat.percepcion
    mod: +1
    condicion: calcular_encuentros # solo al resolver encuentros
```

"+1 percepción" (siempre) **no es** "+1 percepción para calcular encuentros" (`condicion: calcular_encuentros`): el primero mejora la percepción en todo momento; el segundo solo pesa cuando el motor decide si hay un encuentro. Mismo número, alcance distinto.

Palabras clave iniciales (catálogo abierto): `calcular_encuentros`, `tiradas_activas`, `chequeo_miedo`. La mecánica completa vive en [atributos §3.5](atributos.md#35-bonificador-condicional-condicion).

---

## §5 — Aspecto: identidad mecánicamente activa

Un **aspecto** es un rasgo de carácter, condición física, marca de comportamiento o ventaja ganada que tiene peso mecánico. No es solo sabor narrativo — declara un efecto que el motor aplica mientras el personaje lo lleve. Absorbe lo que antes se partía en *rasgo con peso mecánico* (identidad con efecto) y *ventaja* (recompensa narrativa): la diferencia ya no es de categoría, sino de **origen** (ver §5.4). El *rasgo* puramente cosmético —sin efecto— no es un aspecto: sigue siendo un tag `rasgo/*` sin contrato.

### 5.1. Estructura

Un aspecto pasivo declara `efecto` a nivel raíz:

```yaml
slug: vanguardia
nombre: "Vanguardia"
categoria: aspecto
descripcion: >
  Siempre va al frente. Empuja la línea sin que nadie lo pida.
  El rasgo más valioso en un punto de asalto.
efecto:
  - objetivo: stat.iniciativa
    mod: +2
  - objetivo: stat.moral
    mod: +1
    nota: "Empujar la línea arrastra a los de atrás."
```

Un aspecto reactivo declara `trigger` en lugar de `efecto` directo:

```yaml
slug: panico_al_fuego
nombre: "Pánico al fuego"
categoria: aspecto
descripcion: >
  El ruido de los disparos cercanos le dispara el instinto de huida.
  Funciona bajo presión normal, pero falla ante el caos.
trigger:
  evento: bajo_fuego
  condicion: primera_vez
  probabilidad: "60%"
  trigger-action:
    - efecto.huida_instintiva
```

### 5.2. Polaridad mixta

Los aspectos admiten positivos, negativos y combinados en la misma bolsa. No hay jerarquía de deseabilidad: `cobarde` y `veterano` son contratos del mismo tipo, con paquetes opuestos.

```yaml
# Aspecto negativo
slug: cobarde
nombre: "Cobarde"
categoria: aspecto
descripcion: >
  Evita el combate directo siempre que puede. Se paraliza ante la presión.
efecto:
  - objetivo: stat.moral
    mod: -2
  - objetivo: stat.iniciativa
    mod: -1

# Aspecto mixto
slug: terco
nombre: "Terco"
categoria: aspecto
descripcion: >
  No cede. Esa firmeza le salva la moral en situaciones extremas,
  pero lo hace lento para adaptarse a órdenes cambiantes.
efecto:
  - objetivo: stat.moral
    mod: +2
  - objetivo: stat.iniciativa
    mod: -1
```

### 5.3. `requires` en aspectos estructurales

Un aspecto puede declarar `requires` cuando asume una condición previa en la hoja:

```yaml
slug: tirador
nombre: "Tirador experto"
categoria: aspecto
descripcion: >
  Años de práctica le dan una calma que los reclutas no pueden fingir.
efecto:
  - objetivo: attr.mente
    mod: +2
requires:
  require_any:
    - habilidad/em/3
```

Esto es documentación ejecutable. El motor no lo impone; el generador y el curador lo respetan. Ver [§6.4 de sistema-tags](sistema-tags.md#64-sistema-requires).

### 5.4. Origen narrativo (lo que antes era *ventaja*)

Un aspecto de **origen narrativo** es una ventaja otorgada al azar como sorpresa — un hito en campo, una jugada extraordinaria, un momento de suerte. Es la antigua noción de *ventaja*, ahora un aspecto con tres marcas características:

- **`origen: narrativo`** en el catálogo (frente a `canon`/`emergente`/`custom`).
- **Sin `requires` nunca.** Cualquier aspecto narrativo puede aparecer sobre cualquier personaje; la sorpresa es parte de su naturaleza.
- **Siempre positivo.** Su paquete es siempre una ventaja. Las penalizaciones van a aspectos estructurales.

```yaml
slug: ojo_de_aguila
nombre: "Ojo de águila"
categoria: aspecto
origen: narrativo
descripcion: >
  Ve lo que otros se pierden. Alcance visual y percepción táctica fuera
  de lo común — el tipo que avisa antes de que nadie más escuche nada.
efecto:
  - objetivo: attr.mente
    mod: +2
  - objetivo: stat.iniciativa
    mod: +1
```

La vía canónica para ganar un aspecto narrativo es el `historial[]`: un hito `agregar_tag` registra el evento (con `metadata: { categoria: aspecto, valor: <slug> }`) y el tag se agrega a la hoja. El hito es de solo añadir; el aspecto persiste. Ver [historial.md](historial.md). Mecánicamente, en tiempo de ejecución, un aspecto narrativo se aplica igual que cualquier aspecto pasivo — la diferencia es de **origen y semántica**, no de motor.

---

## §6 — Habilidad: habilitador de tirada

Una **habilidad** es el nivel real de un personaje en un **campo**: un área amplia de saber. Su tag es `habilidad/<sigla>/<n>`, con un solo tag por campo. No modifica atributos ni estadísticas: **habilita un chequeo** contra el `atributo_dominante` del campo.

Los campos son doce: `EM` Entrenamiento militar, `MD` Mando, `SA` Sanidad, `IT` Intendencia, `TC` Técnica, `CR` Criptografía, `IM` Inteligencia militar, `LE` Letras y artes, `TR` Trato, `CA` Calle, `MO` Monte y río y `OC` Oculto.

| Nivel | Qué significa |
|---|---|
| 1 (I) | Ayuda. Trabaja bajo la mirada de otro. |
| 2 (II) | Ejerce. Hace el trabajo solo y responde por él. |
| 3 (III) | Dirige. Resuelve lo difícil, conduce a otros y enseña. |

El motor pregunta: ¿el personaje tiene habilidad en el campo? Si sí, puede hacer la tirada. Si no, la acción no es posible (o se resuelve con penalización según regla del motor).

El **entrenamiento** (`entrenamiento/<sigla>/<n>`) es el curso hecho en el campo, que asegura un nivel. La habilidad es lo que el personaje tiene de verdad, y puede ser mayor o menor. El entrenamiento no tiene catálogo propio: se anota por campo y nivel.

### 6.1. Estructura

Cada campo es una entrada de `resources/catalogos/habilidad/<sigla>.md`:

```yaml
slug: em
sigla: EM
nombre: Entrenamiento militar
categoria: habilidad
descripcion: Pelea, arma y disciplina de tropa.
atributo_dominante: cuerpo
niveles:
  1: Recluta
  2: Soldado de línea
  3: Especialista de combate
abarca: [fusilería, armas cortas, tiro de precisión]   # y el resto del campo
tags:
- catalogo/habilidad
- habilidad/em
```

```yaml
slug: sa
sigla: SA
nombre: Sanidad
categoria: habilidad
descripcion: "Curar: del primer auxilio a la cirugía."
atributo_dominante: mente
niveles:
  1: Camillero
  2: Enfermero
  3: Médico
abarca: [primeros auxilios, medicina, cirugía]   # y el resto del campo
tags:
- catalogo/habilidad
- habilidad/sa
```

### 6.2. Por qué la habilidad no modifica estadísticas

Una habilidad no te hace mejor en el atributo; te da acceso a aplicarlo. La diferencia importa: un personaje con `CUERPO 3` y `habilidad/em/2` puede intentar ese disparo. Uno con `CUERPO 5` sin habilidad en `em` no puede. El nivel del atributo determina qué tan bien saldrá la tirada; la habilidad determina si puede hacerse.

Esto evita inflación de estadísticas por acumulación de habilidades y mantiene limpia la separación entre **capacidad** (atributos) y **conocimiento** (habilidades).

---

## §7 — Efecto: bloque estructurado referenciable

Un **efecto** (`efecto.*`) es un bloque de consecuencias mecánicas que puede ser aplicado por referencia desde otras etiquetas — principalmente desde los `trigger-action` de aspectos reactivos, pero también inline en cualquier etiqueta que declare efectos permanentes.

### 7.1. Efecto externo (archivo propio)

Vive en `tags/efecto/{slug}.yaml`. Es el destino de un `trigger-action`:

```yaml
slug: panico_momentaneo
nombre: "Pánico momentáneo"
categoria: efecto
descripcion: >
  El personaje pierde un turno completo bajo fuego y agacha la cabeza.
  Aplica por un turno, luego se disipa.
efecto:
  - objetivo: stat.moral
    mod: -2
  - objetivo: stat.movimiento
    pct: -100
```

```yaml
slug: furia_de_combate
nombre: "Furia de combate"
categoria: efecto
descripcion: >
  Entra en un estado de ataque descontrolado. Sube la agresividad pero
  ignora la cobertura — potente y peligroso para él mismo.
efecto:
  - objetivo: attr.cuerpo
    mod: +2
  - objetivo: attr.mente
    mod: -2
  - objetivo: stat.estress
    mod: -1
```

### 7.2. Efecto inline

Cuando el modificador es permanente y simple, no necesita archivo propio. Se declara directamente en la etiqueta que lo aplica (típicamente un `aspecto` pasivo). Ver [§5 — Aspecto identidad mecánicamente activa](#5--aspecto-identidad-mecánicamente-activa).

### 7.3. Vocabulario canónico

Los modificadores de cualquier efecto —externo o inline— solo pueden apuntar al vocabulario canónico de objetivos (`attr.*` / `stat.*`). La tabla completa está en §4.2; la mecánica de cada variable, en [atributos](atributos.md).

---

## §8 — El patrón en práctica: lectura de una hoja

Cuando el motor sirve un personaje, recorre sus etiquetas y aplica contratos:

1. **Aspectos pasivos** — suma sus `efecto` al cálculo de estadísticas en caliente (incluye los de origen narrativo: sin diferencia mecánica en tiempo de ejecución).
2. **Aspectos reactivos** — registra sus `trigger` para evaluarlos ante eventos de partida.
3. **Habilidades** — marca cada campo y su nivel. El motor lo consulta cuando una acción requiere la habilidad.
4. **Efectos activos** — aplicados directamente o referenciados vía `trigger-action`.

Ningún contrato modifica la hoja persistida. Todo cálculo es **en caliente** sobre los atributos base `cuerpo`, `mente`, `alma`. Las estadísticas (`INICIATIVA`, `MORAL`, etc.) no se guardan — se derivan al servir. Ver [hoja-personaje](hoja-personaje.md) para la estructura de la hoja y [atributos](atributos.md) para las fórmulas de derivación.

---

## §9 — Ejemplos de contratos SyV

### Aspecto de veterano (pasivo, positivo)

```yaml
slug: veterano_de_campo
nombre: "Veterano de campo"
categoria: aspecto
descripcion: >
  Lo ha visto todo. No se sorprende, no se paraliza, no abandona el puesto.
  Su presencia sola eleva a los que tiene al lado.
efecto:
  - objetivo: attr.alma
    mod: +1
  - objetivo: stat.moral
    mod: +1
  - objetivo: stat.iniciativa
    mod: +1
```

### Aspecto de herida antigua (pasivo, negativo)

```yaml
slug: rodilla_vencida
nombre: "Rodilla vencida"
categoria: aspecto
descripcion: >
  Una lesión vieja que nunca cerró del todo. Aguanta en combate,
  pero no corre como antes.
efecto:
  - objetivo: attr.cuerpo
    mod: -1
  - objetivo: stat.movimiento
    pct: -30
```

### Aspecto reactivo de cólera

```yaml
slug: colera_ciega
nombre: "Cólera ciega"
categoria: aspecto
descripcion: >
  Cuando ve caer a un compañero, pierde el control táctico.
  Feroz y peligroso — para todos.
trigger:
  evento: baja_aliada
  condicion: presenciada
  probabilidad: "70%"
  trigger-action:
    - efecto.furia_de_combate
```

### Aspecto narrativo de suerte (origen narrativo, positivo, sin requires)

```yaml
slug: instinto_de_supervivencia
nombre: "Instinto de supervivencia"
categoria: aspecto
origen: narrativo
descripcion: >
  Esquiva por reflejo puro. Ningún entrenamiento lo explica —
  el cuerpo actúa antes de que la cabeza procese la amenaza.
efecto:
  - objetivo: stat.iniciativa
    mod: +1
  - objetivo: attr.cuerpo
    mod: +1
```

### Campo de mando

```yaml
slug: md
sigla: MD
nombre: Mando
categoria: habilidad
descripcion: "Conducir gente: decidir, ordenar y sostener la obediencia."
atributo_dominante: alma
niveles:
  1: Conduce una escuadra
  2: Conduce un pelotón o una compañía
  3: Conduce un cuerpo
abarca: [liderazgo, táctica, planeamiento, estrategia]
tags:
- catalogo/habilidad
- habilidad/md
```

---

## §10 — Extensión del catálogo de contratos

Los contratos se extienden igual que cualquier etiqueta — sin migración, sin permiso (es el pool de §3 creciendo):

- **Nuevo aspecto:** agregar `tags/aspecto/{slug}.yaml` con los cuatro campos obligatorios y el campo `efecto` (o `trigger`). Marcá `origen: narrativo` si es una recompensa de hito (sin `requires`, positivo).
- **Nuevo campo:** agregar `resources/catalogos/habilidad/{sigla}.md` con `sigla`, `niveles` y `atributo_dominante`.
- **Nuevo título:** agregar `resources/catalogos/titulo/{slug}.md` con `lo_da` y, si corresponde, `otorga` y `requires`.
- **Nueva profesión:** agregar `resources/profesiones/{slug}.md` con su `requires`.
- **Nuevo efecto:** agregar `tags/efecto/{slug}.yaml` con la lista de modificadores estructurados.

Un contrato desconocido no rompe la hoja. La coherencia la garantiza la curaduría del catálogo, no la validación de esquema, salvo el `requires` de `rango`, `profesion` y `titulo`, que es condición dura. Detalle de los campos de catálogo en [§6 de sistema-tags](sistema-tags.md#6--campos-del-archivo-de-catálogo).

---

## §11 — Aspectos canónicos

> [!NOTE]
> **Dónde vive el dato, dónde vive el contrato**
>
> El **motor** lee estos aspectos desde sus archivos de catálogo (`resources/tags/aspecto/*.yaml`). Pero el **contrato** —qué entrega cada uno, en vocabulario canónico— vive acá: es la referencia normativa contra la que se valida el catálogo. Si el archivo y esta sección divergen, esta sección manda.

Cuatro aspectos forman el núcleo canónico. Ejercitan los tres atributos (`cuerpo`, `mente`, `alma`), las estadísticas aditivas (`stat.sanar`, `stat.percepcion`) y el mecanismo de `condicion`.

### `aspecto/tactico`

Lectura del campo y anticipación. Actúa siempre primero; ve la emboscada antes que nadie.

```yaml
slug: tactico
nombre: "Táctico"
categoria: aspecto
descripcion: >
  Lee el terreno y la intención del enemigo antes de que se manifieste.
  Reacciona temprano y olfatea la trampa.
efecto:
  - objetivo: stat.iniciativa
    mod: +1
  - objetivo: stat.percepcion
    mod: +1
    condicion: calcular_encuentros
```

El `+1 percepcion` es **condicional**: solo pesa al calcular encuentros (no es una percepción mejor en todo momento, sino mejor *para detectar el encuentro*). Ver §4.3.

### `aspecto/religioso`

La fe como ancla. Sostiene a los suyos y no se quiebra ante el miedo — pero la mansedumbre le resta filo en combate.

```yaml
slug: religioso
nombre: "Religioso"
categoria: aspecto
descripcion: >
  Su fe lo sostiene y sostiene a los de al lado. Inquebrantable ante el
  terror, pero el alma puesta en otra parte le quita filo con las armas.
efecto:
  - objetivo: stat.sanar
    mod: +1
  - objetivo: attr.alma
    mod: +2
    condicion: chequeo_miedo
  - objetivo: stat.iniciativa
    mod: -1
    nota: "Penalización con armas: la mansedumbre resta agresividad."
```

El `+2 alma` solo cuenta en `chequeo_miedo`: no lo hace más perceptivo ni mejor líder en general, solo más firme ante el terror.

### `aspecto/tecnico`

Mente metódica para las acciones deliberadas — demolición, reparación, tiro calculado.

```yaml
slug: tecnico
nombre: "Técnico"
categoria: aspecto
descripcion: >
  Method y cabeza fría para lo que se hace a propósito: colocar una carga,
  reparar bajo presión, calcular un disparo. Brilla cuando él decide la jugada.
efecto:
  - objetivo: attr.mente
    mod: +3
    condicion: tiradas_activas
```

El `+3 mente` solo aplica en `tiradas_activas` (acciones que el personaje inicia deliberadamente); no mejora su reacción ni su defensa pasiva.

### `aspecto/primeros_auxilios`

Sabe estabilizar una herida bajo fuego. Competencia sanitaria pura, siempre activa.

```yaml
slug: primeros_auxilios
nombre: "Primeros auxilios"
categoria: aspecto
descripcion: >
  Estabiliza una herida sin perder la calma. No es médico, pero mantiene
  al compañero con vida hasta que llegue uno.
efecto:
  - objetivo: stat.sanar
    mod: +2
```

`stat.sanar` arranca en `0`; este aspecto la lleva a `+2`. Sin `condicion`: la competencia sanitaria está siempre disponible.

> [!NOTE]
> **Aspecto y habilidad sobre el mismo oficio**
>
> `aspecto/primeros_auxilios` (aporta `stat.sanar`) y `habilidad/sa/1` (habilita la tirada de sanidad contra `mente`) coexisten: el aspecto entrega la capacidad numérica; la habilidad, el acceso a la tirada. Son contratos de tipo distinto.

---

## §12 — Título: se tiene o no se tiene

Un **título** (`titulo/<slug>`) no lleva nivel y lo da una institución. La condición religiosa es un título, nunca un campo. Hay [cuatro](../resources/catalogos/titulo/_moc-titulos.md):

- `sacerdote` — lo da el Seminario, al ordenarlo.
- `religiosa` — lo da su congregación, al profesar.
- `inquisidor` — lo da el Tribunal de la Inquisición, a un sacerdote: `requires: {require_all: [titulo/sacerdote]}`.
- `hermana_de_batalla` — lo da su orden.

Un título declara `lo_da` y puede declarar `otorga`, los niveles que vienen con él:

```yaml
slug: hermana_de_batalla
nombre: Hermana de Batalla
categoria: titulo
descripcion: Religiosa de armas de la Santa Inquisición Argentina. Una plantilla cerrada, igual para todas.
lo_da: Su orden.
otorga:
- habilidad/em/3
- habilidad/tc/1
tags:
- catalogo/titulo
- titulo/hermana_de_batalla
```

---

## §13 — Profesión: lo que el personaje sabe

Una **profesión** (`profesion/<slug>`) es el único perfil con requisitos de oficio. Su ficha vive en [`resources/profesiones/`](../resources/profesiones/_moc-profesiones.md) y declara un `requires`, que es [condición dura](sistema-tags.md#64-sistema-requires):

```yaml
slug: profesion/capellan
nombre: Capellán
requires:
  require_all:
  - titulo/sacerdote
  - habilidad/em/2
escuela: null
puestos: [Capellán]
tags: ["profesion/capellan", "catalogo/profesion"]
```

- `escuela` nombra la escuela sin la que no se ejerce; `null` si no hay ninguna. Cuando existe, `requires` pide además el `entrenamiento` del mismo campo y nivel: un Médico pide `habilidad/sa/3` y `entrenamiento/sa/3`.
- `puestos` son los nombres con que se la ve ejercer. No piden nada propio: cada [`especialidad`](sistema-tags.md#3--categorías-de-referencia) cita su profesión.

