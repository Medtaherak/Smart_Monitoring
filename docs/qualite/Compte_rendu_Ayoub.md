# Compte rendu individuel · Ayoub Bourguiba
**Projet Smart Monitoring — Lot 4, intégration DevOps et Git**  
**Étape 1 — Revue documentaire avant validation du sujet**

## Objectif
Vérifier que la fiche de proposition correspond au dépôt de l’équipe et que ses exigences pourront être testées sur PC. La remise pédagogique de cette étape est la fiche PDF de deux pages.

## Constats de la revue
Référence examinée sur main : d09adda.

| Élément examiné | Constat dans les sources | Décision proposée |
|---|---|---|
| Core/Src/main.c | Le firmware lit le courant et un DHT22 sur PD0. Il émet aussi l’humidité. | Retenir le DHT22 comme deuxième capteur. Introduire la règle thermique indépendante de l’IA. |
| Core/Inc/NanoEdgeAI.h | Deux axes et un échantillon par axe. Le firmware remplit courant RMS puis température. | Rejouer des paires dans le même ordre. Évaluer séparément le modèle et la règle de décision. |
| Transmission UART | Le format texte actuel contient I_x100, T_x10, H_x10, S et A. Le message DHT22_ERROR suit une autre syntaxe. | Spécifier une version commune avec séquence, CRC et bits de défaut. Adapter et tester les deux extrémités lors du développement. |
| Traitement des défauts | Une erreur de lecture du courant ou d’inférence appelle Error_Handler dans la boucle. | Prévoir un état de défaut explicite, une alarme et une reprise testée. |
| Supervision | Le projet contient un sketch ESP8266 et un simulateur Python. | Attribuer à Mohamed Amine l’interface vers l’API Docker. Vérifier les entrées, doublons et pertes. |
| Organisation | Le fascicule individuel attribue à Ayoub la qualité et Git. Aucun Vagrantfile suivi dans la révision examinée. | Réaliser la revue documentaire sous Windows. Reporter les analyses d’exécution au jalon de tests. |

## Preuves de cette étape
- **CAPTURE 1 — Fiche ouverte, schéma lisible et indicateur de deux pages.** Légende : architecture proposée pour validation.
- **CAPTURE 2 — Branche et fichiers préparés dans Git.** Légende : périmètre documentaire de la modification.
- **CAPTURE 3 — Pull request visible sur GitHub, avec titre, branches et identifiant du commit.** Légende : proposition soumise à la revue du groupe.

| Suivi à compléter après exécution | Valeur |
|---|---|
| Date, branche et identifiant du commit publié | À renseigner |
| Lien de la pull request et nom du relecteur | À renseigner |
| Retour du groupe et décision de l’enseignante | En attente |

## Suite du lot 4 après accord sur le sujet
Pour chaque membre, relire un changement réel et consigner fichier/ligne, constat, gravité, recommandation et décision dans docs/revue-devops.md. Prévoir cppcheck sur le C applicatif et pylint sur Simulation/simulation_esp8266.py. Documenter le contrôle des secrets sans afficher les valeurs. Lors du TP Git, consigner le conflit d’exercice, sa résolution, les tests après fusion et le tag approuvé. Ajouter le rapport SonarQube si l’analyse est exécutée. Associer chaque résultat à la commande, au commit et à sa preuve.
