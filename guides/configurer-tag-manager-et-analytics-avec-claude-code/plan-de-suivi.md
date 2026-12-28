# Plan de suivi

## generate_lead
- Quand : le formulaire de contact est envoyé et accepté
- Signal du site : dataLayer.push({event: "generate_lead", form_id: "contact"})
- Paramètre : form_id (quel formulaire)
- Destination : Analytics
- Événement clé : oui, compté une fois par événement
- Jamais dans l'événement : nom, courriel, téléphone

## [nom_de_l_evenement]
- Quand : [ce qui doit être arrivé pour vrai]
- Signal du site : dataLayer.push({event: "[nom_de_l_evenement]", [parametre]: "[valeur]"})
- Paramètre : [parametre] ([à quoi il sert])
- Destination : [Analytics]
- Événement clé : [oui ou non], [compté une fois par événement ou une fois par session]
- Jamais dans l'événement : nom, courriel, téléphone
