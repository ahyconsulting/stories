// Reads width/height of images in /public so every <img> reserves its space (no layout shift).
import { readFileSync, existsSync } from 'node:fs';
import { imageSize } from 'image-size';
import { fileURLToPath } from 'node:url';

const PUBLIC = fileURLToPath(new URL('../../public/', import.meta.url));
const SELF = /^https?:\/\/stories\.ahyconsulting\.com/;
const cache = new Map();

/** Site-relative path for images hosted on this site, otherwise the original URL. */
export function localSrc(src) {
  return src.replace(SELF, '');
}

export function dimensions(src) {
  const path = localSrc(src);
  if (!path.startsWith('/')) return undefined;
  if (cache.has(path)) return cache.get(path);
  let dims;
  try {
    const file = PUBLIC + decodeURIComponent(path.slice(1));
    if (existsSync(file)) {
      const { width, height } = imageSize(readFileSync(file));
      if (width && height) dims = { width, height };
    }
  } catch {}
  cache.set(path, dims);
  return dims;
}
