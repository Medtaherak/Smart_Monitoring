# Rapport intermédiaire — adaptation du TP5 à Smart_Monitoring

**Projet :** Smart_Monitoring — simulation ESP8266 et détection d'anomalies
**Auteur :** Mohamed Amine Ayouni
**Équipe :** Med Taher Akrimi, Kossay Yahyaoui, Mohamed Amine Ayouni et Ayoub Bourguiba
**Date :** 1 décembre 2026
**État :** adaptation locale en cours; exécution Jenkins après modification à réaliser.

## 1. Périmètre du travail

Le guide TP5 fourni par l'enseignante décrit un projet ThermoNode. Sa chaîne comprend le firmware C, une passerelle, des conteneurs Docker, SonarQube, Nexus, un environnement staging et une flotte pilote OTA. Le dépôt travaillé ici est différent : Smart_Monitoring vise le suivi électrique autour de STM32, ESP8266, NanoEdge AI et ThingSpeak. La partie actuellement testée automatiquement est une simulation Python de l'ESP8266 et de la détection d'anomalies.

Le TP5 est donc adapté aux composants réellement présents. L'objectif de cette adaptation est de faire exécuter automatiquement la vérification de syntaxe Python, l'analyse statique, les tests, une porte de couverture et la création d'un paquet traçable. Les services et déploiements propres à ThermoNode sont signalés comme non configurés; aucun résultat ne leur est attribué.

## 2. Architecture CI adaptée

Le flux prévu est :

```text
GitHub (main) → job Jenkins Smart-Monitoring-CI → dépendances Python
→ compilation de syntaxe → Pylint → pytest et couverture → ZIP + SHA-256
→ rapports et artefacts archivés dans Jenkins
```

Le job Jenkins déjà utilisé est un pipeline unique configuré depuis le dépôt SCM sur `main`. Le Jenkinsfile adapté active une interrogation périodique toutes les deux minutes. Un premier lancement manuel après la mise à jour est nécessaire pour que Jenkins charge le nouveau trigger.

Les appels réseau de la simulation sont simulés dans les tests. Le pipeline n'écrit pas sur ThingSpeak et n'a besoin d'aucun secret ThingSpeak. Le paquet ne contient que le README, les deux modules Python applicatifs et les dépendances runtime de la simulation.

## 3. Étapes du pipeline

| Stage | Contrôle ou commande | Rapport / porte | Résultat local |
|---|---|---|---|
| Install Python dependencies | `pip install -r requirements-dev.txt` | Prépare pytest, pytest-cov et Pylint | Dépendances installées dans le virtualenv local |
| Build Python simulation | `python -m compileall -q Simulation` | Arrêt si erreur de syntaxe | Réussi |
| Static analysis | Pylint 4.1.5 sur `detection.py` et `simulation_esp8266.py` | Porte fixée à 10/10 | 10.00/10 |
| Tests and coverage gate | pytest sur `Simulation/tests`, mesure lignes et branches | JUnit; couverture totale minimale 85 % | 51 tests, 97.57 % |
| Package simulation | Script de paquetage Python | ZIP et SHA-256 | ZIP produit; empreinte vérifiée |

Le seuil de couverture de 85 % est un seuil global combinant lignes et branches fourni par pytest-cov. Le rapport affiche séparément les branches observées. Il ne s'agit pas d'une porte SonarQube.

## 4. Résultats et preuves locales

La validation locale effectuée avec Python 3.13.17 a donné :

- vérification de syntaxe réussie;
- Pylint 4.1.5 : 10.00/10;
- 51 tests passés;
- couverture globale combinée : 97.57 %, arrondie à 98 % dans le rapport terminal;
- ZIP de la simulation construit et empreinte SHA-256 correspondante.

Le seuil Pylint a été contrôlé avec un seuil temporaire de 10.1 : le code de retour était non nul. La porte de couverture a aussi été contrôlée avec un seuil temporaire de 100 % : les 51 tests passaient, mais la commande échouait au contrôle de couverture (97.57 %). Ces contrôles démontrent localement que les seuils peuvent bloquer le pipeline. Aucun défaut n'a été ajouté aux sources pour ces essais.

La preuve détaillée des commandes et de leurs limites figure dans `docs/preuves/tp5-adaptation-validation.md`. Le build Jenkins #3 documenté précédemment a réussi 51 tests et 98 % de couverture avec l'ancien Jenkinsfile. Il ne constitue pas une preuve d'exécution Jenkins des stages Pylint et paquetage ajoutés ici. Le Jenkinsfile adapté doit encore être chargé et exécuté sur l'instance Jenkins.

## 5. Correspondance avec les étapes du guide TP5

| Étape du guide | Adaptation à Smart_Monitoring | État |
|---|---|---|
| Plateforme Jenkins/SonarQube/Nexus | Jenkins local est déjà installé; aucun stack Docker de plateforme ou service Sonar/Nexus n'est présent dans le dépôt. | Jenkins disponible; Sonar/Nexus non configurés |
| Image de build reproductible | Le projet ne possède pas `ci/Dockerfile.build` ni un environnement Docker configuré. Les dépendances de développement sont déclarées dans `requirements-dev.txt`, mais il n'y a pas d'image épinglée. | Partiel |
| Build et analyse statique | Compilation de syntaxe Python et Pylint sur les modules de simulation. Le build du firmware STM32/ESP8266 n'est pas défini dans ce pipeline. | Adapté et testé localement |
| Tests et qualité | Pytest avec JUnit et seuil de couverture; contrôle local des seuils bloquants. | Adapté et testé localement |
| SonarQube Quality Gate | Aucun serveur, projet, scanner ou token n'est configuré. Pylint est conservé comme analyse statique locale, sans prétendre remplacer Sonar. | Non fait |
| Tests d'intégration conteneurisés | Les tests actuels sont des tests de simulation et utilisent des appels réseau simulés; aucun broker ou service gateway du TP ThermoNode n'est présent. | Non applicable au périmètre actuel |
| Publication d'artefacts Nexus | La simulation est empaquetée en ZIP et son hash vérifié; Jenkins doit archiver le ZIP. Aucun Nexus n'est configuré et l'immutabilité d'un dépôt distant n'est pas démontrée. | Partiel |
| Staging et promotion pilote OTA | Aucun endpoint staging ni flotte de nœuds OTA n'existe dans le projet. Pas de test matériel réel. | Non fait / hors périmètre actuel |
| Rapport et historique rouge/vert Jenkins | Une synthèse des validations locales est disponible. Il faut exécuter le Jenkinsfile modifié et collecter les preuves Jenkins; les tests locaux à seuil forcé ne sont pas des builds Jenkins. | Partiel |

## 6. Sécurité, limites et prochaines actions

Le pipeline ne nécessite pas de clé ThingSpeak puisque les tests sont simulés. Aucun jeton ni mot de passe n'a été ajouté au dépôt. L'artefact de simulation n'est ni un firmware compilé ni un paquet livré à un appareil.

Les étapes encore dépendantes de l'environnement sont : installer/configurer SonarQube et Nexus si l'enseignante exige leur démonstration; fournir une cible staging et une politique d'approbation si un déploiement est attendu; définir comment compiler les firmware réels avec leurs toolchains; puis exécuter le nouveau Jenkinsfile sur Jenkins et enregistrer sa sortie console, sa Stage View, les rapports et la durée de chaque stage. La validation sur matériel réel reste distincte de la simulation.

Le rapport final du TP devra être complété avec le numéro et la durée du build Jenkins adapté, les captures d'écran demandées, les résultats des services effectivement configurés et les décisions de l'équipe sur tag/version. Aucune livraison v0.3.0 n'est créée automatiquement par cette adaptation.
