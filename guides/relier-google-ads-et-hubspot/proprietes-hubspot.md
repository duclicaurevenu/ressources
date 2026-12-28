# Les propriétés à créer dans HubSpot

Toutes sont des propriétés de contact, en texte sur une seule ligne. Garde les noms internes exacts : le code s'en sert.

## Dernière campagne, dans le formulaire en champs cachés

| Nom interne | Ce qu'elle garde |
| --- | --- |
| `dernier_utm_source` | La plateforme, par exemple google |
| `dernier_utm_medium` | Le type de trafic, par exemple cpc |
| `dernier_utm_campaign` | Le nom de la campagne |
| `dernier_gclid` | L'identifiant de clic de Google |
| `dernier_fbclid` | L'identifiant de clic de Meta |

## Première campagne, jamais dans le formulaire

| Nom interne | Copiée de |
| --- | --- |
| `premier_utm_source` | `dernier_utm_source` |
| `premier_utm_medium` | `dernier_utm_medium` |
| `premier_utm_campaign` | `dernier_utm_campaign` |

## Le workflow (Professional ou Enterprise)

1. Il part à chaque soumission de formulaire, avec la réinscription activée.
2. Si `premier_utm_source` est vide, il copie les trois valeurs.
3. Sinon, il ne fait rien.
