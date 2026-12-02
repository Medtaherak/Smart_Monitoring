"""Tests de la classification des mesures (logique pure, sans reseau).

Les seuils (5.0 A / 50 degC) sont des parametres de SIMULATION synthetiques,
pas des seuils electriques de securite. Ces tests ne representent pas
l'inference NanoEdge executee sur STM32.
"""
import math

import pytest

import detection as d
import simulation_esp8266 as sim

P = d.DEFAULT_PARAMS
I_MAX, T_MAX = P.courant_max, P.temperature_max
EPS = 0.01


# ---------- Scenarios normaux / anormaux ----------
@pytest.mark.parametrize(
    "courant, temperature, attendu",
    [
        (2.5, 30, d.NORMAL),                        # cas normal
        (6.5, 30, d.SURINTENSITE),                  # surintensite seule
        (2.5, 60, d.SURCHAUFFE),                    # surchauffe seule
        (6.5, 60, d.ANOMALIE_COMBINEE),             # anomalie combinee
    ],
)
def test_scenarios_nominaux(courant, temperature, attendu):
    """Les quatre cas de base sont classes dans la bonne categorie."""
    # Arrange : entrees parametrees ; Act :
    resultat = d.classifier(courant, temperature)
    # Assert
    assert resultat == attendu


# ---------- Valeurs limites ----------
@pytest.mark.parametrize(
    "courant, temperature, attendu",
    [
        (I_MAX - EPS, 30, d.NORMAL),                # juste sous le seuil
        (I_MAX, 30, d.NORMAL),                      # sur le seuil
        (I_MAX + EPS, 30, d.SURINTENSITE),          # juste au-dessus
        (2.5, T_MAX - EPS, d.NORMAL),
        (2.5, T_MAX, d.NORMAL),
        (2.5, T_MAX + EPS, d.SURCHAUFFE),
        (I_MAX, T_MAX, d.NORMAL),                   # deux seuils exactement
        (I_MAX + EPS, T_MAX + EPS, d.ANOMALIE_COMBINEE),
    ],
)
def test_valeurs_limites(courant, temperature, attendu):
    """Une valeur egale au seuil est normale, strictement au-dessus elle est anormale."""
    assert d.classifier(courant, temperature) == attendu


def test_seuils_personnalises_sont_des_parametres():
    """Les seuils sont des parametres de simulation modifiables."""
    params = d.SimulationParams(courant_max=1.0, temperature_max=20.0)
    assert d.classifier(1.5, 10, params) == d.SURINTENSITE
    assert d.classifier(0.5, 25, params) == d.SURCHAUFFE


# ---------- Entrees invalides ----------
@pytest.mark.parametrize("mauvais", [None, float("nan"), math.inf, -math.inf])
def test_valeur_absente_ou_non_finie_leve_valueerror(mauvais):
    """Une mesure absente, NaN ou infinie est refusee (ValueError)."""
    with pytest.raises(ValueError):
        d.classifier(mauvais, 30)
    with pytest.raises(ValueError):
        d.classifier(2.5, mauvais)


@pytest.mark.parametrize("mauvais", ["abc", "3.2", [1], True])
def test_texte_ou_type_invalide_leve_typeerror(mauvais):
    """Un texte, une liste ou un booleen est refuse (TypeError)."""
    with pytest.raises(TypeError):
        d.classifier(mauvais, 30)
    with pytest.raises(TypeError):
        d.classifier(2.5, mauvais)


def test_valider_mesure_convertit_entier_en_float():
    """Un entier valide est converti en nombre decimal."""
    assert d.valider_mesure(3) == 3.0
    assert isinstance(d.valider_mesure(3), float)


# ---------- Plages des jeux de donnees synthetiques (equipe) ----------
# Valeurs de SIMULATION, pas des seuils de securite valides sur materiel reel.
@pytest.mark.parametrize(
    "courant, temperature",
    [(2.0, 28.0), (2.5, 30.0), (3.0, 32.0), (2.0, 32.0), (3.0, 28.0)],
)
def test_plage_normale_du_jeu_de_donnees(courant, temperature):
    """Les valeurs de la plage normale du jeu de donnees sont classees NORMAL."""
    assert d.classifier(courant, temperature) == d.NORMAL


@pytest.mark.parametrize("courant", [5.8, 6.0, 6.5, 8.0])
def test_surintensite_du_jeu_de_donnees(courant):
    """Un courant a partir de 5.8 A est classe SURINTENSITE."""
    assert d.classifier(courant, 30.0) == d.SURINTENSITE


@pytest.mark.parametrize("temperature", [55.0, 60.0, 70.0])
def test_surchauffe_du_jeu_de_donnees(temperature):
    """Une temperature a partir de 55 degC est classee SURCHAUFFE."""
    assert d.classifier(2.5, temperature) == d.SURCHAUFFE


def test_zone_entre_seuil_de_simulation_et_jeu_de_donnees():
    """Documente la decision provisoire pour la zone 5.0 A - 5.8 A."""
    # Entre 5.0 A (seuil provisoire) et 5.8 A (debut de la surintensite des
    # donnees), le jeu de donnees ne definit rien : ici on documente la
    # decision provisoire (5.0 A = seuil). A revoir si l'equipe change de seuil.
    assert d.classifier(5.4, 30.0) == d.SURINTENSITE


# ---------- Coherence avec les scenarios du script d'envoi ----------
ATTENDU = {
    "normal": d.NORMAL,
    "surintensite": d.SURINTENSITE,
    "surchauffe": d.SURCHAUFFE,
}


@pytest.mark.parametrize("cle", sorted(ATTENDU))
def test_scenarios_d_envoi_sont_coherents_avec_classifier(cle):
    """Chaque scenario d'envoi est classe comme attendu, drapeau d'anomalie inclus."""
    scenario = sim.SCENARIOS[cle]
    assert d.classifier(scenario["courant"], scenario["temperature"]) == ATTENDU[cle]
    # le drapeau 'anomalie' envoye a ThingSpeak doit suivre la classification
    assert scenario["anomalie"] == (0 if ATTENDU[cle] == d.NORMAL else 1)
