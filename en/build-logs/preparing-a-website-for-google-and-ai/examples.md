# The code examples

[All resources for this Build Log](README.md)

Replace `my-site.com` and the text with your own. Not comfortable with code? Hand this page to your AI and ask it to adapt it to your site.

## Say who wrote the article, and when

Goes in the article's `<head>`. Include only what's visible on the page. [Google documentation](https://developers.google.com/search/docs/appearance/structured-data/article)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Your article title",
  "datePublished": "2026-12-27T09:00:00-05:00",
  "author": {
    "@type": "Person",
    "name": "Your name",
    "url": "https://my-site.com/about"
  }
}
</script>
```

## Link two languages

Put all three lines in the `<head>` of both pages. [Google documentation](https://developers.google.com/search/docs/specialty/international/localized-versions)

```html
<link rel="alternate" hreflang="fr" href="https://my-site.com/a-propos">
<link rel="alternate" hreflang="en" href="https://my-site.com/en/about">
<link rel="alternate" hreflang="x-default" href="https://my-site.com/a-propos">
```

## Keep an empty page out of Google

The page stays visible on your site. Remove the line as soon as the page has content. [Google documentation](https://developers.google.com/search/docs/crawling-indexing/block-indexing)

```html
<meta name="robots" content="noindex, follow">
```

## A sitemap with real dates

The file is called `sitemap.xml`. Change `lastmod` only when the page really changes. [Google documentation](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://my-site.com/about</loc>
    <lastmod>2026-12-27</lastmod>
  </url>
</urlset>
```
