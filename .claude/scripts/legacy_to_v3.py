#!/usr/bin/env python3
"""Move a legacy (Tailwind "mast-dark") blog post onto the v3 guide layout (owner, 2026-12-04).

Reads the live legacy HTML, writes a v3 content JSON to .claude/skills/academy-guide-blog/content/<slug>.json,
stores the cover locally (assets/blog/<slug>/cover.webp) and rebuilds the page with build_v3_post.py.
Content is carried over as written; legacy components are mapped to v3 components:
  def -> v3-q · pull -> v3-quote · step-card run -> v3-steps · stat-row -> v3-stats · myth-card -> v3-pair
  cost/gain/cmd/phase cards -> v3-box · cmp grid -> v3-table · verdict -> {{cta}}
Dropped: kicker eyebrows, epigraph, in-body grow-cta, founder box, ornaments, icons (v3 adds its own CTA,
author box, related posts and sign-up band). Glossary kept only in JSON-LD is rendered visibly so DOM == schema.

  python3 .claude/scripts/legacy_to_v3.py blog/<slug>.html [...]   # --dry: JSON only
"""
import html as H, io, json, os, re, subprocess, sys, urllib.request
from bs4 import BeautifulSoup, NavigableString, Tag
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTENT = os.path.join(ROOT, '.claude', 'skills', 'academy-guide-blog', 'content')
KEEP = {'v3-vid', 'v3-video', 'v3-q', 'l', 'v3-quote', 'v3-steps', 'v3-stats', 'v3-pair', 'yes', 'no', 'v3-box', 'v3-table', 'v3-fig', 'v3-note', 'v3-boxes'}
SKIP_LD = {'Article', 'BlogPosting', 'FAQPage', 'HowTo', 'BreadcrumbList', 'SoftwareApplication', 'DefinedTermSet'}


def clean(t):
    return re.sub(r'\s+', ' ', t or '').strip()


def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:48] or 'term'


def inner(tag):
    return ''.join(str(c) for c in tag.contents).strip()


def lds(soup):
    out = []
    for sc in soup.find_all('script', type='application/ld+json'):
        try:
            o = json.loads(sc.string or '')
        except Exception:
            continue
        for x in (o if isinstance(o, list) else o.get('@graph', [o])):
            if isinstance(x, dict):
                out.append(x)
    return out


def has_cls(t, *names):
    return isinstance(t, Tag) and any(n in (t.get('class') or []) for n in names)


def transform(root, soup):
    """Map legacy components inside root to v3 components (in place)."""
    for t in root.select('.kicker, .orn, svg, script, style, button, .founder, .about-founder, .grow-cta, .x-refs, .toc, .epi'):
        t.decompose()
    for v in root.select('.vid-frame'):
        if v.parent is None:
            continue
        fr = v if v.get('data-yt') else v.select_one('[data-yt]')
        if not fr:
            continue
        vid = fr['data-yt']
        t = fr.select_one('.vid-t')
        title = clean(t.get_text()) if t else 'AllCoaching on YouTube'
        top = v.find_parent(class_='vid-embed') or v
        top.replace_with(BeautifulSoup(
            f'<figure class="v3-fig v3-video"><div class="v3-vid"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{H.escape(title)}" '
            f'loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>'
            f'<figcaption>{H.escape(title)} · AllCoaching on YouTube</figcaption></figure>', 'html.parser'))
    for bc in root.select('.blog-card, a[class*="blog-card"]'):
        if bc.parent is not None:
            bc.decompose()
    first_cta = True
    for v in root.select('.verdict'):
        if v.parent is None or any(a is None for a in [v.parent]):
            continue
        v.replace_with(NavigableString('\n{{cta}}\n' if first_cta else ''))
        first_cta = False
    for d in root.select('.def'):
        if d.parent is None or any(a is None for a in [d.parent]):
            continue
        d['class'] = ['v3-q']
        for l in d.select('.def-l'):
            l['class'] = ['l']
    for p in root.select('.pull, .pull-red'):
        if p.parent is None or any(a is None for a in [p.parent]):
            continue
        txt = inner(p.find('p')) if p.find('p') else inner(p)
        new = BeautifulSoup(f'<blockquote class="v3-quote"><p>{txt}</p></blockquote>', 'html.parser')
        p.replace_with(new)
    # runs of step cards -> one ordered list
    for card in root.select('.step-card'):
        if not card.parent:
            continue
        prev = card.find_previous_sibling()
        if has_cls(prev, 'v3-steps-tmp'):
            ol = prev
        else:
            ol = soup.new_tag('ol')
            ol['class'] = ['v3-steps-tmp']
            card.insert_before(ol)
        h = card.find(['h3', 'h4'])
        name = inner(h) if h else ''
        if h:
            h.decompose()
        sl = card.select_one('.step-l')
        lab = clean(sl.get_text()) if sl else ''
        if lab and not re.match(r'^(step|stage|phase)\s*\d+$', lab, re.I):
            lab = re.sub(r'^(step|stage|phase|criterion|day|week|month)\s*0?(\d+)\s*[—–-]\s*', lambda m: m.group(1).title() + ' ' + m.group(2) + ': ', lab, flags=re.I)
            name = lab if not name else (name if lab.endswith(clean(BeautifulSoup(name, 'html.parser').get_text())) else f'{lab}. {name}' if ':' not in lab else f'{lab.split(":")[0]}: {name}')
        for x in card.select('.step-num, .step-l'):
            x.decompose()
        body = ' '.join(inner(p) for p in card.find_all('p')) or clean(card.get_text(' '))
        li = BeautifulSoup(f'<li><b>{name}</b><span>{body}</span></li>', 'html.parser')
        ol.append(li)
        card.decompose()
    for ol in root.select('.v3-steps-tmp'):
        ol['class'] = ['v3-steps']
    for row in root.select('.stat-row'):
        if row.parent is None or any(a is None for a in [row.parent]):
            continue
        cells = []
        for c in row.select('.stat-cell'):
            n = c.find(class_=re.compile('stat-num'))
            l = c.select_one('.stat-cell-l')
            cells.append(f'<div><b>{inner(n) if n else ""}</b><span>{inner(l) if l else clean(c.get_text(" "))}</span></div>')
        row.replace_with(BeautifulSoup(f'<div class="v3-stats">{"".join(cells)}</div>', 'html.parser'))
    for c in root.select('.stat-cell'):  # stray cells
        c['class'] = ['v3-box']
    for m in root.select('.myth-card'):
        if m.parent is None or any(a is None for a in [m.parent]):
            continue
        halves = m.select('.myth-half')
        parts = []
        for i, hv in enumerate(halves):
            l = hv.select_one('.myth-l')
            lab = inner(l) if l else ''
            if l:
                l.decompose()
            parts.append(f'<div class="{"no" if i == 0 else "yes"}"><h4>{lab}</h4>{inner(hv)}</div>')
        m.replace_with(BeautifulSoup(f'<div class="v3-pair">{"".join(parts)}</div>', 'html.parser'))
    for t in root.select('.cost-card, .gain-card, .cmd, .phase, .do, .dont, .mc, .myth-row'):
        t['class'] = ['v3-box']
        for l in t.select('.cc-l, .gc-l, .mc-l, .phase-number, .phase-meta, .phase-target'):
            l.name = 'p'
            l['class'] = ['l']
    # comparison grids -> tables: replace only the grid that holds the rows; wrappers (captions, titles) stay
    grids = []
    for r in root.find_all(class_=re.compile(r'^cmp-(r|h)\d')):
        if r.parent not in grids:
            grids.append(r.parent)
    for g in grids:
        rows = g.find_all(class_=re.compile(r'^cmp-(r|h)\d'), recursive=False)
        if not rows or g.parent is None:
            continue
        cell = lambda r: r.find_all(['span', 'div', 'p'], recursive=False)
        head = ''.join(f'<th>{inner(x)}</th>' for x in cell(rows[0])) if re.match(r'cmp-h', rows[0]['class'][0]) else ''
        body = ''.join('<tr>' + ''.join(f'<td>{inner(x)}</td>' for x in cell(r)) + '</tr>' for r in rows if not re.match(r'cmp-h', r['class'][0]))
        for r in rows:
            r.decompose()
        g.append(BeautifulSoup(f'<div class="v3-table"><table>{"<thead><tr>" + head + "</tr></thead>" if head else ""}<tbody>{body}</tbody></table></div>', 'html.parser'))
    for tb in root.find_all('table'):
        if not has_cls(tb.parent, 'v3-table'):
            w = soup.new_tag('div')
            w['class'] = ['v3-table']
            tb.wrap(w)
    for img in root.find_all('img'):
        if img.find_parent('figure'):
            fig = img.find_parent('figure')
        else:
            fig = soup.new_tag('figure')
            img.wrap(fig)
        fig['class'] = ['v3-fig']
        img['loading'] = 'lazy'
        img['decoding'] = 'async'
    for t in root.find_all(True):
        for a in list(t.attrs):
            if a == 'class':
                keep = [c for c in t['class'] if c in KEEP]
                if keep:
                    t['class'] = keep
                else:
                    del t['class']
            elif a.startswith('on') or a in ('style', 'data-aos', 'aria-hidden'):
                del t[a]
    # unwrap meaningless wrappers
    for t in root.find_all(['div', 'span']):
        if not t.attrs and t.name == 'div' and t.find(['p', 'ul', 'ol', 'h3', 'h4', 'table', 'figure', 'blockquote', 'div']):
            t.unwrap()
    for br in root.select('h3 br, h4 br'):
        br.replace_with(' ')


def blocks(node):
    """Flatten into a list of block tags, descending into containers that hold an h2."""
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            if c.strip() and c.strip() in ('{{cta}}',):
                out.append(c.strip())
            continue
        if not isinstance(c, Tag):
            continue
        if c.name in ('section', 'div', 'article', 'main') and c.find('h2') and c.name != 'h2' and not has_cls(c, 'v3-q', 'v3-box'):
            if c.get('id') and c.find('h2') and not c.find('h2').get('id'):
                c.find('h2')['data-sid'] = c['id']
            out += blocks(c)
        else:
            out.append(c)
    return out


def get_cover(src, slug, alt):
    d = os.path.join(ROOT, 'assets', 'blog', slug)
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, 'cover.webp')
    if os.path.exists(out):
        return
    if src.startswith('http'):
        data = urllib.request.urlopen(src, timeout=30).read()
        im = Image.open(io.BytesIO(data))
    else:
        im = Image.open(os.path.join(ROOT, re.sub(r'^(\.\./)+|^/', '', src.split('?')[0])))
    im = im.convert('RGB')
    w, h = im.size
    tw, th = (w, int(w * 9 / 16)) if h > w * 9 / 16 else (int(h * 16 / 9), h)
    left, top = (w - tw) // 2, (h - th) // 2
    im.crop((left, top, left + tw, top + th)).resize((1600, 900), Image.LANCZOS).save(out, 'WEBP', quality=86)


def convert(path, dry=False):
    raw = open(os.path.join(ROOT, path), encoding='utf-8').read()
    if 'v3-body' in raw:
        sys.exit(f'{path} is already v3: use --rebuild')
    soup = BeautifulSoup(raw, 'html.parser')
    d = os.path.dirname(path)
    slug = os.path.basename(path)[:-5]
    meta = lambda n, a='name': (soup.find('meta', attrs={a: n}) or {}).get('content', '')
    L = lds(soup)
    types = lambda x: x.get('@type') if isinstance(x.get('@type'), list) else [x.get('@type')]
    art = next((x for x in L if set(types(x)) & {'Article', 'BlogPosting', 'TechArticle'}), {})
    howto = next((x for x in L if x.get('@type') == 'HowTo'), None)
    dts = next((x for x in L if x.get('@type') == 'DefinedTermSet'), None)
    h1 = soup.find('h1')
    mast = h1.find_parent('header') or h1.parent
    dek_p = next((p for p in mast.find_all('p') if len(clean(p.get_text())) > 60), None)
    cat_span = mast.find('span', class_=re.compile('uppercase'))
    category = art.get('articleSection') or (clean(cat_span.get_text()) if cat_span else 'Guide')
    if isinstance(category, list):
        category = category[0]
    cover_fig = soup.find('figure', class_='cover-figure')
    cimg = cover_fig.find('img') if cover_fig else None
    cover_alt = (cimg.get('alt') if cimg else '') or clean(h1.get_text())
    # toc labels
    toc = {}
    for a in soup.select('nav.toc a[href^="#"]'):
        toc[a['href'][1:]] = clean(a.get_text()).rstrip('.')
    # related
    related = []
    for a in soup.select('.x-refs a[href], .blog-card[href], a.blog-card'):
        h = re.sub(r'^https?://allcoaching\.in', '', a.get('href', '')).split('#')[0].split('?')[0]
        if re.match(r'^/(blog|blogs)/', h) and h.rstrip('/') != f'/{d}/{slug}' and h not in related and os.path.exists(os.path.join(ROOT, h.strip('/') + '.html')):
            related.append(h)
    # takeaways
    hb = soup.select_one('.hband')
    takeaways = [inner(li) for li in hb.find_all('li')] if hb else []
    root = soup.select_one('main.article-body') or soup.find('main')
    for t in root.select('.hband'):
        t.decompose()
    transform(root, soup)
    bl = blocks(root)
    sections, pre, cur = [], [], None
    for b in bl:
        if isinstance(b, Tag) and b.name == 'h2':
            sid = b.get('id') or b.get('data-sid') or slugify(clean(b.get_text()))
            for br in b.find_all('br'):
                br.replace_with(' ')
            cur = {'id': sid, 'h2': clean(b.get_text()), 'toc': None, 'parts': []}
            sections.append(cur)
        elif cur is None:
            pre.append(str(b))
        else:
            cur['parts'].append(b)
    faq, glossary, refs, body = [], [], [], []
    for s in sections:
        key = (s['id'] + ' ' + s['h2']).lower()
        frag = BeautifulSoup(''.join(str(p) for p in s['parts']), 'html.parser')
        if s['id'] in ('continue-reading', 'related', 'more-guides', 'keep-reading') or frag.select_one('.blog-card, a[class*="blog-card"]') or 'continue reading' in key:
            continue
        if 'faq' in s['id'] or 'frequently asked' in key or 'aksar puche' in key:
            for det in frag.find_all('details'):
                q = clean(det.summary.get_text())
                det.summary.decompose()
                a = ' '.join(clean(p.get_text(' ')) for p in det.find_all(['p', 'li'])) or clean(det.get_text(' '))
                faq.append([q, H.escape(a, quote=False)])
        elif 'glossary' in key or 'key terms' in key or s['id'] in ('terms', 'shabdkosh'):
            for q in frag.select('.v3-q, dt'):
                h = q.find(['h3', 'h4', 'dfn']) if q.name != 'dt' else q
                if not h:
                    continue
                term = clean(h.get_text())
                dd = q.find_next_sibling('dd') if q.name == 'dt' else None
                defin = inner(dd) if dd else ' '.join(inner(p) for p in q.find_all('p') if 'l' not in (p.get('class') or []))
                dfn = q.find('dfn')
                tid = (dfn.get('id', '')[4:] if dfn and dfn.get('id', '').startswith('dfn-') else '') or slugify(term)
                glossary.append([tid, term, defin])
        elif s['id'] in ('references', 'sources') or re.search(r'\b(references|sources)\b', key):
            refs += [inner(li) for li in frag.find_all('li')] or [inner(p) for p in frag.find_all('p')]
        else:
            s['toc'] = toc.get(s['id']) or s['h2'][:60]
            s['html'] = '\n      '.join(str(p) for p in s['parts']).strip()
            if not clean(BeautifulSoup(s['html'], 'html.parser').get_text()) and '<img' not in s['html'] and '<iframe' not in s['html']:
                continue
            body.append({'id': s['id'], 'h2': s['h2'], 'toc': s['toc'], 'html': s['html']})
    if not glossary and dts:
        for t in dts.get('hasDefinedTerm', []):
            tid = (t.get('@id', '').split('#dfn-')[-1] if '#dfn-' in t.get('@id', '') else slugify(t.get('name', '')))
            glossary.append([tid, t.get('name', ''), H.escape(t.get('description', ''), quote=False)])
    seen = set()
    glossary = [g for g in glossary if not (g[0] in seen or seen.add(g[0]))]
    if pre:
        lead = BeautifulSoup(''.join(pre), 'html.parser')
        extra = [str(x) for x in lead.find_all(recursive=False) if clean(x.get_text()) or x.name in ('figure',)]
    else:
        extra = []
    intro = ([inner(dek_p)] if dek_p else []) + [re.sub(r'^<p>(.*)</p>$', r'\1', e, flags=re.S) for e in extra if e.startswith('<p>')]
    lead_blocks = [e for e in extra if not e.startswith('<p>')]
    if lead_blocks and body:
        body[0]['html'] = '\n      '.join(lead_blocks) + '\n      ' + body[0]['html']
    steps = None
    if howto and howto.get('step'):
        steps = {'name': howto.get('name', ''), 'description': howto.get('description', ''), 'total_time': howto.get('totalTime', 'P14D'),
                 'items': [[clean(x.get('name', '')), clean(x.get('text', ''))] for x in howto['step'] if isinstance(x, dict)]}
    hreflang = [str(l) for l in soup.find_all('link', rel='alternate', hreflang=True)]
    tp = lambda x: x.get('@type') if isinstance(x.get('@type'), str) else ','.join(x.get('@type') or [])
    extra_ld = [x for x in L if not set(types(x)) & (SKIP_LD | {'TechArticle', 'Organization', 'WebPage', 'Person', 'WebSite'})]
    c = {
        'slug': slug, 'dir': d, 'lang': (soup.html.get('lang') or 'en-IN'),
        'title': clean(soup.title.get_text()), 'description': meta('description'),
        'og_description': meta('og:description', 'property') or meta('description'),
        'keywords': [k.strip() for k in meta('keywords').split(',') if k.strip()][:14] or [clean(soup.title.get_text()).lower()],
        'h1': inner(h1), 'dek': H.escape(meta('description'), quote=False), 'category': category,
        'date_published': (art.get('datePublished') or '2026-07-01')[:10], 'date_modified': (art.get('dateModified') or art.get('datePublished') or '2026-10-24')[:10],
        'cover_alt': cover_alt,
        'audience': (art.get('audience') or {}).get('audienceType', 'Indian educators, tutors and coaching institute owners') if isinstance(art.get('audience'), dict) else 'Indian educators, tutors and coaching institute owners',
        'author_note': 'This guide is written from AllCoaching\'s side: plan prices are checked against the studio plan screen, and outside figures are linked to their source.',
        'intro': intro or [H.escape(meta('description'), quote=False)], 'takeaways': takeaways or [H.escape(meta('description'), quote=False)],
        'sections': body, 'faq': faq, 'glossary': glossary, 'references': refs,
        'citations': [x for x in (art.get('citation') or []) if isinstance(x, str)],
        'about': [{k: v for k, v in a.items() if k in ('name', 'sameAs')} for a in (art.get('about') or []) if isinstance(a, dict) and a.get('name')],
        'mentions': [{k: v for k, v in m.items() if k in ('name', 'url')} for m in (art.get('mentions') or []) if isinstance(m, dict) and m.get('name')],
        'related': related[:4], 'legacy': {'hreflang': hreflang, 'extra_ld': extra_ld, 'from': 'legacy-mast-dark'},
    }
    if steps and steps['items']:
        c['steps'] = steps
    if '{{cta}}' not in json.dumps(body) and len(body) > 2:
        body[min(2, len(body) - 1)]['html'] += '\n      {{cta}}'
    for s in body:
        if '<ol class="v3-steps">' in s['html']:
            s['html'] = s['html'].replace('<ol class="v3-steps">', f'<ol class="v3-steps" id="howto-steps" data-total-time="{(steps or {}).get("total_time") or "P14D"}">', 1)
            break
    json.dump(c, open(os.path.join(CONTENT, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if cimg is not None and not dry:
        get_cover(cimg['src'], slug, cover_alt)
    return c


def postbuild(path, c):
    """Carry hreflang + extra JSON-LD over; mark the first steps list as HowTo or drop the empty HowTo block."""
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    lg = c.get('legacy', {})
    if lg.get('hreflang'):
        s = s.replace('  <link rel="canonical"', '\n'.join('  ' + h for h in lg['hreflang']) + '\n  <link rel="canonical"', 1)
    if lg.get('extra_ld'):
        s = s.replace('</head>', ''.join('\n  <script type="application/ld+json">' + json.dumps(x, ensure_ascii=False, separators=(',', ':')) + '</script>' for x in lg['extra_ld']) + '\n</head>', 1)
    if 'id="howto-steps"' not in s:
        if '<ol class="v3-steps">' in s:
            s = s.replace('<ol class="v3-steps">', f'<ol class="v3-steps" id="howto-steps" data-total-time="{(c.get("steps") or {}).get("total_time", "P14D")}">', 1)
        else:
            s = re.sub(r'\s*<!-- Schema 4/6: HowTo[^>]*-->\s*<script type="application/ld\+json">\s*\{"@context":"https://schema.org","@type":"HowTo"\}\s*</script>', '', s)
    open(os.path.join(ROOT, path), 'w', encoding='utf-8').write(s)


def rebuild(p):
    """Rebuild an already converted post from its content JSON (never re-read the v3 page as legacy)."""
    slug = os.path.basename(p)[:-5]
    c = json.load(open(os.path.join(CONTENT, slug + '.json'), encoding='utf-8'))
    subprocess.run([sys.executable, os.path.join(ROOT, '.claude', 'scripts', 'build_v3_post.py'),
                    os.path.join(CONTENT, slug + '.json')], check=True, capture_output=True)
    postbuild(p, c)
    subprocess.run([sys.executable, os.path.join(ROOT, '.claude', 'scripts', 'v3_sync_schema.py'), os.path.join(ROOT, p)], check=True, capture_output=True)
    print('rebuilt', p)


def main():
    dry = '--dry' in sys.argv
    if '--rebuild' in sys.argv:
        for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
            rebuild(p)
        return
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        c = convert(p, dry)
        if dry:
            print(p, 'sections', len(c['sections']), 'faq', len(c['faq']), 'terms', len(c['glossary']), 'refs', len(c['references']))
            continue
        subprocess.run([sys.executable, os.path.join(ROOT, '.claude', 'scripts', 'build_v3_post.py'),
                        os.path.join(CONTENT, c['slug'] + '.json')], check=True, capture_output=True)
        postbuild(p, c)
        subprocess.run([sys.executable, os.path.join(ROOT, '.claude', 'scripts', 'v3_sync_schema.py'), os.path.join(ROOT, p)], check=True, capture_output=True)
        print('v3', p, 'sections', len(c['sections']), 'faq', len(c['faq']), 'terms', len(c['glossary']), 'refs', len(c['references']))


if __name__ == '__main__':
    main()
