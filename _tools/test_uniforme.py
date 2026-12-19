"""Structural checks for `resources/uniforme/` — the uniform rules SSOT.

Every option a profile or rule names must exist in its step, so the API and the game
(which both read these files) never draw a garment the other cannot render.
"""

from __future__ import annotations

from pathlib import Path

import yaml

DIR = Path(__file__).resolve().parent.parent / "resources" / "uniforme"
EXTERNOS = {"puesto", "sexo", "piel", "rostro", "color_pelo"}


def _front(name: str) -> dict:
    text = (DIR / f"{name}.md").read_text()
    return yaml.safe_load(text.split("---\n")[1])


PASOS = _front("pasos")
STEPS = {p["nombre"]: p for p in PASOS["pasos"]}
PUESTOS = set(PASOS["puesto_por_numero"].values()) | {"Soldado"}


def _options(step: dict) -> set:
    return set(step.get("opciones", {}))


def _check_rule(regla: dict, paso: str) -> None:
    for cond, values in regla.get("si", {}).items():
        assert cond in STEPS or cond in EXTERNOS, cond
        if cond == "puesto":
            assert set(values) <= PUESTOS, values
        elif cond in STEPS and _options(STEPS[cond]):
            assert set(values) <= _options(STEPS[cond]), (cond, values)
    opts = _options(STEPS[paso])
    if opts:
        named = set(regla.get("pesos", {})) | set(regla.get("prohibe", [])) | set(regla.get("solo", []))
        assert named <= opts, (paso, named - opts)


def test_step_rules_name_existing_options():
    for paso in PASOS["pasos"]:
        for regla in paso.get("reglas", []):
            _check_rule(regla, paso["nombre"])


def test_army_profiles_name_existing_steps_and_options():
    for ejercito in ("rojo", "confederacion"):
        front = _front(ejercito)
        perfiles = [front["base"], *front["puestos"].values()]
        assert set(front["puestos"]) <= PUESTOS
        for perfil in perfiles:
            for paso, pesos in perfil.items():
                assert paso in STEPS, paso
                if _options(STEPS[paso]):
                    assert set(pesos) <= _options(STEPS[paso]), (ejercito, paso, set(pesos) - _options(STEPS[paso]))
        for paso, reglas in front.get("reglas", {}).items():
            for regla in reglas:
                _check_rule(regla, paso)
        for entrada in front["perfil"]:
            assert entrada["puesto"] in PUESTOS


def test_cloth_and_hair_indices_are_named():
    assert [t["indice"] for t in PASOS["telas"]] == list(range(len(PASOS["telas"])))
    assert [c["indice"] for c in PASOS["pelo_colores"]] == list(range(len(PASOS["pelo_colores"])))
    assert [p["indice"] for p in PASOS["pieles"]] == list(range(6))
    for entry in PASOS["telas"] + PASOS["pelo_colores"] + PASOS["pieles"]:
        assert len(entry["color"]) == 7 and entry["color"].startswith("#")
    assert {"negro", "castano", "castano_claro", "rubio", "pelirrojo"} <= {c["slug"] for c in PASOS["pelo_colores"]}


def test_facial_hair_only_for_men_with_even_odds():
    for nombre, valores in (("barba", ["Ninguna", "Suave", "Completa", "Candado suave"]), ("bigote", ["No", "Sí"])):
        paso = STEPS[nombre]
        assert paso["si"] == {"sexo": ["Chico"]}
        assert list(paso["opciones"]) == valores
        assert len(set(paso["opciones"].values())) == 1
        assert "reglas" not in paso
    pasos = [p["nombre"] for p in PASOS["pasos"]]
    assert pasos.index("peinado") < pasos.index("barba") < pasos.index("bigote")
    for ejercito in ("rojo", "confederacion"):
        front = _front(ejercito)
        for perfil in [front["base"], *front["puestos"].values()]:
            assert not {"barba", "bigote"} & set(perfil), ejercito
        assert not {"barba", "bigote"} & set(front.get("reglas", {})), ejercito


def test_no_backwards_cap_step():
    assert "cabeza_reves" not in STEPS
    for ejercito in ("rojo", "confederacion"):
        front = _front(ejercito)
        for perfil in [front["base"], *front["puestos"].values()]:
            assert "cabeza_reves" not in perfil, ejercito
