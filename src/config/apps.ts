import type { ImageMetadata } from 'astro';
import videoToFrameIcon from '@/assets/apps/video-to-frame.png';
import cheatbookIcon from '@/assets/apps/cheatbook.svg';
import type { Lang } from '@/i18n/utils';

type Localized<T> = Record<Lang, T>;

export interface AppEntry {
  /** Identificador interno y ancla en la portada (#id). */
  id: string;
  name: string;
  /** ID de la ficha de Google Play (applicationId publicado). */
  packageName: string;
  icon: ImageMetadata;
  category: Localized<string>;
  summary: Localized<string>;
  description: Localized<string>;
  chips: Localized<string[]>;
  premium: Localized<string[]>;
  /** Aviso visible en la tarjeta (p. ej. app no oficial). */
  notice?: Localized<string>;
  /** Para el JSON-LD SoftwareApplication. */
  schemaCategory: string;
}

/** Añadir una app = añadir un objeto a esta lista (ver README). */
export const apps: AppEntry[] = [
  {
    id: 'video-to-frame',
    name: 'Video to Frame',
    // El código usa com.videotoframe.app, pero el ID publicado en Play es este.
    packageName: 'com.kr4n30.videotoframe',
    icon: videoToFrameIcon,
    category: { es: 'Fotografía', en: 'Photography' },
    summary: {
      es: 'Extrae el fotograma perfecto de tus vídeos y expórtalo en lote.',
      en: 'Grab the perfect frame from your videos and export in bulk.',
    },
    description: {
      es: 'Elige el fotograma exacto, avanza de 0,1 s en 0,1 s o fotograma a fotograma y exporta muchas capturas a la vez. Todo se procesa en tu móvil: tus vídeos nunca se suben.',
      en: 'Pick the exact frame, step 0.1 s or frame by frame and export many captures at once. Everything is processed on your phone: your videos are never uploaded.',
    },
    chips: {
      es: ['En tu dispositivo', 'Sin cuentas', 'Exportación en lote'],
      en: ['On-device', 'No accounts', 'Bulk export'],
    },
    premium: {
      es: [
        'Sin anuncios',
        'Resolución original',
        'Exportación en lote ilimitada',
        'Extracción automática',
        'WebP, HEIC y PNG',
      ],
      en: [
        'No ads',
        'Original resolution',
        'Unlimited bulk export',
        'Automatic extraction',
        'WebP, HEIC and PNG',
      ],
    },
    schemaCategory: 'PhotographyApplication',
  },
  {
    id: 'cheatbook',
    name: 'CheatBook',
    packageName: 'com.cheatbook.app',
    icon: cheatbookIcon,
    category: { es: 'Guía de juego', en: 'Game guide' },
    summary: {
      es: 'Guía de trucos no oficial: códigos, coleccionables y mapa.',
      en: 'Unofficial cheat guide: codes, collectibles and map.',
    },
    description: {
      es: 'Trucos para consola con búsqueda y favoritos, guía de coches y coleccionables con contador de progreso y un mapa esquemático propio. Cada dato indica lo fiable que es.',
      en: 'Console cheats with search and favourites, a guide to cars and collectibles with a progress counter and an original schematic map. Every entry shows how reliable it is.',
    },
    chips: {
      es: ['Sin cuentas', 'ES · EN', 'Contenido actualizable'],
      en: ['No accounts', 'ES · EN', 'Updatable content'],
    },
    premium: {
      es: ['Sin anuncios', 'Favoritos ilimitados', 'Contador de todos los coleccionables'],
      en: ['No ads', 'Unlimited favourites', 'Counter for every collectible'],
    },
    notice: {
      es: 'App no oficial, sin relación con ningún editor o desarrollador. Las marcas pertenecen a sus propietarios.',
      en: 'Unofficial app, not affiliated with any publisher or developer. Trademarks belong to their owners.',
    },
    schemaCategory: 'GameApplication',
  },
];

export const playUrl = (packageName: string, lang: Lang): string =>
  `https://play.google.com/store/apps/details?id=${encodeURIComponent(packageName)}&hl=${lang}`;
