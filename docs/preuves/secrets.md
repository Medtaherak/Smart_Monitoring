# Contrôle ciblé des secrets · 1er décembre 2026

Révision examinée : `d9a7737`. Détection statique locale, sans vérification de credentials auprès d’un fournisseur.

- Inventaire des fichiers suivis par Git : aucun fichier nommé .env, .env.*, secrets.h, id_rsa ou portant une extension .pem, .key, .p12 ou .pfx. Les règles .env, .env.* et secrets.h figurent dans .gitignore.
- detect-secrets 1.5.0 sur 19 fichiers suivis (Python, sketch Arduino, sources et en-têtes applicatifs STM32, Markdown et .gitignore). Deux alertes « Secret Keyword ». Ligne 14 du simulateur : nom de variable d’environnement. Ligne 47 du test de l’expéditeur : valeur factice utilisée avec un transport simulé. Décision : deux faux positifs sur ce périmètre.
- Relecture des affectations du sketch ESP8266 : champs Wi-Fi et clé d’écriture vides aux lignes 8, 9 et 14. Le simulateur lit sa configuration depuis l’environnement. Un test vérifie que le message d’erreur réseau ne reproduit pas la clé.
- Limites : les dépendances, les binaires, les anciennes révisions et les paramètres externes demandent des contrôles distincts. La règle d’exclusion Git protège les nouveaux fichiers ; elle ne supprime pas un secret déjà versionné.

Commande de reproduction sous Git Bash avec detect-secrets installé :

```bash
detect-secrets scan --all-files $(git ls-files -- '*.py' '*.ino' '*/Core/Src/*.c' '*/Core/Inc/*.h' '*.md' '.gitignore')
```

Pour retrouver exactement le même périmètre, utiliser la révision examinée. Le présent rapport conserve seulement les emplacements, la nature des alertes et leur qualification.
