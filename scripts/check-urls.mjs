// Checks that every URL from the old Jekyll sitemap still resolves in dist/, using GitHub Pages rules:
//   /x/   -> x/index.html
//   /x    -> x (file), x.html, or x/index.html (Pages redirects to /x/)
// Usage: npm run check:urls   (after npm run build)
import { readFileSync, existsSync, statSync } from 'node:fs';
import { join } from 'node:path';

const dist = new URL('../dist/', import.meta.url).pathname;
const list = readFileSync(new URL('./legacy-urls.txt', import.meta.url), 'utf8').split('\n').map((s) => s.trim()).filter(Boolean);
const isFile = (p) => existsSync(p) && statSync(p).isFile();

function resolve(url) {
  const path = decodeURIComponent(url.replace(/^https?:\/\/[^/]+/, '').split(/[?#]/)[0]);
  const base = join(dist, path);
  if (path.endsWith('/')) return isFile(join(base, 'index.html')) ? join(base, 'index.html') : null;
  for (const c of [base, base + '.html', join(base, 'index.html')]) if (isFile(c)) return c;
  return null;
}

const missing = list.filter((u) => !resolve(u));
console.log(`${list.length - missing.length}/${list.length} legacy URLs resolve`);
if (missing.length) { console.log('MISSING:\n' + missing.join('\n')); process.exit(1); }
