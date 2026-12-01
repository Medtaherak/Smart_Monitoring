# Intégration continue avec Jenkins

Le fichier `Jenkinsfile` automatise les vérifications Python du projet à chaque exécution du pipeline :

1. installation des dépendances de développement depuis `requirements-dev.txt` ;
2. exécution de `Simulation/tests` avec pytest ;
3. calcul de la couverture avec pytest-cov ;
4. publication du rapport de tests au format JUnit et archivage du rapport XML de couverture.

Le pipeline prend en charge un agent Linux (`python3`) ou Windows (`py -3`). L’agent doit disposer de Python 3, pip et d’un accès à Internet pour installer les dépendances. Jenkins doit avoir les plugins Pipeline, GitHub Branch Source et JUnit.

## Configuration Jenkins

1. Créer un Multibranch Pipeline dans Jenkins.
2. Ajouter le dépôt GitHub du projet comme source et configurer les identifiants de lecture si le dépôt est privé.
3. Activer la découverte des branches et des pull requests.
4. Enregistrer puis lancer une analyse du dépôt. Jenkins détectera le `Jenkinsfile` à la racine.

Les tests de simulation utilisent des appels réseau simulés. Le pipeline ne transmet pas de données à ThingSpeak et ne nécessite aucune clé API. Ne pas ajouter `THINGSPEAK_WRITE_KEY` aux variables d’environnement Jenkins pour cette suite.

## Rapports produits

- `reports/pytest.xml` : résultats consultables dans l’interface Jenkins.
- `reports/coverage.xml` : rapport de couverture archivé avec les artefacts du build.

Les rapports complets sont générés à chaque exécution et restent des artefacts Jenkins. Une synthèse de la première exécution Windows réussie est conservée dans [la preuve du build #3](preuves/jenkins-build-3.md) ; le journal brut n’est pas ajouté au dépôt, car il contient des chemins locaux propres à la machine.
