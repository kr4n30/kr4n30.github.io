/**
 * Servidor estático que imita a GitHub Pages para los tests y Lighthouse:
 * - /ruta (carpeta) → 301 a /ruta/
 * - /ruta/ → /ruta/index.html
 * - lo que no existe → 404.html con estado 404
 * Uso: node tools/serve.mjs [puerto]   (sirve dist/)
 */
import { createReadStream } from 'node:fs';
import { stat } from 'node:fs/promises';
import { createServer } from 'node:http';
import { extname, join, normalize } from 'node:path';

const ROOT = new URL('../dist/', import.meta.url).pathname;
const PORT = Number(process.argv[2] ?? 4321);
const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.xml': 'application/xml',
  '.json': 'application/json',
  '.webmanifest': 'application/manifest+json',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.webp': 'image/webp',
  '.avif': 'image/avif',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
};
const CNAME = 'CNAME';

const isFile = async (path) => (await stat(path).catch(() => null))?.isFile() ?? false;
const isDir = async (path) => (await stat(path).catch(() => null))?.isDirectory() ?? false;

const send = (res, status, path) => {
  res.writeHead(status, {
    'Content-Type': path.endsWith(CNAME)
      ? 'text/plain'
      : (TYPES[extname(path)] ?? 'application/octet-stream'),
    'Cache-Control': 'max-age=600',
  });
  createReadStream(path).pipe(res);
};

createServer(async (req, res) => {
  const url = new URL(req.url ?? '/', `http://localhost:${PORT}`);
  const pathname = decodeURIComponent(url.pathname);
  const path = normalize(join(ROOT, pathname));
  if (!path.startsWith(ROOT.slice(0, -1))) return send(res, 404, join(ROOT, '404.html'));

  if (pathname.endsWith('/') && (await isFile(join(path, 'index.html'))))
    return send(res, 200, join(path, 'index.html'));
  if (!pathname.endsWith('/') && (await isDir(path))) {
    res.writeHead(301, { Location: `${pathname}/${url.search}` });
    return res.end();
  }
  if (await isFile(path)) return send(res, 200, path);
  if (await isFile(`${path}.html`)) return send(res, 200, `${path}.html`);
  return send(res, 404, join(ROOT, '404.html'));
}).listen(PORT, () => console.log(`dist/ en http://localhost:${PORT}`));
