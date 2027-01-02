#!/usr/bin/env python3
"""Arma `resources/companias/_puestos.md`: lo que pide cada puesto de las compañías tipo.

Suma lo que piden el rango, la profesión y el puesto, y se queda con el nivel más alto de
cada campo. No se edita a mano el archivo de salida.

    uv run --with pyyaml _tools/puestos_de_companias.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

RESOURCES = Path(__file__).resolve().parents[1] / "resources"
DESTINO = RESOURCES / "companias" / "_puestos.md"
EJERCITOS = {"fuerzas_armadas": "Confederación Argentina", "ejercito_rojo": "Ejército Rojo"}
ORDEN = ["alto_mando", "intendencia", "rancho", "sanitarios", "arsenales", "logistica", "motorizada", "mecanizada"]
ROMANOS = {1: "I", 2: "II", 3: "III"}


def _frontmatter(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])


def _fichas(carpeta: str) -> dict[str, dict]:
    return {p.stem: _frontmatter(p) for p in (RESOURCES / carpeta).glob("*.md") if not p.name.startswith("_")}


RANGOS = {(f, r["slug"]): r for f, fm in _fichas("rangos").items() for r in fm["rangos"]}
PROFESIONES = _fichas("profesiones")
TITULOS = _fichas("catalogos/titulo")


def expandir(compania: dict) -> dict:
    """La compañía con cada escuadra citada por sus pelotones puesta en su lugar."""
    definidas = compania["escuadras"]
    pelotones = [
        {**p, "escuadras": [{**definidas[c["escuadra"]], **c} for c in p["escuadras"]]}
        for p in compania["pelotones"]
    ]
    return {**compania, "pelotones": pelotones}


def companias(faccion: str) -> list[dict]:
    todas = {p.stem: expandir(_frontmatter(p)) for p in (RESOURCES / "companias" / faccion).glob("*.md")}
    return [todas[s] for s in ORDEN if s in todas]


def pide(puesto: dict, compania: dict) -> dict:
    """Rango, profesión y requisitos sumados de un puesto."""
    faccion = puesto.get("faccion", compania["faccion"])
    rango = RANGOS.get((faccion, puesto["rango"]), {})
    profesion = PROFESIONES.get(puesto["profesion"], {})
    niveles: dict[tuple[str, str], int] = {}
    titulos: list[str] = []
    atributos: dict[str, int] = {}
    for fuente in (rango, profesion, puesto):
        requires = fuente.get("requires") or {}
        for tag in requires.get("require_all", []):
            negado = tag.startswith("no:")
            familia, slug, *nivel = tag.removeprefix("no:").split("/")
            if familia == "titulo":
                titulos.append(("nunca " if negado else "") + TITULOS[slug]["nombre"])
            else:
                niveles[familia, slug] = max(niveles.get((familia, slug), 0), int(nivel[0]))
        for atributo, minimo in requires.get("atributos", {}).items():
            atributos[atributo] = max(atributos.get(atributo, 0), minimo)
    campos = lambda familia: [f"{c.upper()} {ROMANOS[n]}" for (f, c), n in niveles.items() if f == familia]
    return {
        "rango": rango.get("nombre"),
        "profesion": profesion.get("nombre"),
        "habilidades": campos("habilidad"),
        "cursos": campos("entrenamiento"),
        "ademas": list(dict.fromkeys(titulos))
        + [f"{a.capitalize()} {n}" for a, n in atributos.items()],
    }


def puestos(compania: dict) -> list[dict]:
    """Cada puesto distinto de la compañía, con cuántos son y lo que pide."""
    filas: dict[tuple, dict] = {}
    for p in compania["pelotones"]:
        sueltos = [(p["jefe"], 1)] if "jefe" in p else []
        for q, veces in sueltos + [(q, e["veces"]) for e in p["escuadras"] for q in e["puestos"]]:
            datos = pide(q, compania)
            clave = (q["puesto"], datos["rango"], datos["profesion"], *map(tuple, (datos["habilidades"], datos["cursos"], datos["ademas"])))
            fila = filas.setdefault(clave, {"puesto": q["puesto"], "cantidad": 0, "clave": bool(q.get("clave")), **datos})
            fila["cantidad"] += q.get("cantidad", 1) * veces
    return list(filas.values())


def armar() -> str:
    L = [
        "---",
        "title: Puestos de las compañías tipo",
        "folder: resources/companias",
        "description: Lo que pide cada puesto de las compañías tipo de los dos ejércitos, con su rango, su profesión, sus habilidades y sus cursos.",
        "tags:",
        "  - entidad/guia",
        "---",
        "",
        "# Puestos de las compañías tipo",
        "",
        "Cada puesto de las [compañías tipo](_moc-companias.md), con lo que pide: se suma lo del rango, lo de la profesión y lo propio del puesto. Lo arma `_tools/puestos_de_companias.py`; no se edita a mano.",
        "",
        "- **Habilidades** es el nivel real en cada [campo](../catalogos/habilidad/_moc-habilidades.md): I ayuda, II ejerce, III dirige.",
        "- **Cursos** es el entrenamiento hecho: la Academia Militar, la carrera o el curso de la función.",
        "- **Además** reúne títulos y mínimos de atributo.",
        "- **En negrita**, los puestos clave: llevan nombre propio y siempre tienen personaje. En la Plana Mayor tienen personaje todos.",
        "",
    ]
    celda = lambda xs: " · ".join(xs) if xs else "—"
    for faccion, ejercito in EJERCITOS.items():
        L += [f"## {ejercito}", ""]
        for c in companias(faccion):
            L += [f"### [{c['nombre']}]({faccion}/{c['slug']}.md) — {c['total']} personas", "", f"Estado: {c['estado']}.", ""]
            L += ["| Puesto | Son | Rango | Profesión | Habilidades | Cursos | Además |", "|---|---:|---|---|---|---|---|"]
            for f in puestos(c):
                nombre = f"**{f['puesto']}**" if f["clave"] else f["puesto"]
                L.append(f"| {nombre} | {f['cantidad']} | {f['rango'] or '—'} | {f['profesion'] or '—'} | {celda(f['habilidades'])} | {celda(f['cursos'])} | {celda(f['ademas'])} |")
            L.append("")
    return "\n".join(L)


if __name__ == "__main__":
    DESTINO.write_text(armar(), encoding="utf-8")
    sys.stdout.write(f"{DESTINO}\n")
