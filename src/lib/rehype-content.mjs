// Post-processing for Markdown bodies:
// - images: lazy loading, async decoding, intrinsic width/height, same-site URLs made relative
// - tables: wrapped so they scroll inside their own box on phones (the page never scrolls sideways)
// - external links: rel="noopener"
// - posts dated NEW_TAB_SINCE or later: every link opens in a new tab, with a hidden note for screen readers
import { dimensions, localSrc } from './images.mjs';

function walk(node, fn, parent) {
  fn(node, parent);
  if (node.children) for (const c of [...node.children]) walk(c, fn, node);
}

const NEW_TAB_SINCE = '2026-12-04';

function postDay(file) {
  const m = (file?.path ?? file?.history?.[0] ?? '').match(/(\d{4})-(\d{1,2})-(\d{1,2})-[^/]+\.md$/);
  return m ? `${m[1]}-${m[2].padStart(2, '0')}-${m[3].padStart(2, '0')}` : '';
}

export function rehypeContent() {
  return (tree, file) => {
    const newTab = postDay(file) >= NEW_TAB_SINCE;
    walk(tree, (node, parent) => {
      if (node.type !== 'element') return;
      const p = (node.properties ??= {});
      // The page title is the only <h1>; a Markdown '# heading' in a post becomes <h2>.
      if (node.tagName === 'h1') node.tagName = 'h2';
      if (node.tagName === 'img' && typeof p.src === 'string') {
        p.src = localSrc(p.src);
        p.loading = 'lazy';
        p.decoding = 'async';
        const d = dimensions(p.src);
        if (d && !p.width && !p.height) { p.width = d.width; p.height = d.height; }
        if (p.alt == null) p.alt = '';
      }
      if (node.tagName === 'a' && typeof p.href === 'string') {
        p.href = p.href.replace(/^https?:\/\/stories\.ahyconsulting\.com(?=\/)/, '');
        if (/^https?:\/\//.test(p.href)) p.rel = ['noopener'];
        if (newTab && !p.href.startsWith('#')) {
          p.target = '_blank';
          p.rel = ['noopener'];
          const hint = (node.children ?? []).some((c) => c.properties?.className?.includes?.('new-tab-hint'));
          if (!hint) node.children.push({
            type: 'element', tagName: 'span', properties: { className: ['visually-hidden', 'new-tab-hint'] },
            children: [{ type: 'text', value: ' (opens in a new tab)' }],
          });
        }
      }
      if (node.tagName === 'table' && parent && !(parent.properties?.className ?? []).includes('table-scroll')) {
        const i = parent.children.indexOf(node);
        parent.children[i] = {
          type: 'element', tagName: 'div',
          properties: { className: ['table-scroll'], tabIndex: 0, role: 'region', ariaLabel: 'Table (scrolls sideways)' },
          children: [node],
        };
      }
    });
  };
}
