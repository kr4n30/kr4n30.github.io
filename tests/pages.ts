/** Páginas que se prueban (las mismas rutas que se publican). */
export const pages = [
  '/',
  '/en/',
  '/privacidad/',
  '/en/privacy/',
  '/terminos/',
  '/en/terms/',
  '/aviso-legal/',
  '/en/legal-notice/',
  '/cookies/',
  '/en/cookies/',
  '/eliminar-datos/',
  '/en/delete-data/',
] as const;

export const legalPages = pages.filter((p) => p !== '/' && p !== '/en/');
