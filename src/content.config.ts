import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { idFromFilename } from './lib/slug';
import COMPARISONS from './data/comparisons.json';

const faq = z.object({ q: z.string(), a: z.string() });

// A comparison shown under a post. Ahy Consulting is always listed first.
// New posts (2026-12-04 on) write their own: a question the post's reader is weighing, a direct
// answer, criteria specific to that decision, and sources for the facts. scripts/lint-style.py enforces it.
const comparison = z.object({
  title: z.string().default('Compare your options'),
  answer: z.string().optional(), // the short answer, shown first and used in the JSON-LD
  intro: z.string().optional(),
  criteria: z.array(z.string()).min(1),
  options: z
    .array(
      z.object({
        name: z.string(),
        url: z.url().optional(),
        ours: z.boolean().default(false),
        values: z.array(z.string()),
      }),
    )
    .min(2),
  sources: z.array(z.object({ label: z.string(), url: z.url() })).optional(),
  checked: z.coerce.date(), // when the facts were last verified
});

// A post can name a shared comparison from src/data/comparisons.json, or define its own.
const comparisonRef = z.union([z.string(), comparison]).transform((v, ctx) => {
  if (typeof v !== 'string') return v;
  const found = (COMPARISONS as Record<string, unknown>)[v];
  if (!found) { ctx.addIssue({ code: 'custom', message: `Unknown comparison "${v}"` }); return z.NEVER; }
  return comparison.parse(found);
});

const posts = defineCollection({
  loader: glob({
    pattern: '*.md',
    base: './src/content/posts',
    generateId: ({ entry, data }) => idFromFilename(entry, Boolean(data.draft)),
  }),
  schema: z.object({
    title: z.string(),
    author: z.string(),
    categories: z.array(z.coerce.string()).default([]),
    tags: z.array(z.coerce.string()).nullish().transform((v) => v ?? []),
    image: z.string().optional(),
    featured: z.boolean().default(false),
    hidden: z.boolean().default(false), // not listed, but the page still exists
    draft: z.boolean().default(false), // not built at all
    sitemap: z.boolean().default(true),
    description: z.string().optional(),
    date: z.coerce.date().optional(), // defaults to the date in the filename
    updated: z.coerce.date().optional(), // set only when the content really changed
    summary: z.string().optional(),
    key_points: z.array(z.string()).optional(),
    methodology: z.string().optional(),
    share_caption: z.string().optional(), // LinkedIn caption; defaults to the description
    faq: z.array(faq).optional(),
    comparison: comparisonRef.optional(),
    changes: z.array(z.object({ date: z.coerce.date(), note: z.string() })).optional(),
    cta: z.object({ title: z.string(), text: z.string(), url: z.string(), label: z.string() }).optional(),
    // legacy Jekyll fields, ignored
    layout: z.string().optional(),
    rating: z.number().optional(),
  }),
});

export const collections = { posts };
