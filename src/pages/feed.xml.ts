// /feed.xml: RSS 2.0, latest 20 listed posts (full URL kept from Jekyll).
import { listedPosts, postUrl, postDate, postDescription } from '../lib/posts';
import { SITE, getAuthor } from '../site';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export async function GET() {
  const posts = (await listedPosts()).slice(0, 20);
  const items = posts.map((p) => {
    const url = SITE.url + postUrl(p);
    const cats = [...p.data.categories, ...p.data.tags].map((c) => `<category>${esc(c)}</category>`).join('');
    return `<item><title>${esc(p.data.title.trim())}</title><link>${esc(url)}</link><guid isPermaLink="true">${esc(url)}</guid><pubDate>${postDate(p).toUTCString()}</pubDate><dc:creator>${esc(getAuthor(p.data.author).name)}</dc:creator><description>${esc(postDescription(p))}</description>${cats}</item>`;
  });
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><title>${esc(SITE.title)}</title><description>${esc(SITE.description)}</description><link>${SITE.url}/</link><atom:link href="${SITE.url}/feed.xml" rel="self" type="application/rss+xml"/><language>en</language><lastBuildDate>${new Date().toUTCString()}</lastBuildDate>${items.join('')}</channel></rss>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
}
