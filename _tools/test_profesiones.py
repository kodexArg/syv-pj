#!/usr/bin/env python3
"""Coherencia del modelo de campos, títulos y profesiones del catálogo.

Verifica que todo lo que se pide en un `requires` exista, que especialidades y
rangos lo declaren como corresponde y que cada personaje de ejemplo cumpla lo
que porta.

    uv run --with pyyaml --with pytest pytest _tools/test_profesiones.py
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "resources"
CATALOGOS = RESOURCES / "catalogos"

SIGLAS = ("em", "md", "sa", "it", "tc", "cr", "im", "le", "tr", "ca", "mo", "oc")
ATRIBUTOS = {"cuerpo", "mente", "alma"}
NIVELES = (1, 2, 3)
TAG_NIVEL = re.compile(r"^(habilidad|entrenamiento)/([a-z]+)/(\d+)$")


def _frontmatter(path: Path) -> dict:
    partes = path.read_text(encoding="utf-8").split("---", 2)
    assert len(partes) >= 3, f"{path}: falta el frontmatter"
    return yaml.safe_load(partes[1]) or {}


def _fichas(carpeta: Path, patron: str = "*.md") -> list[Path]:
    return sorted(p for p in carpeta.glob(patron) if not p.name.startswith("_"))


CAMPOS = {p.stem: _frontmatter(p) for p in _fichas(CATALOGOS / "habilidad")}
TITULOS = {p.stem: _frontmatter(p) for p in _fichas(CATALOGOS / "titulo")}
PROFESIONES = {p.stem: _frontmatter(p) for p in _fichas(RESOURCES / "profesiones")}
ESPECIALIDADES = {
    p: fm
    for p in _fichas(RESOURCES / "especialidades", "*/*.md")
    if (fm := _frontmatter(p))["slug"].startswith("especialidad/")
}
RANGOS = {
    (p.stem, r["slug"]): r
    for p in _fichas(RESOURCES / "rangos")
    for r in _frontmatter(p)["rangos"]
}
PERSONAJES = _fichas(RESOURCES / "personajes")


# ── evaluación de requires ───────────────────────────────────────────────

def _cumple_entrada(entrada: str, tags: set[str]) -> bool:
    """Una entrada de `require_all` / `require_any` contra los tags portados."""
    if entrada.startswith("no:"):
        return not _cumple_entrada(entrada.removeprefix("no:"), tags)
    pedido = TAG_NIVEL.match(entrada)
    if not pedido:
        return entrada in tags
    familia, sigla, nivel = pedido.groups()
    return any(
        (m := TAG_NIVEL.match(tag))
        and m.group(1, 2) == (familia, sigla)
        and int(m.group(3)) >= int(nivel)
        for tag in tags
    )


def faltantes(requires: dict | None, tags: set[str], atributos: dict) -> list[str]:
    """Lo que falta para cumplir un bloque `requires`; vacío si se cumple."""
    requires = requires or {}
    falta = [e for e in requires.get("require_all") or [] if not _cumple_entrada(e, tags)]
    alguno = requires.get("require_any") or []
    if alguno and not any(_cumple_entrada(e, tags) for e in alguno):
        falta.append("alguno de: " + ", ".join(alguno))
    for nombre, minimo in (requires.get("atributos") or {}).items():
        if atributos.get(nombre, 0) < minimo:
            falta.append(f"{nombre} {minimo}")
    return falta


def _citas_rotas(entradas: list[str]) -> list[str]:
    """Entradas que citan un campo, nivel o título que no existe en el catálogo."""
    rotas = []
    for entrada in entradas:
        tag = entrada.removeprefix("no:")
        nivel = TAG_NIVEL.match(tag)
        if nivel:
            existe = nivel.group(2) in CAMPOS and int(nivel.group(3)) in NIVELES
        elif tag.startswith("titulo/"):
            existe = tag.removeprefix("titulo/") in TITULOS
        elif tag.startswith("profesion/"):
            existe = tag.removeprefix("profesion/") in PROFESIONES
        else:
            existe = False
        if not existe:
            rotas.append(entrada)
    return rotas


def _entradas(requires: dict) -> list[str]:
    return (requires.get("require_all") or []) + (requires.get("require_any") or [])


@pytest.mark.parametrize(
    ("requires", "tags", "atributos", "cumple"),
    [
        ({"require_all": ["habilidad/em/2"]}, {"habilidad/em/3"}, {}, True),
        ({"require_all": ["habilidad/em/2"]}, {"habilidad/em/1"}, {}, False),
        ({"require_all": ["habilidad/em/2"]}, {"entrenamiento/em/3"}, {}, False),
        ({"require_all": ["titulo/sacerdote"]}, {"titulo/sacerdote"}, {}, True),
        ({"require_all": ["no:titulo/sacerdote"]}, {"titulo/sacerdote"}, {}, False),
        ({"require_any": ["titulo/religiosa", "habilidad/sa/1"]}, {"habilidad/sa/2"}, {}, True),
        ({"require_any": ["titulo/religiosa"]}, set(), {}, False),
        ({"atributos": {"mente": 5}}, set(), {"mente": 5}, True),
        ({"atributos": {"mente": 5}}, set(), {"mente": 4}, False),
    ],
)
def test_faltantes(requires: dict, tags: set, atributos: dict, cumple: bool) -> None:
    assert (not faltantes(requires, tags, atributos)) is cumple


# ── catálogo ─────────────────────────────────────────────────────────────

def test_doce_campos() -> None:
    assert sorted(CAMPOS) == sorted(SIGLAS)


@pytest.mark.parametrize("slug", sorted(CAMPOS))
def test_campo_completo(slug: str) -> None:
    fm = CAMPOS[slug]
    assert fm["slug"] == slug
    assert fm["sigla"] == slug.upper()
    assert fm["atributo_dominante"] in ATRIBUTOS
    assert sorted(fm["niveles"]) == list(NIVELES)
    assert all(fm["niveles"].values())


@pytest.mark.parametrize("slug", sorted(PROFESIONES))
def test_profesion_pide_cosas_que_existen(slug: str) -> None:
    fm = PROFESIONES[slug]
    assert fm["slug"] == f"profesion/{slug}"
    entradas = _entradas(fm.get("requires") or {})
    assert entradas, f"{slug}: requires vacío"
    assert not _citas_rotas(entradas)
    assert set(fm["requires"].get("atributos") or {}) <= ATRIBUTOS


@pytest.mark.parametrize("slug", sorted(TITULOS))
def test_titulo_cita_cosas_que_existen(slug: str) -> None:
    fm = TITULOS[slug]
    assert fm["slug"] == slug
    citas = _entradas(fm.get("requires") or {}) + (fm.get("otorga") or [])
    assert not _citas_rotas(citas)


# ── especialidades y rangos ──────────────────────────────────────────────

@pytest.mark.parametrize(
    "path", list(ESPECIALIDADES), ids=lambda p: f"{p.parent.name}/{p.stem}"
)
def test_especialidad_declara_profesion(path: Path) -> None:
    profesion = ESPECIALIDADES[path].get("profesion")
    assert profesion, f"{path}: sin profesion"
    assert profesion.startswith("profesion/")
    assert not _citas_rotas([profesion])


# El médico de tropa es un enfermero; el de hospital, un médico.
PROFESION_POR_POOL = {"especialidad/oficio/medico"}


def test_especialidad_misma_profesion_en_todos_los_pools() -> None:
    por_slug: dict[str, set[str]] = {}
    for fm in ESPECIALIDADES.values():
        por_slug.setdefault(fm["slug"], set()).add(fm.get("profesion"))
    distintas = {s for s, p in por_slug.items() if len(p) > 1}
    assert distintas == PROFESION_POR_POOL


@pytest.mark.parametrize("clave", sorted(RANGOS), ids="/".join)
def test_rango_requires(clave: tuple[str, str]) -> None:
    rango = RANGOS[clave]
    requires = rango.get("requires") or {}
    if rango.get("mando"):
        assert _entradas(requires), f"{clave}: manda y no pide nada"
    assert not _citas_rotas(_entradas(requires))
    assert set(requires.get("atributos") or {}) <= ATRIBUTOS


# ── personajes ───────────────────────────────────────────────────────────

def _slugs(tags: list[str], familia: str) -> list[str]:
    return [t.split("/", 1)[1] for t in tags if t.startswith(f"{familia}/")]


@pytest.mark.parametrize("path", PERSONAJES, ids=lambda p: p.name)
def test_personaje_cumple_lo_que_porta(path: Path) -> None:
    fm = _frontmatter(path)
    tags = set(fm["tags"])
    pedidos: dict[str, dict] = {}

    (faccion,) = _slugs(fm["tags"], "faccion")
    for rango in _slugs(fm["tags"], "rango"):
        # `independiente` no tiene escalera de mando: su rango puede no existir.
        if faccion != "independiente":
            assert (faccion, rango) in RANGOS, f"rango/{rango} no está en {faccion}"
        pedidos[f"rango/{rango}"] = RANGOS.get((faccion, rango), {}).get("requires")
    for slug in _slugs(fm["tags"], "profesion"):
        assert slug in PROFESIONES, f"profesion/{slug} no existe"
        pedidos[f"profesion/{slug}"] = PROFESIONES[slug]["requires"]
    for slug in _slugs(fm["tags"], "titulo"):
        assert slug in TITULOS, f"titulo/{slug} no existe"
        pedidos[f"titulo/{slug}"] = TITULOS[slug].get("requires")

    sin_cumplir = {
        tag: falta
        for tag, requires in pedidos.items()
        if (falta := faltantes(requires, tags, fm["atributos"]))
    }
    assert not sin_cumplir, f"{path.name}: {sin_cumplir}"


@pytest.mark.parametrize("path", PERSONAJES, ids=lambda p: p.name)
def test_personaje_un_tag_por_campo(path: Path) -> None:
    tags = _frontmatter(path)["tags"]
    for familia in ("habilidad", "entrenamiento"):
        campos = [s.split("/")[0] for s in _slugs(tags, familia)]
        assert len(campos) == len(set(campos)), f"{path.name}: {familia} repetida"


# ── restos del vocabulario anterior ──────────────────────────────────────

def test_sin_tags_de_habilidad_o_entrenamiento_fuera_del_modelo() -> None:
    # El lookbehind deja afuera las rutas (`../habilidad/em.md`).
    citado = re.compile(r"(?<![\w./])(habilidad|entrenamiento)/([a-z0-9_]+(?:/[a-z0-9_]+)*)")
    sobran = []
    for path in sorted([*RESOURCES.rglob("*.md"), *RESOURCES.rglob("*.yaml")]):
        for familia, resto in citado.findall(path.read_text(encoding="utf-8")):
            tag = f"{familia}/{resto}"
            # Cada campo se etiqueta a sí mismo en el catálogo, sin nivel.
            if path.parent == CATALOGOS / "habilidad" and tag == f"habilidad/{path.stem}":
                continue
            if not TAG_NIVEL.match(tag) or _citas_rotas([tag]):
                sobran.append(f"{path.relative_to(ROOT)}: {tag}")
    assert not sobran
