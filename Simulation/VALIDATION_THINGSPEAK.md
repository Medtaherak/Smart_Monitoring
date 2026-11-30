# Validation de l’envoi ThingSpeak — lot Mohamedamine Ayouni

## Périmètre

Cette validation utilise les scénarios synthétiques du projet. Elle vérifie le mapping des champs, le retour HTTP, l’identifiant d’entrée ThingSpeak et la cadence. Elle ne valide ni une acquisition réelle des capteurs, ni l’inférence NanoEdge AI sur le STM32, ni le matériel physique.

## Mapping du canal

| Champ ThingSpeak | Valeur envoyée | Scénario normal | Surintensité simulée | Surchauffe simulée |
|---|---|---:|---:|---:|
| Field 1 | Courant (A) | 2.5 | 6.5 | 2.5 |
| Field 2 | Similarité NanoEdge (%) | 95 | 20 | 25 |
| Field 3 | Indicateur d’anomalie (0/1) | 0 | 1 | 1 |
| Field 4 | État NanoEdge | 1 | 1 | 1 |
| Field 5 | Température (°C) | 30 | 30 | 60 |

## Installation et tests hors ligne

Depuis la racine du dépôt :

```bash
python -m pip install -r Simulation/requirements.txt
python -m pip install pytest
python -m pytest -q Simulation/tests
```

Les tests remplacent l’appel HTTP par un faux serveur local en mémoire. Ils ne contactent pas ThingSpeak et n’utilisent aucune clé réelle.

## Configuration privée et démonstration réelle

Le script lit la clé d’écriture uniquement depuis `THINGSPEAK_WRITE_KEY`. Ne l’inscris pas dans un fichier suivi par Git, dans une commande contenant la valeur, dans une capture ou dans le rapport.

Dans un terminal Bash, saisis la clé de manière masquée et exporte-la pour la session :

```bash
read -rsp "ThingSpeak Write API Key: " THINGSPEAK_WRITE_KEY
export THINGSPEAK_WRITE_KEY
echo
```

Dans Windows PowerShell (pas CMD), tu peux aussi la saisir sans l’afficher ni l’inscrire dans la commande :

```powershell
$secure = Read-Host -Prompt "ThingSpeak Write API Key" -AsSecureString
$pointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
try {
    $env:THINGSPEAK_WRITE_KEY = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($pointer)
} finally {
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($pointer)
}
```

Ensuite, envoie les scénarios individuellement et vérifie chaque nouvelle entrée sur le canal ThingSpeak :

```bash
python Simulation/simulation_esp8266.py --scenario normal
python Simulation/simulation_esp8266.py --scenario surintensite
python Simulation/simulation_esp8266.py --scenario surchauffe
unset THINGSPEAK_WRITE_KEY
```

Sous PowerShell, remplace `python` par `py` si nécessaire, adapte les séparateurs de chemins si tu les utilises et efface la variable à la fin avec `Remove-Item Env:THINGSPEAK_WRITE_KEY`.

Chaque commande choisissant un scénario effectue un seul envoi. Pour vérifier la périodicité, utilise le mode cyclique :

```bash
read -rsp "ThingSpeak Write API Key: " THINGSPEAK_WRITE_KEY
export THINGSPEAK_WRITE_KEY
echo
python Simulation/simulation_esp8266.py --interval 20
```

Arrête la boucle avec `Ctrl+C`. La valeur par défaut est 20 secondes ; toute boucle configurée sous 16 secondes est refusée. Il faut conserver deux heures d’envoi visibles et calculer leur différence pour fournir la preuve de cadence. Puis saisis `unset THINGSPEAK_WRITE_KEY`.

## Erreurs HTTP et protection des secrets

Les tests automatisés couvrent une réponse HTTP 503, le corps `0` de refus ThingSpeak, une réponse inattendue et une erreur de connexion. Aucun de ces cas ne doit annoncer un envoi confirmé. Le message d’erreur n’affiche pas la clé.

Le `.gitignore` du dépôt ignore déjà `.env`, `.env.*` et les fichiers `secrets.h`. Vérifications à exécuter sans afficher de secret :

```bash
git check-ignore -v .env
git status --short
python -c 'import os; print("THINGSPEAK_WRITE_KEY définie:", bool(os.getenv("THINGSPEAK_WRITE_KEY")))'
```

La valeur affichée par la dernière commande est seulement `True` ou `False`. Ne fais jamais `echo $THINGSPEAK_WRITE_KEY`.

## Éléments de preuve à joindre

- Capture du canal avec un envoi normal.
- Capture du canal avec une anomalie simulée.
- Deux horodatages successifs montrant au moins 16 secondes d’écart.
- Sortie de `pytest` et preuve que `.env` est ignoré.
- Résultat du cas d’échec HTTP simulé, sans clé dans la capture.

Tant que ces captures ne sont pas faites sur le canal du projet, seuls les tests hors ligne sont validés ; ne présente pas cela comme une validation réelle du service cloud.
