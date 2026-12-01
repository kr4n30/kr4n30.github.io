/**
 * https://kr4n30.tech/app-ads.txt (IAB Tech Lab app-ads.txt 1.0.x).
 * Formato: dominio del sistema publicitario, ID de editor, relación, ID de TAG.
 * f08c47fec0942fa0 es el ID de certificación TAG de Google.
 */
import type { APIRoute } from 'astro';
import { site } from '@/config/site';

export const GET: APIRoute = () =>
  new Response(`google.com, ${site.admobPublisherId}, DIRECT, f08c47fec0942fa0\n`, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
