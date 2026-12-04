// Reproduces Jekyll's `permalink: /:title/` so every old URL is kept exactly.
// Jekyll uses slugify mode "pretty" with case preserved: any run of characters other than
// letters, digits and ._~!$&'()+,;=@ becomes one hyphen (hyphens included), then edges are trimmed.
const FILENAME = /^(\d{2,4})-(\d{1,2})-(\d{1,2})-(.+)\.(md|markdown)$/;

export function jekyllSlug(title: string): string {
  return title.replace(/[^\p{L}\p{M}\p{Nd}._~!$&'()+,;=@]+/gu, '-').replace(/^-+|-+$/g, '');
}

export function parseFilename(file: string) {
  const name = file.split('/').pop()!;
  const m = name.match(FILENAME);
  if (!m) throw new Error(`Post filename must start with YYYY-MM-DD-: ${file}`);
  const [, y, mo, d, title] = m;
  return { date: new Date(Date.UTC(+y, +mo - 1, +d)), slug: jekyllSlug(title) };
}

export function idFromFilename(file: string, draft: boolean): string {
  const { slug } = parseFilename(file);
  return draft ? `draft--${file.replace(/\.md$/, '')}` : slug;
}

export function categorySlug(name: string): string {
  return name.toLowerCase().trim().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
}
