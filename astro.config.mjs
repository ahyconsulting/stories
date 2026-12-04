import { defineConfig } from 'astro/config';
import { rehypeContent } from './src/lib/rehype-content.mjs';

export default defineConfig({
  site: 'https://stories.ahyconsulting.com',
  trailingSlash: 'ignore',
  // "preserve" keeps Jekyll's output shape: about.astro -> /about (about.html), [slug]/index.astro -> /slug/
  build: { format: 'preserve' },
  markdown: {
    rehypePlugins: [rehypeContent],
    shikiConfig: { theme: 'github-light' },
  },
});
