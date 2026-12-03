# Rapport intermédiaire — adaptation du TP5 à Smart_Monitoring

**Projet :** Smart_Monitoring — surveillance intelligente et détection d’anomalies
**Auteur :** Mohamed Amine Ayouni
**Équipe :** Med Taher Akrimi, Kossay Yahyaoui, Mohamed Amine Ayouni et Ayoub Bourguiba
**Date de mise à jour :** 3 décembre 2026
**Branche de travail :** `ci/adaptation-smart-monitoring`

## 1. Résumé

Ce travail transpose au dépôt Smart_Monitoring les pratiques d’intégration et de livraison continue présentées dans le TP5. Le guide fourni porte sur un autre système, ThermoNode, et prévoit une plateforme Docker avec SonarQube, Nexus, un environnement staging et une promotion OTA. Smart_Monitoring contient une simulation ESP8266 et une application de détection d’anomalies en Python, ainsi qu’un projet STM32CubeIDE. L’adaptation cible donc les éléments qui peuvent être vérifiés et exécutés avec les sources et l’environnement actuellement disponibles.

Le Jenkinsfile comprend l’installation des dépendances, la compilation de syntaxe Python, Pylint, les tests avec couverture, la création d’une archive et une vérification SHA-256. Le paquet est désormais construit de façon reproductible : mêmes sources, mêmes octets d’archive et même empreinte. Les contrôles locaux sur la révision actuelle ont réussi : **56 tests**, **97,81 % de couverture combinée lignes/branches** (98 % arrondi), **Pylint 10/10**, compilation Python et validation de l’empreinte.

La PR #10 a été approuvée puis fusionnée dans `main`. Le build Jenkins #9 a ensuite validé le commit de fusion `bbd11554b30303e3baac79cc3ba7c6cdf8112bac` : **56 tests réussis**, **97,81 % de couverture combinée lignes/branches**, **Pylint 10/10**, compilation Python, création du ZIP et contrôle SHA-256 réussis. Les deux tests ThingSpeak ajoutés (réponse vide et identifiant négatif) sont ainsi couverts par ce build sur `main`.

## 2. Projet et périmètre

Le dépôt comprend des sources de simulation Python et de détection, des tests automatisés, un projet STM32F407 généré avec STM32CubeIDE et un dossier Arduino. Le flux Jenkins retenu vérifie actuellement la simulation Python. Il ne constitue pas une compilation du firmware ni une validation sur carte.

Le répertoire STM32 contient une configuration Eclipse/STM32CubeIDE et un linker script, mais aucun Makefile autonome identifié. Les outils `arm-none-eabi-gcc`, `make`, Docker et STM32CubeIDE CLI ne sont pas disponibles dans l’environnement de travail observé. Ajouter une étape de compilation STM32 sans ces prérequis ferait échouer le job ou produirait une fausse validation ; cette étape reste donc à configurer quand l’outilchain et sa version seront disponibles sur l’agent Jenkins.

Les appels réseau de la simulation sont substitués dans les tests. Le pipeline ne transmet pas de données à ThingSpeak et n’utilise aucune clé ThingSpeak. Les résultats décrivent la simulation logicielle uniquement.

## 3. Chaîne d’intégration mise en place

```text
Dépôt Git → Jenkins → dépendances Python → compilation de syntaxe
→ Pylint → pytest + JUnit + couverture → ZIP reproductible
→ contrôle SHA-256 → rapports et paquet archivés par Jenkins
```

Le job Jenkins `Smart-Monitoring-CI` pointe sur le dépôt amont `Medtaherak/Smart_Monitoring` et la branche `*/main`. Après la fusion de la PR #10, le build #9 a récupéré automatiquement la révision de fusion et exécuté le Jenkinsfile présent dans `main`. Le Jenkinsfile utilise `py -3` sur Windows et `python3` sur Unix, avec une interrogation périodique du dépôt.

| Étape | Contrôle appliqué | Résultat attendu |
|---|---|---|
| Install Python dependencies | Installation depuis `requirements-dev.txt` | Environnement prêt pour les outils de qualité |
| Build Python simulation | `compileall` sur `Simulation` et `tools` | Échec du build si une erreur de syntaxe est détectée |
| Static analysis | Pylint sur les modules applicatifs, seuil 10/10 | Échec si le score descend sous le seuil |
| Tests and coverage gate | Pytest, rapport JUnit, couverture lignes et branches, seuil 85 % | Échec si les tests échouent ou si la couverture est insuffisante |
| Package simulation | Création de `smart-monitoring-simulation.zip` et `SHA256SUMS` | Archive limitée aux fichiers nécessaires à la simulation |
| Verify package integrity | Recalcul et comparaison du SHA-256 avec le manifeste | Échec si le ZIP est absent, altéré ou si le manifeste ne correspond pas |
| Post actions | Publication JUnit et archivage des rapports et artefacts | Résultats consultables dans Jenkins |

Le script de paquetage écrit des métadonnées ZIP fixes et un ordre de fichiers stable. Le contrôle d’intégrité est une porte distincte du pipeline. Cela rend le paquet local reproductible et détecte une altération après création. Cela ne remplace pas un dépôt distant immuable tel que Nexus.

## 4. Vérifications et résultats

### 4.1 Révision de travail — validation locale

Les commandes ont été exécutées avec Python 3.13.17 et l’environnement virtuel du projet :

- `compileall` sur les sources Python et les outils : réussi ;
- Pylint 4.1.5 sur `Simulation/detection.py` et `Simulation/simulation_esp8266.py` : **10,00/10** ;
- Pytest sur `Simulation/tests` : **56 tests réussis**, dont les deux nouveaux cas ThingSpeak (corps vide et identifiant négatif) ;
- couverture combinée : **97,81 %** (98 % arrondi) ;
- création du ZIP : réussie ;
- seconde création à partir des mêmes sources : octets identiques ;
- vérification SHA-256 du ZIP : réussie ;
- test négatif de l’intégrité : l’ajout de données au ZIP fait échouer la vérification du manifeste.

Trois tests couvrent les nouveaux outils : reproductibilité de l’archive, acceptation d’une empreinte correcte et rejet d’une archive altérée. Les tests ne modifient pas les sources applicatives.

### 4.2 Exécutions Jenkins déjà observées

| Build | Révision / source | Résultat constaté | Portée |
|---|---|---|---|
| #4 | Branche `ci/adaptation-smart-monitoring`, commit `621c5d9` | Succès ; compilation Python ; Pylint 10/10 ; 51 tests ; couverture combinée 97,57 % ; ZIP, somme SHA-256 et rapport XML archivés | Valide les stages du Jenkinsfile adapté à cette révision, avant l’ajout du contrôle SHA-256 séparé |
| #5 | Branche d’adaptation, déclenché lors d’un changement temporaire de configuration | Succès | Exécution de la version précédente du pipeline adapté |
| #6 | `main`, commit `691e409` | Succès ; 51 tests ; couverture lignes 98 % | Jenkinsfile historique de `main`, ne valide pas les nouvelles étapes Pylint, package et vérification d’intégrité |
| #7 | `ci/adaptation-smart-monitoring`, commit `8695546711493830ddb1cb96a8c1751f613e4d79` | **Succès en 46 s** ; compilation Python ; Pylint 10/10 ; **54 tests réussis** ; couverture combinée 97,70 % ; ZIP, manifeste SHA-256 et couverture archivés ; étape `Verify package integrity` réussie | Valide l’itération précédente, avant les deux tests ThingSpeak ajoutés ensuite |
| #9 | `main`, commit de fusion `bbd11554b30303e3baac79cc3ba7c6cdf8112bac` (PR #10) | **Succès** ; compilation Python ; Pylint 10/10 ; **56 tests réussis** ; couverture combinée 97,81 % ; ZIP créé, manifeste SHA-256 vérifié, rapports JUnit/couverture et artefacts archivés | Valide la PR #10 fusionnée et les deux tests ThingSpeak supplémentaires sur `main` |

Le Stage View du build #4 indiquait environ **1 min 9 s** au total ; le build #7 de la révision précédente a pris **46 s**. Les durées affichées pendant le build #9 n’étaient pas stabilisées dans la console consultée ; aucune durée précise n’est donc revendiquée ici.

## 5. Correspondance avec le TP5

| Élément du TP5 | Adaptation au projet | État |
|---|---|---|
| Dépôt et pipeline versionné | Jenkinsfile versionné et intégré à `main` par la PR #10 | Réalisé ; build #9 valide la révision fusionnée |
| Build reproductible | Dépendances Python déclarées ; archive ZIP à métadonnées déterministes | Réalisé pour la simulation Python ; image Docker épinglée absente |
| Analyse statique | Pylint avec seuil bloquant 10/10 | Réalisé pour les modules Python ciblés |
| Tests et qualité | Pytest, JUnit, couverture de branches et seuil 85 % | Réalisé ; 56 tests et 97,81 % sur le build #9 de `main` |
| Porte SonarQube | Aucun serveur, scanner, projet ou webhook n’est configuré | Non réalisé ; Pylint n’est pas présenté comme SonarQube |
| Intégration conteneurisée | Tests réseau simulés ; aucun Compose de services de test | Non réalisé / non adapté aux services actuellement présents |
| Artefact et intégrité | ZIP reproductible, empreinte SHA-256 et vérification avant archivage | ZIP et somme vérifiés puis archivés par Jenkins #9 ; publication Nexus et preuve d’immutabilité distante absentes |
| Tag de version | Aucun tag `v0.3.0` créé | À décider par l’équipe après validation de la version livrable |
| Staging et approbation | Aucun environnement staging ou étape de promotion configurés | Non réalisé ; cible et procédure d’approbation à fournir |
| Déploiement pilote / OTA | Pas de flotte cible ni de journal OTA dans le périmètre testé | Non réalisé ; aucune preuve matérielle revendiquée |
| Historique rouge/vert de Jenkins | Builds #4, #5, #7 et #9 réussis ; #9 valide le Jenkinsfile fusionné sur `main` | Injection de seuils vérifiée localement, sans build Jenkins rouge dédié |

Les seuils ont aussi été testés localement avec des valeurs volontairement impossibles : Pylint échoue avec 10,1 lorsque le score est 10,0, et la porte de couverture échoue à 100 % lorsque le résultat est inférieur. Ces essais prouvent le comportement bloquant des commandes, mais pas l’historique Jenkins rouge demandé dans le scénario TP5.

## 6. Sécurité, limites et conditions de complétion

Aucun secret ThingSpeak n’est requis par ces tests simulés et aucun secret n’a été ajouté au pipeline ou à l’archive. Cette observation ne remplace pas un audit historique complet du dépôt Git.

Les limites suivantes restent explicites :

- pas de validation du firmware STM32 sur une toolchain installée ni de test sur matériel réel ;
- pas de SonarQube ni de Quality Gate distante ;
- pas de Nexus, de publication distante ou de vérification d’immutabilité par rejeu ;
- pas d’environnement staging, d’approbation de livraison ou de déploiement OTA ;
- aucun audit historique complet du dépôt Git pour rechercher des secrets ;

Pour traiter ces éléments, il faudra un agent Jenkins équipé de la toolchain STM32 si la compilation firmware est exigée, les URL et accès aux services SonarQube/Nexus, une cible de staging et une politique d’approbation OTA. Les secrets éventuels devront être enregistrés dans le magasin de credentials Jenkins, jamais dans le dépôt.

## 7. Conclusion

La partie CI adaptée à la simulation Python est intégrée à `main` et validée par le build Jenkins #9 : 56 tests réussis, couverture combinée de 97,81 %, Pylint 10/10, compilation Python et contrôle SHA-256 réussis. Les volets qui nécessitent des infrastructures non disponibles — SonarQube, Nexus, staging, OTA et validation sur carte STM32 — restent explicitement hors du périmètre réalisé et requièrent les ressources décrites dans ce rapport.
