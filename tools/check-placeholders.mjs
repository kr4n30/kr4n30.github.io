/**
 * Lista los marcadores [EN_MAYÚSCULAS] que siguen sin rellenar en src/ y dist/.
 * Uso: pnpm check:placeholders  (con --strict sale con error si queda alguno).
 */
import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';

const PATTERN = /\[[A-Z][A-Z0-9_]{2,}\]/g;
const roots = ['src', 'dist'];
const found = new Map();

async function walk(dir) {
  let entries;
  try {
    entries = await readdir(dir, { withFileTypes: true });
  } catch {
    return;
  }
  for (const entry of entries) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) await walk(path);
    else if (/\.(astro|ts|md|json|html|txt|xml)$/.test(entry.name)) {
      const text = await readFile(path, 'utf8');
      for (const match of text.matchAll(PATTERN)) {
        found.set(match[0], [...new Set([...(found.get(match[0]) ?? []), path])]);
      }
    }
  }
}

for (const root of roots) await walk(root);

if (found.size === 0) {
  console.log('Sin marcadores pendientes.');
} else {
  for (const [marker, files] of found) {
    const where = files.slice(0, 3).join(', ') + (files.length > 3 ? ` (+${files.length - 3})` : '');
    console.log(`::warning title=Marcador sin rellenar::${marker} en ${where}`);
  }
  if (process.argv.includes('--strict')) process.exit(1);
}
