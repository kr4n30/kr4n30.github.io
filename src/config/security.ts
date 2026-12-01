/**
 * Content Security Policy entregada en <meta http-equiv> (GitHub Pages no permite
 * cabeceras propias). Desde <meta> NO funcionan frame-ancestors, report-uri,
 * report-to ni sandbox: los navegadores las ignoran (CSP3 §6.1 / W3C).
 * No hay 'unsafe-inline': Astro emite CSS y JS como archivos externos
 * (build.inlineStylesheets 'never') y un test lo comprueba en cada build.
 */
const directives: Record<string, string[]> = {
  'default-src': ["'none'"],
  'script-src': ["'self'"],
  'style-src': ["'self'"],
  'img-src': ["'self'", 'data:'],
  'font-src': ["'self'"],
  'connect-src': ["'self'"],
  'manifest-src': ["'self'"],
  'base-uri': ["'none'"],
  'form-action': ["'none'"],
  'upgrade-insecure-requests': [],
};

export const contentSecurityPolicy = Object.entries(directives)
  .map(([name, values]) => [name, ...values].join(' '))
  .join('; ');

export const referrerPolicy = 'strict-origin-when-cross-origin';
