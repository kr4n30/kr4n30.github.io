import { readFile } from 'node:fs/promises';
import { expect, test } from '@playwright/test';
import { legalPages, pages } from './pages';

test.describe('páginas', () => {
  for (const path of pages) {
    test(`${path} carga sin errores, con CSP y sin scroll horizontal @mobile`, async ({ page }) => {
      const errors: string[] = [];
      page.on('console', (msg) => {
        if (msg.type() === 'error') errors.push(msg.text());
      });
      page.on('pageerror', (err) => errors.push(err.message));

      const response = await page.goto(path);
      expect(response?.status()).toBe(200);
      await expect(page.locator('h1')).toHaveCount(1);
      await expect(page.locator('meta[http-equiv="Content-Security-Policy"]')).toHaveAttribute(
        'content',
        /default-src 'none'.*script-src 'self'.*style-src 'self'/,
      );
      await expect(page.locator('link[rel="canonical"]')).toHaveAttribute(
        'href',
        `https://kr4n30.tech${path}`,
      );
      await expect(page.locator('link[hreflang="x-default"]')).toHaveCount(1);

      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      expect(overflow).toBeLessThanOrEqual(0);
      expect(errors).toEqual([]);
    });
  }

  test('ancho mínimo de 320px sin scroll horizontal', async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 640 });
    for (const path of pages) {
      await page.goto(path);
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      expect(overflow, path).toBeLessThanOrEqual(0);
    }
  });
});

test.describe('seguridad y build', () => {
  test('ningún HTML tiene scripts ni estilos en línea (CSP sin unsafe-inline)', async () => {
    const { globSync } = await import('node:fs');
    const files = globSync('dist/**/*.html');
    expect(files.length).toBeGreaterThan(10);
    for (const file of files) {
      const html = await readFile(file, 'utf8');
      const inlineScripts = [...html.matchAll(/<script(?![^>]*\bsrc=)([^>]*)>/g)].filter(
        (m) => !m[1]?.includes('application/ld+json'),
      );
      expect(inlineScripts, file).toHaveLength(0);
      expect(html, file).not.toMatch(/<style[\s>]/);
      expect(html, file).not.toMatch(/\sstyle="/);
      expect(html, file).not.toMatch(/\son[a-z]+="/);
    }
  });

  test('JavaScript total por debajo de 10 KB', async () => {
    const { globSync, statSync } = await import('node:fs');
    const total = globSync('dist/**/*.js').reduce((sum, f) => sum + statSync(f).size, 0);
    expect(total).toBeLessThan(10 * 1024);
  });

  test('enlaces externos con rel="noopener noreferrer"', async ({ page }) => {
    for (const path of pages) {
      await page.goto(path);
      const bad = await page
        .locator('a[target="_blank"]')
        .evaluateAll((links) =>
          links.filter((a) => !/noopener/.test(a.getAttribute('rel') ?? '')).map((a) => a.outerHTML),
        );
      expect(bad, path).toEqual([]);
    }
  });

  test('archivos de la raíz para Google, AdMob y GitHub Pages', async () => {
    const appAds = await readFile('dist/app-ads.txt', 'utf8');
    expect(appAds).toMatch(/^google\.com, pub-\d{16}, DIRECT, f08c47fec0942fa0\n$/);
    expect(await readFile('dist/CNAME', 'utf8')).toBe('kr4n30.tech\n');
    await expect(readFile('dist/.nojekyll')).resolves.toBeDefined();
    const security = await readFile('dist/.well-known/security.txt', 'utf8');
    expect(security).toMatch(/^Contact: mailto:/m);
    const expires = /^Expires: (.+)$/m.exec(security)?.[1] ?? '';
    const days = (Date.parse(expires) - Date.now()) / 86_400_000;
    expect(days).toBeGreaterThan(30);
    expect(days).toBeLessThan(365);
    expect(await readFile('dist/robots.txt', 'utf8')).toContain(
      'Sitemap: https://kr4n30.tech/sitemap-index.xml',
    );
    const sitemap = await readFile('dist/sitemap-0.xml', 'utf8');
    expect(sitemap).toContain('https://kr4n30.tech/privacidad/');
    expect(sitemap).not.toContain('/404');
    expect(sitemap).not.toContain('/privacy-policy/');
  });

  test('app-ads.txt y security.txt se sirven como texto', async ({ request }) => {
    for (const path of ['/app-ads.txt', '/.well-known/security.txt', '/robots.txt']) {
      const res = await request.get(path);
      expect(res.status(), path).toBe(200);
      expect(res.headers()['content-type'], path).toMatch(/^text\/plain/);
    }
  });
});

test.describe('rutas y redirecciones', () => {
  test('las rutas sin barra final llevan a la versión con barra', async ({ page }) => {
    for (const path of ['/privacidad', '/en/privacy', '/eliminar-datos']) {
      await page.goto(path);
      await expect(page).toHaveURL(new RegExp(`${path}/$`));
    }
  });

  test('los alias redirigen con meta refresh, canonical y noindex', async ({ page }) => {
    await page.goto('/privacy/');
    await expect(page).toHaveURL(/\/en\/privacy\/$/);
    const html = await readFile('dist/privacy/index.html', 'utf8');
    expect(html).toContain('http-equiv="refresh"');
    expect(html).toContain('<meta name="robots" content="noindex">');
    expect(html).toContain('<link rel="canonical" href="https://kr4n30.tech/en/privacy/">');
  });

  test('404 bilingüe con enlace a inicio', async ({ page }) => {
    const res = await page.goto('/no-existe/');
    expect(res?.status()).toBe(404);
    await expect(page.getByRole('link', { name: 'Volver al inicio' })).toHaveAttribute('href', '/');
    await expect(page.getByRole('link', { name: 'Back to home' })).toHaveAttribute('href', '/en/');
  });

  test('el selector de idioma enlaza la misma página en el otro idioma', async ({ page }) => {
    await page.goto('/privacidad/');
    await page.locator('.lang-switch').click();
    await expect(page).toHaveURL(/\/en\/privacy\/$/);
    await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  });
});

test.describe('mejora progresiva', () => {
  test('el tema se guarda y se aplica antes de pintar', async ({ page }) => {
    await page.goto('/');
    const toggle = page.locator('[data-theme-toggle]');
    await toggle.click();
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
    await page.reload();
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
    await toggle.click();
    await toggle.click();
    await expect(page.locator('html')).not.toHaveAttribute('data-theme', /.+/);
  });

  test('sin JS: la web funciona y el botón de tema no aparece', async ({ browser }) => {
    const context = await browser.newContext({ javaScriptEnabled: false });
    const page = await context.newPage();
    for (const path of ['/', '/privacidad/']) {
      await page.goto(path);
      await expect(page.locator('h1')).toBeVisible();
    }
    await expect(page.locator('[data-theme-toggle]')).toBeHidden();
    await context.close();
  });

  test('índice y botones de copiar enlace en las páginas legales', async ({ page }) => {
    for (const path of legalPages) {
      await page.goto(path);
      const sections = await page.locator('.legal-section > h2[id]').count();
      expect(sections, path).toBeGreaterThan(2);
      await expect(page.locator('.copy-link')).toHaveCount(sections);
      await expect(page.locator('[data-toc] a').first()).toBeAttached();
    }
  });
});
