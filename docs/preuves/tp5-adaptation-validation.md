# Validation de l’adaptation TP5 — Smart_Monitoring

**Mise à jour :** 2 décembre 2026
**Branche :** `ci/adaptation-smart-monitoring`

## Validation locale de la révision actuelle

Environnement : Windows, Python 3.13.17, environnement virtuel du dépôt.

| Contrôle | Résultat |
|---|---|
| `compileall -q Simulation tools` | Réussi |
| Pylint sur `Simulation/detection.py` et `Simulation/simulation_esp8266.py` | 10,00/10 |
| Pytest sur `Simulation/tests` | 56 réussis, dont deux cas ThingSpeak ajoutés après Jenkins #7 |
| Couverture combinée lignes et branches | 97,81 % (98 % arrondi) |
| Création de l’archive de simulation | Réussie |
| Reproductibilité | Deux ZIP produits à partir des mêmes entrées sont identiques octet par octet |
| Vérification du manifeste SHA-256 | Réussie |
| Détection d’une archive altérée | Le test négatif confirme l’échec de vérification attendu |

Les trois tests de paquetage vérifient la reproductibilité, l’acceptation d’une somme valide et le rejet d’une archive altérée. Deux tests ThingSpeak supplémentaires vérifient le rejet d’un corps de réponse vide et d’un identifiant négatif.

## Builds Jenkins observés

| Build | Source | Résultat et limites |
|---|---|---|
| #4 | `ci/adaptation-smart-monitoring`, commit `621c5d9` | Réussi : 51 tests, Pylint 10/10, couverture combinée 97,57 %, compilation Python, ZIP et empreinte archivés. Il précède l’ajout de l’étape Jenkins distincte `Verify package integrity`. |
| #5 | Branche d’adaptation | Réussi sur le pipeline précédent, déclenché pendant un changement temporaire de configuration. |
| #6 | `main`, commit `691e409` | Réussi : 51 tests et couverture lignes 98 %, avec le Jenkinsfile historique de `main`; ne valide pas les nouveaux stages de l’adaptation. |
| #7 | `ci/adaptation-smart-monitoring`, commit `8695546711493830ddb1cb96a8c1751f613e4d79` | **Réussi en 46 s** : compilation Python, Pylint 10/10, **54 tests**, couverture combinée 97,70 %, ZIP et `SHA256SUMS` archivés ; `Verify package integrity` réussi. |

Le Stage View de #4 indiquait environ 1 min 9 s. Le build final #7 a duré 46 s ; les durées détaillées de #4 ne sont pas extrapolées au build #7.

**État de preuve :** le build #7 valide le commit `8695546` et tous les stages du Jenkinsfile adapté, y compris l’étape de contrôle SHA-256, avec 54 tests. Les deux tests ThingSpeak ajoutés ensuite passent localement, mais nécessitent un nouveau build Jenkins pour être validés par CI. Le job Jenkins a été restauré sur le dépôt amont et `*/main`.

## Limites d’infrastructure

SonarQube, son webhook et Quality Gate; Nexus et son contrôle d’immutabilité; Docker Compose d’intégration; staging; approbation OTA; toolchain de compilation STM32; et tests sur matériel réel ne sont pas configurés ou disponibles dans l’environnement validé. Les tests ThingSpeak utilisent des appels simulés et ne publient pas de données réelles.
