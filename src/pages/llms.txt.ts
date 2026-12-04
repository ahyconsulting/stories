// /llms.txt: a plain-text map of the site for AI assistants (same sections as the Jekyll version).
import { listedPosts, postUrl, postDescription, postCategories } from '../lib/posts';
import { SITE, ORG } from '../site';

const FEATURED = ['ecommerce', 'business', 'growth', 'magento', 'shopify', 'seo', 'security'];
const OFF_TOPIC = ['life', 'wellness', 'fearnogorilla', 'motivation'];

export async function GET() {
  const posts = await listedPosts();
  const line = (p: (typeof posts)[number], desc: boolean) =>
    `- [${p.data.title.trim()}](${SITE.url}${encodeURI(postUrl(p))})${desc ? `: ${postDescription(p)}` : ''}`;
  const featured = posts.filter((p) => postCategories(p).some((c) => FEATURED.includes(c)));
  const rest = posts.filter((p) => !featured.includes(p) && !postCategories(p).some((c) => OFF_TOPIC.includes(c)));
  const text = `# ${SITE.title}

> The blog of ${ORG.name} (${ORG.url}), an eCommerce and web development and design firm specialising in Magento, WordPress, Shopify and modern-stack development. Posts cover eCommerce performance and conversion, platform choice, IT project estimation and pricing, UI/UX and web development.

- Company site: ${ORG.url}
- Contact: ${ORG.email}
- Full post list: ${SITE.url}/sitemap.xml
- RSS: ${SITE.url}/feed.xml

## Featured: eCommerce, business and case studies
${featured.map((p) => line(p, true)).join('\n')}

## Web development, UI/UX and technology
${rest.map((p) => line(p, false)).join('\n')}
`;
  return new Response(text, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}
