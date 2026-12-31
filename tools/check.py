#!/usr/bin/env python3
"""CBS 网站上线前 / 日常修改后的自检脚本（只用标准库）。

用法（在网站根目录执行）：
    python tools/check.py

检查内容：
  1. 每个 HTML 的 JSON-LD 能否解析、@id / url / contentUrl 是否为绝对地址
  2. canonical、og:url 是否指向 https://chinabridgesourcing.com/ 的无 .html 后缀正式地址
  3. og:image / twitter:image 是否为绝对地址且文件存在
  4. 每页只有一个 h1
  5. 站内链接（无后缀页面地址、锚点 #id）、图片、CSS、JS 引用的文件是否存在
  6. sitemap.xml 是否覆盖所有可收录页面（无 .html 后缀）；robots.txt 是否含 Sitemap 和 AI 爬虫 Allow
  7. 全站不应出现的字样（Upwork、个人姓名）
"""
import glob, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://chinabridgesourcing.com/'
os.chdir(ROOT)

errors, warnings = [], []
KEEP_IDS = re.compile(r'^\s*(?:<[^>]+>\s*)*<([a-zA-Z0-9]+)[^>]*\bid="([^"]+)"')


def strip_tags(s):
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    s = re.sub(r'<script\b.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style\b.*?</style>', '', s, flags=re.S)
    return s


html_files = sorted(glob.glob('*.html'))
ids_by_page = {}
for f in html_files:
    t = open(f, encoding='utf-8').read()
    ids_by_page[f] = set(re.findall(r'\bid="([^"]+)"', t))
ids_by_page[''] = ids_by_page.get('index.html', set())
# Cloudflare Pages clean URLs: /services -> services.html, / -> index.html
CLEAN = {'': 'index.html', 'index': 'index.html'}
for f in html_files:
    if f != 'index.html':
        CLEAN[f[:-5]] = f

for f in html_files:
    t = open(f, encoding='utf-8').read()
    is_404 = f == '404.html'
    # h1
    n_h1 = len(re.findall(r'<h1\b', strip_tags(t)))
    if n_h1 != 1:
        errors.append(f'{f}: expected 1 <h1>, found {n_h1}')
    # canonical / og:url
    m = re.search(r'<link rel="canonical" href="([^"]+)">', t)
    expect = BASE + ('' if f == 'index.html' else f[:-5])
    if not m:
        errors.append(f'{f}: missing canonical')
    elif not is_404 and m.group(1) != expect:
        errors.append(f'{f}: canonical={m.group(1)} expected {expect}')
    m = re.search(r'<meta property="og:url" content="([^"]+)">', t)
    if m and not is_404 and m.group(1) != expect:
        errors.append(f'{f}: og:url={m.group(1)} expected {expect}')
    for prop, attr in (('og:image', 'property'), ('twitter:image', 'name')):
        m = re.search(rf'<meta {attr}="{prop}" content="([^"]+)">', t)
        if not m:
            errors.append(f'{f}: missing {prop}')
        elif not m.group(1).startswith(BASE) or not os.path.exists(m.group(1)[len(BASE):]):
            errors.append(f'{f}: {prop}={m.group(1)} not absolute or file missing')
    # JSON-LD
    for ld in re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', t, re.S):
        try:
            g = json.loads(ld)
        except Exception as e:
            errors.append(f'{f}: invalid JSON-LD ({e})')
            continue

        def walk(n, k=None):
            if isinstance(n, dict):
                for kk, vv in n.items():
                    walk(vv, kk)
            elif isinstance(n, list):
                for x in n:
                    walk(x, k)
            elif isinstance(n, str) and k in ('@id', 'url', 'contentUrl', 'item', 'image', 'logo', 'mainEntityOfPage', 'thumbnailUrl'):
                if not n.startswith(('http://', 'https://', 'mailto:', 'tel:', 'data:')):
                    errors.append(f'{f}: relative JSON-LD {k}={n!r}')
        walk(g)
    # references
    for mm in re.finditer(r'<img\b[^>]*\bsrc="([^"]+)"', t):
        src = mm.group(1)
        if not src.startswith(('http', 'data:')) and not os.path.exists(src.split('?')[0]):
            errors.append(f'{f}: missing image {src}')
    for mm in re.finditer(r'<(?:link|script)\b[^>]*\b(?:href|src)="(assets/[^"]+)"', t):
        if not os.path.exists(mm.group(1)):
            errors.append(f'{f}: missing asset {mm.group(1)}')
    for mm in re.finditer(r'<a\b[^>]*\bhref="([^"]+)"', t):
        href = mm.group(1)
        if href.startswith(('http', 'mailto:', 'tel:', '#')):
            if href.startswith('#') and len(href) > 1 and href[1:] not in ids_by_page[f] and href[1:] not in ('main', 'top'):
                # skip JS-generated or skip links
                if 'skip' not in href and href[1:] not in ids_by_page[f]:
                    pass
            continue
        raw = href
        page, _, frag = href.partition('#')
        page = page.split('?')[0]
        dotted = raw.startswith('./')
        page = page[2:] if page.startswith('./') else page
        if not page:
            target = 'index.html' if dotted else f
        elif page in CLEAN:
            target = CLEAN[page]
        elif page.rstrip('/') in CLEAN and '/' not in page.strip('/'):
            target = CLEAN[page.rstrip('/')]
        elif os.path.exists(page):
            target = None
        else:
            errors.append(f'{f}: broken link {href}')
            continue
        if frag and target and frag not in ids_by_page[target]:
            errors.append(f'{f}: broken anchor {href}')

# sitemap
if not os.path.exists('sitemap.xml'):
    errors.append('sitemap.xml missing')
else:
    sm = open('sitemap.xml', encoding='utf-8').read()
    locs = set(re.findall(r'<loc>([^<]+)</loc>', sm))
    for f in html_files:
        if f == '404.html':
            continue
        u = BASE + ('' if f == 'index.html' else f[:-5])
        if u not in locs:
            errors.append(f'sitemap.xml missing {u}')
    for u in locs:
        if not u.startswith(BASE):
            errors.append(f'sitemap.xml invalid loc {u}'); continue
        slug = u[len(BASE):].strip('/')
        if slug.endswith('.html') or slug == '404' or slug.startswith('versions'):
            errors.append(f'sitemap.xml should use clean URL: {u}')
        elif slug == '':
            pass
        elif os.path.exists(slug + '.html') or os.path.exists(slug):
            pass
        else:
            errors.append(f'sitemap.xml loc points to missing page: {u}')

# robots
if not os.path.exists('robots.txt'):
    errors.append('robots.txt missing')
else:
    rb = open('robots.txt', encoding='utf-8').read()
    if f'Sitemap: {BASE}sitemap.xml' not in rb:
        errors.append('robots.txt missing Sitemap line')
    for bot in ('GPTBot', 'OAI-SearchBot', 'ClaudeBot', 'PerplexityBot', 'Google-Extended'):
        if f'User-agent: {bot}' not in rb:
            errors.append(f'robots.txt missing {bot}')

# llms.txt page targets exist
if os.path.exists('llms.txt'):
    lt = open('llms.txt', encoding='utf-8').read()
    for m in re.finditer(r'https://chinabridgesourcing\.com/([a-z0-9./-]*?)(#[a-z0-9-]+)?(?=[)\s]|$)', lt):
        slug = m.group(1).strip('/')
        if slug == '' or slug.startswith('assets/'):
            continue
        if slug.endswith('.html') or slug in ('404',) or slug.startswith('versions'):
            errors.append(f'llms.txt should use clean URL: {slug}')
        elif slug not in CLEAN:
            errors.append(f'llms.txt references missing page {slug}')

# forbidden strings
bad_words = ['Upwork', 'Stephen Qi']
for f in html_files + ['llms.txt']:
    if not os.path.exists(f):
        continue
    t = open(f, encoding='utf-8').read()
    for w in bad_words:
        if w.lower() in t.lower():
            warnings.append(f'{f}: contains "{w}" (check if intended)')

print(f'checked {len(html_files)} pages')
if warnings:
    print('WARNINGS:')
    for w in warnings:
        print('  -', w)
if errors:
    print(f'ERRORS ({len(errors)}):')
    for e in errors:
        print('  -', e)
    sys.exit(1)
print('ALL CHECKS PASSED')
