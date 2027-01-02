---
title: "Generación Procedural de Personajes"
tags:
  - syv/pj/generacion
  - syv/pj/procedural
aliases:
  - generacion-procedural
  - flujo-de-creacion
---

# Generación Procedural de Personajes

Flujo canónico para construir un personaje de *Subordinación y Valor* desde la nada: una secuencia de fases ordenadas que parte sin ningún dato y termina con una hoja completa —situada, equipada, con vínculos y con una historia propia.

Ver [hoja-personaje](hoja-personaje.md).

---

## Cómo leer este flujo

El flujo es una **secuencia de fases en orden estricto**: cada una depende de lo que fijó la anterior y le pasa restricciones a la siguiente. Esa es la columna vertebral, y no cambia. Lo que sí cambia es **cuánto se llena**: no todo personaje pasa por todas las fases con la misma profundidad.

El orden no es arbitrario: la **prosa es siempre la última fase**, porque el modelo de lenguaje necesita todo lo demás ya resuelto para escribir una historia coherente. Y el **equipo es la última capa antes de la prosa**: lo que el personaje carga se decide cuando ya sabemos quién es, qué sabe y a quién es leal.

> [!NOTE]
> **El flujo es un esqueleto, no una jaula**
>
> El esquema es **abierto** (ver [sistema-tags.md §7](sistema-tags.md)). Se pueden crear personajes con campos que **no figuran en este flujo**, por tres vías especiales:
>
> 1. **Campo provisto como entrada.** Cualquier campo que el flujo sortearía puede entregarse ya fijado. El generador lo respeta y no lo sortea — así se dirigen personajes concretos sin salirse del flujo.
> 2. **Catálogo abierto.** Un personaje puede portar etiquetas de categorías que este flujo ni nombra (`oficio_civil.herrero`, `vicio.fuma`, `credo.anatema`). Entran sin migración; el flujo no necesita conocerlas de antemano.
> 3. **`extras`.** Lo que no encaja en ningún bloque de la hoja viaja en la válvula de escape (ver [hoja-personaje.md §7](hoja-personaje.md)).
>
> Y a la inversa: un personaje puede **omitir fases enteras**. Un civil no pasa por rango ni por equipo militar; un personaje de Diégesis puede entrar directo a la prosa con todo lo demás provisto a mano.

---

## Principios rectores

- **Determinismo de estadísticas**: los atributos base (`cuerpo`, `mente`, `alma`) se leen de tablas de configuración por rango. Cero azar en esa fase.
- **Azar portable**: toda probabilidad se expresa en porcentaje; todo modificador como delta entero o porcentaje. Nunca un número mágico insertado en código.
- **Reproducibilidad por semilla**: la misma semilla reproduce el mismo personaje efímero. El canonizado pierde esa propiedad tras el primer hito (la historia narrada ya es irrepetible).
- **Basado en configuración**: pesos de sorteo, tablas de atributos, restricciones cruzadas, depósitos de nombres — todo vive en archivos de configuración externos al generador. Cambiar una regla es editar la configuración, no código.

---

## Orden de fases

```
Fase 1 — Afiliación   → facción, subfacción, rango, mando, especialidad
Fase 2 — Identidad    → género, edad, nombre, sobrenombre, fenotipo
Fase 3 — Atributos    → cuerpo, mente, alma
Fase 4 — Formación    → entrenamiento, habilidades, profesión y títulos
Fase 5 — Aspectos     → aspecto/* (carácter mecánicamente activo)
Fase 6 — Vínculos     → lealtad/*, aliado/*, nemesis/*
Fase 7 — Equipo       → arma, utilitario, vestidura
Fase 8 — Prosa        → historia por LLM (congela al canonizar)
```

Cada fase depende de la anterior. Las restricciones cruzadas (p. ej. rango → edad mínima) viajan como tabla de reglas consultada antes de sortear.

> [!CAUTION]
> **De acá en adelante: el flujo de ejemplo de un combatiente**
>
> Todo lo que sigue —Afiliación, Identidad, Atributos, Formación, Aspectos, Vínculos, Equipo— es **un recorrido de ejemplo: el de un combatiente**. Se elige un combatiente a propósito, porque es el caso que ejercita el flujo **completo** y los dos ejes del universo: la **subordinación** (facción, subfacción, rango, mando, lealtad — la cadena de obediencia) y el **valor** (atributos, equipo y aspectos en combate).
>
> Para un **no-combatiente** el esqueleto es el mismo, pero se llena distinto: un civil no tiene rango ni mando, puede no tener facción, y varias fases se omiten o se relajan. Donde abajo se lee "el combatiente", entendé "el ejemplo que recorre todas las fases"; no es una obligación del esquema.

---

## Fase 1 — Afiliación

La **afiliación** sitúa al personaje dentro de la estructura de subordinación del universo. En el ejemplo del combatiente se llena **completa**: pertenece a un bando, a una subfacción, tiene un rango, una capacidad de mando definida y una especialidad derivada.

> [!NOTE]
> **Por qué acá facción y subfacción *no* son opcionales**
>
> En el caso general la afiliación puede quedar vacía (ver el esqueleto de arriba). Pero hemos definido un **combatiente**: un combatiente pelea **por** algo y **dentro** de algo. Por eso, en este recorrido, facción y subfacción se fijan siempre — es lo que permite hacer el recorrido completo.

### 1.1. Facción

Exactamente un tag `faccion/*`. Las facciones disponibles no se fijan en este flujo: salen de `resources/facciones/*.md` — un archivo por facción, catálogo abierto (ver [_moc-facciones.md](../resources/facciones/_moc-facciones.md) para el índice vigente). Cuando no se provee, se sortea **uniforme** entre las facciones que el contexto habilite.

### 1.2. Subfacción

Al menos un tag `subfaccion/*`, y puede tener varios. Se sortean entre las subfacciones **compatibles con la facción** de §1.1 que la documentación defina (cada subfacción declara su `faccion_padre` en el catálogo: una facción o una lista, si sirve a más de una). Una subfacción con `probabilidad: 0` nunca sale por sorteo: solo entra provista, como el **Ejército Regular** que fija cada escuadra tipo. La subfacción afina de qué tropa específica viene el combatiente, y más adelante sesga su equipo.

### 1.3. Rango

El combatiente recibe un rango: exactamente un tag `rango/*`. Los rangos **no son globales**: son una escalera jerárquica **por facción**, en `resources/rangos/<faccion>.md` — un archivo por facción (ver [_moc-rangos.md](../resources/rangos/_moc-rangos.md) para el índice). Cada archivo declara una lista `rangos:` donde cada entrada trae:

```yaml
rangos:
- slug: recluta
  nombre: Recluta
  faccion: fuerzas_armadas
  probabilidad: 30
  atributos_base: { cuerpo: 3, mente: 2, alma: 2 }
  edad_min: 18
  edad_max: 24
  mando_default: soldado_linea
```

La `probabilidad` de sorteo (la escasez operativa: muchos reclutas, pocos líderes) y el rango de edad admisible (`edad_min`/`edad_max`) viajan **inline en el mismo YAML del rango** — no en una tabla aparte. El rango alimenta los atributos (Fase 3, vía `atributos_base`) y la especialidad (§1.5).

### 1.4. Mando — ¿puede liderar?

> [!TIP]
> **Decisión de diseño: el mando se decide en la Afiliación**
>
> El **mando** —la capacidad de liderar— es un eje **separado del rango** (ver [sistema-tags.md §3](sistema-tags.md): `mando` es "capacidad de mando, extra al rango"). Por eso se decide acá, en Fase 1: es parte de la estructura de subordinación, debe quedar fijado antes de Identidad (un líder puede exigir edad mínima) y de él se deriva la especialidad.

El software produce un booleano explícito:

```yaml
puede_liderar: true | false
```

- `puede_liderar: true` → se agrega un tag `mando/*` acorde (el grado de mando que la documentación defina para ese rango).
- `puede_liderar: false` → ningún tag `mando/*`.

Algunos rangos **implican** mando (`cabo` y `sargento` ⇒ `mando: escuadra`, `teniente` ⇒ `mando: peloton`, según `resources/rangos/fuerzas_armadas.md`); en el resto el defecto es `false`, pero el contexto puede elevarlo. La regla rango → mando vive en el propio archivo de rangos de la facción (campo `mando`/`mando_default`), no en una tabla aparte.

### 1.5. Especialidad (determinístico)

Cerrada la cadena de subordinación, la especialidad se deriva **sin azar**: mapeo directo desde rango (y mando). P. ej. un `rango/sargento` con `mando: escuadra` en `fuerzas_armadas` deriva a `especialidad/combate/lider`. No se sortea: es determinístico. (Este es el tag `especialidad/*` de la hoja; `identidad.especialidad` es su lectura humana — ver [hoja-personaje.md §1.2](hoja-personaje.md).)

La especialidad es el **puesto**: lo que el combatiente hace hoy. No pide nada propio: su ficha cita una **profesión** (`profesion: profesion/<slug>`), y Formación (Fase 4) le da al personaje lo que esa profesión exige. El puesto queda en la hoja solo si se cumple (§4.3).

La **lealtad de base** del combatiente a su facción se siembra más adelante, en la fase de Vínculos (§6) — el hogar único de todas las etiquetas relacionales.

### 1.6. Restricciones que esta fase impone a Fase 2

La afiliación elegida **puede** acotar el rango de edad o el conjunto de géneros válidos en Fase 2. Esa restricción **ya vive en el propio rango**: los campos `edad_min`/`edad_max` de la entrada en `resources/rangos/<faccion>.md` (§1.3) — no hay tabla de reglas cruzadas aparte. Por ejemplo, en `resources/rangos/fuerzas_armadas.md`: `recluta` → `edad_min: 18, edad_max: 24`; `sargento` → `edad_min: 26, edad_max: 45`. El generador lee esos campos antes de sortear Fase 2 y recorta el rango al subconjunto válido.

---

## Fase 2 — Identidad personal

Genera el bloque `personaje.identidad` respetando las restricciones de Fase 1.

### 2.1. Género

Sorteo ponderado (pesos de ejemplo, ajustables en configuración):

| Resultado | Peso |
| :--- | ---: |
| `masculino` | 45% |
| `femenino` | 45% |
| `no_binario` | 5% |
| `desconocido` | 5% |

Si Fase 1 restringe el conjunto, se re-sortea hasta caer dentro del conjunto permitido (no se sesga la tabla base).

### 2.2. Edad

Rango por defecto: **12–70 años**, entero, uniforme. Si Fase 1 estrecha el rango, se re-sortea hasta caer dentro del intervalo permitido.

### 2.3. Nombre

Sorteo desde depósitos curados (`resources/nombres/`):

- `varones.txt` — nombres masculinos, formato `Nombre|Apodo`
- `mujeres.txt` — nombres femeninos, formato `Nombre|Apodo`
- `apellidos.txt` — apellidos (mezcla hispana + inmigración argentina)

Composición: `{nombre} {apellido}`. Selección uniforme dentro del depósito del género. La estructura admite depósitos alternativos por facción (`nombres_m_<faccion>.txt`) sin tocar el generador.

### 2.4. Sobrenombre

Probabilidad de emitir sobrenombre: **50%** por personaje. El apodo está curado en el depósito junto al nombre (`Francisco|Pancho`). Si no se emite, el campo queda `null`.

### 2.5. Fenotipo — ascendencia, piel y pelo

El fenotipo **no es azar libre**: sale de la facción. Primero se sortea la **ascendencia** con los pesos de la facción ([fenotipo_por_faccion](../resources/reglas/fenotipo_por_faccion.md)); después, el **tono de piel** con los pesos de esa ascendencia ([fenotipo_ascendencias](../resources/reglas/fenotipo_ascendencias.md)), y al final el **color de pelo** con los pesos de esa piel ([fenotipo_pelo](../resources/reglas/fenotipo_pelo.md)), o con la tabla propia de la facción para esa piel si la tiene ([fenotipo_pelo_por_faccion](../resources/reglas/fenotipo_pelo_por_faccion.md)). Se emiten tres tags: `ascendencia/<slug>`, `piel/<slug>` y `pelo/<slug>`.

- Una facción sin entrada en la regla no recibe fenotipo: queda librado al render (ver [apariencia.md §4](apariencia.md#4--sparse-por-diseño-lo-no-dicho-queda-librado-al-azar)).
- El fenotipo es **apariencia visible**: no modifica atributos, rango, especialidad ni lealtad, y la prosa no lo convierte en rasgo de carácter.
- El pelo es **lavado**: solo tonos naturales, sin tinturas ni canas, con rubios y pelirrojos solo en pieles claras. Barba y bigote llevan el mismo color.
- `ascendencia`, `piel` y `pelo` se pueden fijar con `tag=`: lo fijado reemplaza al sorteo y lo demás se sortea compatible. Una combinación imposible (un pelo que no es natural, o que no cuadra con la piel) responde 409.
- El sorteo usa una semilla derivada propia, así que agregarlo no altera el resto de las fases de una misma semilla.

### 2.6. `slug` y `especialidad`

- `slug`: diferido al servidor al persistir (patente `^[A-Z0-9]{8}$`); en memoria volátil queda `null`.
- `especialidad`: la lectura humana del puesto fijado en la Afiliación (§1.5); `null` si no tiene. La vocación de pertenencia la da el `rango`.

---

## Fase 3 — Atributos

**Cero aleatoriedad.** Lookup determinístico sobre el tag `rango/*` de Fase 1: no hay tabla global de atributos por rango. `atributos_base` vive **inline en cada entrada** de `resources/rangos/<faccion>.md` (§1.3) — el lookup es `rango del personaje → esa entrada.atributos_base`.

> **Ejemplo — Ejemplo real trazable: `fuerzas_armadas` / `recluta`**
>
> `resources/rangos/fuerzas_armadas.md`, entrada `recluta`: `atributos_base: { cuerpo: 3, mente: 2, alma: 2 }`. Un combatiente con `rango/recluta` en `faccion/fuerzas_armadas` arranca con esos tres valores, sin sorteo.

> [!NOTE]
> **`cuerpo` ← viejo `fis`, `mente` ← viejo `tac`, `alma` es nuevo**
>
> El renombre es lineal en dos columnas: `cuerpo` toma los valores del viejo `fis` y `mente` los del viejo `tac`. El tercer atributo viejo —`men` (mental)— se **descarta**: no tiene columna heredera. `alma` (Aura, liderazgo, voluntad, temple) es un atributo **nuevo**, **reasignado por clase** según rúbrica —no heredado de `men`—: altísimo en alto clero, chamanismo y líderes de escuadra; alto en militantes y fanáticos; bajo (2–3) en el resto.

Topes absolutos de la escala: `cuerpo 7`, `mente 7`, `alma 7`. Los valores de creación quedan por debajo; el tope solo se alcanza vía hito narrativo. Si el personaje no tiene rango, los atributos caen a una línea base `ciudadano` implícita (`cuerpo: 2, mente: 2, alma: 2`) — este caso especial no es un rango de ningún catálogo por facción; es el piso civil fuera del sistema de rangos.

Los `atributos_base` viven en el archivo de rangos de cada facción (no en código). Cambiar un valor de rango es editar esa entrada; el generador la lee en tiempo de ejecución.

> [!NOTE]
> **Inmutabilidad práctica**
>
> Un ascenso posterior cambia el tag `rango/*` pero no los atributos. El progreso real es el equipo, los aspectos y los vínculos ganados en campaña. Mutación solo vía hito `triple_cero` o `mejora_atributo`.

---

## Fase 4 — Formación

Lo que el combatiente **sabe hacer**. Formación le da lo que exigen su rango y la profesión de su especialidad, para que la hoja salga cumpliendo sus `requires` (ver [sistema-tags.md §6.4](sistema-tags.md#64-sistema-requires)). En cada campo vale el nivel más alto que se le pida, contando los que traiga un título exigido en `otorga`.

> **Entrada:** rango y especialidad, con su profesión (Fase 1). · **Salida:** etiquetas `entrenamiento/*`, `habilidad/*`, `titulo/*` y `profesion/*`.

### 4.1. Entrenamiento (`entrenamiento/*`)

El curso hecho en un campo, que asegura un nivel.

- Un `entrenamiento/<sigla>/<n>` por cada campo exigido, con el nivel pedido.
- Con 25% de probabilidad, un curso más en otro campo, de nivel 1.

### 4.2. Habilidades (`habilidad/*`)

El nivel real en cada campo. Habilita una tirada contra el `atributo_dominante` del campo; no modifica atributos (ver [contratos.md §6](contratos.md)).

Parte del nivel que asegura el curso y se mueve según [habilidad_variacion](../resources/reglas/habilidad_variacion.md): 60% queda igual, 25% sube un nivel, 15% baja uno. El máximo es 3.

- En un campo exigido nunca queda por debajo de lo exigido.
- En el curso extra la variación corre completa: si baja de 1, no deja habilidad.

### 4.3. Profesión y títulos (`profesion/*`, `titulo/*`)

- Los títulos exigidos se agregan a la hoja (`titulo/sacerdote`).
- El tag `profesion/<slug>` y la especialidad se emiten solo si se cumplen. Si alguien fija habilidades a mano y deja de cumplir, los dos tags no se emiten y se dice qué falta.

> **Ejemplo — un médico**
>
> `especialidad/oficio/medico` cita `profesion/medico`, que pide `SA III`. El personaje recibe `entrenamiento/sa/3`, `habilidad/sa/3` y la profesión.

El arma que haga lucir esas habilidades se elige después, en Equipo (Fase 7), de forma coherente con ellas.

---

## Fase 5 — Aspectos

Quién **es** el combatiente bajo presión: su carácter mecánicamente activo. Un **aspecto** declara un paquete de efectos que el motor aplica mientras el personaje lo lleve (ver [contratos.md §5](contratos.md)). Es la fase que le da textura: el veterano que no se quiebra, el cobarde, el terco, el de cólera ciega.

> **Entrada:** afiliación, atributos, formación, edad. · **Salida:** etiquetas `aspecto/*` y `rasgo/*`.

### 5.1. Sorteo de aspectos (`aspecto/*`)

1. Cuota típica: **0–3** aspectos, según configuración por rango.
2. Cada aspecto elegible se pondera por su `peso_narrativo` (1..5) — sugerencia de frecuencia, no probabilidad estricta (ver [sistema-tags.md §6.3](sistema-tags.md)).
3. Se respetan `requires` y `excluye`: por eso esta fase va **después** de Formación — sus precondiciones (habilidades, rango, entrenamiento) ya están en la hoja: `aspecto/tirador` pide `habilidad/em/3`. Y se evita lo incoherente (no se sortea `cobarde` junto a `vanguardia`).
4. **Coherencia con la identidad**: la edad sesga el depósito. Un combatiente de 19 años no saca `aspecto/veterano`; uno de 55, sí lo tiene a tiro.
5. **Sorpresa narrativa**: con baja probabilidad puede caer un aspecto de `origen: narrativo` (siempre positivo, sin `requires`) — el golpe de suerte, el `ojo_de_aguila` (ver [contratos.md §5.4](contratos.md)).

### 5.2. Rasgos físicos (`rasgo/*`)

Marcas observables —cicatrices, tatuajes, constitución— sorteadas con baja cuota. Admiten **huérfanos**: `rasgo/cicatriz_perturbadora` afirma la marca sin explicarla; su origen lo salda la prosa (Fase 8).

### 5.3. Lo que **no** se sortea al nacer

> [!WARNING]
> **Estados de campaña, no de creación**
>
> Estas categorías **no** entran a ningún sorteo de creación — son estados volátiles que se ganan en partida, no se nace con ellos:
> - `salud/*`, `moral/*`, `mental/*` — arrancan limpios (depósitos llenos, sin condiciones).
> - `estado/*` — se fija determinístico a `disponible`.

---

## Fase 6 — Vínculos

Los lazos del personaje: a quién es **leal**, quién es su **aliado**, quién su **némesis**. En *Subordinación y Valor* esto no es decoración: la subordinación —por quién pelea, a quién obedece, a quién traicionaría— es la mitad del nombre del universo. La prosa no puede contar a un combatiente sin saber sus vínculos, por eso esta fase va **antes** del equipo y de la historia.

Las tres son etiquetas **relacionales** de la misma familia: su slug referencia el destino del vínculo (ver [sistema-tags.md §4](sistema-tags.md), [nemesis-y-aliados.md](nemesis-y-aliados.md), [lealtad.md](lealtad.md)). Por eso viven juntas en una sola fase.

> **Entrada:** afiliación (Fase 1), identidad, aspectos. · **Salida:** etiquetas `lealtad/*`, `aliado/*`, `nemesis/*`.

### 6.1. Lealtades (`lealtad/*`)

- **Lealtad de base**: todo combatiente arranca leal a su bando — `lealtad.<faccion>`, determinística desde la facción de Fase 1. Es el piso de la subordinación.
- **Lealtades finas**: el contexto puede sembrar adhesiones más específicas — a un líder (`lealtad.<patente>`), a una subfacción o a un credo (`lealtad.<slug>`). Son opcionales, pero cuando existen pesan más que la lealtad de bando y abren conflicto narrativo (¿obedezco al credo o a la facción?).

### 6.2. Aliados y némesis (`aliado/*` / `nemesis/*`)

- En la generación procedural pura el personaje arranca **sin** `aliado/*` / `nemesis/*` — se ganan en campaña.
- Cuando se siembra un vínculo, se agrega su tag (`aliado.<patente>` / `nemesis.<slug>`) y se registra el hito que lo funda (`formacion_lealtad` / `identificacion_nemesis`), cuya `descripcion` carga la prosa del lazo (ver [historial.md](historial.md)).
- Un némesis del **propio bando** es legítimo (traición personal, vieja deuda): el vínculo no mira la facción, la mira la lealtad. Los vínculos de némesis se siembran solo si el contexto de campaña lo requiere explícitamente.

---

## Fase 7 — Equipo

La **última capa material** antes de la prosa: lo que el combatiente carga. Se decide al final —cuando ya sabemos su rango, su formación y sus vínculos— para que el kit sea coherente con todo lo anterior (a la `especialidad/combate/tirador`, o a quien tiene `habilidad/em/3`, le toca un arma de alcance largo, no un fusil de `rango/recluta`).

> **Entrada:** afiliación (Fase 1) y formación (Fase 4). · **Salida:** etiquetas `equipo/*`.

### 7.1. Ejes del equipo

El equipo se sortea **por eje**, con una cuota por eje definida en configuración — no como una bolsa indiferenciada. Así se garantiza un kit coherente (no tres armas y cero munición):

| Eje | Subcategoría | Cuota típica | Regla |
| :--- | :--- | :--- | :--- |
| Arma principal | `equipo/arma/*` | exactamente 1 | acorde al rango/especialidad/formación (alcance largo para el tirador; fusil básico para el recluta) |
| Utilitario | `equipo/utilitario/*` | 0–N | granadas, botiquín, radio, prismáticos… según especialidad y cuota |
| Vestidura | `equipo/vestidura/*` | 0–1 | uniforme o protección de la subfacción |

### 7.2. Procedimiento

1. Para cada eje, el catálogo filtra el equipo elegible para el rango, facción, subfacción y formación del personaje (respetando `requires`).
2. Cada entrada elegible tiene un `peso` de sorteo declarado (entero; ausente = 1).
3. Se sortea sin reemplazo hasta cubrir la cuota del eje, o hasta agotar elegibles sin conflicto.
4. Las armas declaran `tipo_accion` y `alcance` en el catálogo; el sorteo respeta lo que la especialidad y la habilidad exigen. El `peso` físico (kg) de cada ítem es informativo en creación.

> [!NOTE]
> **El equipo es progreso, no nacimiento fijo**
>
> El equipo cargado al crear es el punto de partida; en campaña se gana, se pierde y se cambia. Por eso vive en `tags[]` como cualquier etiqueta, no en un bloque aparte.

---

## Fase 8 — Prosa por modelo de lenguaje

La **fase final**, y por eso la última: el modelo de lenguaje necesita **todo lo anterior** —afiliación, atributos, formación, aspectos, vínculos, equipo— para escribir una historia que cierre. Con todo fijado, el generador compone un aviso y genera el campo `personaje.historia`. La prosa es donde el personaje **se vuelve alguien**: no repite las etiquetas, las **explica y las ancla**.

> [!IMPORTANT]
> **La prosa carga los datos personales — incluida la procedencia**
>
> `historia` es un string estático, pero generado con un aviso muy específico. Todo el dato personal que no es etiqueta vive acá: de **dónde viene** el personaje (su lugar, su procedencia), por qué tiene la cicatriz, en qué guerra se hizo veterano, cómo aprendió a tirar, qué lo ata a sus lealtades. El aviso obliga a que la prosa **salde la referencia** de los tags subjetivos y huérfanos (ver [sistema-tags.md §2](sistema-tags.md)): el lugar y el pasado quedan en la historia, no en un campo aparte.

- El aviso se compone con todos los datos ya fijados en las fases 1–7.
- La prosa se trata como **borrador volátil** hasta la canonización.
- Al canonizar: `historia` se congela (se persiste tal cual, inmutable desde ese momento). No se regenera ante cambios de etiquetas o atributos.
- La reproducibilidad por semilla **no aplica a la prosa**: dos llamadas con la misma semilla pueden producir textos distintos por variabilidad del modelo. La semilla controla las fases 1–7; la prosa es inherentemente no determinística.

> [!WARNING]
> **Congelado canónico**
>
> Una vez que `canonizado_en` está presente en los metadatos, `historia` no se toca. Cualquier evolución posterior va al `historial[]` como hito narrativo.

---

## Generación por puesto de escuadra

Una **escuadra tipo** es la plantilla de 16 puestos de una facción, en `resources/escuadras/<faccion>.md` (ver [_moc-escuadras.md](../resources/escuadras/_moc-escuadras.md)). Es la matriz para generar una escuadra completa: una hoja por puesto, con la misma semilla para toda la escuadra.

Cada puesto usa la primera vía especial del flujo, el **campo provisto como entrada**:

- **Fase 1 queda fijada por la escuadra y el puesto**: la escuadra fija la subfacción (`subfaccion: ejercito_regular`, la tropa de línea; no se sortea) y el puesto fija facción, rango y especialidad. Un puesto puede declarar su propia `subfaccion`. El mando sale del rango, como siempre.
- **El uniforme sale de las reglas de Cadena de Mando**: toda hoja de un ejército del juego (`faccion.ejercito_rojo`, `faccion.fuerzas_armadas`) sortea su uniforme con [uniforme](../resources/uniforme/pasos.md), con el perfil del puesto que su rango o especialidad ocupa. Cada decisión queda como tag `uniforme.<paso>.<slug>`. Así la API y el juego sortean con las mismas reglas de compatibilidad de prendas. En esas hojas el uniforme reemplaza a la vestidura (`equipo.vestidura.*` no se sortea); arma y utilitario siguen como siempre.
- **Un puesto con `variantes` sortea antes el género** (Fase 2.1, con los pesos de [genero_pesos](../resources/reglas/genero_pesos.md)) y después fija la afiliación de la variante que corresponda. Así, el puesto 6 de la Confederación es un capellán o, si sale mujer, una Hermana de Batalla de la Inquisición. Una variante puede cambiar hasta la facción: la Hermana es `faccion.iglesia` aunque sirva en una escuadra de las Fuerzas Armadas.
- **El resto de las fases corre igual**: identidad, atributos por rango, formación, aspectos, vínculos y prosa.
- **La hoja lleva su puesto**: el tag `cadena_de_mando.{numero}` (ver [sistema-tags](sistema-tags.md)). Canonizada, ocupa ese puesto en el plantel canonizado.

> [!IMPORTANT]
> **Escalafón no es orden de mando**
>
> El **rango** dice el escalafón; el **`orden`** del puesto dice quién manda si cae el de arriba. No siempre coinciden. El oficial criptógrafo de la Confederación tiene escalafón de sargento, pero va séptimo, detrás del capellán: los oficiales criptógrafos tienen prohibido tomar decisiones importantes.

El orden de mando es un dato de la escuadra, no del personaje: la hoja guarda el rango y la especialidad, y el consumidor que necesita el puesto lo lee de la escuadra. La numeración de puestos de un juego concreto (por ejemplo, las 32 identidades de Cadena de Mando) también es del consumidor.

---

## Reproducibilidad por semilla

```
semilla → personaje efímero determinístico
```

- Las fases **1–7** son reproducibles: dada la misma `semilla` (y los campos provistos como entrada), la secuencia de sorteos ponderados produce idéntico resultado.
- La `semilla` se guarda en `metadatos.extras.semilla` durante la vida efímera.
- La **Fase 8 (prosa)** queda fuera: es no determinística por naturaleza del modelo.
- **Al canonizar**: el personaje gana identidad permanente (slug asignado, historia congelada, primer hito registrado). A partir del primer hito la reproducibilidad se pierde: el historial es de solo añadir y la historia no se regenera.

> [!NOTE]
> **Propósito de la semilla**
>
> La semilla sirve para regenerar el mismo borrador (p. ej. previsualizar antes de canonizar, o revertir una edición no confirmada). No es un identificador permanente; no se expone en la API pública.

---

## Resumen del flujo

```
semilla  (+ campos provistos como entrada)
        │
        ▼
[Fase 1] Afiliación   facción → subfacción → rango → mando → especialidad
        │  (catálogo de la documentación SyV; subordinación)
        ▼
[Fase 2] Identidad    género → edad → nombre → sobrenombre
        │  (depósitos en resources/nombres/, restricciones de Fase 1)
        ▼
[Fase 3] Atributos    cuerpo, mente, alma
        │  (tabla rango → atributos, cero azar)
        ▼
[Fase 4] Formación    entrenamiento → habilidades → profesión y títulos
        │  (lo que exigen el rango y la profesión; variación sorteada)
        ▼
[Fase 5] Aspectos     aspecto/* (+ rasgo/*)   ·   estados de campaña NO se sortean
        │  (ponderado por peso_narrativo, sesgado por edad)
        ▼
[Fase 6] Vínculos     lealtad/* (base + finas) → aliado/* → nemesis/*
        │  (etiquetas relacionales; la subordinación del universo)
        ▼
[Fase 7] Equipo       arma → utilitario → vestidura
        │  (última capa material; sorteo por eje, coherente con formación)
        ▼
[Fase 8] Prosa        historia — el LLM ancla lugar, pasado, vínculos y referencias
        │  (usa las fases 1–7; volátil hasta canonización, no determinística)
        ▼
   personaje efímero
        │
   canonización
        │
        ▼
   personaje canónico (slug asignado, historia congelada, semilla descartada)
```
