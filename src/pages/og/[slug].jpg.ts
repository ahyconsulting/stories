// Share image for every post (LinkedIn, X, WhatsApp, Slack): 1200x630 JPEG with the post title,
// its category and the Stories by Ahy brand. Posts with a picture show it whole above a brand bar.
// Rendered at build time with satori (layout to SVG) and sharp (SVG to JPEG).
import type { APIRoute, GetStaticPaths } from 'astro';
import fs from 'node:fs';
import path from 'node:path';
import satori from 'satori';
import sharp from 'sharp';
import { allPosts, postCategories, categoryName, imageUrl, type Post } from '../../lib/posts';

const W = 1200, H = 630;
const BRAND = '#0f4c81', INK = '#0b0c0c';
const font = (w: number) => fs.readFileSync(`node_modules/@fontsource/public-sans/files/public-sans-latin-${w}-normal.woff`);
const fonts = [
  { name: 'Public Sans', data: font(400), weight: 400 as const, style: 'normal' as const },
  { name: 'Public Sans', data: font(700), weight: 700 as const, style: 'normal' as const },
];
const mark = 'data:image/svg+xml;base64,' + fs.readFileSync('public/assets/images/ahy-mark.svg').toString('base64');

export const getStaticPaths: GetStaticPaths = async () =>
  (await allPosts()).map((post) => ({ params: { slug: post.id }, props: { post } }));

// The post's own picture as a JPEG data URI (satori can't read WebP), fitted whole inside w x h.
async function picture(post: Post, w: number, hgt: number): Promise<string | undefined> {
  const src = imageUrl(post.data.image);
  if (!src || /^https?:/.test(src)) return undefined;
  const file = path.join('public', decodeURIComponent(src));
  if (!fs.existsSync(file)) return undefined;
  const buf = await sharp(file).resize(w, hgt, { fit: 'contain', background: INK }).jpeg({ quality: 85 }).toBuffer();
  return 'data:image/jpeg;base64,' + buf.toString('base64');
}

const h = (type: string, style: object, children?: unknown, extra: object = {}) => ({ type, props: { style, children, ...extra } });

const brand = (size: number) =>
  h('div', { display: 'flex', alignItems: 'center', gap: size * 0.45 }, [
    h('img', {}, undefined, { src: mark, width: size, height: Math.round(size * 0.857) }),
    h('div', { display: 'flex', flexDirection: 'column' }, [
      h('div', { fontSize: size * 0.6, fontWeight: 700, color: '#fff', lineHeight: 1 }, 'Stories'),
      h('div', { fontSize: size * 0.28, color: '#fff', opacity: 0.85, letterSpacing: 3, marginTop: size * 0.1 }, 'BY AHY'),
    ]),
  ]);
const chip = (cat?: string) =>
  cat ? [h('div', { display: 'flex', background: '#fff', color: BRAND, fontWeight: 700, padding: '6px 16px' }, categoryName(cat))] : [];
const site = h('div', { display: 'flex', opacity: 0.85 }, 'stories.ahyconsulting.com');

export const GET: APIRoute = async ({ props }) => {
  const post = props.post as Post;
  const title = post.data.title.trim();
  const cat = postCategories(post)[0];
  const BAR = 110, EDGE = 10;
  const pic = await picture(post, W, H - BAR - EDGE);

  // With a picture: the picture whole, and a brand bar under it. Without: a title card.
  const body = pic
    ? h('div', { display: 'flex', flexDirection: 'column', width: W, height: H - EDGE }, [
        h('img', {}, undefined, { src: pic, width: W, height: H - BAR - EDGE }),
        h('div', { display: 'flex', alignItems: 'center', justifyContent: 'space-between', height: BAR, padding: '0 48px', fontSize: 24, color: '#fff' }, [
          brand(60),
          h('div', { display: 'flex', alignItems: 'center', gap: 20 }, [...chip(cat), site]),
        ]),
      ])
    : h('div', { display: 'flex', flexDirection: 'column', justifyContent: 'space-between', width: W, height: H - EDGE, padding: '56px 64px 52px' }, [
        brand(64),
        h('div', { display: 'flex', fontSize: title.length < 55 ? 68 : title.length < 90 ? 58 : 50, fontWeight: 700, color: '#fff', lineHeight: 1.15, letterSpacing: -0.5, maxWidth: 1040 }, title),
        h('div', { display: 'flex', alignItems: 'center', gap: 20, fontSize: 24, color: '#fff' }, [...chip(cat), site]),
      ]);

  const svg = await satori(
    h('div', { display: 'flex', flexDirection: 'column', width: W, height: H, background: INK, fontFamily: 'Public Sans' }, [
      body,
      h('div', { display: 'flex', width: W, height: EDGE, background: BRAND }),
    ]) as never,
    { width: W, height: H, fonts },
  );
  const jpg = await sharp(Buffer.from(svg)).jpeg({ quality: 86, mozjpeg: true }).toBuffer();
  return new Response(new Uint8Array(jpg), { headers: { 'Content-Type': 'image/jpeg' } });
};
