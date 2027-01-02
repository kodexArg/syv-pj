#!/usr/bin/env python3
"""Coherencia de las compañías tipo: tamaños, totales, mandos y slugs.

    uv run --with pyyaml --with pytest pytest _tools/test_companias.py
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

RESOURCES = Path(__file__).resolve().parents[1] / "resources"
TAMANOS = {3, 7, 11, 16}
PELOTON_MAX = 50


def _frontmatter(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])


ARCHIVOS = sorted((RESOURCES / "companias").glob("*/*.md"))
RANGOS = {
    p.stem: {r["slug"] for r in _frontmatter(p)["rangos"]}
    for p in (RESOURCES / "rangos").glob("*.md")
    if not p.name.startswith("_")
}


def _tamano(escuadra: dict) -> int:
    return sum(q.get("cantidad", 1) for q in escuadra["puestos"])


def _puestos(compania: dict) -> list[dict]:
    jefes = [p["jefe"] for p in compania["pelotones"] if "jefe" in p]
    return jefes + [q for p in compania["pelotones"] for e in p["escuadras"] for q in e["puestos"]]


def _existe(tag: str) -> bool:
    partes = tag.split("/")
    if partes[0] in ("habilidad", "entrenamiento"):
        return (RESOURCES / "catalogos/habilidad" / f"{partes[1]}.md").exists() and partes[2] in "123"
    return partes[0] == "titulo" and (RESOURCES / "catalogos/titulo" / f"{partes[1]}.md").exists()


def test_hay_companias():
    assert ARCHIVOS


@pytest.mark.parametrize("ruta", ARCHIVOS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_compania(ruta: Path):
    c = _frontmatter(ruta)
    assert (c["faccion"], c["slug"]) == (ruta.parent.name, ruta.stem)

    total = 0
    citados = [c["conduce"]]
    for p in c["pelotones"]:
        personas = int("jefe" in p)
        citados += [p["conduce"], p.get("responde_a")]
        for e in p["escuadras"]:
            assert _tamano(e) in TAMANOS, f"{p['nombre']}/{e['nombre']}"
            personas += _tamano(e) * e["veces"]
            citados.append(e.get("responde_a"))
        assert personas <= PELOTON_MAX, p["nombre"]
        total += personas
    assert total == c["total"]

    puestos = _puestos(c)
    assert {x for x in citados if x} <= {q["puesto"] for q in puestos}

    if "depende_de" in c:
        mando = _frontmatter(ruta.with_name("alto_mando.md"))
        assert c["depende_de"] in {q["puesto"] for q in _puestos(mando)}

    propios = {(r.get("faccion", c["faccion"]), r["slug"]) for r in c["rangos_propios"]}
    for faccion, slug in propios:
        assert slug not in RANGOS[faccion], f"{slug} ya está en el catálogo de rangos"
    for q in puestos:
        rango = (q.get("faccion", c["faccion"]), q["rango"])
        assert q["rango"] is None or rango in propios or q["rango"] in RANGOS[rango[0]], q
        assert q["profesion"] is None or (RESOURCES / "profesiones" / f"{q['profesion']}.md").exists(), q
    for x in [*c["rangos_propios"], *puestos]:
        for tag in x.get("requires", {}).get("require_all", []):
            assert _existe(tag), tag


@pytest.mark.parametrize("ruta", ARCHIVOS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_quien_tiene_personaje(ruta: Path):
    """La Plana Mayor entera tiene personaje; en las demás, los puestos clave."""
    c = _frontmatter(ruta)
    assert c["personajes"] == ("todos" if ruta.stem == "alto_mando" else "claves")
    for p in c["pelotones"]:
        assert p.get("jefe", {"clave": True}).get("clave"), p["nombre"]
        for e in p["escuadras"]:
            assert e["puestos"][0].get("clave"), f"{p['nombre']}/{e['nombre']}: quien conduce es clave"


def test_al_jefe_de_escuadra_rojo_no_se_le_pide_instruccion_militar():
    rojas = [q for p in ARCHIVOS if p.parent.name == "ejercito_rojo" for q in _puestos(_frontmatter(p))]
    jefes = [q for q in rojas if q["puesto"] == "Jefe de Escuadra"]
    assert jefes
    for q in jefes:
        assert (q["rango"], q["profesion"], q["lider_revolucionario"]) == (None, None, "exige")
        assert "require_all" not in q["requires"] and set(q["requires"]["atributos"]) == {"mente", "alma"}


def test_las_mismas_companias_en_los_dos_ejercitos():
    por_faccion = {f: {p.stem for p in ARCHIVOS if p.parent.name == f} for f in ("fuerzas_armadas", "ejercito_rojo")}
    assert por_faccion["ejercito_rojo"] - por_faccion["fuerzas_armadas"] == {"rancho"}
    assert not por_faccion["fuerzas_armadas"] - por_faccion["ejercito_rojo"]


def test_el_listado_de_puestos_esta_al_dia():
    import puestos_de_companias

    assert puestos_de_companias.DESTINO.read_text(encoding="utf-8") == puestos_de_companias.armar()


def test_el_comisario_nunca_es_lider_revolucionario():
    rojas = [q for p in ARCHIVOS if p.parent.name == "ejercito_rojo" for q in _puestos(_frontmatter(p))]
    assert {q["lider_revolucionario"] for q in rojas if q["puesto"] == "Comisario"} == {"nunca"}
