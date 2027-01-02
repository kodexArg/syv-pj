#!/usr/bin/env python3
"""Coherencia de las compañías tipo: tamaños, totales, mandos y slugs.

    uv run --with pyyaml --with pytest pytest _tools/test_companias.py
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from puestos_de_companias import expandir

RESOURCES = Path(__file__).resolve().parents[1] / "resources"
TAMANOS = {3, 7, 11, 16}
PELOTON_MAX = 50


def _frontmatter(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])


CLAVES = {
    "compania": {"title", "slug", "nombre", "faccion", "numero", "total", "conduce", "depende_de", "personajes", "tags",
                 "estado", "falta_confirmar", "escuadras", "pelotones"},
    "peloton": {"nombre", "conduce", "responde_a", "jefe", "escuadras"},
    "escuadra": {"nombre", "responde_a", "puestos"},
    "cita": {"escuadra", "veces"},
    "puesto": {"puesto", "cantidad", "rango", "faccion", "profesion", "clave", "requires", "a_cargo", "hace"},
}


def _compania(path: Path) -> dict:
    return expandir(_frontmatter(path))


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
    partes = tag.removeprefix("no:").split("/")
    if partes[0] in ("habilidad", "entrenamiento"):
        return (RESOURCES / "catalogos/habilidad" / f"{partes[1]}.md").exists() and partes[2] in "123"
    return partes[0] == "titulo" and (RESOURCES / "catalogos/titulo" / f"{partes[1]}.md").exists()


@pytest.mark.parametrize("ruta", ARCHIVOS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_forma_del_archivo(ruta: Path):
    """Solo claves conocidas, cada escuadra definida una vez y citada, y el estado dicho."""
    c = _frontmatter(ruta)
    assert set(c) <= CLAVES["compania"]
    definidas = list(c["escuadras"].values())
    assert all(a != b for i, a in enumerate(definidas) for b in definidas[:i]), "escuadra repetida"
    assert {x["escuadra"] for p in c["pelotones"] for x in p["escuadras"]} == set(c["escuadras"])
    for p in c["pelotones"]:
        assert set(p) <= CLAVES["peloton"]
        assert all(set(x) == CLAVES["cita"] for x in p["escuadras"])
    for e in definidas:
        assert set(e) <= CLAVES["escuadra"]
    for q in [p["jefe"] for p in c["pelotones"] if "jefe" in p] + [q for e in definidas for q in e["puestos"]]:
        assert set(q) <= CLAVES["puesto"], q
    assert c["estado"] in ("aprobada", "propuesta")
    assert bool(c["falta_confirmar"]) == (c["estado"] == "propuesta")


def test_hay_companias():
    assert ARCHIVOS


@pytest.mark.parametrize("ruta", ARCHIVOS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_compania(ruta: Path):
    c = _compania(ruta)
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
        mando = _compania(ruta.with_name("alto_mando.md"))
        assert c["depende_de"] in {q["puesto"] for q in _puestos(mando)}

    for q in puestos:
        assert q["rango"] is None or q["rango"] in RANGOS[q.get("faccion", c["faccion"])], q
        assert q["profesion"] is None or (RESOURCES / "profesiones" / f"{q['profesion']}.md").exists(), q
    for x in puestos:
        for tag in x.get("requires", {}).get("require_all", []):
            assert _existe(tag), tag


@pytest.mark.parametrize("ruta", ARCHIVOS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_quien_tiene_personaje(ruta: Path):
    """La Plana Mayor entera tiene personaje; en las demás, los puestos clave."""
    c = _compania(ruta)
    assert c["personajes"] == ("todos" if ruta.stem == "alto_mando" else "claves")
    for p in c["pelotones"]:
        assert p.get("jefe", {"clave": True}).get("clave"), p["nombre"]
        for e in p["escuadras"]:
            assert e["puestos"][0].get("clave"), f"{p['nombre']}/{e['nombre']}: quien conduce es clave"


def test_al_jefe_de_escuadra_rojo_no_se_le_pide_instruccion_militar():
    rojas = [q for p in ARCHIVOS if p.parent.name == "ejercito_rojo" for q in _puestos(_compania(p))]
    jefes = [q for q in rojas if q["puesto"] == "Jefe de Escuadra"]
    assert jefes
    for q in jefes:
        assert (q["rango"], q["profesion"]) == (None, None)
        assert q["requires"]["require_all"] == ["titulo/lider_revolucionario"]
        assert set(q["requires"]["atributos"]) == {"mente", "alma"}


def test_las_mismas_companias_en_los_dos_ejercitos():
    por_faccion = {f: {p.stem for p in ARCHIVOS if p.parent.name == f} for f in ("fuerzas_armadas", "ejercito_rojo")}
    assert por_faccion["ejercito_rojo"] - por_faccion["fuerzas_armadas"] == {"rancho"}
    assert not por_faccion["fuerzas_armadas"] - por_faccion["ejercito_rojo"]


def test_el_listado_de_puestos_esta_al_dia():
    import puestos_de_companias

    assert puestos_de_companias.DESTINO.read_text(encoding="utf-8") == puestos_de_companias.armar()


def test_el_comisario_nunca_es_lider_revolucionario():
    rojas = [q for p in ARCHIVOS if p.parent.name == "ejercito_rojo" for q in _puestos(_compania(p))]
    comisarios = [q for q in rojas if q["puesto"] == "Comisario"]
    assert comisarios
    assert all("no:titulo/lider_revolucionario" in q["requires"]["require_all"] for q in comisarios)
