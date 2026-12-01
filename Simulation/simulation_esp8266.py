"""Send synthetic Smart Monitoring measurements to ThingSpeak."""

from __future__ import annotations

import argparse
import os
import time
from collections.abc import Callable, Mapping
from typing import Any

import requests

THINGSPEAK_URL = "https://api.thingspeak.com/update"
API_KEY_ENV = "THINGSPEAK_WRITE_KEY"
MIN_INTERVAL_SECONDS = 16
DEFAULT_INTERVAL_SECONDS = 20
REQUEST_TIMEOUT_SECONDS = 15

SCENARIOS: dict[str, dict[str, Any]] = {
    "normal": {
        "nom": "FONCTIONNEMENT NORMAL",
        "courant": 2.5,
        "similarite": 95,
        "anomalie": 0,
        "etat": 1,
        "temperature": 30,
    },
    "surintensite": {
        "nom": "SURINTENSITE SIMULEE",
        "courant": 6.5,
        "similarite": 20,
        "anomalie": 1,
        "etat": 1,
        "temperature": 30,
    },
    "surchauffe": {
        "nom": "SURCHAUFFE SIMULEE",
        "courant": 2.5,
        "similarite": 25,
        "anomalie": 1,
        "etat": 1,
        "temperature": 60,
    },
}


def build_fields(data: Mapping[str, Any]) -> dict[str, Any]:
    """Map one simulated measurement to the project's five ThingSpeak fields."""
    return {
        "field1": data["courant"],
        "field2": data["similarite"],
        "field3": data["anomalie"],
        "field4": data["etat"],
        "field5": data["temperature"],
    }


def envoyer_donnees(
    data: Mapping[str, Any],
    api_key: str,
    http_get: Callable[..., Any] | None = None,
) -> bool:
    """Send one update and report success only when ThingSpeak confirms it."""
    if http_get is None:
        http_get = requests.get

    params = {"api_key": api_key, **build_fields(data)}
    try:
        response = http_get(
            THINGSPEAK_URL,
            params=params,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
    except requests.Timeout:
        print("Échec : délai d’attente réseau dépassé.")
        return False
    except requests.RequestException as erreur:
        # Do not print the exception: request URLs may contain the API key.
        print(f"Échec : erreur réseau ({type(erreur).__name__}).")
        return False

    if response.status_code != 200:
        print(f"Échec : réponse HTTP {response.status_code}.")
        return False

    body = response.text.strip()
    try:
        entry_id = int(body)
    except ValueError:
        print("Échec : réponse ThingSpeak inattendue.")
        return False

    if entry_id <= 0:
        print("Échec : ThingSpeak n’a pas créé d’entrée (réponse 0).")
        return False

    print(f"Envoi confirmé par ThingSpeak (entrée {entry_id}).")
    return True


def _print_measurement(data: Mapping[str, Any]) -> None:
    print(f"\n--- {data['nom']} ---")
    print(f"Courant       : {data['courant']} A")
    print(f"Similarité    : {data['similarite']} %")
    print(f"Anomalie      : {data['anomalie']}")
    print(f"État NanoEdge : {data['etat']}")
    print(f"Température   : {data['temperature']} °C")


def main(argv: list[str] | None = None) -> int:
    """Run the selected simulation and return its process exit code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scenario",
        choices=sorted(SCENARIOS),
        help="n’envoyer qu’un scénario ; sans cette option, les scénarios tournent en boucle",
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="envoyer une seule mesure normale (ou le scénario choisi)",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=DEFAULT_INTERVAL_SECONDS,
        help=f"intervalle des envois répétés en secondes (minimum {MIN_INTERVAL_SECONDS})",
    )
    args = parser.parse_args(argv)

    if not args.once and args.interval < MIN_INTERVAL_SECONDS:
        parser.error(f"l’intervalle doit être d’au moins {MIN_INTERVAL_SECONDS} secondes")

    api_key = os.environ.get(API_KEY_ENV, "").strip()
    if not api_key:
        print(f"Configuration manquante : définis la variable {API_KEY_ENV} localement.")
        return 2

    if args.scenario:
        selected = [SCENARIOS[args.scenario]]
    elif args.once:
        selected = [SCENARIOS["normal"]]
    else:
        selected = list(SCENARIOS.values())

    print("Simulation ThingSpeak — les mesures sont synthétiques.")
    if args.once or args.scenario:
        data = selected[0]
        _print_measurement(data)
        return 0 if envoyer_donnees(data, api_key) else 1

    while True:
        for data in selected:
            _print_measurement(data)
            envoyer_donnees(data, api_key)
            print(f"Prochaine transmission dans {args.interval} secondes.")
            time.sleep(args.interval)


if __name__ == "__main__":
    raise SystemExit(main())
