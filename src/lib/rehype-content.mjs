// Post-processing for Markdown bodies:
// - images: lazy loading, async decoding, intrinsic width/height, same-site URLs made relative
// - tables: wrapped so they scroll inside their own box on phones (the page never scrolls sideways)
// - external links: rel="noopener"
import { dimensions, localSrc } from './images.mjs';

function walk(node, fn, parent) {
  fn(node, parent);
  if (node.children) for (const c of [...node.children]) walk(c, fn, node);
}

export function rehypeContent() {
  return (tree) => {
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
