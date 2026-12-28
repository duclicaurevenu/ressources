# Les prompts du guide

Remplace ce qui est entre crochets, et garde l’ordre : chaque prompt se sert du précédent. Les accès à donner avant chacun sont dans le guide sur [duclicaurevenu.com](https://duclicaurevenu.com/guides/configurer-tag-manager-et-analytics-avec-claude-code).

## Faire l’inventaire

```text
Fais l’inventaire de mon conteneur Tag Manager [GTM-XXXXXXX] et de ma propriété Analytics [nom ou numéro]. Pour Tag Manager, écris un script Python avec google-api-python-client et l’environnement .venv de ce dossier. Charge l’accès avec Credentials.from_authorized_user_file, depuis ~/.config/suivi-google/tag-manager.json, sans jamais afficher le contenu de ce fichier. Lis la version en ligne et les espaces de travail. Respecte la limite de 25 demandes par 100 secondes. Pour Analytics, prends le connecteur analytics-mcp. Regarde aussi le code de mon site [adresse ou dossier] pour trouver les balises posées directement dedans. Ne change rien. Écris le résultat dans inventaire.md : chaque balise avec son déclencheur et sa destination, les doublons possibles, les balises en pause, les éléments jamais utilisés, les événements clés et les dimensions personnalisées. Sépare ce que tu as lu de ce que tu supposes.
```

## Demander une proposition

```text
Lis plan-de-suivi.md et inventaire.md. Prépare la configuration Tag Manager qui manque, sans rien créer encore. Montre-moi un tableau : nom, type, déclencheur, variables, paramètres et destination. Réutilise ce qui existe déjà. Pour les balises Analytics, copie la structure de la balise [nom de la balise modèle]. Suis cette façon de nommer : « GA4 - generate_lead » pour une balise, « Événement - generate_lead » pour un déclencheur, « DL - form_id » pour une variable. Aucune balise HTML personnalisée. Dis-moi ce qui n’est pas clair dans le plan, puis attends mon accord.
```

## Créer dans un espace de travail

```text
C’est approuvé. Crée un nouvel espace de travail nommé [Suivi - date] et travaille seulement dans celui-là. Crée les variables, puis les déclencheurs, puis les balises. Si un élément du même nom existe, arrête-toi. N’efface rien et ne modifie rien qui existait avant. À la fin, relis l’espace de travail avec l’API et compare-le à la proposition approuvée. Donne-moi la liste des changements, les écarts et le lien vers l’espace de travail. Ne crée pas de version et ne publie pas.
```

## Appliquer le plan dans Analytics

```text
Dans la propriété Analytics [nom ou numéro], compare les événements clés et les dimensions personnalisées avec plan-de-suivi.md. Montre-moi ce qui manque et attends mon accord. Ensuite, crée seulement ce que j’ai approuvé, avec le connecteur analytics-mcp. Ne modifie et n’archive rien d’autre. À la fin, relis la propriété et confirme ce qui a été créé.
```
