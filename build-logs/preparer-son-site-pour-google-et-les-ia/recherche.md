# Recherche SEO et AEO : ce qui est prouvé, ce qui ne l'est pas

[Toutes les ressources de ce Build Log](README.md)

Par Joey Lalonde, Du clic au revenu (https://duclicaurevenu.com). Recherche faite avec Claude, sources consultées le 27 décembre 2026.

AEO veut dire « answer engine optimization » : être lu et cité par ChatGPT, Claude, Gemini, Perplexity ou les réponses IA de Google.

## Comment lire ce document

- **Confirmé** : écrit par la plateforme elle-même.
- **Étude** : mesuré par quelqu'un, souvent une entreprise qui vend des outils SEO. C'est presque toujours une corrélation, pas une preuve.
- **Opinion** : mon jugement, sans preuve trouvée.

Ce domaine change vite. Revérifie les chiffres à la source avant de t'y fier.

## L'essentiel

1. Il n'y a pas de recette prouvée pour se faire citer par une IA.
2. La base : être lisible sans JavaScript, être indexé, et publier du contenu précis et vécu.
3. Les études sur l'AEO se contredisent souvent. Méfie-toi des pourcentages sans méthode.

## Être trouvé

- **Confirmé.** Pour apparaître dans les réponses IA de Google, une page doit être indexée et pouvoir s'afficher avec un extrait. Aucun fichier ni balisage spécial n'est requis. [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- **Étude.** Environ 38 % des pages citées dans les Aperçus IA étaient aussi dans le top 10 de Google, contre environ 76 % dans l'étude précédente. La méthode a changé entre les deux. [Ahrefs, mars 2026](https://ahrefs.com/blog/ai-overview-citations-top-10/)
- **Étude.** Entre 1,74 % et 6,11 % des nouvelles pages atteignent le top 10 de Google en un an, selon l'échantillon. [Ahrefs, mai 2025](https://ahrefs.com/pt/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/)

## Les robots à laisser passer

| Plateforme | Robot | Source |
|---|---|---|
| Google, réponses IA comprises | Googlebot | [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| ChatGPT | OAI-SearchBot | [OpenAI](https://developers.openai.com/api/docs/bots) |
| Claude | Claude-SearchBot et Claude-User | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Perplexity | PerplexityBot | [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) |

**Le piège chez Cloudflare (confirmé).** Googlebot, Bingbot et Applebot font la recherche et l'entraînement avec le même robot. Bloquer l'entraînement les bloque donc aussi. [Cloudflare, juillet 2026](https://blog.cloudflare.com/content-independence-day-ai-options/)

**Prévenir les moteurs (confirmé).** Crawler Hints, offert dans tous les forfaits de Cloudflare, avertit les moteurs qui utilisent IndexNow quand une page semble avoir changé. [Cloudflare](https://developers.cloudflare.com/cache/advanced-configuration/crawler-hints/)

## La technique

- **JavaScript (étude).** Les robots de ChatGPT, de Claude et de Perplexity ne l'exécutent à peu près jamais. [Vercel, décembre 2024](https://vercel.com/blog/the-rise-of-the-ai-crawler), [Tygart Media, novembre 2026](https://tygartmedia.com/do-ai-crawlers-render-javascript-server-log-white-paper/)
- **HTML déjà rempli (confirmé).** Google le recommande encore, parce que tous les robots n'exécutent pas le JavaScript. [Google](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- **Titres (confirmé).** Descriptifs, concis et différents d'une page à l'autre. [Google](https://developers.google.com/search/docs/appearance/title-link)
- **Plan du site (confirmé).** Google utilise la date `lastmod` si elle est exacte. Il ignore `priority` et `changefreq`. [Google](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- **Vitesse (confirmé).** Elle compte dans le classement, mais la pertinence passe d'abord. Viser la note parfaite juste pour le SEO n'est peut-être pas le meilleur usage de ton temps. [Google](https://developers.google.com/search/docs/appearance/page-experience)
- **Données structurées (étude).** Ahrefs a suivi 1 885 pages qui en ont ajouté : aucun gain important de citations. Ces pages étaient déjà très citées, donc ça ne prouve rien pour un petit site. [Ahrefs, mai 2026](https://ahrefs.com/blog/schema-ai-citations/)

## Le contenu

- **Confirmé.** Google valorise l'expérience de première main et un point de vue unique. Il n'y a pas de longueur idéale, et pas besoin de découper le texte pour l'IA. [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- **Confirmé.** Google encourage fortement à indiquer l'auteur là où le lecteur s'y attend. L'E-E-A-T n'est pas un facteur de classement en soi. [Google](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- **Confirmé.** Écrire avec l'IA est permis. Produire beaucoup de pages sans valeur ajoutée peut enfreindre les règles antipourriel. Il faut tout vérifier à la main. [Google](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)
- **Étude.** Une revue des recherches sur le sujet ne trouve aucune technique dont l'effet est stable sur toutes les plateformes. Un seul auteur, prépublication. [arXiv, juillet 2026](https://arxiv.org/abs/2607.14035)

## Un site en deux langues

- **Confirmé.** Google recommande une adresse différente pour chaque langue, et d'éviter les redirections automatiques selon la langue supposée. [Google](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- **Confirmé.** Les balises hreflang doivent aller dans les deux sens, sinon elles sont ignorées. Chaque page se nomme aussi elle-même. [Google](https://developers.google.com/search/docs/specialty/international/localized-versions)
- **Étude.** En novembre 2026, ChatGPT cherchait seulement en anglais pour 16,5 % de ses réponses à des questions en français. La taille de l'échantillon français n'est pas donnée. [Peec AI](https://peec.ai/blog/chatgpt-searches-in-english-even-when-you-don-t)

## Les mythes

- **« Il faut un fichier llms.txt. »** Google l'ignore pour sa recherche. 97 % des fichiers étudiés n'ont reçu aucune visite en mai 2026. [Ahrefs](https://ahrefs.com/blog/llmstxt-study/)
- **« Tu es troisième dans ChatGPT. »** La même question redonne la même liste moins d'une fois sur 100. [SparkToro, via Search Engine Land](https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076)
- **À ne jamais faire :** acheter des liens pour le classement, produire des pages en masse, cacher du texte pour tromper les moteurs ou tenter de manipuler les réponses IA. [Google](https://developers.google.com/search/docs/essentials/spam-policies)

## Les limites

- La plupart des études portent sur l'anglais et sur de gros sites.
- Je n'ai trouvé aucune mesure propre au français québécois dans les réponses des IA.
- Rien ici ne garantit une position ni une citation.

---

La suite : [le plan à cocher](plan.md)
