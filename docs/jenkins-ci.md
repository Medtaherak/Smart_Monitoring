# Pipeline Jenkins de Smart_Monitoring

Le pipeline est adapté à la simulation Python ESP8266 du dépôt. Il ne reprend pas à l’identique le pipeline ThermoNode du guide TP5, dont les répertoires firmware/gateway, les services Docker, SonarQube et Nexus ne sont pas présents dans ce projet.

## Étapes automatisées

1. Installer les dépendances de `requirements-dev.txt`.
2. Vérifier la syntaxe des modules Python avec `compileall`.
3. Analyser les deux modules applicatifs avec Pylint, avec un seuil de 10/10.
4. Exécuter `Simulation/tests`, produire le rapport JUnit et vérifier une couverture globale d’au moins 85 %. `--cov-branch` inclut les branches dans la mesure.
5. Créer un ZIP limité au code de la simulation et à ses dépendances runtime, puis écrire son empreinte SHA-256.
6. Publier les résultats JUnit et archiver XML de couverture, ZIP et empreinte comme artefacts Jenkins.

Les commandes fonctionnent sous Linux (`python3`) et Windows (`py -3`). Pylint est épinglé à `4.1.5`. Le pipeline poll le dépôt toutes les deux minutes une fois que Jenkins a chargé cette version du `Jenkinsfile`.

## Configuration de ce Jenkins local

Le job existant est un Pipeline unique configuré « Pipeline script from SCM », sur le dépôt GitHub de Smart_Monitoring et sa branche `main`. Après fusion du Jenkinsfile adapté, lancer une première fois **Build Now** pour charger le nouveau trigger `pollSCM`; les pushes ultérieurs seront détectés périodiquement.

Les tests simulent les appels réseau. Ils ne publient pas vers ThingSpeak et ne nécessitent aucune clé API. Ne pas ajouter `THINGSPEAK_WRITE_KEY` à Jenkins pour cette suite.

## Rapports et limites

- `reports/pytest.xml` : résultats JUnit affichés dans Jenkins.
- `reports/coverage.xml` : rapport XML de couverture.
- `dist/smart-monitoring-simulation.zip` et `dist/SHA256SUMS` : paquet et empreinte SHA-256.
- Les rapports Pylint figurent dans la console du build.

Ces fichiers de build sont des artefacts Jenkins et ne doivent pas être commités. Une synthèse du build historique #3 est conservée dans [sa preuve](preuves/jenkins-build-3.md). Les validations du pipeline adapté sur la machine de développement sont consignées séparément dans [la preuve d’adaptation TP5](preuves/tp5-adaptation-validation.md). Elles ne remplacent pas une exécution Jenkins du nouveau Jenkinsfile.

## Étapes TP5 non configurées

SonarQube, Nexus, une cible staging, une flotte OTA, un build de firmware embarqué et les preuves de tests rouges/verts par injection ne sont pas fournis par ce dépôt ou cette machine. Pylint et l’archive Jenkins sont des adaptations partielles; ils ne doivent pas être présentés comme équivalents à SonarQube, Nexus ou à un déploiement matériel.
