import es from './es.json';
import en from './en.json';
import { routes, type RouteKey } from './routes';

export const languages = {
  es: { label: 'Español', short: 'ES', htmlLang: 'es-ES', ogLocale: 'es_ES' },
  en: { label: 'English', short: 'EN', htmlLang: 'en', ogLocale: 'en_GB' },
} as const;

export type Lang = keyof typeof languages;
const defaultLang: Lang = 'es';

const dictionaries = { es, en } satisfies Record<Lang, Record<string, string>>;
export type UiKey = keyof typeof es;

/** Devuelve la función de traducción para un idioma, con interpolación {clave}. */
export function useTranslations(lang: Lang) {
  return (key: UiKey, vars: Record<string, string> = {}): string => {
    const text = dictionaries[lang][key] ?? dictionaries[defaultLang][key];
    return text.replace(/\{(\w+)\}/g, (_, name: string) => vars[name] ?? `{${name}}`);
  };
}

export const localizedPath = (key: RouteKey, lang: Lang): string => routes[key][lang];

export const otherLang = (lang: Lang): Lang => (lang === 'es' ? 'en' : 'es');
