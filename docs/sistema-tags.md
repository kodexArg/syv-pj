---
title: "Sistema de Tags"
tags:
  - syv/pj/docs
  - syv/tags
aliases:
  - Sistema de Tags
  - sistema-tags
---

# Sistema de Tags

> [!NOTE]
> **Propósito**
>
> Este documento describe el sistema de tags de syv-pj: qué es un tag, cómo se escribe, cómo se estructura su entrada en el catálogo y cómo se extiende sin migración.
> En este documento se habla con frecuencia de [contratos](contratos.md). Bien: las habilidades son, en esencia, tags.
> La relación entre los tags de la hoja y las entidades del universo es absolutamente lineal e intencional.
---

## §1 — Mecánica universal del tag

Un **tag** es la unidad atómica del esquema. Es un identificador discreto que se aplica a un personaje y comunica una cosa concreta: una habilidad ganada, un estado de pánico, un fusil al hombro, una lealtad jurada, una cicatriz en la mejilla.

> [!TIP]
> **Regla rectora**
>
> Todo lo que es discreto y no es identidad, atributo, prosa o auditoría **es un tag**. Sin excepciones: incluso los vínculos personales —aliados y némesis— son tags. Ver [§5 — Categorías relacionales: `aliado` y `nemesis`](#5--categorías-relacionales-aliado-y-nemesis) y [nemesis-y-aliados.md](nemesis-y-aliados.md).

Esta regla es expansiva por diseño. El sistema no predice los tipos de tag que existirán; provee una notación plana y declarativa para que cualquier hecho futuro encaje sin migración.

**Lo que NO es un tag:**

- `identidad` — slug opaco, nombre, sobrenombre, especialidad, género, edad.
- `atributos` — `cuerpo`, `mente`, `alma`. Magnitudes numéricas persistidas.
- `historia` — prosa biográfica.
- `historial` — eventos temporales estructurados (de solo añadir).
- `metadatos` — marcas de tiempo de auditoría.
- `extras` — diccionario libre para clientes externos.

**Lo que SÍ es un tag:**

- `habilidad/*`
- `aspecto/*`
- `entrenamiento/*`
- y muchos otros más
  
---

## §2 — Notación barra

Un tag se escribe como cadena única: `<categoria>/<slug>`.

También es perfectamente válido `<slug>`

En raras excepciones, se recurre al tercer segmento `<categoria>/<parent>/<slug>`.

En `habilidad` y `entrenamiento` el tercer segmento es el **nivel**: `<categoria>/<sigla>/<n>`, con la sigla del campo en minúscula y `n` igual a 1, 2 o 3. `habilidad/em/2` es nivel 2 en el campo `em`; en prosa se abrevia `EM II`.

- El **primer segmento** es la categoría (eje semántico mayor):
	- `habilidad/*`
	- `aspecto/*`
	- `equipo/*`
	- ...
- Los **segmentos intermedios** son subcategorías anidadas, usualmente el segmento intermedio es el slug del tag padre.
- El **último segmento** es el slug específico.
	- `rasgo/cicatriz_quemadura`
	- `arma/pistola_9mm`

**Reglas del slug de tag:** minúsculas, guiones bajos como único separador, sin acentos, sin espacios, sin caracteres especiales. Ejemplos: `pistola`, `precision`, `ejercito_rojo`, `lider_de_escuadra`.

> [!IMPORTANT]
> **Asimetría de slugs**
>
> El slug de tag es **legible por diseño**. El slug de personaje (`identidad.slug`) es la antítesis: patente opaca `^[A-Z0-9]{8}$` (ej. `K9F2H3M4`), inmutable y no semántica. No confundir.

**Prohibido multiconjunto:** `tags[]` no puede funcionar como un multiconjunto. Por ejemplo, tres `equipo/utilitario/cargador` **NO** significan tres cargadores físicos; el motor se queda con el último valor (que deberá estar en la referencia del tag, o será `vacío`).

Con los niveles vale lo mismo: hay un solo tag `habilidad` por campo y un solo tag `entrenamiento` por campo, el más alto.

**Huérfanos:** se invita a dejar tags huérfanos con conceptos que pueden llenarse luego, cuando el tag es suficientemente comunicativo, como "aspecto/cicatriz_perturbadora". Otro ejemplo más feliz de tags huérfanos: `aspecto/personal/pianista`, y no sabremos qué tan bueno es hasta que creemos la referencia del tag en la historia del personaje; es decir, un tag subjetivo.

**Resolución contra el catálogo:** el parser troza el tag por `/` y mapea segmentos a directorios. `arma/pistola_9mm` resuelve a `tags/arma/pistola_9mm.yaml`. La barra es deliberada: la jerarquía del dominio y la del catálogo en disco son una sola — el tag anida en el árbol exactamente como anida en el catálogo.

El nivel es la excepción: no abre archivo. `habilidad/em/2` y `entrenamiento/em/2` resuelven a la misma entrada, la del campo [`em`](../resources/catalogos/habilidad/em.md).

---

## §3 — Categorías de referencia

Las categorías curadas a la fecha. La tabla es **ilustrativa, no exhaustiva**: por el principio abierto/cerrado, el universo de tags es **abierto e infinito** — el sistema acepta categorías nuevas sin migración ni rupturas (ver [§7 — Extensibilidad](#7--extensibilidad)). Son puntos de referencia, no menú restrictivo.

| Categoría | Significado |
|---|---|
| `faccion` | Pertenencia macro (bando). |
| `subfaccion` | Grupo militar o político subordinado a una facción. |
| `rango` | Designación operativa jerárquica de campo. |
| `mando` | Capacidad de mando (extra al rango) dentro de la facción. |
| `estado` | Disponibilidad operativa. Exactamente uno por personaje. |
| `salud` | Estado físico actual. Acumulable. |
| `moral` | Estado anímico actual. Acumulable. |
| `mental` | Estado de concentración actual. Acumulable. |
| `rasgo` | Rasgo físico observable y **sin efecto** (cicatriz, tatuaje, constitución). Si tiene peso mecánico es un `aspecto`, no un `rasgo` (ver [contratos](contratos.md)). |
| `aspecto` | Identidad mecánicamente activa. Ver [contratos](contratos.md). |
| `habilidad` | Nivel real en un campo: `habilidad/<sigla>/<n>`. Un solo tag por campo. Habilita la tirada contra el atributo dominante del campo. Los [doce campos](../resources/catalogos/habilidad/_moc-habilidades.md) y sus niveles: ver [contratos](contratos.md). |
| `entrenamiento` | Curso hecho en un campo: `entrenamiento/<sigla>/<n>`. Asegura ese nivel. Un solo tag por campo, el más alto. |
| `titulo` | [Título](../resources/catalogos/titulo/_moc-titulos.md) que se tiene o no se tiene; lo da una institución o un pueblo. La condición religiosa es un título. |
| `profesion` | [Profesión](../resources/profesiones/_moc-profesiones.md): lo que el personaje sabe. Es el único perfil con requisitos de oficio. |
| `ascendencia` | Ascendencia visible (`caucasica`, `latina`, `negra`). Solo apariencia: sin efecto mecánico. Exactamente una o ninguna. |
| `piel` | Tono de piel (`muy_clara`, `clara`, `oliva`, `morena`), derivado de la ascendencia. Solo apariencia. |
| `pelo` | Color de pelo natural (`rubio`, `castano`, `negro`…), derivado de la ascendencia. Solo apariencia. |
| `efecto` | Bloque estructurado referenciable por otros tags. |
| `equipo` | Equipo cargado. Subcategorías: `arma`, `utilitario`, `vestidura`. |
| `especialidad` | El puesto o función (lo que *hace* hoy: fusilero, médico, inquisidor…). No pide nada propio: cita una `profesion`. Subcategorías: `oficio`, `jerarquia`, `narrativo`, `combate`. La vocación de pertenencia la da el `rango`. |
| `uniforme` | Uniforme de Cadena de Mando, en forma `uniforme.{paso}.{slug}` (`uniforme.torso.camisa`, `uniforme.color_torso.negro`). Lo sortean las reglas de [uniforme](../resources/uniforme/pasos.md) en las hojas de los ejércitos del juego, donde reemplaza a `equipo.vestidura`. Uno por paso, salvo `accesorios`. |
| `cadena_de_mando` | Puesto que ocupa el personaje en el plantel de Cadena de Mando, en forma plana `cadena_de_mando.{numero}` (`1`–`32`). El número ya dice el ejército y el puesto (ver [reglas/cadena_de_mando](../resources/reglas/cadena_de_mando.md)). Exactamente uno o ninguno. |
| `lealtad` | Lealtad vigente. Apunta a cualquier entidad (facción, subfacción, grupo, religión, personaje…). Ver [§4 — Categoría relacional: `lealtad`](#4--categoría-relacional-lealtad). |
| `aliado` | Vínculo de alianza vigente. Apunta a personaje, facción, subfacción o grupo. Ver [§5 — Categorías relacionales: `aliado` y `nemesis`](#5--categorías-relacionales-aliado-y-nemesis). |
| `nemesis` | Enemistad vigente. Mismo destino que `aliado`, sin restricción de bando. Ver [§5 — Categorías relacionales: `aliado` y `nemesis`](#5--categorías-relacionales-aliado-y-nemesis). |

El motor acepta tags fuera del canon. La coherencia la sostiene la curaduría, no la integridad referencial. La excepción es `requires` en `rango`, `profesion` y `titulo`, que es condición dura ([§6.4](#64-sistema-requires)).

---

## §4 — Categoría relacional: `lealtad`

`lealtad` codifica un vínculo de adhesión vigente, en forma **plana** `lealtad.{slug}`. El slug es una **referencia** al destino —facción, subfacción, grupo, religión o incluso otro personaje (por su patente)—, no un slug libre; sin segmento intermedio que anuncie el tipo. No tiene entradas propias en el catálogo: la resolución apunta al catálogo de la entidad referida.

Misma mecánica que `aliado` / `nemesis` (§5). Detalle en [lealtad.md](lealtad.md).

---

## §5 — Categorías relacionales: `aliado` y `nemesis`

Los vínculos personales **son tags relacionales**, de la misma familia que `lealtad` (§4). `aliado/*` codifica una alianza vigente; `nemesis/*`, una enemistad vigente. Su slug es una **referencia** al destino del vínculo:

```
aliado.{slug}     →  personaje (patente), facción, subfacción o grupo
nemesis.{slug}    →  ídem, sin restricción de bando
```

A diferencia de `lealtad` —que solo apunta a entidades de catálogo— estos pueden apuntar también a **otro personaje**, por su patente (`aliado/K9F2H3M4`). La referencia carga el identificador literal del destino: patente opaca para personajes, slug legible para entidades de catálogo (la asimetría de §2).

**La prosa del vínculo no vive en el tag.** El tag afirma la relación; la **cuenta** el hito que la formó (`formacion_lealtad` / `identificacion_nemesis`) en el [historial.md](historial.md). Así el vínculo se cuenta y se filtra como cualquier tag, sin perder su textura narrativa.

> [!NOTE]
> **Detalle completo en su propio documento**
>
> Esta sección fija solo el contrato del tag. El porqué del cambio, los tipos de destino, el ciclo de vida y la división tag/hito viven en [nemesis-y-aliados.md](nemesis-y-aliados.md).

---

## §6 — Campos del archivo de catálogo

Cada tag canónico o emergente tiene una entrada en el catálogo. Cuatro campos son siempre obligatorios; el resto es condicional u opcional y se declara solo si suma información real.

### 6.1. Campos obligatorios siempre

```yaml
slug:
  tipo: string
  regla: Último segmento del tag. Minúsculas + guion bajo, sin acentos.

nombre:
  tipo: string
  regla: Nombre legible, 1-3 palabras, sin slugificar.
  proposito: Lo que la vista muestra como tag.

categoria:
  tipo: string
  regla: Primer segmento del tag. Solo la raíz; `subcategoria` lleva el intermedio.

descripcion:
  tipo: string
  regla: 1-3 frases canónicas sobre el significado del tag.
```

Las fichas de `especialidad` y `profesion` llevan el tag completo en `slug` y la descripción en el cuerpo.

### 6.2. Campos obligatorios condicionales

Obligatorios solo cuando la categoría lo demanda:

```yaml
subcategoria:
  obligatorio_si: categoria ∈ {equipo, especialidad}

requires:
  obligatorio_si: categoria = profesion
  uso: Lo que exige el oficio. Ver §6.4.

sigla:
  obligatorio_si: categoria = habilidad
  uso: Sigla del campo en mayúscula (EM). En el tag va en minúscula.

niveles:
  obligatorio_si: categoria = habilidad
  uso: Nombre legible de cada nivel (1, 2, 3).

atributo_dominante:
  obligatorio_si: categoria = habilidad
  enum: [cuerpo, mente, alma]

profesion:
  obligatorio_si: categoria = especialidad (salvo sin_especialidad)
  tipo: tag profesion/*
  uso: La profesión que el puesto exige.

lo_da:
  obligatorio_si: categoria = titulo
  uso: Quién otorga el título, en prosa.

peso:
  obligatorio_si: categoria = equipo
  tipo: int (0..50 kg)

efecto:
  obligatorio_si: >
    categoria = aspecto (salvo que declare trigger en su lugar)
    o categoria = efecto
  uso: >
    Lista de modificadores estructurados. Cada uno con `objetivo` (attr.* / stat.*),
    un valor (`mod` entero o `pct` porcentaje) y una `nota` opcional. Ver contratos.md.

equipo_arma.tipo_accion:
  obligatorio_si: subcategoria = arma
  enum: [cerrojo, semiauto, automatico, cuerpo_a_cuerpo]

equipo_arma.alcance:
  obligatorio_si: subcategoria = arma
  enum: [corto, medio, largo]

subfaccion/faccion_padre:
  obligatorio_si: categoria = subfaccion
  tipo: tag faccion/* o lista de tags faccion/* (subfacción compartida, p. ej. ejercito_regular)
```

### 6.3. Campos opcionales

Declaralos solo si aportan información real:

```yaml
origen:
  enum: [canon, emergente, custom]
  default: emergente

requires:
  uso: Precondiciones del tag. Obligatorio en profesion (§6.2). Ver §6.4.

otorga:
  uso: Solo en titulo. Niveles (habilidad/<sigla>/<n>) que vienen con el título.

excluye:
  uso: Tags incompatibles con este. Simétrico al prefijo no: de requires.

tags_relacionados:
  uso: Tags que típicamente acompañan a este. Informativo, no normativo.

peso_narrativo:
  tipo: int (1..5)
  uso: Sugerencia al sorteador sobre frecuencia apropiada. No es probabilidad estricta.

metadatos:
  campos: [version_introducida, creado_en, ultima_actualizacion]
```

### 6.4. Sistema `requires`

El bloque `requires` declara qué necesita un personaje para portar un tag. Tiene tres subbloques combinables:

```yaml
require_all:
  semantica: El personaje debe tener TODOS estos tags.

require_any:
  semantica: Basta con UNO de estos tags. Opcional.

atributos:
  semantica: Mínimos de cuerpo, mente o alma. Opcional.
```

**Niveles:** una entrada `habilidad/<sigla>/<n>` o `entrenamiento/<sigla>/<n>` se cumple con nivel **mayor o igual** a `n`: quien tiene `habilidad/em/3` cumple `habilidad/em/2`. El resto de las entradas se cumple con el tag exacto.

**Modificador NOT:** prefijá cualquier entrada con `"no:"` para invertir la condición. Es una cadena con prefijo literal — consultable con `startswith("no:")`, obvio a la lectura humana.

```yaml
# Un rango: condición dura
requires:
  require_all:
    - habilidad/em/1
    - habilidad/md/2
  atributos:
    mente: 5
```

```yaml
# Sintaxis de require_any y no:
requires:
  require_all:
    - no:estado/baja
  require_any:
    - especialidad/combate/tirador
    - habilidad/em/3
```

> [!IMPORTANT]
> **Dónde es condición dura**
>
> En `rango`, `profesion` y `titulo` el tag se porta solo si el `requires` se cumple, lo otorgue el azar, la historia o una mano. Cumplirlo no lo asigna: lo asignan la historia o el azar.
>
> Una `especialidad` se porta solo si se porta la `profesion` que declara su ficha. La ficha es la del pool del personaje: la misma especialidad declara casi siempre la misma profesión, salvo `especialidad/oficio/medico`, que en la tropa es un Enfermero.
>
> En `aspecto` y `equipo`, `requires` es documentación ejecutable: el generador lo respeta y nada más.

**Los aspectos de origen narrativo no usan `requires`.** Son recompensas otorgadas al azar; no tienen depósito por rango ni precondiciones. Ver [contratos](contratos.md).

---

## §7 — Extensibilidad

El catálogo es **andamiaje, no jaula**. Tres ejes de extensión sin permiso ni migración:

1. **Nuevos valores dentro de una categoría existente** — `aspecto/pulso_firme`, `rasgo/cicatriz_quemadura`. Entran con `origen: emergente` la primera vez.
2. **Nuevas subcategorías dentro de una familia** — `equipo/montura/caballo_criollo` agrega un nivel a `equipo/*`. El día que aparezca el primer caso real, no antes.
3. **Categorías nuevas enteras** — `oficio_civil.herrero`, `vicio.fuma`, `mascota.perro_pastor`. El analizador solo necesita el primer segmento para enrutar.

**Garantía:** un tag desconocido no rompe la hoja.

**Regla de espera:** no se anticipan plantillas para tipos de tag que aún no existen. El catálogo crece por curaduría ante necesidades reales, no por especulación.

---

## §8 — Efectos y disparadores en el catálogo

Los efectos mecánicos de un tag se declaran de dos maneras según su naturaleza:

**Efecto pasivo / permanente (inline):** mientras el personaje tenga el tag, el efecto está activo. Se declara en el campo `efecto` a nivel raíz, como lista de modificadores estructurados.

```yaml
efecto:
  - objetivo: stat.iniciativa
    mod: +2
  - objetivo: stat.moral
    mod: +1
```

**Efecto reactivo / disparado (trigger):** el efecto se aplica ante un evento en partida. Se declara en un bloque `trigger` con `trigger-action` apuntando a entradas del catálogo `efecto.*`.

```yaml
trigger:
  evento: chequeo_moral
  condicion: fallado
  probabilidad: "50%"
  trigger-action:
    - efecto.panico_momentaneo
```

> [!TIP]
> **Vocabulario canónico de efectos**
>
> El campo `objetivo` de cada modificador apunta a una variable en notación punto:
> - Atributos base: `attr.cuerpo`, `attr.mente`, `attr.alma`
> - Estadísticas calculadas: `stat.iniciativa`, `stat.moral`, `stat.fatiga`, `stat.movimiento`, `stat.estress`, `stat.sanar`, `stat.percepcion`
>
> El valor va en `mod` (delta entero) o `pct` (porcentaje). Un campo opcional `condicion` (palabra clave) restringe cuándo cuenta el modificador; `nota` es opcional.
> Ver [contratos](contratos.md) para la forma completa y [atributos](atributos.md) para la mecánica de cada variable.
