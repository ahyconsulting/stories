// One connected schema.org @graph per page (ported from the Jekyll _includes/schema.html).
import { SITE, ORG, getAuthor } from '../site';
import { type Post, postDate, postUpdated, postDescription, imageUrl, wordCount, postCategories, categoryName } from './posts';

export const ORG_ID = ORG.url + '#organization';
export const SITE_ID = SITE.url + '/#website';
const abs = (path: string) => new URL(path, SITE.url).href;

export function baseGraph(): object[] {
  return [
    {
      '@type': 'Organization', '@id': ORG_ID, name: ORG.name, url: ORG.url,
      logo: { '@type': 'ImageObject', '@id': ORG.url + '#logo', url: abs(ORG.logo), width: ORG.logoWidth, height: ORG.logoHeight },
      description: ORG.description, email: ORG.email, sameAs: ORG.sameAs,
    },
    {
      '@type': 'WebSite', '@id': SITE_ID, url: SITE.url + '/', name: SITE.title, description: SITE.description,
      inLanguage: 'en', publisher: { '@id': ORG_ID },
      potentialAction: { '@type': 'SearchAction', target: SITE.url + '/search/?q={search_term_string}', 'query-input': 'required name=search_term_string' },
    },
  ];
}

export function breadcrumbGraph(url: string, items: { name: string; url: string }[]) {
  return {
    '@type': 'BreadcrumbList', '@id': url + '#breadcrumb',
    itemListElement: items.map((it, i) => ({ '@type': 'ListItem', position: i + 1, name: it.name, item: abs(it.url) })),
  };
}

export function postGraph(post: Post, path: string, cats: string[] = postCategories(post)): object[] {
  const url = abs(path);
  const authorKey = post.data.author;
  const author = getAuthor(authorKey);
  const personId = `${SITE.url}/#/schema/person/${authorKey.toLowerCase()}`;
  const crumbs = [{ name: 'Home', url: '/' }];
  if (cats[0]) crumbs.push({ name: categoryName(cats[0]), url: `/category/${cats[0]}/` });
  crumbs.push({ name: post.data.title.trim(), url: path });

  const graph: object[] = [
    {
      '@type': 'Person', '@id': personId, name: author.name,
      ...(author.role && { jobTitle: author.role }), ...(author.bio && { description: author.bio }),
      url: author.url, worksFor: { '@id': ORG_ID },
    },
    {
      '@type': 'BlogPosting', '@id': url + '#article',
      mainEntityOfPage: { '@type': 'WebPage', '@id': url }, url,
      headline: post.data.title.trim().slice(0, 110),
      description: postDescription(post),
      ...(post.data.image && { image: [abs(imageUrl(post.data.image)!)] }),
      datePublished: postDate(post).toISOString(),
      dateModified: postUpdated(post).toISOString(),
      author: { '@id': personId }, publisher: { '@id': ORG_ID }, isPartOf: { '@id': SITE_ID },
      ...(cats[0] && { articleSection: categoryName(cats[0]) }),
      ...(post.data.tags.length && { keywords: post.data.tags.join(', ') }),
      wordCount: wordCount(post), inLanguage: 'en',
      speakable: { '@type': 'SpeakableSpecification', cssSelector: post.data.summary ? ['#post-title', '#summary'] : ['#post-title', '.prose > p:first-of-type'] },
    },
    breadcrumbGraph(url, crumbs),
  ];
  if (post.data.faq?.length) {
    graph.push({
      '@type': 'FAQPage', '@id': url + '#faq', isPartOf: { '@id': url + '#article' },
      mainEntity: post.data.faq.map((x) => ({ '@type': 'Question', name: x.q, acceptedAnswer: { '@type': 'Answer', text: x.a } })),
    });
  }
  const c = post.data.comparison;
  if (c && c.answer) {
    // Plain ItemList: one entry per option, each criterion spelled out, so answer engines can quote a row.
    const opts = [...c.options].sort((a, b) => Number(b.ours) - Number(a.ours));
    graph.push({
      '@type': 'ItemList', '@id': url + '#compare', name: c.title, description: c.answer,
      isPartOf: { '@id': url + '#article' }, numberOfItems: opts.length,
      itemListElement: opts.map((o, i) => ({
        '@type': 'ListItem', position: i + 1, name: o.name, ...(o.url && { url: o.url }),
        description: c.criteria.map((k, j) => `${k}: ${o.values[j] ?? 'n/a'}`).join('. '),
      })),
    });
  }
  return graph;
}
