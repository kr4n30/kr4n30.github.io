/**
 * Comprobación de enlaces internos sobre dist/: cada href interno debe existir
 * como archivo y cada #ancla debe existir en la página de destino.
 * (Sustituye a linkinator, que arrastraba una dependencia con aviso de seguridad.)
 */
import { existsSync, globSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { expect, test } from '@playwright/test';

const DIST = 'dist';

const fileFor = (pathname: string): string => {
  const clean = decodeURIComponent(pathname);
  return clean.endsWith('/') ? join(DIST, clean, 'index.html') : join(DIST, clean);
};

const idsCache = new Map<string, Set<string>>();
const idsOf = (file: string): Set<string> => {
  let ids = idsCache.get(file);
  if (!ids) {
    ids = new Set([...readFileSync(file, 'utf8').matchAll(/\sid="([^"]+)"/g)].map((m) => m[1] ?? ''));
    idsCache.set(file, ids);
  }
  return ids;
};

test('todos los enlaces internos y anclas existen', () => {
  const broken: string[] = [];
  for (const file of globSync(`${DIST}/**/*.html`)) {
    const html = readFileSync(file, 'utf8');
    const base = new URL(`https://kr4n30.tech/${file.slice(DIST.length + 1).replace(/index\.html$/, '')}`);
    for (const [, href] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
      if (!href || /^(mailto:|data:)/.test(href)) continue;
      const url = new URL(href, base);
      if (url.origin !== 'https://kr4n30.tech') continue;
      const target = fileFor(url.pathname);
      if (!existsSync(target)) {
        broken.push(`${file} → ${href} (no existe ${target})`);
        continue;
      }
      if (url.hash && target.endsWith('.html')) {
        const id = decodeURIComponent(url.hash.slice(1));
        if (!idsOf(target).has(id)) broken.push(`${file} → ${href} (falta #${id})`);
      }
    }
  }
  expect(broken, broken.join('\n')).toEqual([]);
});
