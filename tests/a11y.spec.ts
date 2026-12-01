import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';
import { pages } from './pages';

// WCAG 2.2 AA (incluye 2.0/2.1 A y AA) + buenas prácticas de axe.
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'];

for (const scheme of ['dark', 'light'] as const) {
  test.describe(`axe · tema ${scheme}`, () => {
    test.use({ colorScheme: scheme });

    for (const path of [...pages, '/404-no-existe/']) {
      test(`${path} @mobile`, async ({ page }) => {
        await page.goto(path);
        const results = await new AxeBuilder({ page }).withTags(TAGS).analyze();
        const summary = results.violations.map(
          (v) => `${v.id} (${v.impact}): ${v.nodes.map((n) => n.target.join(' ')).join(', ')}`,
        );
        expect(summary, summary.join('\n')).toEqual([]);
      });
    }
  });
}

test('el menú móvil se abre, se cierra con Escape y devuelve el foco @mobile', async ({ page, isMobile }) => {
  test.skip(!isMobile, 'Solo en móvil');
  await page.goto('/');
  const summary = page.locator('[data-nav-menu] > summary');
  await summary.click();
  await expect(page.locator('[data-nav-menu]')).toHaveAttribute('open', '');
  await page.keyboard.press('Escape');
  await expect(page.locator('[data-nav-menu]')).not.toHaveAttribute('open', '');
  await expect(summary).toBeFocused();
});

test('el enlace para saltar al contenido es el primer foco', async ({ page }) => {
  await page.goto('/');
  await page.keyboard.press('Tab');
  await expect(page.locator('.skip-link')).toBeFocused();
});
