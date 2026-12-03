# Preuve Jenkins — build #9 sur `main`

**Date :** 3 décembre 2026  
**Job :** `Smart-Monitoring-CI`  
**Build :** [#9 — console Jenkins](http://localhost:8080/job/Smart-Monitoring-CI/9/console)  
**Dépôt configuré :** `https://github.com/Medtaherak/Smart_Monitoring.git`  
**Branche construite :** `main`  
**Commit :** `bbd11554b30303e3baac79cc3ba7c6cdf8112bac` — fusion de la PR #10.

## Résultat

Le build s’est terminé avec le statut **SUCCESS**. Jenkins a récupéré le `Jenkinsfile` depuis `main`, puis a exécuté toutes les étapes définies dans le pipeline.

| Étape | Résultat vérifié |
|---|---|
| Installation des dépendances Python | Réussie avec Python 3.13.17 |
| Compilation de syntaxe (`compileall`) | Réussie |
| Analyse statique Pylint | **10,00/10** |
| Tests et couverture | **56 tests réussis** ; **97,81 %** de couverture combinée lignes/branches ; seuil minimal de 85 % satisfait |
| Création du paquet de simulation | Archive ZIP et manifeste `SHA256SUMS` créés |
| Vérification d’intégrité | **Réussie** — empreinte SHA-256 du ZIP conforme au manifeste |
| Actions finales Jenkins | Rapport JUnit enregistré et artefacts archivés |

Les deux cas ThingSpeak ajoutés avant la fusion — réponse vide et identifiant négatif — font partie des 56 tests exécutés par ce build.

## Configuration Jenkins constatée

Le job `Smart-Monitoring-CI` conserve sa configuration de référence : le dépôt amont `Medtaherak/Smart_Monitoring`, le spécificateur `*/main`, le chemin `Jenkinsfile` et le déclenchement périodique SCM `H/2 * * * *`. Le build #9 confirme également qu’il a effectivement récupéré le commit de fusion indiqué ci-dessus.

## Périmètre et limites

Cette preuve valide la chaîne CI de la simulation Python et la création/intégrité de son ZIP. Elle ne constitue pas une validation de firmware ni une validation sur carte STM32. SonarQube, Nexus, staging et OTA restent non configurés ; leur mise en place demande respectivement un serveur/scanner et une Quality Gate, un dépôt d’artefacts, une cible staging avec procédure d’approbation, et une cible matérielle avec une chaîne de déploiement OTA sécurisée. Les tests ThingSpeak utilisent des réponses simulées et n’envoient pas de données réelles.

Les artefacts et rapports détaillés restent consultables sur l’instance locale Jenkins du poste qui a exécuté le build.
