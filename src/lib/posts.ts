import { getCollection, type CollectionEntry } from 'astro:content';
import { parseFilename, categorySlug } from './slug';
import { CATEGORY_NAMES } from '../site';

export type Post = CollectionEntry<'posts'>;

export const postUrl = (p: Post) => `/${p.id}/`;
export const postDate = (p: Post) => p.data.date ?? parseFilename(p.filePath!).date;
export const postUpdated = (p: Post) => p.data.updated ?? postDate(p);

/**
 * Scheduled publishing: a post dated in the future stays out of the build until
 * PUBLISH_HOUR_UTC on its date. 14:00 UTC is 9am US Eastern in winter (10am in summer).
 * The deploy workflow rebuilds the site daily just after this hour.
 */
export const PUBLISH_HOUR_UTC = 14;
export function publishAt(p: Post): Date {
  const d = postDate(p);
  // A date with a time (e.g. `date: 2026-12-04T11:00:00Z`) publishes at that exact time.
  if (d.getUTCHours() || d.getUTCMinutes()) return d;
  return new Date(+d + PUBLISH_HOUR_UTC * 3_600_000);
}
export const isPublished = (p: Post, now = new Date()) => +publishAt(p) <= +now;

/** Every built post (drafts and scheduled posts excluded), newest first. */
export async function allPosts(): Promise<Post[]> {
  const posts = await getCollection('posts', (p) => !p.data.draft && isPublished(p));
  return posts.sort((a, b) => +postDate(b) - +postDate(a));
}

/** Posts that appear in lists, feeds and llms.txt. */
export async function listedPosts(): Promise<Post[]> {
  return (await allPosts()).filter((p) => !p.data.hidden);
}

export function categoryName(slug: string): string {
  return CATEGORY_NAMES[slug] ?? slug.charAt(0).toUpperCase() + slug.slice(1).replace(/-/g, ' ');
}

export function postCategories(p: Post) {
  return [...new Set(p.data.categories.map(categorySlug))].filter(Boolean);
}

/** Plain text of the Markdown body (for word counts and fallback descriptions). */
export function plainText(md: string): string {
  return md
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[#>*_`|~-]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

export function wordCount(p: Post): number {
  return plainText(p.body ?? '').split(' ').filter(Boolean).length;
}

export const readingMinutes = (p: Post) => Math.max(1, Math.round(wordCount(p) / 220));

/** First real paragraph of the body, for posts without a description or summary. */
export function firstParagraph(p: Post): string {
  const blocks = (p.body ?? '').split(/\n\s*\n/).map((b) => b.trim());
  const para = blocks.find((b) => b && !/^(#|!\[|<|\||```|\*\*\*|---|>)/.test(b) && plainText(b).length > 60);
  return plainText(para ?? blocks[0] ?? '');
}

export function truncate(s: string, n: number): string {
  if (s.length <= n) return s;
  const cut = s.slice(0, n - 1);
  return cut.slice(0, cut.lastIndexOf(' ')).replace(/[,.;:]$/, '') + '…';
}

export function postDescription(p: Post): string {
  return truncate(p.data.description ?? p.data.summary ?? firstParagraph(p), 160);
}

export function imageUrl(src?: string): string | undefined {
  if (!src) return undefined;
  if (/^https?:\/\//.test(src)) return src;
  return '/' + src.replace(/^\/+/, '');
}

export function formatDate(d: Date): string {
  return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}

export const isoDate = (d: Date) => d.toISOString().slice(0, 10);

export function paginate<T>(items: T[], per: number) {
  const pages: T[][] = [];
  for (let i = 0; i < items.length; i += per) pages.push(items.slice(i, i + per));
  return pages;
}
