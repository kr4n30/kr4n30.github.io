import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { legalDocs } from './i18n/routes';

/**
 * Textos legales: src/content/legal/{es,en}/<doc>.md
 * El id de cada entrada es «es/privacy», «en/terms», etc.
 */
const legal = defineCollection({
  loader: glob({ pattern: '{es,en}/*.md', base: './src/content/legal' }),
  schema: z.object({
    doc: z.enum(legalDocs),
    lang: z.enum(['es', 'en']),
    title: z.string().min(3),
    description: z.string().min(20).max(180),
    updated: z.coerce.date(),
    version: z.string().regex(/^\d+\.\d+(\.\d+)?$/),
    /** Primera capa (AEPD): tabla resumen con lo esencial. */
    summary: z
      .array(z.object({ label: z.string(), value: z.string() }))
      .min(1)
      .optional(),
    history: z
      .array(
        z.object({
          version: z.string(),
          date: z.coerce.date(),
          changes: z.string(),
        }),
      )
      .min(1),
  }),
});

export const collections = { legal };
