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
    assert [p["indice"] for p in PASOS["pieles"]] == list(range(len(PASOS["pieles"])))
    for entry in PASOS["telas"] + PASOS["pelo_colores"] + PASOS["pieles"]:
        assert len(entry["color"]) == 7 and entry["color"].startswith("#")
    assert {"negro", "castano", "castano_claro", "rubio", "pelirrojo"} <= {c["slug"] for c in PASOS["pelo_colores"]}


def test_facial_hair_step_is_even_and_armies_bend_it():
    # The game's newest pieces (Larga, Tupido) weigh 0 in the general step: only a profile uses them.
    for nombre, valores, nuevas in (
        ("barba", ["Ninguna", "Suave", "Completa", "Candado suave", "Larga"], ["Larga"]),
        ("bigote", ["No", "Sí", "Tupido"], ["Tupido"]),
    ):
        paso = STEPS[nombre]
        assert paso["si"] == {"sexo": ["Chico"]}
        assert list(paso["opciones"]) == valores
        assert all(paso["opciones"][v] == 0 for v in nuevas)
        assert len({w for v, w in paso["opciones"].items() if v not in nuevas}) == 1
        assert "reglas" not in paso
    pasos = [p["nombre"] for p in PASOS["pasos"]]
    assert pasos.index("peinado") < pasos.index("barba") < pasos.index("bigote")
    # The general step stays even; each army bends it in its own profile.
    conf, rojo = _front("confederacion"), _front("rojo")
    assert conf["base"]["barba"] == {"Ninguna": 1}  # Confederación: no beards...
    capellan = conf["puestos"]["Capellán"]["barba"]
    assert capellan["Ninguna"] / sum(capellan.values()) < 0.25  # ...but the chaplain beats the 75 % average
    assert "vello_chica" not in conf  # Confederación women: never
    lider = rojo["puestos"]["Sargento"]
    assert lider["barba"] == {"Larga": 1} and lider["bigote"] == {"Tupido": 1}
    peinado = rojo["reglas"]["peinado"][0]["pesos"]
    assert peinado["Muy largo"] == 100 and sum(peinado.values()) == 100  # pesos, not solo (game rule)
    vello = rojo["vello_chica"]
    assert vello["barba"]["Ninguna"] / sum(vello["barba"].values()) == 0.99
    assert vello["bigote"]["No"] / sum(vello["bigote"].values()) == 0.99


def test_no_backwards_cap_step():
    assert "cabeza_reves" not in STEPS
    for ejercito in ("rojo", "confederacion"):
        front = _front(ejercito)
        for perfil in [front["base"], *front["puestos"].values()]:
            assert "cabeza_reves" not in perfil, ejercito


def test_habit_is_always_black():
    front = _front("confederacion")
    capellan = front["puestos"]["Capellán"]
    assert capellan["torso"] == {"Clerical": 1}
    assert capellan["tela"] == {1: 1} and capellan["color_torso"] == {1: 1}
    assert capellan["mangas"] == {"Larga": 1}
    assert capellan["chaleco"] == {"Ninguno": 1} and capellan["poncho"] == {"Ninguno": 1}
    assert set(capellan["accesorios"].values()) == {0}
    for paso, valor in (("tela", 1), ("color_torso", 1), ("torso", "Clerical")):
        reglas = [r for r in front["reglas"][paso] if "Capellán" in r["si"].get("puesto", [])]
        assert reglas and all(r.get("solo") == [valor] for r in reglas), paso


def _regla(nombre: str) -> dict:
    texto = (Path(__file__).resolve().parent.parent / "resources" / "reglas" / f"{nombre}.md").read_text()
    return yaml.safe_load(texto.split("---")[1])["valor"]


def _piel_de(faccion: str) -> dict[str, float]:
    por_faccion = _regla("fenotipo_por_faccion")[faccion]
    ascendencias = _regla("fenotipo_ascendencias")
    total: dict[str, float] = {}
    for ascendencia, peso in por_faccion.items():
        piel = ascendencias[ascendencia]["piel"]
        suma = sum(piel.values())
        for tono, p in piel.items():
            total[tono] = total.get(tono, 0) + peso / sum(por_faccion.values()) * p / suma
    return total


def test_skin_palette_and_curves():
    assert [t["slug"] for t in PASOS["pieles"]] == ["muy_clara", "clara", "oliva", "morena"]
    rojo = _piel_de("ejercito_rojo")
    assert abs(rojo["muy_clara"] - 0.45) < 1e-9
    assert abs(rojo.get("oliva", 0) + rojo.get("morena", 0) - 0.45) < 1e-9
    assert abs(rojo["clara"] - 0.10) < 1e-9
    confederacion = _piel_de("fuerzas_armadas")
    orden = [confederacion.get(t, 0) for t in ("muy_clara", "clara", "oliva", "morena")]
    assert orden == sorted(orden, reverse=True)
    assert 0.05 <= confederacion["morena"] <= 0.10
    tonos = {t["slug"] for t in PASOS["pieles"]}
    for tabla in _regla("fenotipo_ascendencias").values():
        assert set(tabla["piel"]) <= tonos


NATURALES = {"negro", "castano_oscuro", "castano", "castano_claro", "rubio", "pelirrojo"}


def _pelo_de(faccion: str) -> dict[str, float]:
    tabla = _regla("fenotipo_pelo")
    total: dict[str, float] = {}
    for tono, p in _piel_de(faccion).items():
        for color, w in tabla[tono].items():
            total[color] = total.get(color, 0) + p * w / sum(tabla[tono].values())
    return total


def test_washed_hair_is_natural_and_matches_the_skin():
    tabla = _regla("fenotipo_pelo")
    assert set(tabla) == {t["slug"] for t in PASOS["pieles"]}
    paleta = {c["slug"] for c in PASOS["pelo_colores"]}
    for tono, pesos in tabla.items():
        assert sum(pesos.values()) == 100, tono
        assert set(pesos) <= NATURALES <= paleta, tono
    for tono in ("oliva", "morena"):
        assert not {"rubio", "pelirrojo"} & set(tabla[tono])
    assert tabla["muy_clara"]["rubio"] > tabla["clara"]["rubio"]
    assert all("pelo" not in a for a in _regla("fenotipo_ascendencias").values())


def test_hair_is_the_argentine_average_with_a_bit_more_blond_and_red():
    for faccion in ("fuerzas_armadas", "ejercito_rojo"):
        pelo = _pelo_de(faccion)
        assert pelo["negro"] + pelo["castano_oscuro"] > 0.5
        assert 0.06 <= pelo["rubio"] <= 0.12
        assert 0.01 <= pelo["pelirrojo"] <= 0.03


def test_vello_chica_names_existing_options():
    for ejercito in ("rojo", "confederacion"):
        vello = _front(ejercito).get("vello_chica") or {}
        for paso, pesos in vello.items():
            assert paso in ("barba", "bigote") and set(pesos) <= _options(STEPS[paso]), (ejercito, paso)


def test_faction_hair_tables_stay_washed():
    reglas = DIR.parent / "reglas"
    general = yaml.safe_load((reglas / "fenotipo_pelo.md").read_text().split("---\n")[1])["valor"]
    por_faccion = yaml.safe_load((reglas / "fenotipo_pelo_por_faccion.md").read_text().split("---\n")[1])["valor"]
    for faccion, tablas in por_faccion.items():
        for piel, tabla in tablas.items():
            assert piel in general and sum(tabla.values()) == 100, (faccion, piel)
            assert set(tabla) <= {c for t in general.values() for c in t}, (faccion, piel)
            if piel not in ("muy_clara", "clara"):
                assert not tabla.get("rubio") and not tabla.get("pelirrojo"), (faccion, piel)


def test_every_hairstyle_weighs_more_than_zero_for_some_sex_and_new_ones_are_authorized():
    # autorizados.gd rejects a hairstyle with weight 0 for the character's sex.
    pesos = PASOS["pelo_pesos"]
    assert list(STEPS["peinado"]["opciones"])[-2:] == ["Muy largo", "Media melena despeinada"]
    assert set(STEPS["peinado"]["opciones"]) == set(pesos["Chica"]) == set(pesos["Chico"])
    assert pesos["Chica"]["Media melena despeinada"] > 0  # the Confederación sergeant
    assert pesos["Chico"]["Muy largo"] > 0 and pesos["Chica"]["Muy largo"] > 0  # the Rojo leader, any sex
