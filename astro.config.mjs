import { defineConfig } from 'astro/config';
import { rehypeContent } from './src/lib/rehype-content.mjs';

export default defineConfig({
  site: 'https://stories.ahyconsulting.com',
  trailingSlash: 'ignore',
  // "preserve" keeps Jekyll's output shape: about.astro -> /about (about.html), [slug]/index.astro -> /slug/
  build: { format: 'preserve' },
  markdown: {
    // Keep straight quotes and plain hyphens as written (house style: no curly quotes, no em dashes).
    smartypants: false,
    rehypePlugins: [rehypeContent],
    shikiConfig: { theme: 'github-light' },
  },
});
