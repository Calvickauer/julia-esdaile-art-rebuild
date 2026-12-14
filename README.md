# Julia Esdaile Art — rebuild preview

Static Astro rebuild of juliaesdaileart.com. Buy buttons link to the existing WooCommerce product pages. See AUDIT.md.

- Data: src/data/products.json (from the public Woo Store API, content-src/ holds raw scrape)
- Images: scripts/images.mjs builds AVIF/WebP 400-1600w into public/img
- Build: npm ci && npm run build

## Deployment notes
- **robots.txt:** on this GitHub Pages *project* preview it is served at `/julia-esdaile-art-rebuild/robots.txt`. Crawlers only read `robots.txt` at the domain root, so the preview copy is ignored and Lighthouse SEO on some pages can lose points for it. When the site moves to the real domain (juliaesdaileart.com), `robots.txt` **must sit at the domain root** (`https://juliaesdaileart.com/robots.txt`). Set `site` to that domain and `base` to `/` in `astro.config.mjs`.
