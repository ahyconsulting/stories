// Render one post's Markdown for the calendar's local preview (scripts/calendar.py, /preview/<slug>).
// Usage: node scripts/preview-post.mjs src/content/posts/<file>.md  ->  JSON {data, html} on stdout.
// Uses the same Markdown libraries as the Astro build; the page layout is the calendar's own, not the site's.
import { readFileSync } from 'node:fs';
import { parse } from 'yaml';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkGfm from 'remark-gfm';
import remarkRehype from 'remark-rehype';
import rehypeRaw from 'rehype-raw';
import rehypeStringify from 'rehype-stringify';

const SITE = 'https://stories.ahyconsulting.com';
const text = readFileSync(process.argv[2], 'utf8');
const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
const data = m ? parse(m[1]) ?? {} : {};
const body = m ? m[2] : text;

let html = String(
  await unified().use(remarkParse).use(remarkGfm).use(remarkRehype, { allowDangerousHtml: true })
    .use(rehypeRaw).use(rehypeStringify).process(body),
);
// Links to other pages of the site point at the live site; images under /images etc. are served by the calendar.
html = html.replace(/href="\/(?!\/)/g, `href="${SITE}/`);

process.stdout.write(JSON.stringify({ data, html }, (k, v) => (v instanceof Date ? v.toISOString() : v)));
