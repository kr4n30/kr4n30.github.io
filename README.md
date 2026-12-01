# kr4n30.tech

Web oficial de **kr4n30**, desarrollador independiente de apps Android: presenta las apps de Google Play y aloja sus textos legales (privacidad, términos, aviso legal, cookies y eliminación de datos) en español e inglés, además de `app-ads.txt` para AdMob.

- Astro 7 estático, CSS nativo con `@layer`, sin frameworks de UI.
- Sin cookies, sin analítica, sin terceros: fuente Manrope autoalojada.
- CSP estricta en `<meta>` sin `'unsafe-inline'` (comprobada por un test en cada build).
- WCAG 2.2 AA (axe en todas las páginas, temas claro y oscuro, escritorio y móvil).
- Lighthouse 100/100/100/100, LCP ≈ 1,1 s en móvil limitado, ~3 KB de JS.
- Despliegue con GitHub Actions en GitHub Pages; acciones fijadas por SHA.

Guías: [despliegue, dominio y DNS](docs/GUIA-DESPLIEGUE.md) · [Play Console y AdMob](docs/PLAY-CONSOLE-Y-ADMOB.md).

## Requisitos

- Node.js ≥ 22.23.4 (`.nvmrc`; Astro 7 lo exige).
- pnpm 12 (`corepack enable` usa la versión de `packageManager`).

## Comandos

| Comando                   | Qué hace                                                                                    |
| ------------------------- | ------------------------------------------------------------------------------------------- |
| `pnpm install`            | Instala dependencias (y el hook de Husky)                                                   |
| `pnpm dev`                | Servidor de desarrollo en <http://localhost:4321> (sin CSP: Astro no la aplica en dev)      |
| `pnpm build`              | Genera `dist/`                                                                              |
| `pnpm preview`            | Sirve `dist/` imitando a GitHub Pages (301 a la barra final, 404.html con estado 404)       |
| `pnpm lint`               | ESLint + Stylelint + Prettier (comprobación)                                                |
| `pnpm format`             | Formatea todo con Prettier                                                                  |
| `pnpm typecheck`          | `astro check` (TypeScript estricto)                                                         |
| `pnpm knip`               | Código, exportaciones y dependencias sin usar                                               |
| `pnpm test`               | Playwright: páginas, CSP, redirecciones, 404, sin JS, axe y enlaces (requiere `pnpm build`) |
| `pnpm lhci`               | Lighthouse CI (móvil) con los umbrales del proyecto (requiere `pnpm build`)                 |
| `pnpm check:placeholders` | Lista los marcadores `[ASÍ]` sin rellenar (`--strict` falla si queda alguno)                |
| `pnpm icons`              | Regenera los PNG/ICO de `public/` desde `public/favicon.svg`                                |
| `pnpm verify`             | lint + tipos + build + tests                                                                |

La primera vez: `pnpm exec playwright install chromium`. Si ya tienes un Chromium, puedes usarlo con `PW_CHROMIUM_PATH=/ruta/a/chrome pnpm test` y `CHROME_PATH=/ruta/a/chrome pnpm lhci`.

## Estructura

```text
src/
  config/site.ts         Marca, URL, correo, titular, ID de editor de AdMob (única fuente de verdad)
  config/apps.ts         Catálogo de apps
  config/security.ts     Content Security Policy
  content.config.ts      Esquema Zod de los textos legales
  content/legal/{es,en}/ Textos legales en Markdown
  i18n/                  Textos de la interfaz (es.json, en.json), rutas por idioma y utilidades
  layouts/               BaseLayout (head, CSP, SEO) y LegalLayout (resumen, índice, historial)
  components/            Componentes pequeños con props tipadas
  lib/rehype-legal.ts    {{variables}} del titular y secciones con ancla en los textos legales
  scripts/               Mejora progresiva: tema, menú móvil, índice y copiar enlace
  styles/                Tokens y CSS por capas (@layer)
  pages/                 Rutas; también app-ads.txt, robots.txt, security.txt, OG y alias
public/                  CNAME, .nojekyll, favicon, iconos, manifest, theme-init.js
tests/                   Playwright + axe + comprobación de enlaces
tools/                   Servidor tipo Pages, iconos y marcadores
.github/                 CI, despliegue, CodeQL y Dependabot
```

## Añadir una app

1. Pon el icono en `src/assets/apps/` (PNG de 512 px o SVG).
2. Añade un objeto a `apps` en `src/config/apps.ts` (`packageName` = el ID que aparece en la URL de Google Play).
3. Revisa los textos legales: si la app usa un SDK o un permiso nuevo, añádelo a las tablas de la política de privacidad (es y en) y sube la versión y el historial.
4. `pnpm verify`.

La tarjeta, el pie, el JSON-LD (`SoftwareApplication`) y la imagen OG se generan solos.

## Actualizar un texto legal

1. Edita `src/content/legal/es/<doc>.md` y su traducción en `en/` (prevalece el español).
2. En el frontmatter cambia `updated`, sube `version` y añade una entrada a `history` con un resumen del cambio.
3. Los datos del titular no se escriben a mano: usa `{{owner.name}}`, `{{owner.taxId}}`, `{{owner.address}}`, `{{email}}` o `{{domain}}`, que salen de `src/config/site.ts`.
4. Cada `##` se convierte en una tarjeta con ancla y entrada en el índice. El esquema Zod valida el frontmatter en el build.

## Añadir un idioma

1. Crea `src/i18n/<código>.json` con las mismas claves que `es.json`.
2. Añádelo a `languages` en `src/i18n/utils.ts`, a cada entrada de `routes` en `src/i18n/routes.ts`, a `i18n.locales` y a `hreflang` en `astro.config.ts`, y al `z.enum` de `src/content.config.ts`.
3. Crea `src/content/legal/<código>/*.md` y las páginas en `src/pages/<código>/`.
4. Ajusta `otherLang` (hoy alterna entre dos idiomas) y añade las rutas a `tests/pages.ts`.

## Marcadores por rellenar

Están en `src/config/site.ts`: `[EMAIL_CONTACTO]`, `[NOMBRE_O_RAZON_SOCIAL]`, `[NIF]` y `[DIRECCION_POSTAL_COMPLETA]` (y `registry` si eres sociedad). Verifica también `admobPublisherId`. `pnpm check:placeholders` los lista; la CI los muestra como avisos.

## Seguridad

GitHub Pages no permite cabeceras HTTP propias, así que la CSP va en `<meta>` (sin `frame-ancestors`, `report-uri` ni `sandbox`, que ahí no funcionan). Detalles, límites y la opción de Cloudflare en [docs/GUIA-DESPLIEGUE.md](docs/GUIA-DESPLIEGUE.md#seguridad). Para informar de una vulnerabilidad: [/.well-known/security.txt](https://kr4n30.tech/.well-known/security.txt).

## Licencia

Código © kr4n30. Manrope: SIL Open Font License 1.1. Iconos de interfaz basados en Material Symbols (Apache 2.0).
