#!/usr/bin/env python3
"""CBS static blog builder.

Usage (run from the site root or anywhere):
    python blog/build_blog.py

What it does
------------
1. Reads every post in blog/posts/*.html (front matter + HTML body).
2. Renders each one to <slug>.html in the site root using blog/template.html.
3. Rebuilds the guide list, filter buttons and ItemList schema in insights.html.
4. Prints a small summary. Files starting with "_" are ignored (drafts / examples).

To publish a new article: copy blog/posts/_example-post.html to blog/posts/<slug>.html,
edit the front matter + body, run this script. See blog/README.md (Chinese guide).
"""
import os, re, sys, json, html, datetime

BLOG_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BLOG_DIR)
POSTS_DIR = os.path.join(BLOG_DIR, 'posts')
TEMPLATE = os.path.join(BLOG_DIR, 'template.html')
MANIFEST = os.path.join(ROOT, 'assets', 'img', 'images.json')
INSIGHTS = os.path.join(ROOT, 'insights.html')
SITE = 'https://chinabridgesourcing.com/'

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
MONTHS_SHORT = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def parse_front_matter(text):
    """Minimal YAML subset: `key: value` lines and `key:` + `  - item` lists."""
    text = text.lstrip('\ufeff \t\r\n')
    while text.startswith('<!--'):
        c = text.find('-->')
        if c < 0:
            break
        text = text[c + 3:].lstrip()
    if not text.startswith('---'):
        raise ValueError('post must start with a front matter block delimited by ---')
    end = text.find('\n---', 3)
    if end < 0:
        raise ValueError('front matter block is not closed with ---')
    head = text[3:end].strip('\n').split('\n')
    body = text[end + 4:].lstrip('\n')
    meta, key = {}, None
    for line in head:
        if not line.strip() or line.strip().startswith('#'):
            continue
        m = re.match(r'^\s+-\s?(.*)$', line)
        if m and key is not None:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(m.group(1).strip())
            continue
        m = re.match(r'^([A-Za-z_][A-Za-z0-9_]*):\s?(.*)$', line)
        if not m:
            raise ValueError('cannot parse front matter line: ' + line)
        key, val = m.group(1), m.group(2).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
            val = val[1:-1]
        meta[key] = val if val != '' else []
    return meta, body


def fmt_date(iso, short=False):
    y, m, d = [int(x) for x in iso.split('-')]
    return f'{d} {MONTHS_SHORT[m - 1]} {y}' if short else f'{d} {MONTHS[m - 1]} {y}'


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def load_posts():
    slots = json.load(open(MANIFEST, encoding='utf-8'))['slots']
    posts = []
    errors = []
    for fn in sorted(os.listdir(POSTS_DIR)):
        if not fn.endswith('.html') or fn.startswith('_'):
            continue
        path = os.path.join(POSTS_DIR, fn)
        try:
            meta, body = parse_front_matter(open(path, encoding='utf-8').read())
        except Exception as e:
            errors.append(f'{fn}: {e}')
            continue
        if str(meta.get('draft', '')).lower() == 'true':
            continue
        slug = meta.get('slug') or fn[:-5]
        meta['slug'] = re.sub(r'[^a-z0-9\-]', '-', slug.lower()).strip('-')
        if not meta.get('title'):
            errors.append(f'{fn}: missing title'); continue
        img_key = meta.get('image', '')
        img_rel = img_key if img_key.startswith('assets/') else f'assets/img/{img_key}.jpg'
        if not img_key or not os.path.exists(os.path.join(ROOT, img_rel.split('/')[-1] if False else img_rel)):
            errors.append(f'{fn}: hero image not found ({img_key!r}). Add it under assets/img/ first.'); continue
        slot = slots.get(os.path.basename(img_rel)[:-4], {})
        meta['_image_rel'] = img_rel
        meta['_image_alt'] = meta.get('image_alt') or slot.get('alt') or meta['title']
        meta['_image_chip'] = meta.get('image_chip') or ('Guide · ' + meta.get('category', 'Sourcing'))
        meta['_image_w'] = str(meta.get('image_width') or slot.get('width') or 900)
        meta['_image_h'] = str(meta.get('image_height') or slot.get('height') or 675)
        meta['_body'] = body
        posts.append(meta)
    # newest first; same-day posts can be pinned with `order: 1` (lower = earlier)
    def _order(p):
        try:
            return int(p.get('order', 50))
        except Exception:
            return 50
    posts.sort(key=lambda p: (-int(p.get('date', '1970-01-01').replace('-', '')), _order(p), p.get('slug', '')))
    return posts, slots, errors


def image_object(page, key, slot, oid_suffix=None):
    oid = f'{page}#{oid_suffix or ("img-" + key)}'
    return {
        '@type': 'ImageObject', '@id': oid, 'contentUrl': SITE + slot['file'], 'url': SITE + slot['file'],
        'width': slot['width'], 'height': slot['height'], 'caption': slot['caption'],
        'creditText': slot['credit'], 'creator': {'@type': 'Organization', 'name': 'Pexels'},
        'license': slot['licenseUrl'], 'acquireLicensePage': slot['source'],
    }


def render_post(p, template, slots):
    slug = p['slug'] + '.html'
    title = p['title']
    seo_title = p.get('seo_title') or f'{title} | China Bridge Sourcing'
    desc = p.get('description') or p.get('lead') or ''
    lead = p.get('lead') or desc
    author = p.get('author') or 'CBS Editorial Team'
    og_image = p.get('og_image') or 'og-cover.jpg'
    if not os.path.exists(os.path.join(ROOT, 'assets', 'img', og_image)):
        raise ValueError(f"{p['slug']}: og_image assets/img/{og_image} not found")
    og_alt = p.get('og_image_alt') or title
    date = p.get('date') or datetime.date.today().isoformat()
    updated = p.get('updated') or date
    read_time = p.get('read_time') or '5'
    cover = (f'<figure class="article-cover">\n'
             f'          <img src="{p["_image_rel"]}" width="{p["_image_w"]}" height="{p["_image_h"]}" alt="{p["_image_alt"]}" loading="eager" decoding="async" fetchpriority="high">\n'
             f'          <figcaption><span class="media-chip">{p["_image_chip"]}</span></figcaption>\n'
             f'        </figure>')
    # TOC: explicit list wins, otherwise derive from h2 ids in the body
    toc = p.get('toc') or []
    if isinstance(toc, str):
        toc = [toc]
    if not toc:
        for hid, htxt in re.findall(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', p['_body'], flags=re.S):
            toc.append(f'{strip_tags(htxt)}|#{hid}')
    toc_html = '\n'.join(f'          <li><a href="{item.split("|")[-1]}">{item.split("|")[0]}</a></li>' for item in toc)

    # JSON-LD
    page_url = SITE + p['slug']
    body_imgs = []
    for k in re.findall(r'assets/img/([a-z0-9\-]+)\.jpg', p['_body']):
        if k not in body_imgs and k in slots:
            body_imgs.append(k)
    hero_key = os.path.basename(p['_image_rel'])[:-4]
    img_keys = [hero_key] + [k for k in body_imgs if k != hero_key]
    graph = []
    bp = {
        '@type': 'BlogPosting', '@id': f'{page_url}#article', 'headline': title, 'description': desc,
        'datePublished': date, 'dateModified': updated, 'inLanguage': 'en',
        'author': {'@type': 'Organization', 'name': 'China Bridge Sourcing Editorial Team', 'url': SITE},
        'publisher': {'@type': 'Organization', 'name': 'China Bridge Sourcing', 'logo': {'@type': 'ImageObject', 'url': SITE + 'assets/img/favicon-512.png'}},
        'mainEntityOfPage': page_url, 'about': {'@id': SITE + '#organization'},
        'articleSection': p.get('category', 'Sourcing'),
        'image': [{'@id': f'{page_url}#img-{k}'} for k in img_keys if k in slots] + [{'@id': f'{page_url}#ogimage'}],
        'thumbnailUrl': f'{SITE}assets/img/{og_image}', 'primaryImageOfPage': {'@id': f'{page_url}#img-{hero_key}'},
    }
    cits = p.get('citation') or []
    if isinstance(cits, str):
        cits = [cits]
    if cits:
        bp['citation'] = cits
    graph.append(bp)
    graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE},
        {'@type': 'ListItem', 'position': 2, 'name': 'Insights', 'item': SITE + 'insights'},
        {'@type': 'ListItem', 'position': 3, 'name': p.get('breadcrumb') or p.get('category') or title, 'item': page_url},
    ]})
    faqs = p.get('faq') or []
    if isinstance(faqs, str):
        faqs = [faqs]
    if faqs:
        qs = []
        for f in faqs:
            q, a = (f.split('|', 1) + [''])[:2]
            qs.append({'@type': 'Question', 'name': q.strip(), 'acceptedAnswer': {'@type': 'Answer', 'text': a.strip()}})
        graph.append({'@type': 'FAQPage', 'mainEntity': qs})
    for k in img_keys:
        if k in slots:
            graph.append(image_object(page_url, k, slots[k]))
    graph.append({'@type': 'ImageObject', '@id': f'{page_url}#ogimage', 'contentUrl': f'{SITE}assets/img/{og_image}', 'url': f'{SITE}assets/img/{og_image}',
                  'width': 1200, 'height': 630, 'caption': og_alt, 'representativeOfPage': True})
    jsonld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2)

    out = template
    repl = {
        '{{SEO_TITLE}}': seo_title, '{{DESCRIPTION}}': desc, '{{SLUG}}': p['slug'], '{{OG_TITLE}}': p.get('og_title') or title,
        '{{OG_DESCRIPTION}}': p.get('og_description') or desc, '{{OG_IMAGE}}': og_image, '{{OG_IMAGE_ALT}}': og_alt,
        '{{JSONLD}}': jsonld, '{{BREADCRUMB}}': p.get('breadcrumb') or p.get('category') or title, '{{CATEGORY}}': p.get('category', 'Sourcing'),
        '{{H1}}': title, '{{LEAD}}': lead, '{{AUTHOR}}': author, '{{UPDATED_DISPLAY}}': fmt_date(updated), '{{READ_TIME}}': str(read_time),
        '{{COVER}}': cover, '{{TOC}}': toc_html, '{{TOC_CTA_URL}}': re.sub(r'\.html(?=#|$)', '', p.get('toc_cta_url') or 'pricing.html'),
        '{{TOC_CTA_TEXT}}': p.get('toc_cta_text') or 'See CBS pricing', '{{BODY}}': p['_body'],
    }
    for k, v in repl.items():
        out = out.replace(k, v)
    left = re.findall(r'\{\{[A-Z0-9_]+\}\}', out)
    if left:
        raise ValueError(f"{p['slug']}: unresolved tokens {sorted(set(left))}")
    return out


def card_html(p):
    hero = os.path.basename(p['_image_rel'])[:-4]
    slot = p.get('_slot', {})
    w = slot.get('width', p['_image_w']); h = slot.get('height', p['_image_h'])
    return f'''      <a class="insight-card insight-card--media" href="{p['slug']}" data-category="{p.get('category_key') or 'general'}" data-reveal>
        <figure class="insight-card__media"><img src="{p['_image_rel']}" width="{w}" height="{h}" alt="{p['_image_alt']}" loading="lazy" decoding="async"></figure>
        <div class="insight-card__body">
          <div class="insight-card__meta"><span class="tag">{p.get('category', 'Guide')}</span><span>{p.get('read_time', '5')} min read</span></div>
          <h3 class="h5">{p['title']}</h3>
          <p>{p.get('excerpt') or p.get('description') or ''}</p>
          <div class="insight-card__foot"><span class="small muted">Updated {fmt_date(p.get('updated') or p.get('date'), short=True)}</span><span class="insight-card__arrow"><svg aria-hidden="true"><use href="#i-arrow"></use></svg></span></div>
        </div>
      </a>'''


def rebuild_insights(posts, slots):
    s = open(INSIGHTS, encoding='utf-8').read()
    if '<!-- FILTER-BAR:START' not in s or '<!-- POSTS:START' not in s:
        raise ValueError('insights.html is missing the FILTER-BAR / POSTS markers')
    cats, seen = [], set()
    for p in posts:
        key = p.get('category_key') or 'general'
        if key not in seen:
            seen.add(key); cats.append((key, p.get('category', 'Guide')))
    bar = ['    <!-- FILTER-BAR:START (generated by blog/build_blog.py — edit posts in blog/posts/) -->',
           '    <div class="filter-bar" data-filter-bar data-filter-scope="guide-grid" role="group" aria-label="Filter guides by topic">',
           '      <button class="filter-btn" type="button" data-filter="all" aria-pressed="true">All guides</button>']
    for i, (key, label) in enumerate(cats):
        bar.append(f'      <button class="filter-btn" type="button" data-filter="{key}" aria-pressed="false">{label}</button>')
    bar += ['    </div>', '    <!-- FILTER-BAR:END -->']
    grid = ['    <!-- POSTS:START (generated by blog/build_blog.py — edit posts in blog/posts/) -->',
            '    <div class="insight-grid" id="guide-grid" data-reveal-stagger>']
    cards = [card_html(p) for p in posts]
    grid.append('\n'.join(cards))
    grid += ['    </div>', '    <!-- POSTS:END -->']
    s = re.sub(r'    <!-- FILTER-BAR:START.*?<!-- FILTER-BAR:END -->', lambda m: '\n'.join(bar), s, flags=re.S)
    s = re.sub(r'    <!-- POSTS:START.*?<!-- POSTS:END -->', lambda m: '\n'.join(grid), s, flags=re.S)

    # JSON-LD: ItemList + image objects
    m = re.search(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', s, flags=re.S)
    data = json.loads(m.group(2)); graph = data['@graph']
    graph[:] = [n for n in graph if not (n.get('@type') == 'ImageObject' and re.match(r'insights(?:\.html)?#img-', str(n.get('@id', '')).split('/')[-1]))]
    page = next(n for n in graph if n.get('@type') == 'CollectionPage')
    page['mainEntity'] = {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': f"{SITE}{p['slug']}", 'name': p['title']} for i, p in enumerate(posts)]}
    page['dateModified'] = max((p.get('updated') or p.get('date') or '') for p in posts) if posts else datetime.date.today().isoformat()
    refs = []
    for k in dict.fromkeys([os.path.basename(p['_image_rel'])[:-4] for p in posts]):
        if k in slots:
            graph.append(image_object(SITE + 'insights', k, slots[k])); refs.append({'@id': f'{SITE}insights#img-{k}'})
    og = next((n for n in graph if n.get('@id') == SITE + 'insights#ogimage'), None)
    if refs:
        page['image'] = refs + ([{'@id': SITE + 'insights#ogimage'}] if og else [])
        page['primaryImageOfPage'] = refs[0]
    body = json.dumps(data, ensure_ascii=False, indent=2)
    s = s[:m.start()] + m.group(1).rstrip() + '\n' + body + '\n' + m.group(3).lstrip() + s[m.end():]
    open(INSIGHTS, 'w', encoding='utf-8').write(s)


def main():
    template = open(TEMPLATE, encoding='utf-8').read()
    posts, slots, errors = load_posts()
    if errors:
        print('Post errors:')
        for e in errors:
            print('  -', e)
        sys.exit(1)
    if not posts:
        print('No posts found in blog/posts/.'); sys.exit(1)
    for p in posts:
        p['_slot'] = slots.get(os.path.basename(p['_image_rel'])[:-4], {})
        out = render_post(p, template, slots)
        with open(os.path.join(ROOT, p['slug'] + '.html'), 'w', encoding='utf-8') as f:
            f.write(out)
        print('built', p['slug'] + '.html', f"({p.get('date')}, {p.get('category')})")
    rebuild_insights(posts, slots)
    print(f'updated insights.html with {len(posts)} guide(s)')


if __name__ == '__main__':
    main()
