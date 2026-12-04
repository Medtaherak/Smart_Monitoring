# Rapport de revue DevOps — Smart Monitoring

**Lot 4 · Ayoub Bourguiba · Mise à jour du 4 décembre 2026**

La revue porte sur les changements proposés par les trois autres membres et sur la version intégrée de la simulation. Les décisions ci-dessous sont des conclusions techniques à discuter en équipe. Seules les actions visibles dans GitHub constituent des approbations officielles.

## 1. Révisions et périmètre

| Contribution | Révision examinée | État observé dans l’historique |
|---|---|---|
| Kossay Yahyaoui, [PR 1](https://github.com/Medtaherak/Smart_Monitoring/pull/1) | 1be3af2 | Intégrée par d9a7737 |
| Med Taher Akrimi, [PR 2](https://github.com/Medtaherak/Smart_Monitoring/pull/2) | e249bf8 | Fermée sans fusion (GitHub : closed, merged=false). Les corrections utiles ont été reprises dans les contributions intégrées, selon le retour de Med Taher. |
| Mohamed Amine Ayouni, [PR 3](https://github.com/Medtaherak/Smart_Monitoring/pull/3) | 1041bb9 | Intégrée par 54936c3 |
| Ayoub Bourguiba, [PR 4](https://github.com/Medtaherak/Smart_Monitoring/pull/4) | 6da2e30 | Intégrée dans main par cc8c385. Approbation de Kossay visible dans la capture du 30 novembre |
| Ayoub Bourguiba, PR #9 | `19911cb` avant cette actualisation | Rapport du Lot 4 en dernière revue |
| Mohamed Amine Ayouni, PR #10 | `a889c8b` | Pipeline et tests ThingSpeak intégrés par `bbd11554` |
| Kossay Yahyaoui, PR #11 | `113a064` | Tests du Lot 2 intégrés par `262e9f9` |
| Mohamed Amine Ayouni, PR #12 | `d6e41fb` | Preuve Jenkins #9 intégrée par `4da76c3` |

[Sortie git log complète](preuves/historique-git.txt) · [Vue graphique de la sortie enregistrée](preuves/historique-git.png) · [Capture GitHub de la revue documentaire](preuves/capture-revue-pr4.png).

## 2. Revue croisée

| Membre, fichier et lignes sur sa révision | Constat et conséquence | Priorité, recommandation et décision |
|---|---|---|
| Kossay · Simulation/tests/test_detection.py, 107–127 | Le test documente la zone entre seuil et jeu synthétique, puis compare le classement des trois scénarios avec le drapeau envoyé au serveur. Cela couvre une incohérence entre simulation et télémétrie. | Tests relus. Le classement à 5,4 A reste une décision provisoire à valider avec Taher. |
| Med Taher · Simulation/simulation_esp8266.py, 59–72 | Un HTTP 200 avec un texte vide, négatif ou non numérique satisfait le critère « différent de 0 ». L’affichage de l’exception réseau peut inclure l’URL de requête avec ses paramètres. | Constat historique sur la version fermée. La PR 3 intégrée vérifie un identifiant positif et limite les informations affichées lors des erreurs réseau. Aucune fusion de la PR 2 à effectuer. |
| Mohamed Amine · Simulation/simulation_esp8266.py, 67–98 et Simulation/tests/test_simulation_esp8266.py, 62–95 | L’envoi distingue erreur réseau, HTTP refusé, réponse illisible et identifiant non positif. Les tests injectent un transport factice et contrôlent le texte affiché. | Accepté pour le transport simulé. Remarque traitée dans la PR #10 par deux tests explicites. Pour un déploiement, vérifier aussi la configuration des journaux du proxy. |

## 3. Contrôles historiques du 1er décembre 2026

Sur une copie de main à d9a7737, Python 3.12.14, pytest 9.2.0, Pylint 4.1.5 et cppcheck 2.22.0. Les tests portent sur la simulation PC et utilisent des doubles pour les appels réseau.

| Contrôle | Résultat | Suite |
|---|---|---|
| pytest après fusion des PR 1 et 3 | 51 réussites, 0 échec. [Sortie](preuves/pytest.txt) | Refaire le contrôle sur chaque future fusion. |
| Pylint initial | 9,82/10. C0116 sur main() du simulateur et C0115 sur SimulationParams. [Sortie](preuves/pylint-avant.txt) | Deux docstrings ajoutées dans cette proposition, sans désactiver de règle. |
| Pylint et pytest après corrections | 10,00/10 ; 51 tests réussis. [Pylint](preuves/pylint-apres.txt) · [pytest](preuves/pytest-apres-docstrings.txt) | Faire relire les deux ajouts par les responsables des fichiers. |
| cppcheck sur Core/Src/main.c | Quatre remarques de portée de variables (209, 210, 313, 315), un diagnostic sur le compteur matériel (190) et un paramètre potentiellement const (745). [Sortie](preuves/cppcheck.txt) | Portée : style, faible priorité. Compteur DWT : possible faux positif à vérifier avec les en-têtes CMSIS et les accès volatils de la cible. Paramètre : vérifier le prototype HAL avant modification. |
| Secrets et fichiers sensibles | Deux alertes qualifiées sur 19 fichiers du périmètre initial. [Détail du contrôle](preuves/secrets.md) | Refaire sur la révision finale et après les changements de configuration. |
| SonarQube | Scanner et Docker CLI absents de l’environnement de revue, aucun serveur de projet fourni. | Analyse en attente. Si le groupe fournit l’instance et le projet, consigner commit, date, état du quality gate et lien de l’analyse. Garder le jeton hors Git. |

Depuis la racine, avec les outils installés dans l’environnement Python :

```bash
python -m pip install -r requirements-dev.txt pylint==4.1.5
python -m pytest -q Simulation/tests
python -m pylint --persistent=n Simulation/simulation_esp8266.py Simulation/detection.py
cppcheck --enable=warning,style,performance,portability --std=c11 --quiet Stage_ete_stm/Stage_ete_stm/Core/Src/main.c
git log --graph --oneline --decorate --all -25
```

### Traçabilité des exécutions de pytest

Rejeu du 1er décembre dans une copie propre de chaque commit, avec la commande `python -m pytest -q Simulation/tests`. Le nombre correspond aux tests présents dans chaque révision.

| Révision | SHA Git complet testé | Résultat |
|---|---|---|
| Fusion PR 3 | `54936c3977a64a64eafd17006b430fe54e75a1db` | 8 réussites |
| Fusion PR 1, après la PR 3 | `d9a7737516436555fd9aa0ae9041558e9074692b` | 51 réussites |
| Lot 4, deux docstrings ajoutées | `fd83b230532cf7dce10feb901433087b9f8b03a4` | 51 réussites |
| Fusion PR 6 dans main | `0bbe6aae3093d5ba2e93776b62d2ae0df080fba2` | 51 réussites |
| main vérifiée après fusion PR 8 | `691e409b0616758699115a687f2cb816875637f1` | 51 réussites |

Les 51 tests du contrôle initial ont été exécutés après la fusion de la PR 1. Le commit de fusion antérieur de la PR 3 contenait alors huit tests. La vérification après fusion du lot 4 correspond à la ligne PR 6. [Journal du rejeu](preuves/pytest-par-revision.txt).

### Suivi des retours

| Membre | Retour documenté | Décision ou point ouvert |
|---|---|---|
| Med Taher | A validé explicitement la formulation sur la fermeture sans fusion et la reprise des corrections utiles dans son message transmis à Ayoub. | Retour reçu. |
| Kossay | Kossay confirme ses approbations des [PR #4](https://github.com/Medtaherak/Smart_Monitoring/pull/4#pullrequestreview-6121690142) et [#5](https://github.com/Medtaherak/Smart_Monitoring/pull/5#pullrequestreview-6129731313). Pour la [PR #6](https://github.com/Medtaherak/Smart_Monitoring/pull/6#pullrequestreview-6129963194), GitHub enregistre une revue `APPROVED` du compte `koussay2002` sur `fd83b23`. Kossay indique avoir approuvé uniquement les PR #4 et #5 à cette étape. La confirmation technique sur les seuils provient de son message du 2 décembre. | Retour reçu le 2 décembre par message transmis à Ayoub. Kossay confirme la docstring de SimulationParams et le comportement aux limites. La décision sur la zone intermédiaire reste ouverte avec Taher. |
| Mohamed Amine | Deux tests ajoutés au commit `a889c8b` vérifient le rejet des réponses HTTP 200 avec corps vide ou identifiant `-7`. Tous deux ont réussi au build #9. | La docstring de `main()` figure dans le code analysé. La [demande de confirmation](https://github.com/Medtaherak/Smart_Monitoring/pull/9#issuecomment-7358172062) reste la dernière trace explicite retrouvée sur ce point. |

Kossay confirme que 5,0 A et 50 °C sont des paramètres de simulation. Leur utilisation comme seuils de sécurité sort du périmètre validé. À température normale, `test_valeurs_limites` vérifie que 4,99 A et 5,0 A donnent `NORMAL` et que 5,01 A donne `SURINTENSITE`.

Le jeu synthétique couvre 2 à 3 A en fonctionnement normal et commence à 5,8 A pour la surintensité. Pour un courant supérieur à 3 A et inférieur ou égal à 5,0 A, le simulateur renvoie `NORMAL` à température normale, même hors de la plage normale du jeu. Dans l’intervalle ouvert entre 5,0 et 5,8 A, le jeu ne fixe aucun classement. Le test `test_zone_entre_seuil_de_simulation_et_jeu_de_donnees` documente le choix actuel pour 5,4 A, classé `SURINTENSITE` par le seuil de simulation. **Décision provisoire, à valider avec Taher avant de la retenir comme exigence de l’équipe.**

Consigner pour chaque réponse la date, le lien du commentaire et la décision ou la correction correspondante. Le contrôle SonarQube reste en attente de l’environnement. Pylint sur les deux modules applicatifs de main à 691e409 donne 10,00/10.

## 4. Conflit et préparation de la version

Dans un dépôt temporaire, deux branches ont modifié la même ligne de suivi. La fusion a signalé le conflit. La résolution a conservé les deux contributions ; le contenu du commit de fusion et le statut propre ont été vérifiés. [Transcription de l’exercice](preuves/conflit-exercice.txt).

Avant le tag, le groupe doit convenir du contenu de la version, examiner les retours encore attendus et confirmer les contributions incluses. Sur main synchronisée, relever le SHA, relancer pytest et Pylint, vérifier le statut avec git status et la disponibilité du numéro avec git tag --list. Après accord du groupe, créer un tag annoté sur ce SHA et pousser ce seul tag. Aucun tag de livraison n’a été créé lors de cette revue.

## 5. Vérification du 2 décembre 2026 et revue de la PR #11

| Version | Pytest | Pylint 4.1.5 |
|---|---:|---|
| main synchronisée, `cc8c385c8084ccf51c6a5711dd3775683e240dd7` | 51/51 | 10/10 sur les deux modules applicatifs |
| PR #11, `113a064aa6357f11d816d9547d4fff9404a501e4` | 51/51 | 10/10 sur les modules applicatifs et 10/10 sur les deux fichiers de tests modifiés |
| Fusion locale de main, #9, #10 et #11 dans cet ordre | 54/54 | Mêmes périmètres et mêmes notes que pour la PR #11 |

La PR #11 centralise les imports via `pythonpath = Simulation` dans pytest.ini. La comparaison des trois fichiers conserve les assertions, les paramètres et les doublures réseau. Les docstrings explicitent notamment le comportement au seuil. Avis technique favorable sur le SHA examiné. Les trois tests supplémentaires de la PR #10 portent sur la reproductibilité du paquet, la vérification de son empreinte et le rejet d’un paquet altéré. Les trois fusions locales se sont appliquées sans conflit. Les PR #9, #10 et #11 étaient ouvertes lors du contrôle. Les copies de test étaient propres avant et après exécution.

[Commandes, sorties, SHA et historique](preuves/controle-2026-12-02.txt). Cppcheck retrouve six diagnostics de style sur le fichier C examiné. Le contrôle ciblé des secrets retrouve les deux faux positifs déjà documentés. La transcription de l’exercice de conflit reste disponible en section 4.

**SonarQube.** Aucun exécutable sonar-scanner ni Docker CLI dans le PATH de cet environnement de revue. Aucune URL de serveur ni clé de projet fournie pour cette analyse. Exécution impossible dans ces conditions. Aucun rapport, score ou Quality Gate disponible.

## 6. Build Jenkins #9 et préparation de la livraison · 3 décembre 2026

Le job `Smart-Monitoring-CI` a réussi sur `main` au commit `bbd11554b30303e3baac79cc3ba7c6cdf8112bac` (fusion de la PR #10). Pytest a réussi les **56 tests**. La couverture combinée lignes et branches atteint **97,81 %** pour un seuil de 85 %. Pylint donne **10/10** sur les deux modules applicatifs. L’empreinte SHA-256 recalculée pour le ZIP correspond au manifeste `SHA256SUMS`. Jenkins a enregistré le rapport JUnit et archivé les artefacts. [Preuve du build #9](https://github.com/Medtaherak/Smart_Monitoring/blob/d6e41fbacd30ad4b95e9cbca225dbf96e8df4f3a/docs/preuves/jenkins-build-9-main.md).

La PR #12 a ensuite intégré cette preuve, puis la PR #11 a été fusionnée dans `main` au SHA `262e9f90d04157067bbd12ac2c7c427f0c5e89f8`. Le build #9 précède ces deux fusions.

Après la dernière relecture et la fusion de la PR #9, Ayoub synchronisera `main`, relancera Pytest et Pylint, vérifiera la propreté du dépôt et communiquera le SHA complet testé. Le tag annoté proposé, `v1.0.0`, sera créé et poussé après validation collective de ce SHA et du numéro.
