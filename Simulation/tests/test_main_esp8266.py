"""Tests de main() : scenarios choisis, echec et boucle d'envoi (sans reseau)."""
import pytest

import simulation_esp8266 as sim


class StopSimulation(Exception):
    """Interrompt la boucle infinie pendant le test."""


@pytest.fixture(autouse=True)
def cle_factice(monkeypatch):
    """Fournit une cle API factice pour que main() ne lise pas de vraie cle."""
    monkeypatch.setenv(sim.API_KEY_ENV, "CLE_FACTICE")


def test_once_envoie_le_scenario_normal(monkeypatch):
    """Avec --once, le scenario normal est envoye une seule fois."""
    envois = []
    monkeypatch.setattr(
        sim, "envoyer_donnees", lambda data, key: envois.append((data, key)) or True
    )

    assert sim.main(["--once"]) == 0
    assert envois == [(sim.SCENARIOS["normal"], "CLE_FACTICE")]


def test_scenario_choisi_est_envoye(monkeypatch):
    """Avec --scenario, seul le scenario demande est envoye."""
    envois = []
    monkeypatch.setattr(sim, "envoyer_donnees", lambda data, key: envois.append(data) or True)

    assert sim.main(["--scenario", "surchauffe"]) == 0
    assert envois == [sim.SCENARIOS["surchauffe"]]


def test_echec_d_envoi_retourne_1(monkeypatch):
    """Un echec d'envoi fait retourner le code 1."""
    monkeypatch.setattr(sim, "envoyer_donnees", lambda data, key: False)

    assert sim.main(["--once"]) == 1


def test_boucle_enchaine_les_scenarios_puis_attend(monkeypatch, capsys):
    """La boucle envoie les scenarios dans l'ordre, avec la pause par defaut."""
    envois, pauses = [], []
    monkeypatch.setattr(
        sim, "envoyer_donnees", lambda data, key: envois.append(data["nom"]) or True
    )

    def fausse_pause(secondes):
        pauses.append(secondes)
        if len(pauses) == 2:
            raise StopSimulation

    monkeypatch.setattr(sim.time, "sleep", fausse_pause)

    with pytest.raises(StopSimulation):
        sim.main([])

    assert pauses == [sim.DEFAULT_INTERVAL_SECONDS] * 2
    assert envois == [sim.SCENARIOS["normal"]["nom"], sim.SCENARIOS["surintensite"]["nom"]]
    assert "FONCTIONNEMENT NORMAL" in capsys.readouterr().out


def test_nombre_scenarios():
    """Vérifie que les trois scénarios de simulation sont définis."""
    assert len(sim.SCENARIOS) == 3
    assert set(sim.SCENARIOS) == {"normal", "surintensite", "surchauffe"}
