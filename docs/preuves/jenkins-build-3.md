# Preuve d'exécution Jenkins — build #3

**Date :** 1 décembre 2026  
**Job :** `Smart-Monitoring-CI`  
**Dépôt :** `https://github.com/Medtaherak/Smart_Monitoring.git`  
**Branche :** `main`  
**Commit testé :** `cdbd5eb3f3da7d9a91f644b545bfaa23df97e061` (`ci: add Jenkins pipeline for Python tests (#7)`)

## Résultat

- Installation des dépendances de développement réussie avec Python 3.13.17.
- **51 tests réussis** en 1,31 seconde.
- **98 % de couverture** au total (254 instructions, 4 non couvertes).
- Rapports JUnit et XML de couverture générés et archivés par Jenkins.
- Résultat final : **`Finished: SUCCESS`**.

La couverture est de 100 % pour `Simulation/detection.py` et les fichiers de tests, et de 95 % pour `Simulation/simulation_esp8266.py`.

## Avertissements non bloquants

Jenkins indique qu'aucune installation Git nommée n'est configurée et qu'aucun publisher Checks API adapté n'est disponible. Le dépôt a néanmoins été récupéré, les rapports ont été enregistrés et le pipeline s'est terminé avec succès.

Cette preuve résume le journal du build #3. Le journal brut n'est pas inclus, car il contient des chemins locaux propres à la machine Windows.
