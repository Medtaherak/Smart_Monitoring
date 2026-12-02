# Validation locale de l'adaptation TP5

**Date :** 2 décembre 2026
**Branche :** `ci/adaptation-smart-monitoring`
**Environnement :** Windows, Python 3.13.17, virtualenv local ignoré par Git.

## Étapes adaptées vérifiées

| Étape | Résultat local |
|---|---|
| Build Python | `python -m compileall -q Simulation` réussi. |
| Analyse statique | Pylint 4.1.5, score 10.00/10; seuil configuré à 10.0. |
| Tests et couverture | 51 tests réussis; couverture combinée lignes/branches 97.57 %, affichée 98 %; seuil du pipeline 85 %. |
| Package | ZIP créé avec README, modules de simulation et dépendance runtime. |
| Intégrité du package | Empreinte SHA-256 générée et comparée au ZIP; correspondance confirmée. |

## Vérification des portes

Pour contrôler le comportement de blocage sans modifier le code du projet, les seuils ont été forcés temporairement au-delà des résultats observés :

- Pylint a retourné un code d’échec avec un seuil de 10.1 alors que le score observé était 10.00/10.
- Pytest a exécuté les 51 tests, puis a échoué la porte de couverture avec un seuil de 100 % alors que la couverture était 97.57 %.
- Avec les seuils réels du pipeline (Pylint 10.0 et couverture 85 %), les contrôles locaux ont réussi.

Il s'agit de vérifications locales du comportement des commandes, pas de builds Jenkins rouges/verts. Aucun défaut n'a été injecté dans les sources et aucun historique de builds d'injection Jenkins n'est revendiqué.

## Validation Jenkins

Le Jenkinsfile adapté a été exécuté par le job Jenkins local après correction de la disponibilité de Python 3.13 pour le service Jenkins.

| Build Jenkins | Source | Résultat |
|---|---|---|
| #4 | `ci/adaptation-smart-monitoring`, commit `621c5d9` | Succès; compilation Python; Pylint 10,00/10; 51 tests réussis; couverture lignes/branches 97,57 %; seuil de 85 % dépassé; ZIP, `SHA256SUMS` et rapport XML de couverture archivés. |
| #6 | `main`, commit `691e409` | Succès; 51 tests réussis; couverture lignes de 98 %; le job a été remis sur le dépôt amont et la branche `main`. Ce build utilise le Jenkinsfile présent sur `main` et ne valide pas les étapes Pylint et package du Jenkinsfile TP5 de la branche d'adaptation. |

Le build #5 a été déclenché automatiquement pendant le changement temporaire de configuration Jenkins et a également réussi sur la branche d'adaptation. Le job est ensuite revenu à sa configuration habituelle `Medtaherak/Smart_Monitoring`, branche `main`.

## Portée non validée

SonarQube, Nexus, Docker Compose de plateforme, déploiement staging et promotion OTA ne sont pas configurés. La simulation est testée avec des appels réseau simulés; aucun test sur matériel réel ni publication ThingSpeak n'a été effectué par ce pipeline.
