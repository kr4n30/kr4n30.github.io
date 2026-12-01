/**
 * Única fuente de verdad de la marca y de los datos del titular.
 * Los valores entre corchetes son marcadores que debes rellenar (ver README → «Marcadores»).
 * `pnpm check:placeholders` lista los que queden en el código y en dist/.
 */
export const site = {
  name: 'kr4n30',
  url: 'https://kr4n30.tech',
  /** Lema del hero (es/en). */
  tagline: {
    es: 'Apps Android sencillas, rápidas y respetuosas con tu privacidad.',
    en: 'Simple, fast Android apps that respect your privacy.',
  },
  /** Correo de contacto y de privacidad. Debe coincidir con el de Play Console. */
  email: '[EMAIL_CONTACTO]',
  /** Datos del titular (LSSI-CE art. 10 y RGPD art. 13). */
  owner: {
    name: '[NOMBRE_O_RAZON_SOCIAL]',
    taxId: '[NIF]',
    address: '[DIRECCION_POSTAL_COMPLETA]',
    /** Solo si es una sociedad; si eres persona física deja null. */
    registry: null as string | null,
  },
  /** Ficha de desarrollador en Google Play. */
  playDeveloperUrl: 'https://play.google.com/store/apps/developer?id=kr4n30',
  github: 'https://github.com/kr4n30',
  /**
   * ID de editor de AdMob (AdMob → Ajustes → Información de la cuenta).
   * Tomado del ads.txt de la web antigua: VERIFICA que es el mismo en AdMob.
   */
  admobPublisherId: 'pub-6818233483684146',
  themeColor: { dark: '#060A1A', light: '#F4F6FD' },
} as const;
