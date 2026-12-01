/**
 * /.well-known/security.txt (RFC 9116). «Expires» es obligatorio y debe ser
 * inferior a un año: se calcula en cada build (cada despliegue lo renueva).
 * Si pasas meses sin desplegar, lanza el workflow a mano (workflow_dispatch).
 */
import type { APIRoute } from 'astro';
import { site } from '@/config/site';

export const GET: APIRoute = () => {
  const expires = new Date();
  expires.setUTCDate(expires.getUTCDate() + 180);
  expires.setUTCHours(0, 0, 0, 0);
  const body = [
    `Contact: mailto:${site.email}`,
    `Expires: ${expires.toISOString().replace('.000', '')}`,
    'Preferred-Languages: es, en',
    `Canonical: ${new URL('/.well-known/security.txt', site.url).href}`,
    `Policy: ${new URL('/aviso-legal/#seguridad-y-comunicacion-de-vulnerabilidades', site.url).href}`,
    '',
  ].join('\n');
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
