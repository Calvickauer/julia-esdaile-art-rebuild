import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
export default defineConfig({
  site: 'https://calvickauer.github.io',
  base: '/julia-esdaile-art-rebuild/',
  trailingSlash: 'always',
  integrations: [sitemap(), {
    // R3 LOW 3: font-display: optional so a late web font never swaps in and moves text.
    name: 'font-display-optional',
    hooks: {
      'astro:build:done': async ({ dir }) => {
        const { readdir, readFile, writeFile } = await import('node:fs/promises');
        const { join } = await import('node:path');
        const { fileURLToPath } = await import('node:url');
        const root = fileURLToPath(dir);
        const walk = async (d) => {
          for (const e of await readdir(d, { withFileTypes: true })) {
            const f = join(d, e.name);
            if (e.isDirectory()) await walk(f);
            else if (/\.(html|css)$/.test(e.name)) {
              const s = await readFile(f, 'utf8');
              const t = s.replace(/font-display:swap/g, 'font-display:optional');
              if (t !== s) await writeFile(f, t);
            }
          }
        };
        await walk(root);
      },
    },
  }],
  build: { inlineStylesheets: 'always' },
});
