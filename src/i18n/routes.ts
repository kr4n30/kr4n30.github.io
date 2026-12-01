/**
 * Mapa de rutas por idioma. Las rutas en español no llevan prefijo; las inglesas, /en/.
 * Añadir un idioma: añade la clave aquí, en i18n/utils.ts (`languages`) y en astro.config.ts.
 */
export const routes = {
  home: { es: '/', en: '/en/' },
  privacy: { es: '/privacidad/', en: '/en/privacy/' },
  terms: { es: '/terminos/', en: '/en/terms/' },
  legalNotice: { es: '/aviso-legal/', en: '/en/legal-notice/' },
  cookies: { es: '/cookies/', en: '/en/cookies/' },
  deleteData: { es: '/eliminar-datos/', en: '/en/delete-data/' },
} as const;

export type RouteKey = keyof typeof routes;

/** Documentos legales (coinciden con el campo `doc` del frontmatter). */
export const legalDocs = ['privacy', 'terms', 'legalNotice', 'cookies', 'deleteData'] as const;
export type LegalDoc = (typeof legalDocs)[number];

/**
 * Alias → destino. Astro genera para cada uno una página con meta refresh,
 * canonical y noindex. Útiles para enlaces cortos o antiguos.
 */
export const aliases: Record<string, string> = {
  '/privacy': routes.privacy.en,
  '/privacy-policy': routes.privacy.en,
  '/politica-de-privacidad': routes.privacy.es,
  '/terms': routes.terms.en,
  '/legal-notice': routes.legalNotice.en,
  '/delete-data': routes.deleteData.en,
  '/eliminar-cuenta': routes.deleteData.es,
};
