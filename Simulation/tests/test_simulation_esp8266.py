"""Offline tests for the ThingSpeak sender; no real API key or HTTP call."""

from pathlib import Path
import sys

import pytest
import requests

SIMULATION_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SIMULATION_DIR))

import simulation_esp8266 as simulation  # noqa: E402


class FakeResponse:
    def __init__(self, status_code: int, text: str):
        self.status_code = status_code
        self.text = text


def test_mapping_matches_project_fields():
    data = simulation.SCENARIOS["normal"]

    assert simulation.build_fields(data) == {
        "field1": 2.5,
        "field2": 95,
        "field3": 0,
        "field4": 1,
        "field5": 30,
    }


def test_success_requires_http_200_and_positive_entry_id(capsys):
    calls = []

    def fake_get(url, *, params, timeout):
        calls.append((url, params, timeout))
        return FakeResponse(200, "12345\n")

    assert simulation.envoyer_donnees(
        simulation.SCENARIOS["normal"], "private-key-123", http_get=fake_get
    ) is True
    assert calls == [
        (
            simulation.THINGSPEAK_URL,
            {
                "api_key": "private-key-123",
                "field1": 2.5,
                "field2": 95,
                "field3": 0,
                "field4": 1,
                "field5": 30,
            },
            simulation.REQUEST_TIMEOUT_SECONDS,
        )
    ]
    output = capsys.readouterr().out
    assert "12345" in output
    assert "private-key-123" not in output


@pytest.mark.parametrize(
    ("response", "expected_message"),
    [
        (FakeResponse(503, "service unavailable"), "HTTP 503"),
        (FakeResponse(200, "0"), "réponse 0"),
        (FakeResponse(200, "not-an-entry-id"), "inattendue"),
    ],
)
def test_rejected_response_never_reports_success(response, expected_message, capsys):
    result = simulation.envoyer_donnees(
        simulation.SCENARIOS["normal"],
        "private-key-123",
        http_get=lambda *args, **kwargs: response,
    )

    output = capsys.readouterr().out
    assert result is False
    assert expected_message in output
    assert "confirmé" not in output
    assert "private-key-123" not in output


def test_network_error_is_reported_without_leaking_key(capsys):
    def fake_get(*args, **kwargs):
        raise requests.ConnectionError("failed URL contains private-key-123")

    result = simulation.envoyer_donnees(
        simulation.SCENARIOS["normal"], "private-key-123", http_get=fake_get
    )

    output = capsys.readouterr().out
    assert result is False
    assert "erreur réseau" in output
    assert "private-key-123" not in output


def test_empty_response_is_rejected(capsys):
    result = simulation.envoyer_donnees(
        simulation.SCENARIOS["normal"],
        "private-key-123",
        http_get=lambda *args, **kwargs: FakeResponse(200, ""),
    )

    output = capsys.readouterr().out
    assert result is False
    assert "réponse ThingSpeak inattendue" in output
    assert "confirmé" not in output
    assert "private-key-123" not in output


def test_negative_entry_id_is_rejected(capsys):
    result = simulation.envoyer_donnees(
        simulation.SCENARIOS["normal"],
        "private-key-123",
        http_get=lambda *args, **kwargs: FakeResponse(200, "-7"),
    )

    output = capsys.readouterr().out
    assert result is False
    assert "entrée" in output
    assert "confirmé" not in output
    assert "private-key-123" not in output


def test_interval_below_16_seconds_is_rejected(capsys):
    with pytest.raises(SystemExit) as error:
        simulation.main(["--interval", "15"])

    assert error.value.code == 2
    assert "au moins 16 secondes" in capsys.readouterr().err


def test_missing_api_key_stops_before_any_network_call(monkeypatch, capsys):
    monkeypatch.delenv(simulation.API_KEY_ENV, raising=False)

    assert simulation.main(["--once"]) == 2
    output = capsys.readouterr().out
    assert simulation.API_KEY_ENV in output
    assert "api_key" not in output
