
# Intelligent Electrical Monitoring and Anomaly Detection

## Project Overview

This project focuses on the design and implementation of an intelligent electrical current monitoring system and anomaly detection using STM32F407, ACS712, NanoEdge AI, ESP8266 and ThingSpeak.

## Project Architecture

- **STM32F407:** Main microcontroller for data acquisition and processing.
- **ACS712:** Electrical current measurement.
- **DHT22:** Temperature and humidity measurement.
- **NanoEdge AI:** Anomaly detection based on current and temperature data.
- **ESP8266:** Wi-Fi communication.
- **ThingSpeak:** Remote monitoring and visualization.

## Repository Structure

```text
Smart_Electrical_Monitoring/
├── STM32/
├── ESP8266/
├── Simulation/
├── README.md
└── .gitignore
```

## Current Project Status

- STM32 firmware developed and compiled.
- NanoEdge AI library integrated.
- ESP8266 firmware developed and compiled.
- Python simulation sends synthetic data to ThingSpeak.
- Physical hardware validation is not yet performed.

## Technologies

- STM32CubeIDE
- Arduino IDE
- NanoEdge AI Studio
- Python
- ThingSpeak
- Git and GitHub

## Security

Wi-Fi credentials and ThingSpeak API keys must not be committed to this repository.

## Author

University Internship Project

## Lot 4 — Intégration DevOps et qualité · Ayoub Bourguiba

Ayoub suit l’historique Git, examine un changement de chaque coéquipier et rassemble les preuves avant la livraison du groupe. Chaque contribution passe par une branche et une pull request vers `main`. Le rapport rattache les constats à une révision, une ligne et une décision de revue.

| Responsabilité | Résultat ou preuve |
|---|---|
| Branches, fusions et revue croisée | [Historique Git](docs/preuves/historique-git.png), [revue des trois contributions](docs/revue-devops.md) et [exercice de conflit résolu](docs/preuves/conflit-exercice.txt). |
| Qualité Python | Pylint sur les deux modules applicatifs, [avant](docs/preuves/pylint-avant.txt) et [après](docs/preuves/pylint-apres.txt) deux corrections de documentation. |
| Contrôle C et secrets | [Sortie cppcheck](docs/preuves/cppcheck.txt) et [contrôle ciblé des fichiers sensibles](docs/preuves/secrets.md). |
| Tests historiques du 1er décembre 2026 | [51 tests Python réussis](docs/preuves/pytest.txt) sur `d9a7737`, après intégration des PR n° 1 et 3. |
| SonarQube et version | Analyse conditionnée à un serveur et un scanner disponibles. Après accord sur le périmètre final, rejouer les tests sur le commit de livraison, puis créer le tag selon la convention du groupe. |

**État au 3 décembre 2026.** Les PR #10 et #11 sont intégrées dans `main`. Le build Jenkins #9 a testé le commit de fusion de la #10 (`bbd11554b30303e3baac79cc3ba7c6cdf8112bac`) avant la fusion de la #11. Résultats sur la simulation Python : **56 tests réussis**, **97,81 % de couverture lignes/branches**, **Pylint 10/10** et **vérification SHA-256 du ZIP réussie**. [Preuve Jenkins #9](https://github.com/Medtaherak/Smart_Monitoring/blob/d6e41fbacd30ad4b95e9cbca225dbf96e8df4f3a/docs/preuves/jenkins-build-9-main.md).

Les [contrôles du 2 décembre](docs/preuves/controle-2026-12-02.txt) conservent les sorties et les SHA des essais antérieurs. SonarQube reste en attente faute d’environnement disponible. Après la fusion de la PR #9, l’équipe validera le SHA de `main` retesté et le tag proposé `v1.0.0`.

Les commandes de reproduction, la portée des contrôles et les points ouverts figurent dans le [rapport du lot 4](docs/revue-devops.md).

## Intégration continue Jenkins

Le [pipeline Jenkins](Jenkinsfile) vérifie la syntaxe, analyse le code Python, exécute les tests et la porte de couverture, puis archive un paquet ZIP avec son empreinte SHA-256. La [configuration Jenkins](docs/jenkins-ci.md) décrit le job SCM utilisé. Les tests utilisent des appels réseau simulés et ne nécessitent pas de clé ThingSpeak.

L'adaptation des étapes pertinentes du TP5 au périmètre Smart_Monitoring et ses limites sont documentées dans le [rapport intermédiaire](docs/rapport-intermediaire.md).
