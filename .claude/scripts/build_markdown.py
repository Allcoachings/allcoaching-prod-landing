#!/usr/bin/env python3
"""Write a Markdown copy of every public page next to its HTML (pricing.html -> pricing.md).

Why: AI agents that send "Accept: text/markdown" get the .md from .htaccess (far fewer tokens than
HTML). The copy is the page's <main> (or <article>/<body>) without header, footer, scripts or forms.
Each HTML page also gets <link rel="alternate" type="text/markdown"> to its copy.
Run after any page change:  python3 .claude/scripts/build_markdown.py
"""
import glob, os, re, sys
from bs4 import BeautifulSoup, Comment, NavigableString, Tag

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
SITE = 'https://allcoaching.in'
SKIP_DIRS = ('templates/', 'dist/', 'sources/', 'scripts/', 'assets/', 'demo/', 'landing/themes/', 'acapi/', 'data/', 'institute/')
SKIP_FILES = {'404.html'}
DROP = ['script', 'style', 'noscript', 'svg', 'nav', 'header', 'footer', 'form', 'iframe', 'video', 'button', 'template', 'picture', 'canvas', 'dialog']
BLOCK = {'p', 'div', 'section', 'article', 'main', 'ul', 'ol', 'li', 'table', 'blockquote', 'details', 'figure', 'dl', 'aside',
         'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'pre', 'hr', 'summary', 'dt', 'dd', 'figcaption', 'tr'}


def url_of(path):
    u = '/' + path[:-5]
    if u.endswith('/index'):
        u = u[:-5]
    return SITE + u


def clean(t):
    return re.sub(r' ([,.;:?)])', r'\1', re.sub(r'\s+', ' ', t))


PHRASE = {'a', 'strong', 'b', 'em', 'i', 'code', 'sup', 'sub', 'u', 's', 'mark', 'abbr', 'dfn'}


def inline(node):
    if isinstance(node, Comment):
        return ''
    if isinstance(node, NavigableString):
        return clean(str(node))
    if not isinstance(node, Tag):
        return ''
    n = node.name
    if n == 'br':
        return ' '
    if n == 'img':
        return ''
    inner = ''.join(inline(c) for c in node.children)
    if n == 'a':
        href = (node.get('href') or '').strip()
        text = inner.strip()
        if not text or not href or href.startswith(('#', 'javascript:')):
            return inner
        if href.startswith('/'):
            href = SITE + href
        return f'[{text}]({href})'
    if n in ('strong', 'b') and inner.strip() and len(inner) < 200:
        return f'**{clean(inner).strip()}**' + (' ' if inner.endswith(' ') else '')
    if n == 'code' and inner.strip():
        return f'`{inner.strip()}`'
    if n not in PHRASE:
        return ' ' + inner + ' '      # span / div / small pills sit side by side: keep them apart
    return inner


def has_block(node):
    return any(isinstance(c, Tag) and (c.name in BLOCK or has_block(c)) for c in node.children)


def table(node, out):
    rows = []
    for tr in node.find_all('tr'):
        cells = [clean(inline(c)).strip().replace('|', '/') for c in tr.find_all(['th', 'td'])]
        if any(cells):
            rows.append(cells)
    if not rows:
        return
    w = max(len(r) for r in rows)
    rows = [r + [''] * (w - len(r)) for r in rows]
    out.append('| ' + ' | '.join(rows[0]) + ' |')
    out.append('|' + ' --- |' * w)
    out += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
    out.append('')


def walk(node, out):
    for c in node.children:
        if isinstance(c, Comment):
            continue
        if isinstance(c, NavigableString):
            t = clean(str(c)).strip()
            if t:
                out += [t, '']
            continue
        if not isinstance(c, Tag):
            continue
        n = c.name
        if n in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            t = clean(c.get_text(' ')).strip()
            if t:
                out += ['#' * int(n[1]) + ' ' + t, '']
        elif n in ('ul', 'ol'):
            i = 0
            for li in c.find_all('li', recursive=False):
                t = clean(inline(li)).strip()
                if t:
                    i += 1
                    out.append((f'{i}. ' if n == 'ol' else '- ') + t)
            out.append('')
        elif n == 'table':
            table(c, out)
        elif n == 'summary':
            t = clean(c.get_text(' ')).strip()
            if t:
                out += ['**' + t + '**', '']
        elif n == 'blockquote':
            t = clean(inline(c)).strip()
            if t:
                out += ['> ' + t, '']
        elif n == 'hr':
            pass
        elif has_block(c):
            walk(c, out)
        else:
            t = clean(inline(c)).strip()
            if t:
                out += [t, '']


def convert(path):
    soup = BeautifulSoup(open(path, encoding='utf-8', errors='replace').read(), 'html.parser')
    refresh = soup.find('meta', attrs={'http-equiv': re.compile('refresh', re.I)})
    if refresh:
        return None
    title = clean(soup.title.get_text()).strip() if soup.title else ''
    d = soup.find('meta', attrs={'name': 'description'})
    desc = (d.get('content') or '').strip() if d else ''
    root = soup.find('main') or soup.find('article') or soup.body
    if root is None:
        return None
    for t in root.find_all(DROP):
        t.decompose()
    for t in root.find_all(attrs={'aria-hidden': 'true'}):
        t.decompose()
    for t in root.find_all(attrs={'hidden': True}):
        t.decompose()
    out = []
    walk(root, out)
    body, prev = [], None
    for line in out:                      # collapse blank runs and exact repeats (marquees)
        if line == '' and prev == '':
            continue
        if line and line == prev:
            continue
        body.append(line)
        prev = line
    text = '\n'.join(body).strip()
    if len(text.split()) < 40:
        return None
    head = [f'# {title}' if title and not text.startswith('# ') else '', f'> {desc}' if desc else '',
            f'Source: {url_of(path)} · AllCoaching (https://allcoaching.in) · All pages: https://allcoaching.in/llms.txt', '']
    return '\n\n'.join(h for h in head[:3] if h) + '\n\n' + text + '\n'


MD_LINK = re.compile(r'\n?[ \t]*<link rel="alternate" type="text/markdown"[^>]*>')


def link_markdown(html_path, md_path):
    """Point agents that read the HTML at the clean Markdown copy (idempotent)."""
    h = open(html_path, encoding='utf-8').read()
    tag = f'<link rel="alternate" type="text/markdown" href="/{md_path}" title="Markdown version for AI agents" />'
    if tag in h:
        return
    h2 = MD_LINK.sub('', h)
    i = h2.lower().find('</head>')
    if i < 0:
        return
    h2 = h2[:i] + '  ' + tag + '\n' + h2[i:]
    open(html_path, 'w', encoding='utf-8').write(h2)


def main():
    n = 0
    for f in sorted(p.replace(os.sep, '/') for p in glob.glob('**/*.html', recursive=True)):
        if f.startswith(SKIP_DIRS) or f in SKIP_FILES:
            continue
        md = convert(f)
        target = f[:-5] + '.md'
        if md is None:
            if os.path.exists(target) and target not in ('landing/README.md',):
                os.remove(target)
            continue
        if target == 'landing/README.md':
            continue
        open(target, 'w', encoding='utf-8').write(md)
        link_markdown(f, target)
        n += 1
    print('markdown pages written:', n)


if __name__ == '__main__':
    main()
