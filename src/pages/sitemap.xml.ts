// /sitemap.xml (same URL as before, referenced by robots.txt and Search Console).
import { allPosts, listedPosts, postUrl, postUpdated, postCategories, isoDate } from '../lib/posts';
import { SITE } from '../site';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/'/g, '&apos;').replace(/</g, '&lt;');

export async function GET() {
  const posts = (await allPosts()).filter((p) => !p.data.hidden && p.data.sitemap);
  const listed = await listedPosts();
  const cats = [...new Set(listed.flatMap(postCategories))];
  const latest = posts.length ? isoDate(postUpdated(posts[0])) : undefined;
  const urls: { loc: string; lastmod?: string }[] = [
    { loc: '/', lastmod: latest },
    { loc: '/about' },
    { loc: '/categories' },
    ...cats.map((c) => ({ loc: `/category/${c}/` })),
    ...posts.map((p) => ({ loc: postUrl(p), lastmod: isoDate(postUpdated(p)) })),
  ];
  const body = urls
    .map((u) => `<url><loc>${esc(SITE.url + encodeURI(u.loc))}</loc>${u.lastmod ? `<lastmod>${u.lastmod}</lastmod>` : ''}</url>`)
    .join('\n');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${body}\n</urlset>\n`, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
}
