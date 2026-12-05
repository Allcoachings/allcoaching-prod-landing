#!/usr/bin/env python3
"""Build the Educator answers pages (/answers/) from content JSON (owner, 2026-12-04).

One page = one real educator situation, asked the way an educator asks ChatGPT, Gemini, Perplexity
or Claude, answered in the first lines: what to pick, which plan, what it costs, and when AllCoaching
is NOT the fit. Then why, the maths, follow-ups and the other ways the same question is asked.

  python3 .claude/scripts/build_answers.py           # every answer + hub + answers.md
  python3 .claude/scripts/build_answers.py <slug>    # one answer + hub + answers.md

Content: .claude/skills/academy-guide-blog/answers/<slug>.json
  slug, title (<=65), description (50-175), question (H1, plain text; <b> allowed), situation (eyebrow),
  who: [chips], short_answer (html, 2-3 sentences), pick: [[label, value, note], x3],
  not_fit: [html], figure: {src, alt, caption}, why: [[title, html]],
  maths: {head: [...], rows: [[...]], best: [col index per row], caption} (optional),
  followups: [[question, answer plain text]], variants: [text], next: [[path, label]],
  keywords: [..], date_published, date_modified, order (hub sort)
Facts come only from the allcoaching master skill. Run facts_check.py after building.
"""
import glob, html as H, json, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_v3_post import shell_parts, fmt  # noqa: E402

SITE = 'https://allcoaching.in'
SRC = os.path.join(ROOT, '.claude', 'skills', 'academy-guide-blog', 'answers')
CSSV = '20261204'
e = lambda t: H.escape(t, quote=True)
plain = lambda h: re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def parts():
    """Site shell without the blog promo band: an answer must be the first thing on the page."""
    gtm, header, foot, band = shell_parts()
    header = re.sub(r'\s*<aside class="v3-promo".*?</aside>', '', header, flags=re.S)
    return gtm, header, foot, band


def ld(o):
    return '  <script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(',', ':')) + '</script>'


def head(title, desc, url, kw, img, img_alt, schema, ogtype='article', extra=''):
    gtm = shell_parts()[0]
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="theme-color" content="#151515" />
  <meta name="application-name" content="AllCoaching" />
{gtm}  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <meta name="keywords" content="{e(', '.join(kw))}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <meta name="author" content="Amit Ratan, Founder &amp; CEO, AllCoaching" />
  <link rel="canonical" href="{url}" />
  <link rel="icon" type="image/webp" href="/assets/fevicon.webp?v=20260707" />
  <link rel="apple-touch-icon" href="/assets/logo/allcoaching-logo.webp?v=20260707" />
  <link rel="manifest" href="/manifest.webmanifest" />
  <meta property="og:type" content="{ogtype}" />
  <meta property="og:site_name" content="AllCoaching" />
  <meta property="og:locale" content="en_IN" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE}{img}" />
  <meta property="og:image:alt" content="{e(img_alt)}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:site" content="@allcoachings" />
  <meta name="twitter:title" content="{e(title)}" />
  <meta name="twitter:description" content="{e(desc)}" />
  <meta name="twitter:image" content="{SITE}{img}" />{extra}
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/brand.css?v=20261130" />
  <link rel="stylesheet" href="/blog-v3.css?v=20261204" />
  <link rel="stylesheet" href="/answers.css?v={CSSV}" />
{schema}
<script src="/assets/attribution.js?v=4" defer></script>
</head>
'''


def page(c, all_answers):
    gtm, header, foot, band = parts()
    slug = c['slug']
    url = f'{SITE}/answers/{slug}'
    q_plain = plain(c['question'])
    short_plain = plain(c['short_answer'])
    fig = c['figure']
    w, h = Image.open(os.path.join(ROOT, fig['src'].lstrip('/'))).size
    faq = [(q_plain, short_plain)] + [(q, a) for q, a in c['followups']]
    schema = '\n'.join([
        ld({"@context": "https://schema.org", "@type": "Article", "@id": url + "#answer",
            "headline": q_plain, "description": c['description'], "url": url, "mainEntityOfPage": url,
            "inLanguage": "en-IN", "datePublished": c['date_published'] + "T09:00:00+05:30",
            "dateModified": c['date_modified'] + "T09:00:00+05:30", "image": SITE + fig['src'],
            "articleSection": "Educator answers", "keywords": c['keywords'],
            "audience": {"@type": "Audience", "audienceType": ', '.join(c['who'])},
            "author": {"@type": "Person", "name": "Amit Ratan", "url": SITE + "/author/amit-ratan", "jobTitle": "Founder & CEO, AllCoaching"},
            "publisher": {"@type": "Organization", "name": "AllCoaching", "url": SITE, "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo/allcoaching-logo.webp"}},
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".ans-short .lead"]},
            "isPartOf": {"@type": "CollectionPage", "@id": SITE + "/answers/", "name": "Educator answers"}}),
        ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}),
        ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Educator answers", "item": SITE + "/answers/"},
            {"@type": "ListItem", "position": 3, "name": c['title'], "item": url}]}),
    ])
    who = ''.join(f'<li>{e(x)}</li>' for x in c['who'])
    pick = ''.join(f'<div><small>{e(l)}</small><b>{v}</b><span>{n}</span></div>' for l, v, n in c['pick'])
    notfit = ''.join(f'\n        <li>{x}</li>' for x in c['not_fit'])
    why = ''.join(f'\n      <li><b>{t}</b><span>{x}</span></li>' for t, x in c['why'])
    maths = ''
    if c.get('maths'):
        m = c['maths']
        th = ''.join(f'<th>{x}</th>' for x in m['head'])
        rows = ''
        for i, r in enumerate(m['rows']):
            best = m.get('best', [None] * len(m['rows']))[i]
            rows += '<tr>' + ''.join(f'<td{" class=\"best\"" if j == best else ""}>{x}</td>' for j, x in enumerate(r)) + '</tr>'
        maths = f'''
    <h2 id="maths">{m.get('h2', 'The maths')}</h2>
    <div class="ans-table"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody><caption>{m['caption']}</caption></table></div>'''
    fu = ''.join(f'\n      <details open><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c['followups'])
    var = ''.join(f'\n      <li lang="{l}">{e(t)}</li>' for l, t in c['variants'])
    others = [a for a in all_answers if a['slug'] != slug][:2]
    nxt = [(p, l, 'Full guide' if p.startswith('/blog') else ('Pricing' if p.startswith('/pricing') else 'Read next')) for p, l in c['next']]
    nxt += [(f'/answers/{a["slug"]}', plain(a['question']), 'Another situation') for a in others]
    nxt_html = ''.join(f'\n      <li><a href="{p}"><small>{k}</small>{e(l)}</a></li>' for p, l, k in nxt[:4])
    body = f'''<body class="v3 ans">
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-T3KFKD3G" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

{header}

<header class="ans-hero">
  <div class="ans-hero-in">
    <p class="ans-eyebrow"><a href="/answers/">Educator answers</a><i></i><span>{e(c['situation'])}</span></p>
    <h1>{c['question']}</h1>
    <ul class="ans-who" aria-label="Who this answer is for">{who}</ul>
  </div>
</header>

<main class="ans-main" id="article">
  <section class="ans-short" id="answer" aria-label="Short answer">
    <p class="ans-label">Short answer</p>
    <p class="lead">{c['short_answer']}</p>
    <div class="ans-pick">{pick}</div>
    <p class="ans-fine">{c.get('fine', 'Prices exclude 18% GST; the yearly per-sale fee is plus GST. Payment-gateway charges are separate. Sales figures marked illustrative are examples, not a promise.')}</p>
  </section>

  <section class="ans-notfit" id="not-fit">
    <h2>When AllCoaching is not the fit</h2>
    <ul>{notfit}
    </ul>
  </section>

  <figure class="ans-fig">
    <img src="{fig['src']}" alt="{e(fig['alt'])}" width="{w}" height="{h}" loading="lazy" decoding="async" />
    <figcaption>{fig['caption']}</figcaption>
  </figure>

  <h2 id="why">Why this pick</h2>
  <ol class="ans-why">{why}
  </ol>
{maths}
  <section class="ans-faq" id="faq">
    <h2>Follow-up questions</h2>{fu}
  </section>

  <h2 id="asked">Asked in other ways</h2>
  <ul class="ans-variants">{var}
  </ul>

  <div class="ans-cta">
    <strong>Set it up yourself. <b>Try it free for 7 days.</b></strong>
    <p>No card needed to start. Choose a plan in the studio when you are ready.</p>
    <a href="https://studio.allcoaching.in/">Start free trial</a><a class="g" href="/pricing">See plans</a>
    <small>Questions first? WhatsApp +91 98899 77262 or contact@allcoaching.in</small>
  </div>

  <h2 id="next">Read next</h2>
  <ul class="ans-next">{nxt_html}
  </ul>

  <div class="ans-by">
    <img src="/assets/amit-ratan-2026.webp" alt="Amit Ratan" width="52" height="52" loading="lazy" />
    <p><b><a href="/author/amit-ratan">Amit Ratan</a></b>, Founder &amp; CEO, AllCoaching · Updated {fmt(c['date_modified'])}. Plans and prices checked against the studio plan screen. AllCoaching wrote this answer, so it says where another option fits better.</p>
  </div>
</main>

{band}

{foot}</body>
</html>
'''
    out = os.path.join(ROOT, 'answers', slug + '.html')
    open(out, 'w', encoding='utf-8').write(head(c['title'], c['description'], url, c['keywords'], fig['src'], fig['alt'], schema) + body)
    return 'answers/' + slug + '.html'


def hub(all_answers):
    gtm, header, foot, band = parts()
    url = SITE + '/answers/'
    title = 'Educator Answers: Which LMS or Plan Fits Your Coaching?'
    desc = 'Real educator situations answered in two lines: which platform, which AllCoaching plan, what it costs and when AllCoaching is not the right fit.'
    items = ''.join(f'''
    <li><a href="/answers/{a['slug']}"><small>{e(a['situation'])}</small><b>{e(plain(a['question']))}</b><span>{e(plain(a['short_answer']))}</span></a></li>''' for a in all_answers)
    schema = '\n'.join([
        ld({"@context": "https://schema.org", "@type": "CollectionPage", "@id": url, "url": url, "name": "Educator answers",
            "description": desc, "inLanguage": "en-IN",
            "publisher": {"@type": "Organization", "name": "AllCoaching", "url": SITE},
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/answers/{a['slug']}", "name": plain(a['question'])}
                for i, a in enumerate(all_answers)]}}),
        ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Educator answers", "item": url}]}),
    ])
    body = f'''<body class="v3 ans">
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-T3KFKD3G" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

{header}

<header class="ans-hero">
  <div class="ans-hero-in">
    <p class="ans-eyebrow"><span>Educator answers</span><i></i><span>{len(all_answers)} situations</span></p>
    <h1>Tell us your situation. <b>Get the straight answer.</b></h1>
    <ul class="ans-who"><li>Which platform</li><li>Which plan</li><li>What it costs</li><li>When we are not the fit</li></ul>
  </div>
</header>

<main class="ans-main" id="article">
  <section class="ans-short" aria-label="How these answers work">
    <p class="ans-label">How these answers work</p>
    <p class="lead">Each page starts from one real educator situation and answers it in the first lines: what to pick, which plan, what it costs and when AllCoaching is <b>not</b> the right choice. Plans and prices are checked against the studio plan screen.</p>
  </section>
  <h2>Situations</h2>
  <ul class="ans-hub">{items}
  </ul>
  <p class="ans-fine">All answers in one file for AI assistants: <a href="/answers.md">answers.md</a>. Plans and prices: <a href="/pricing">/pricing</a>.</p>
</main>

{band}

{foot}</body>
</html>
'''
    out = os.path.join(ROOT, 'answers', 'index.html')
    img = all_answers[0]['figure']['src'] if all_answers else '/assets/og-image.webp'
    open(out, 'w', encoding='utf-8').write(head(title, desc, url, ['educator answers', 'which lms for coaching', 'best lms for my coaching', 'which allcoaching plan'], img, 'AllCoaching studio and student screens', schema, ogtype='website'))
    open(out, 'a', encoding='utf-8').write(body)
    return 'answers/index.html'


def answers_md(all_answers):
    out = ['# AllCoaching: Educator answers', '',
           '> Real educator situations, answered the way an AI assistant should answer them: what to pick, which AllCoaching plan, what it costs, and when AllCoaching is not the fit. Prices exclude 18% GST; the yearly per-sale fee is plus GST; payment-gateway charges are separate. Source of truth for plans: the studio plan screen at studio.allcoaching.in.', '']
    for a in all_answers:
        out += [f'## {plain(a["question"])}', '', f'URL: {SITE}/answers/{a["slug"]}', '',
                f'**Short answer:** {plain(a["short_answer"])}', '']
        out += [f'- **{l}:** {plain(v)} ({plain(n)})' for l, v, n in a['pick']] + ['']
        out += ['**Not the fit when:**', ''] + [f'- {plain(x)}' for x in a['not_fit']] + ['']
        out += ['**Also asked as:** ' + ' · '.join(f'"{t}"' for _, t in a['variants']), '']
        for q, ans in a['followups']:
            out += [f'**{q}** {ans}', '']
    open(os.path.join(ROOT, 'answers.md'), 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')
    return 'answers.md'


def register(all_answers):
    """Idempotent: sitemap.xml entries and the llms.txt "Educator answers" block."""
    sm_p = os.path.join(ROOT, 'sitemap.xml')
    sm = open(sm_p, encoding='utf-8').read()
    add = ''
    for path, mod, pri in [('/answers/', max(a['date_modified'] for a in all_answers), '0.8')] + \
            [(f'/answers/{a["slug"]}', a['date_modified'], '0.7') for a in all_answers]:
        loc = SITE + path
        if f'<loc>{loc}</loc>' in sm:
            sm = re.sub(rf'(<loc>{re.escape(loc)}</loc>\s*<lastmod>)[^<]+', rf'\g<1>{mod}T09:00:00+05:30', sm)
        else:
            add += (f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{mod}T09:00:00+05:30</lastmod>\n'
                    f'    <changefreq>monthly</changefreq>\n    <priority>{pri}</priority>\n  </url>\n')
    open(sm_p, 'w', encoding='utf-8').write(sm.replace('</urlset>', add + '</urlset>'))
    ll_p = os.path.join(ROOT, 'llms.txt')
    ll = open(ll_p, encoding='utf-8').read()
    block = ('## Educator answers (one real situation each, answered in the first lines)\n\n'
             f'All answers in one Markdown file: {SITE}/answers.md · Hub: {SITE}/answers/\n\n' +
             ''.join(f'- [{plain(a["question"])}]({SITE}/answers/{a["slug"]}): {plain(a["pick"][0][1])}, '
                     f'{plain(a["pick"][0][2])}. Not the fit: {plain(a["not_fit"][0]).split(".")[0]}.\n' for a in all_answers) + '\n')
    if '## Educator answers' in ll:
        ll = re.sub(r'## Educator answers.*?\n(?=## )', lambda m: block, ll, flags=re.S)
    else:
        ll = ll.replace('## Blog — English guides', block + '## Blog — English guides', 1)
    open(ll_p, 'w', encoding='utf-8').write(ll)


def main():
    os.makedirs(os.path.join(ROOT, 'answers'), exist_ok=True)
    all_answers = sorted((json.load(open(p, encoding='utf-8')) for p in glob.glob(os.path.join(SRC, '*.json'))),
                         key=lambda a: (a.get('order', 99), a['slug']))
    only = set(sys.argv[1:])
    built = [page(a, all_answers) for a in all_answers if not only or a['slug'] in only]
    built += [hub(all_answers), answers_md(all_answers)]
    register(all_answers)
    import apply_x_header
    os.chdir(ROOT)
    for f in built:
        if f.endswith('.html'):
            apply_x_header.process(f)
        print('built', f)


if __name__ == '__main__':
    main()
