// Site-wide settings (ported from the old Jekyll _config.yml).
export const SITE = {
  url: 'https://stories.ahyconsulting.com',
  title: 'Stories by Ahy',
  shortTitle: 'Stories by Ahy',
  description:
    'Research, case studies and practical guides on commerce, AI and the platforms businesses sell on, from the team at Ahy Consulting.',
  ga4: 'G-J8KH4MV1YG',
  perPage: 6, // keep 6: the old /page2/ … /page32/ URLs must still exist
  privacyUrl: 'https://www.ahyconsulting.com/privacy-policy',
};

export const ORG = {
  name: 'Ahy Consulting',
  url: 'https://www.ahyconsulting.com/',
  logo: '/assets/images/favicon.png',
  logoWidth: 225,
  logoHeight: 225,
  email: 'info@ahyconsulting.com',
  contactUrl: 'https://www.ahyconsulting.com/contact',
  bookingUrl: 'https://experts.ahycommerce.com/book/',
  description:
    'Ahy Consulting is a commerce and AI systems partner. It plans, builds and improves the commerce platforms and AI systems businesses run on, across Magento, Shopify, WooCommerce and WordPress.',
  sameAs: [
    'https://www.linkedin.com/company/ahyconsulting',
    'https://x.com/ahyconsulting',
    'https://www.facebook.com/ahyconsulting',
    'https://www.instagram.com/ahyconsulting/',
    'https://clutch.co/profile/ahy-consulting',
    'https://www.crunchbase.com/organization/ahy-consulting',
    'https://github.com/ahyconsulting',
    'https://www.wikidata.org/wiki/Q142464583',
  ],
};

export interface Author {
  name: string;
  role?: string;
  bio?: string;
  url: string;
}

const COMPANY_LINKEDIN = 'https://www.linkedin.com/company/ahyconsulting';

// Keys match the `author:` value in post front matter (case-sensitive, as in Jekyll).
export const AUTHORS: Record<string, Author> = {
  harpreet: { name: 'Harpreet', bio: 'Founder of Ahy Consulting. Developer.', url: COMPANY_LINKEDIN },
  mona: { name: 'Mona', bio: 'Designer and UX specialist.', url: COMPANY_LINKEDIN },
  ameer: { name: 'Ameer', bio: 'Developer.', url: COMPANY_LINKEDIN },
  naobi: { name: 'Naobi Kay', url: COMPANY_LINKEDIN },
  Anand: { name: 'Anand', url: COMPANY_LINKEDIN },
  Aditya: { name: 'Aditya', url: COMPANY_LINKEDIN },
  Sayli: { name: 'Sayli', url: COMPANY_LINKEDIN },
  ashutosh: { name: 'Ashutosh', url: COMPANY_LINKEDIN },
};

export function getAuthor(key: string): Author {
  return AUTHORS[key] ?? { name: 'Ahy Consulting team', url: COMPANY_LINKEDIN };
}

// Display names for category slugs. Anything missing is title-cased.
export const CATEGORY_NAMES: Record<string, string> = {
  ecommerce: 'eCommerce', ui: 'UI', ux: 'UX', seo: 'SEO', wordpress: 'WordPress',
  magento: 'Magento', shopify: 'Shopify', web: 'Web development', it: 'IT',
  ai: 'AI', fearnogorilla: 'Fear no gorilla', tech: 'Tech', 'ui-ux': 'UI/UX', email: 'Email marketing', css: 'CSS', javascript: 'JavaScript',
};
