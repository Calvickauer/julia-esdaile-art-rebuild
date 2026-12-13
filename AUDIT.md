# Audit: juliaesdaileart.com (live WordPress/WooCommerce site)

Audit date: Dec 13, 2026 (read-only crawl, no logins, nothing on the live site was changed).
Sources: `wp-sitemap.xml` (5 sub-sitemaps, 83 URLs), the public Woo Store API (`/wp-json/wc/store/v1/products`, X-WP-Total 69), `/wp-json/wp/v2/pages` (8 pages), every product's 146 variations, and Lighthouse 12 (mobile, headless Chrome). Raw data is in `content-src/`.

## Inventory recovered

| Category | Expected | Found |
|---|---|---|
| All Prints | 54 | 54 |
| Originals | 9 | 9 |
| Greeting Cards | 5 | 5 |
| Sticker | 1 | 1 |
| **Total** | 69 | **69** (51 variable, 18 simple, 146 variations, 200 product images) |

Every product is in stock and none is on sale. No hidden or draft products are visible through the public API.

## Lighthouse (mobile, live site)

| Page | Performance | Accessibility | Best practices | SEO | LCP | Page weight |
|---|---|---|---|---|---|---|
| Home `/` | 71 | 96 | 93 | 92 | 6.7 s | 619 KiB |
| Product `/product/moments-of-contemplation/` | 69 | 100 | 93 | 92 | 7.4 s | 1,446 KiB |

The main problems: 8–11 render-blocking CSS/JS files (Lighthouse estimates 1.2–1.7 s of savings), no modern image formats (117–362 KiB of savings), offscreen images that aren't lazy-loaded on product pages (332 KiB), 71–94 KiB of unused JS, a console error on both pages, and no meta description.

## Images
- Of the 200 product originals, **34 are over 1 MB** and **89 are over 2000 px**. Together they total **181.8 MB**. The largest are 6048×8064 phone photos: IMG_9334 is 11.1 MB, IMG_9332 is 10.8 MB, IMG_9335 is 10.4 MB, IMG_9343 is 9.8 MB and IMG_9339 is 7.2 MB.
- WordPress serves JPEG only (no WebP/AVIF). About 58 of the 254 page images aren't lazy-loaded.
- **All 200 product images have empty alt text** in the media library (Store API `alt: ""`). The theme falls back to the product name on product pages.
- **9 content images have no alt at all**: home (3), About (1), Contact (2), Events (2), Hello world (1).

## SEO and metadata
- **None of the 82 crawled pages has a meta description.**
- **None has `og:title` or `og:image`**, and there are no Twitter cards, so shared links show no preview image.
- Category archives, `/homepage/` (the actual store) and `/category/uncategorized/` have no canonical.
- Product pages do have WooCommerce Product JSON-LD (69 of 69). Non-product pages have no Organization/WebSite schema.
- The site title says "Creating beautiful **Watercolor** Art", but the 9 originals and the newer prints are acrylic.
- The default WordPress **"Hello world!" post** and the **"Uncategorized"** category are still published and listed in the sitemap.
- `/shop/` returns **404**. The store lives at `/homepage/`, a confusing slug whose page title is "Store". The home page links to it, and to `/?page_id=90` (an ugly URL).
- Product HTML averages 198 KB per page. Server response plus download averaged 1.6 s per product page in the crawl.

## Links
- 281 unique links were found across all 83 pages, and 270 of them were checked.
- When fetched in parallel, the server's Mod_Security answered **406 Not Acceptable** to most requests. Sequential retries returned **200** for all of them, so there are **no broken internal links**. The WAF is aggressive, though, and may also block legitimate crawlers and link-preview bots.
- The `/wp-json/wp/v2/product` endpoint returns a Mod_Security 406, so product publish dates aren't available. Sitemap `lastmod` and the Store API's date ordering were used instead.

## Mobile and accessibility
- The viewport meta sets `minimum-scale=1` (not a zoom block, but unnecessary). The pages render responsively.
- Heading structure: the store page `/homepage/` and the category archives have **no H1** (they start at H2, 5–12 per page).
- Lighthouse flagged a **link without a discernible name** on the home page.
- Contact is only an email address in body text (`Julia@juliaesdaileart.com`). No social links were found anywhere on the site.

## What the rebuild fixes
| Problem | Rebuild |
|---|---|
| Multi-MB JPEGs, no modern formats | AVIF + WebP at 400/800/1200/1600w (an 800w WebP averages about 70 KB), `srcset`/`sizes`, width/height set, lazy-loading below the fold, eager `fetchpriority=high` hero |
| Empty alt text | Every image has alt text built from the title and the type of piece (it never invents the medium). Decorative duplicates use `alt=""` |
| No meta description, OG or Twitter tags | Per-page title, description, canonical (preview base), `og:image` from the artwork, `summary_large_image` |
| Schema gaps | Product JSON-LD with Offer/AggregateOffer (price, currency, availability, url, per-variant offers) on every detail page |
| Render-blocking CSS/JS | Static HTML, inlined CSS, self-hosted variable fonts, no third-party JS. The only scripts are the small gallery filter and lightbox |
| Missing H1, unnamed links | One H1 per page, ordered headings, labelled controls, a skip link, visible focus rings, 44 px tap targets |
| Hello world / Uncategorized / `/homepage/` slug | Not carried over. Clean `/gallery/` and `/work/<slug>/` URLs, sitemap-index.xml and robots.txt |
| Checkout | Unchanged. "Buy" links go to each product's existing WooCommerce permalink |

## Rebuild Lighthouse (mobile, local production build)
| Page | Performance | Accessibility | Best practices | SEO | LCP |
|---|---|---|---|---|---|
| Home | 98 | 100 | 100 | 100 | 2.3 s |
| Gallery | 96 | 100 | 100 | 100 | 2.8 s |
| Detail (Moments of Contemplation) | 99 | 100 | 100 | 100 | 2.0 s |

CLS is 0 and TBT is 0 ms on all three pages.
