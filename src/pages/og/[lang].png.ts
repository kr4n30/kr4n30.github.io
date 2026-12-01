/**
 * Imagen Open Graph (1200×630) generada en el build con Satori + resvg.
 * Usa Manrope desde @fontsource/manrope (Satori no lee woff2, por eso el .woff).
 */
import { readFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { Resvg } from '@resvg/resvg-js';
import type { APIRoute, GetStaticPaths } from 'astro';
import satori from 'satori';
import { apps } from '@/config/apps';
import { site } from '@/config/site';
import { languages, type Lang } from '@/i18n/utils';

const require = createRequire(import.meta.url);
const font = (weight: number): Promise<Buffer> =>
  readFile(require.resolve(`@fontsource/manrope/files/manrope-latin-${weight}-normal.woff`));

export const getStaticPaths = (() =>
  (Object.keys(languages) as Lang[]).map((lang) => ({ params: { lang } }))) satisfies GetStaticPaths;

type Node = { type: string; props: Record<string, unknown> };
const h = (type: string, style: Record<string, unknown>, children?: unknown): Node => ({
  type,
  props: { style, children },
});

export const GET: APIRoute = async ({ params }) => {
  const lang = (params['lang'] ?? 'es') as Lang;
  const tree = h(
    'div',
    {
      width: '100%',
      height: '100%',
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      padding: '80px',
      color: '#F1F4FF',
      fontFamily: 'Manrope',
      backgroundColor: '#060A1A',
      backgroundImage:
        'radial-gradient(ellipse at 50% 0%, rgba(47,107,255,0.45), rgba(139,92,246,0.18) 45%, rgba(6,10,26,0) 70%), linear-gradient(180deg, #0E1636 0%, #060A1A 45%, #060A1A 100%)',
    },
    [
      h(
        'div',
        {
          fontSize: 150,
          fontWeight: 800,
          letterSpacing: '-0.04em',
          backgroundImage: 'linear-gradient(135deg, #22D3EE, #2F6BFF, #8B5CF6)',
          backgroundClip: 'text',
          color: 'transparent',
        },
        site.name,
      ),
      h('div', { fontSize: 44, fontWeight: 500, color: '#9AA6D1', marginTop: 12 }, site.tagline[lang]),
      h(
        'div',
        { display: 'flex', gap: 16, marginTop: 48 },
        apps.map((app) =>
          h(
            'div',
            {
              fontSize: 30,
              fontWeight: 500,
              padding: '10px 26px',
              borderRadius: 30,
              border: '2px solid rgba(76,141,255,0.4)',
              backgroundColor: '#131D45',
            },
            app.name,
          ),
        ),
      ),
    ],
  );

  const svg = await satori(tree as Parameters<typeof satori>[0], {
    width: 1200,
    height: 630,
    fonts: [
      { name: 'Manrope', data: await font(500), weight: 500, style: 'normal' },
      { name: 'Manrope', data: await font(800), weight: 800, style: 'normal' },
    ],
  });
  const png = new Resvg(svg, { fitTo: { mode: 'width', value: 1200 } }).render().asPng();
  return new Response(new Uint8Array(png), { headers: { 'Content-Type': 'image/png' } });
};
