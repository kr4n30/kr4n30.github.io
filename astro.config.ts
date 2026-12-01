import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { aliases, routes } from './src/i18n/routes';
import { rehypeLegalSections, rehypeSiteVars } from './src/lib/rehype-legal';

const SITE = 'https://kr4n30.tech';
const hreflang = { es: 'es-ES', en: 'en' } as const;

const isExcludedFromSitemap = (path: string): boolean =>
  path === '/404/' || Object.keys(aliases).some((alias) => path === `${alias}/`);

// https://docs.astro.build/en/reference/configuration-reference/
export default defineConfig({
  // Repositorio de usuario (kr4n30.github.io) con dominio propio: sin subruta.
  site: SITE,
  base: '/',
  output: 'static',
  // GitHub Pages sirve /ruta/index.html y redirige /ruta → /ruta/ (301).
  trailingSlash: 'always',
  build: {
    format: 'directory',
    // Nada de <style> en línea: la CSP no permite 'unsafe-inline'.
    inlineStylesheets: 'never',
  },
  vite: {
    build: {
      // Nada de data: URI para scripts o fuentes; todo como archivo externo.
      assetsInlineLimit: 0,
    },
  },
  i18n: {
    locales: ['es', 'en'],
    defaultLocale: 'es',
    routing: { prefixDefaultLocale: false },
  },
  markdown: {
    rehypePlugins: [rehypeSiteVars, rehypeLegalSections],
  },
  prefetch: false,
  devToolbar: { enabled: false },
  integrations: [
    sitemap({
      // Fuera del sitemap: 404 y alias de redirección (llevan noindex).
      filter: (page) => !isExcludedFromSitemap(new URL(page).pathname),
      // hreflang en el sitemap también para rutas con slug traducido (/aviso-legal/ ↔ /en/legal-notice/).
      serialize: (item) => {
        const path = new URL(item.url).pathname;
        const route = Object.values(routes).find((r) => Object.values(r).includes(path as never));
        if (!route) return item;
        return {
          ...item,
          links: (Object.keys(hreflang) as (keyof typeof hreflang)[]).map((lang) => ({
            lang: hreflang[lang],
            url: new URL(route[lang], SITE).href,
          })),
        };
      },
    }),
  ],
});
