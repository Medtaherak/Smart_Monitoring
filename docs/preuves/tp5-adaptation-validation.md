# Validation de l’adaptation TP5 — Smart_Monitoring

**Mise à jour :** 2 décembre 2026
**Branche :** `ci/adaptation-smart-monitoring`

## Validation locale de la révision actuelle

Environnement : Windows, Python 3.13.17, environnement virtuel du dépôt.

| Contrôle | Résultat |
|---|---|
| `compileall -q Simulation tools` | Réussi |
| Pylint sur `Simulation/detection.py` et `Simulation/simulation_esp8266.py` | 10,00/10 |
| Pytest sur `Simulation/tests` | 54 réussis |
| Couverture combinée lignes et branches | 97,70 % (98 % arrondi) |
| Création de l’archive de simulation | Réussie |
| Reproductibilité | Deux ZIP produits à partir des mêmes entrées sont identiques octet par octet |
| Vérification du manifeste SHA-256 | Réussie |
| Détection d’une archive altérée | Le test négatif confirme l’échec de vérification attendu |

Les trois nouveaux tests vérifient la reproductibilité, l’acceptation d’une somme valide et le rejet d’une archive altérée.

## Builds Jenkins observés

| Build | Source | Résultat et limites |
|---|---|---|
| #4 | `ci/adaptation-smart-monitoring`, commit `621c5d9` | Réussi : 51 tests, Pylint 10/10, couverture combinée 97,57 %, compilation Python, ZIP et empreinte archivés. Il précède l’ajout de l’étape Jenkins distincte `Verify package integrity`. |
| #5 | Branche d’adaptation | Réussi sur le pipeline précédent, déclenché pendant un changement temporaire de configuration. |
| #6 | `main`, commit `691e409` | Réussi : 51 tests et couverture lignes 98 %, avec le Jenkinsfile historique de `main`; ne valide pas les nouveaux stages de l’adaptation. |

Le Stage View de #4 indiquait environ 1 min 9 s : dépendances 30 s, compilation 1 s, Pylint 7 s, tests/couverture 6 s, paquetage 1 s et post-actions environ 0,56 s. Ces temps ne sont pas ceux de la révision actuelle.

**État de preuve :** les dernières modifications sont validées en local ; un nouveau build Jenkins de la révision finale reste nécessaire. Les builds historiques ci-dessus ne sont pas utilisés pour prétendre que ce nouveau build a déjà eu lieu.

## Limites d’infrastructure

SonarQube, son webhook et Quality Gate; Nexus et son contrôle d’immutabilité; Docker Compose d’intégration; staging; approbation OTA; toolchain de compilation STM32; et tests sur matériel réel ne sont pas configurés ou disponibles dans l’environnement validé. Les tests ThingSpeak utilisent des appels simulés et ne publient pas de données réelles.
