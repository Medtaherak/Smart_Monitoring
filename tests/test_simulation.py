
"""Tests automatisés de la simulation ESP8266 et ThingSpeak."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "Simulation"))

import simulation_esp8266 as sim  # noqa: E402  # pylint: disable=wrong-import-position


def test_nombre_scenarios():
    """Vérifie que trois scénarios de simulation sont définis."""
    assert len(sim.scenarios) == 3


def test_scenario_normal():
    """Vérifie les valeurs du scénario de fonctionnement normal."""
    normal = sim.scenarios[0]

    assert normal["courant"] == 2.5
    assert normal["anomalie"] == 0
    assert normal["temperature"] == 30


def test_scenario_surintensite():
    """Vérifie les valeurs du scénario de surintensité."""
    surintensite = sim.scenarios[1]

    assert surintensite["courant"] == 6.5
    assert surintensite["anomalie"] == 1


def test_scenario_surchauffe():
    """Vérifie les valeurs du scénario de surchauffe."""
    surchauffe = sim.scenarios[2]

    assert surchauffe["temperature"] == 60
    assert surchauffe["anomalie"] == 1


def test_envoi_reussi(monkeypatch, capsys):
    """Vérifie l'envoi réussi des données vers ThingSpeak."""

    class FakeResponse:
        """Simule une réponse HTTP réussie de ThingSpeak."""

        # pylint: disable=too-few-public-methods
        status_code = 200
        text = "12345"

    def fake_get(*args, **kwargs):  # pylint: disable=unused-argument
        assert kwargs["params"]["field1"] == 2.5
        assert kwargs["params"]["field5"] == 30
        return FakeResponse()

    monkeypatch.setattr(sim.requests, "get", fake_get)

    sim.envoyer_donnees(sim.scenarios[0], "FAUSSE_CLE_TEST")

    output = capsys.readouterr().out
    assert "ENVOI REUSSI" in output


def test_echec_envoi(monkeypatch, capsys):
    """Vérifie la gestion d'un échec de transmission ThingSpeak."""

    class FakeResponse:
        """Simule une réponse HTTP refusée par ThingSpeak."""

        # pylint: disable=too-few-public-methods
        status_code = 200
        text = "0"

    def fake_get(*args, **kwargs):  # pylint: disable=unused-argument
        return FakeResponse()

    monkeypatch.setattr(sim.requests, "get", fake_get)

    sim.envoyer_donnees(sim.scenarios[0], "FAUSSE_CLE_TEST")

    output = capsys.readouterr().out
    assert "ECHEC DE L'ENVOI" in output


def test_erreur_connexion(monkeypatch, capsys):
    """Vérifie la gestion d'une erreur de connexion réseau."""

    def fake_get(*args, **kwargs):  # pylint: disable=unused-argument
        raise sim.requests.ConnectionError("Connexion impossible")

    monkeypatch.setattr(sim.requests, "get", fake_get)

    sim.envoyer_donnees(sim.scenarios[0], "FAUSSE_CLE_TEST")

    output = capsys.readouterr().out
    assert "Erreur de connexion" in output


def test_main(monkeypatch, capsys):
    """Vérifie le fonctionnement principal de la simulation."""
    monkeypatch.setattr(sim.getpass, "getpass", lambda prompt: "FAUSSE_CLE")
    monkeypatch.setattr(sim, "envoyer_donnees", lambda data, key: None)

    class StopSimulation(Exception):
        """Interrompt la simulation pendant le test."""

    def fake_sleep(seconds):
        assert seconds == 20
        raise StopSimulation

    monkeypatch.setattr(sim.time, "sleep", fake_sleep)

    try:
        sim.main()
    except StopSimulation:
        pass

    output = capsys.readouterr().out
    assert "SIMULATION ESP8266 - THINGSPEAK" in output
    assert "FONCTIONNEMENT NORMAL" in output
