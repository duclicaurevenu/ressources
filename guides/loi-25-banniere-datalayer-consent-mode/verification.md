# Vérifier son consentement : Loi 25, HubSpot, Tag Manager et Consent Mode

Une liste de configuration, pas un avis juridique.

## La bannière

- [ ] Elle s'affiche pour un visiteur du Québec
- [ ] Type Opt-in, avec un choix par catégorie
- [ ] Accepter et Refuser ont le même poids, et rien n'est coché d'avance
- [ ] Le texte dit ce que tu actives, pourquoi, et si des renseignements sortent du Québec
- [ ] Lien vers la politique de confidentialité
- [ ] Un bouton dans le bas de page permet de changer d'avis

## Le code du site

- [ ] Le refus par défaut est placé avant Tag Manager
- [ ] Le refus par défaut n'est pas limité à des pays européens
- [ ] Aucun pixel ni balise collé à la main ailleurs dans le code
- [ ] Aucun nom, courriel ou téléphone inutile dans le dataLayer

## Tag Manager

- [ ] Le déclencheur `choix_consentement` existe
- [ ] Les balises de chargement l'utilisent, une fois par page
- [ ] Chaque balise de statistiques exige `analytics_storage`
- [ ] Chaque balise de publicité exige `ad_storage`
- [ ] L'aperçu du consentement ne montre aucune balise oubliée

## Les tests, chacun dans une fenêtre privée

| Test | Statistiques | Publicité | Date et capture |
|---|---|---|---|
| Aucun choix, puis une deuxième page | Fermé | Fermé | |
| Refuse, puis envoie un formulaire | Fermé | Fermé | |
| Accepte tout, puis recharge la page | Actif | Actif | |
| Accepte seulement les statistiques | Actif | Fermé | |
| Change d'avis, puis recharge la page | Fermé | Fermé | |

## À faire valider par un juriste

- [ ] Analytics seul, sans publicité
- [ ] Le mode avancé de Consent Mode, si tu veux l'utiliser
- [ ] Les conversions envoyées par le serveur après un refus
- [ ] L'évaluation pour les fournisseurs hors du Québec
