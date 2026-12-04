"""Replace heavy Instagram/Twitter embeds with plain links and remove empty spacer markup."""
import re, glob
IG = re.compile(r'<blockquote class="instagram-media"[^>]*data-instgrm-permalink="(https://www\.instagram\.com/p/[^/"?]+/)[^"]*".*?</blockquote>\s*(<script[^>]*instagram\.com/embed\.js[^>]*></script>)?', re.S)
TW = re.compile(r'<blockquote class="twitter-tweet"[^>]*>.*?<a href="(https://twitter\.com/[^"?]+/status/\d+)[^"]*">[^<]*</a></blockquote>\s*(<script[^>]*platform\.twitter\.com/widgets\.js[^>]*></script>)?', re.S)
n = 0
for f in glob.glob('src/content/posts/*.md'):
    s = open(f).read(); o = s
    s = IG.sub(lambda m: f'<p><a href="{m.group(1)}" rel="noopener">See this post on Instagram</a></p>', s)
    s = TW.sub(lambda m: f'<p><a href="{m.group(1)}" rel="noopener">See this post on X (Twitter)</a></p>', s)
    s = re.sub(r'\n?<p class="mb-5">\s*</p>\n?', '\n', s)
    s = s.replace('target="\\_blank"', 'target="_blank" rel="noopener"')
    if s != o: open(f, 'w').write(s); n += 1
print('changed', n)
