#!/usr/bin/env python3
"""Cobertura e integridad de los dos juegos de fichas e íconos (propio y reglamentario).

    uv run --with pyyaml --with pytest pytest -q _tools/test_fichas.py
"""

from __future__ import annotations

import json
import re
import struct
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "resources"
COMPANIAS_DIR = RESOURCES / "companias"
FICHAS_DIR = RESOURCES / "fichas"

JUEGOS = (
    ("propio", FICHAS_DIR),
    ("reglamentario", FICHAS_DIR / "reglamentario"),
)

SVG_NS = "{http://www.w3.org/2000/svg}"
TIPOS_FUENTE = {"emblema", "material", "propio"}


def _slug(texto: str) -> str:
    norm = unicodedata.normalize("NFD", texto)
    sin_acentos = "".join(c for c in norm if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "_", sin_acentos.lower().strip()).strip("_")


def _frontmatter(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])


def _png_size(path: Path) -> tuple[int, int]:
    cabecera = path.read_bytes()[:24]
    assert cabecera[:8] == b"\x89PNG\r\n\x1a\n", f"{path} no es un PNG válido"
    return struct.unpack(">II", cabecera[16:24])


def _companias_definidas() -> list[tuple[str, str]]:
    return sorted((p.parent.name, p.stem) for p in COMPANIAS_DIR.glob("*/*.md"))


def _escuadras_definidas() -> list[tuple[str, str, int]]:
    encontradas: set[tuple[str, str, int]] = set()
    for p in sorted(COMPANIAS_DIR.glob("*/*.md")):
        bando = p.parent.name
        fm = _frontmatter(p)
        for e in fm["escuadras"].values():
            tam = sum(q.get("cantidad", 1) for q in e["puestos"])
            encontradas.add((bando, _slug(e["nombre"]), tam))
    return sorted(encontradas)


def _svgs_escuadras() -> list[tuple[str, Path]]:
    return [
        (nombre, p)
        for nombre, base in JUEGOS
        for p in sorted((base / "escuadras").glob("*/*.svg"))
    ]


def _svgs_iconos() -> list[tuple[str, Path]]:
    return [
        (nombre, p)
        for nombre, base in JUEGOS
        for p in sorted((base / "iconos").glob("*/*.svg"))
    ]


def test_archivos_base_y_laminas():
    assert (FICHAS_DIR / "_moc-fichas.md").exists()
    assert (FICHAS_DIR / "colores.json").exists()
    colores = json.loads((FICHAS_DIR / "colores.json").read_text(encoding="utf-8"))
    for bando in ("fuerzas_armadas", "ejercito_rojo"):
        assert bando in colores
        assert set(colores[bando]) >= {"fondo", "icono"}

    for nombre, base in JUEGOS:
        for lamina in ("lamina_companias.png", "lamina_escuadras.png", "lamina_32px.png"):
            ruta = base / lamina
            assert ruta.exists(), f"Falta {lamina} en juego {nombre}"
            w, h = _png_size(ruta)
            assert w > 0 and h > 0


@pytest.mark.parametrize("juego,base", JUEGOS, ids=lambda x: x[0] if isinstance(x, tuple) else str(x))
@pytest.mark.parametrize("bando,slug", _companias_definidas(), ids=lambda x: str(x))
def test_existe_ficha_de_cada_compania_definida(juego: str, base: Path, bando: str, slug: str):
    svg = base / "companias" / bando / f"{slug}.svg"
    png = base / "companias" / bando / f"{slug}.png"
    assert svg.exists(), f"Falta SVG de compañía {juego}/{bando}/{slug}"
    assert png.exists(), f"Falta PNG de compañía {juego}/{bando}/{slug}"
    assert _png_size(png) == (512, 512)

    icono_slug = f"{slug}_{bando}" if (juego == "propio" and slug == "intendencia") else slug
    assert (base / "iconos" / "companias" / f"{icono_slug}.svg").exists()


@pytest.mark.parametrize("juego,base", JUEGOS, ids=lambda x: x[0] if isinstance(x, tuple) else str(x))
@pytest.mark.parametrize("bando,slug,tamano", _escuadras_definidas(), ids=lambda x: str(x))
def test_existe_ficha_de_cada_escuadra_definida(juego: str, base: Path, bando: str, slug: str, tamano: int):
    svg = base / "escuadras" / bando / f"{slug}_{tamano}.svg"
    png = base / "escuadras" / bando / f"{slug}_{tamano}.png"
    assert svg.exists(), f"Falta SVG de escuadra {juego}/{bando}/{slug}_{tamano}"
    assert png.exists(), f"Falta PNG de escuadra {juego}/{bando}/{slug}_{tamano}"
    assert _png_size(png) == (512, 512)
    assert (base / "iconos" / "escuadras" / f"{slug}.svg").exists()


@pytest.mark.parametrize("juego,svg_path", _svgs_escuadras(), ids=lambda x: str(x))
def test_escuadra_svg_tiene_tantos_tropa_como_su_nombre(juego: str, svg_path: Path):
    m = re.search(r"_(\d+)$", svg_path.stem)
    assert m, f"Nombre sin tamaño: {svg_path.name}"
    esperado = int(m.group(1))

    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    tropas = [
        el for el in root.iter(f"{SVG_NS}rect")
        if "tropa" in (el.attrib.get("class") or "").split()
    ]
    assert len(tropas) == esperado, f"{juego}/{svg_path.name}: tiene {len(tropas)} tropa, esperaba {esperado}"
    numeros = [int(el.attrib["data-n"]) for el in tropas]
    assert numeros == list(range(1, esperado + 1))

    png = svg_path.with_suffix(".png")
    assert png.exists() and _png_size(png) == (512, 512)


@pytest.mark.parametrize("juego,svg_path", _svgs_iconos(), ids=lambda x: str(x))
def test_icono_suelto_viewbox_cuadrado_y_current_color(juego: str, svg_path: Path):
    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    vb = [float(x) for x in root.attrib["viewBox"].split()]
    assert len(vb) == 4 and vb[2] == vb[3] and vb[2] > 0, f"{juego}/{svg_path.name}"
    paths = list(root.iter(f"{SVG_NS}path"))
    assert paths, f"Sin <path> en {juego}/{svg_path}"
    assert all(p.attrib.get("fill") == "currentColor" for p in paths)


def test_reglamentario_fuentes_completas():
    reg = FICHAS_DIR / "reglamentario"
    fuentes_path = reg / "fuentes.json"
    assert fuentes_path.exists()
    fuentes = json.loads(fuentes_path.read_text(encoding="utf-8"))
    assert set(fuentes) == {"companias", "escuadras"}

    for grupo in ("companias", "escuadras"):
        slugs_svg = {p.stem for p in (reg / "iconos" / grupo).glob("*.svg")}
        assert set(fuentes[grupo]) == slugs_svg, f"Desajuste de fuentes en {grupo}"
        for slug, info in fuentes[grupo].items():
            assert info["tipo"] in TIPOS_FUENTE, f"{grupo}/{slug}: tipo inválido {info['tipo']}"
            assert info["referencia"].strip(), f"{grupo}/{slug}: sin referencia"
            assert info["fuente"].strip(), f"{grupo}/{slug}: sin fuente"
