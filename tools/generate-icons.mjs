/**
 * Genera los iconos PNG/ICO de public/ a partir de public/favicon.svg.
 * Uso: pnpm icons  (solo hace falta si cambias el logotipo).
 */
import { readFile, writeFile } from 'node:fs/promises';
import { Resvg } from '@resvg/resvg-js';

const svg = await readFile(new URL('../public/favicon.svg', import.meta.url), 'utf8');
// Versión sin media query (los rasterizadores no la evalúan) y sin esquinas para «maskable».
const light = svg.replace(/@media[^}]*}}/, '');
const maskable = light
  .replace('rx="16"', 'rx="0"')
  .replace('<path class="k"', '<path class="k" transform="translate(9.6 9.6) scale(.7)"');

const png = (source, size) => new Resvg(source, { fitTo: { mode: 'width', value: size } }).render().asPng();

const out = (name) => new URL(`../public/${name}`, import.meta.url);
await writeFile(out('icon-192.png'), png(light, 192));
await writeFile(out('icon-512.png'), png(light, 512));
await writeFile(out('icon-maskable-512.png'), png(maskable, 512));
await writeFile(out('apple-touch-icon.png'), png(maskable, 180));

// favicon.ico con una imagen PNG de 32×32 incrustada (válido desde Windows Vista).
const ico32 = png(light, 32);
const header = Buffer.alloc(22);
header.writeUInt16LE(0, 0);
header.writeUInt16LE(1, 2);
header.writeUInt16LE(1, 4);
header.writeUInt8(32, 6);
header.writeUInt8(32, 7);
header.writeUInt16LE(1, 10);
header.writeUInt16LE(32, 12);
header.writeUInt32LE(ico32.length, 14);
header.writeUInt32LE(22, 18);
await writeFile(out('favicon.ico'), Buffer.concat([header, ico32]));
console.log('Iconos generados en public/');
