# Les exemples de code

[Toutes les ressources de ce Build Log](README.md)

Remplace `mon-site.com` et les textes par les tiens. Tu n'es pas à l'aise avec le code? Donne cette page à ton IA et demande-lui de l'adapter à ton site.

## Dire qui a écrit l'article, et quand

À mettre dans le `<head>` de l'article. Mets seulement ce qui est visible sur la page. [Documentation de Google](https://developers.google.com/search/docs/appearance/structured-data/article)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Le titre de ton article",
  "datePublished": "2026-12-27T09:00:00-05:00",
  "author": {
    "@type": "Person",
    "name": "Ton nom",
    "url": "https://mon-site.com/a-propos"
  }
}
</script>
```

## Relier deux langues

Mets les trois lignes dans le `<head>` des deux pages. [Documentation de Google](https://developers.google.com/search/docs/specialty/international/localized-versions)

```html
<link rel="alternate" hreflang="fr" href="https://mon-site.com/a-propos">
<link rel="alternate" hreflang="en" href="https://mon-site.com/en/about">
<link rel="alternate" hreflang="x-default" href="https://mon-site.com/a-propos">
```

## Garder une page vide hors de Google

La page reste visible sur ton site. Retire la ligne dès que la page a du contenu. [Documentation de Google](https://developers.google.com/search/docs/crawling-indexing/block-indexing)

```html
<meta name="robots" content="noindex, follow">
```

## Un plan du site avec de vraies dates

Le fichier s'appelle `sitemap.xml`. Change `lastmod` seulement quand la page change vraiment. [Documentation de Google](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://mon-site.com/a-propos</loc>
    <lastmod>2026-12-27</lastmod>
  </url>
</urlset>
```
