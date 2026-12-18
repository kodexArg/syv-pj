#!/usr/bin/env python3
"""Import the Cadena de Mando uniform rules from Godot into `resources/uniforme/` (YAML).

One-shot, deterministic migration: after it runs, `resources/uniforme/` is the single
source of truth and the game regenerates its GDScript from it. Kept so the mapping
GDScript -> YAML stays auditable (and testable: `test_uniforme_desde_godot.py`).

Historical: the game now generates its GDScript from `resources/uniforme/`, so this importer
no longer runs against current Godot sources. Edit the YAML directly.

Usage (as it ran): uv run --with pyyaml python _tools/uniforme_desde_godot.py <cadena-de-mando repo>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "resources" / "uniforme"

TELAS = [
    ("verde_oliva", "Verde oliva"),
    ("negro", "Negro"),
    ("caqui", "Caqui"),
    ("marron", "Marrón"),
    ("mostaza", "Mostaza"),
    ("gris_verdoso", "Gris verdoso"),
    ("gris", "Gris"),
    ("azul_marino", "Azul marino"),
    ("blanco", "Blanco"),
]
PELO_COLORES = ["negro", "castano_oscuro", "castano", "castano_claro", "rubio", "canoso"]
# Colors syv-pj needs that Godot did not have at import time (index, slug, hex).
PELO_EXTRA = [(6, "pelirrojo", "#8e3b1f")]
# Steps whose value comes from elsewhere in syv-pj or only feeds Godot's render.
# Which Godot post profile a sheet wears, by its tags (first match wins; else "Soldado").
# Mirrors the squad posts: a person carries the uniform of the post their rank/specialty fills.
PERFIL = {
    "Rojo": [
        ("rango/lider_revolucionario", "Sargento"),
        ("rango/comisario", "Cabo Primero"),
        ("rango/cabo", "Cabo"),
        ("especialidad/oficio/logistica", "Estafeta"),
        ("especialidad/combate/artillero", "Apuntador"),
        ("especialidad/oficio/medico", "Capellán"),
        ("rango/tecnico_voluntario", "Criptógrafo"),
    ],
    "Confederación": [
        ("rango/sargento", "Sargento"),
        ("rango/cabo_primero", "Cabo Primero"),
        ("rango/cabo", "Cabo"),
        ("especialidad/oficio/estafeta", "Estafeta"),
        ("especialidad/combate/apuntador", "Apuntador"),
        ("rango/capellan", "Capellán"),
        ("rango/hermano", "Capellán"),
        ("rango/oficial_criptografo", "Criptógrafo"),
    ],
}
FUERA_DEL_UNIFORME = {"puesto", "piel", "rostro", "sexo", "color_pelo", "equipo"}


def _const_block(text: str, name: str) -> str:
    """The literal after `const NAME ... :=` up to its matching bracket."""
    m = re.search(rf"^const {name}\b[^=]*:?=\s*", text, re.M)
    if not m:
        raise KeyError(name)
    start = m.end()
    opener = text[start]
    closer = {"{": "}", "[": "]"}[opener]
    depth = 0
    for i in range(start, len(text)):
        if text[i] == opener:
            depth += 1
        elif text[i] == closer:
            depth -= 1
            if depth == 0:
                return text[start : i + 1]
    raise ValueError(name)


def _eval(literal: str, names: dict) -> object:
    src = re.sub(r"\btrue\b", "True", literal)
    src = re.sub(r"\bfalse\b", "False", src)
    src = re.sub(r'Color\(("[^"]*")\)', r"\1", src)
    src = re.sub(r"Color\([^)]*\)", "None", src)
    src = re.sub(r"\b(Constantes|ConstantesAspecto|Pelo|Equipo|Vestuario)\.", "", src)
    return eval(src, {"__builtins__": {}}, names)  # noqa: S307 — trusted local source


def importar(game: Path) -> dict[str, dict]:
    aspecto = (game / "mundo/constantes-aspecto.gd").read_text()
    pelo = (game / "mundo/constantes-pelo.gd").read_text()
    reglas = (game / "cliente/recursos/aspecto/uniforme/reglas.gd").read_text()

    names: dict = {}
    for n in ("TELAS_PANTALON", "TELAS_TORSO", "TELAS_CHALECO", "CALZAS", "PONCHO_NINGUNO"):
        names[n] = _eval(_const_block(aspecto, n), names)
    for n in ("PEINADOS", "PESOS", "COLORES"):
        names[n] = _eval(_const_block(pelo, n), names)
    telas_hex = _eval(_const_block(aspecto, "TELAS"), names)
    names["LUGARES"] = []
    for n in ("PUESTOS", "PUESTO_POR_NUMERO", "INSIGNIA_POR_PUESTO", "EJERCITOS"):
        names[n] = _eval(_const_block(aspecto, n), names)

    pasos = []
    for paso in _eval(_const_block(reglas, "PASOS"), names):
        if paso["nombre"] in FUERA_DEL_UNIFORME:
            continue
        if "nombres_de" in paso:
            paso["opciones"] = {p["nombre"]: 1 for p in paso.pop("nombres_de")}
        if paso.get("tipo") == "por_puesto":
            paso.pop("tabla")
        pasos.append(paso)

    return {
        "pasos": {
            "title": "Uniforme — pasos del sorteo",
            "tags": ["regla", "regla/uniforme"],
            "clave": "uniforme_pasos",
            "telas": [
                {"indice": i, "slug": s, "nombre": n, "color": f"#{telas_hex[i]}"} for i, (s, n) in enumerate(TELAS)
            ],
            "pelo_colores": [
                {"indice": i, "slug": s, "color": f"#{names['COLORES'][i]}"} for i, s in enumerate(PELO_COLORES)
            ]
            + [{"indice": i, "slug": s, "color": c} for i, s, c in PELO_EXTRA],
            "pelo_pesos": names["PESOS"],
            "insignia_por_puesto": names["INSIGNIA_POR_PUESTO"],
            "puestos_genericos": names["PUESTOS"],
            "puesto_por_numero": names["PUESTO_POR_NUMERO"],
            "pasos": pasos,
        },
        "rojo": {
            "title": "Uniforme — Ejército Rojo",
            "tags": ["regla", "regla/uniforme", "faccion/ejercito_rojo"],
            "clave": "uniforme_rojo",
            "ejercito": "Rojo",
            "perfil": [{"tag": t, "puesto": p} for t, p in PERFIL["Rojo"]],
            "faccion": "ejercito_rojo",
            **names["EJERCITOS"]["Rojo"],
        },
        "confederacion": {
            "title": "Uniforme — Confederación",
            "tags": ["regla", "regla/uniforme", "faccion/fuerzas_armadas"],
            "clave": "uniforme_confederacion",
            "ejercito": "Confederación",
            "perfil": [{"tag": t, "puesto": p} for t, p in PERFIL["Confederación"]],
            "faccion": "fuerzas_armadas",
            **names["EJERCITOS"]["Confederación"],
        },
    }


CUERPOS = {
    "pasos": (
        "# Uniforme — pasos del sorteo\n\n"
        "Fuente única de las reglas de uniforme de **Cadena de Mando**. La API (`syv-pj-api`) y el "
        "juego (`cadena-de-mando`, que genera su GDScript desde acá) sortean con estas mismas reglas.\n\n"
        "- **`pasos`** se recorren en orden. Cada paso sortea una opción con sus pesos. Un paso con `si` "
        "solo corre si las decisiones previas cumplen la condición.\n"
        "- **El perfil** del ejército (`base`, y encima el del `puesto`) reemplaza los pesos del paso. "
        "Sin ejército conocido rigen los `puestos_genericos`.\n"
        "- **`reglas`** del paso y del ejército se aplican después, en orden: `pesos` pisa pesos, "
        "`prohibe` pone en 0 y `solo` deja en 0 todo lo demás.\n"
        "- **Todo en 0**: cae en la primera opción con pieza (fuera de `sin_pieza`).\n"
        "- **`lista`** sortea cada opción por separado, con su peso como porcentaje.\n"
        "- **`por_puesto`** toma `insignia_por_puesto`, con `defecto` si el puesto no figura.\n"
        "- **Telas y color de pelo** son índices de Godot; `telas` y `pelo_colores` les dan nombre y "
        "color (`#rrggbb`), y el juego genera sus paletas desde acá. `pelo_colores` traduce también el "
        "tag `pelo.*` de la hoja. La hoja guarda cada decisión como tag `uniforme.<paso>.<slug>`.\n\n"
        "Fuera del uniforme: `piel`, `pelo` (color) y el sexo salen del fenotipo de la hoja; "
        "`rostro` y `equipo` son del render del juego.\n"
    ),
    "rojo": "# Uniforme — Ejército Rojo\n\nPerfil de uniforme del Ejército Rojo: `base`, `puestos` y `reglas`. `perfil` elige el puesto cuyo uniforme lleva la hoja, por su primer tag que coincida (si ninguno, `Soldado`). Ver [pasos](pasos.md).\n",
    "confederacion": "# Uniforme — Confederación\n\nPerfil de uniforme de la Confederación: `base`, `puestos` y `reglas`. `perfil` elige el puesto cuyo uniforme lleva la hoja, por su primer tag que coincida (si ninguno, `Soldado`). Ver [pasos](pasos.md).\n",
}


def escribir(datos: dict[str, dict], dest: Path = DEST) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for nombre, front in datos.items():
        body = yaml.safe_dump(front, allow_unicode=True, sort_keys=False, width=100)
        (dest / f"{nombre}.md").write_text(f"---\n{body}---\n{CUERPOS[nombre]}")


if __name__ == "__main__":
    escribir(importar(Path(sys.argv[1])))
