# Julia Esdaile Art — rebuild preview

Static Astro rebuild of juliaesdaileart.com. Buy buttons link to the existing WooCommerce product pages. See AUDIT.md.

- Data: src/data/products.json (from the public Woo Store API, content-src/ holds raw scrape)
- Images: scripts/images.mjs builds AVIF/WebP 400-1600w into public/img
- Build: npm ci && npm run build
