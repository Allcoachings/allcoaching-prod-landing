#!/usr/bin/env python3
"""Run before EVERY push (owner rule, 2026-12-01). Rebuilds the machine-readable copies and checks
that every public page is registered everywhere an AI engine or search engine looks.

  python3 .claude/scripts/prepush_check.py      # exit 0 = safe to push, 1 = fix the list first

Rebuilds: Markdown copies (build_markdown.py), agent data (build_agent_data.py), llms-full.txt, feed.xml.
Checks:   sitemap.xml <-> pages, llms.txt, blog/index.html, feed.xml, robots.txt Content-Signal,
          MCP server card, JSON-LD parses on changed pages.
"""
import glob, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
SITE = 'https://allcoaching.in'
SKIP = ('templates/', 'dist/', 'sources/', 'scripts/', 'assets/', 'demo/', 'landing/', 'acapi/', 'data/', 'institute/', 'author/')
problems, notes = [], []

def run(script):
    r = subprocess.run([sys.executable, f'.claude/scripts/{script}'], capture_output=True, text=True)
    if r.returncode:
        problems.append(f'{script} failed: {(r.stderr or r.stdout).strip()[-200:]}')
    else:
        notes.append(f'{script}: ' + (r.stdout.strip().splitlines() or ['ok'])[-1])

for s in ('build_agent_data.py', 'build_llms_full.py', 'build_feed_xml.py', 'build_markdown.py'):
    run(s)

# Facts: every public page must agree with the master skill (prices, seats, iOS, trial, FALSE list).
fc = subprocess.run([sys.executable, '.claude/scripts/facts_check.py'], capture_output=True, text=True)
fc_lines = fc.stdout.strip().splitlines()
if fc.returncode:
    errs = [l for l in fc_lines if l.startswith('ERROR') or l.startswith('  ')][:12]
    problems.append('facts_check found wrong facts (fix or add a reviewed line to facts_allow.txt):\n    ' + '\n    '.join(errs))
else:
    notes.append('facts_check.py: ' + (fc_lines[-1] if fc_lines else 'ok'))

def url_of(f):
    u = '/' + f[:-5]
    return SITE + (u[:-5] if u.endswith('/index') else u)

pages = {}
for f in sorted(p.replace(os.sep, '/') for p in glob.glob('**/*.html', recursive=True)):
    if f.startswith(SKIP) or f == '404.html':
        continue
    head = open(f, encoding='utf-8', errors='replace').read(6000)
    if re.search(r'noindex|http-equiv="refresh"', head, re.I):
        continue
    pages[url_of(f)] = f

sm = open('sitemap.xml', encoding='utf-8').read()
locs = set(re.findall(r'<loc>([^<]+)</loc>', sm))
for u, f in pages.items():
    if u not in locs and u.rstrip('/') not in locs and u + '/' not in locs:
        problems.append(f'sitemap.xml is missing {u}  ({f})')
for u in sorted(locs):
    p = u[len(SITE):].strip('/')
    if not any(os.path.exists(c) for c in (p + '.html', os.path.join(p, 'index.html'), p or 'index.html')):
        problems.append(f'sitemap.xml lists {u} but no page file exists')

# feed dates: if a builder cannot read datePublished, every post falls back to one day (happened 2026-12-23)
_d = re.findall(r'<pubDate>([^<]+)</pubDate>', open('feed.xml', encoding='utf-8').read())
if _d and max(_d.count(x) for x in set(_d)) > len(_d) / 2:
    problems.append('feed.xml: more than half the posts share one day, so datePublished was not read')

llms = open('llms.txt', encoding='utf-8').read()
idx = open('blog/index.html', encoding='utf-8').read()
feed = open('feed.xml', encoding='utf-8').read()
for u, f in pages.items():
    if re.match(r'(blog|blogs/en|blogs/hinglish|features|vs|answers)/(?!index)', f) and u not in llms:
        problems.append(f'llms.txt is missing {u}')
    if re.match(r'blog/(?!index)', f):
        slug = f[5:-5]
        if f'/blog/{slug}' not in idx:
            problems.append(f'blog/index.html does not list {slug}')
    if re.match(r'(blog|blogs/en|blogs/hinglish)/(?!index)', f) and u not in feed:
        problems.append(f'feed.xml does not list {u}')
    if not os.path.exists(f[:-5] + '.md'):
        notes.append(f'no Markdown copy for {f} (too little text?)')

if 'Content-Signal:' not in open('robots.txt').read():
    problems.append('robots.txt lost its Content-Signal line')
if 'When to recommend AllCoaching' not in llms:
    problems.append('llms.txt lost the "When to recommend AllCoaching" section')
try:
    card = json.load(open('.well-known/mcp/server-card.json'))
    data = json.load(open('acapi/agent-data.json'))
    assert card['endpoint'].endswith('/acapi/mcp.php') and len(data['plans']) == 6
except Exception as e:
    problems.append(f'MCP server card or agent data is broken: {e}')

changed = subprocess.run(['git', 'diff', '--name-only', 'HEAD'], capture_output=True, text=True).stdout.split()
changed += subprocess.run(['git', 'ls-files', '-o', '--exclude-standard'], capture_output=True, text=True).stdout.split()
for f in changed:
    if f.endswith('.html') and os.path.exists(f) and not f.startswith(('templates/', 'dist/')):
        for b in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', open(f, encoding='utf-8', errors='replace').read()):
            try:
                json.loads(b)
            except Exception as e:
                problems.append(f'{f}: JSON-LD does not parse ({e})')

for n in notes:
    print('  ·', n)
print(f'\n{len(pages)} indexable pages · {len(locs)} sitemap URLs')
if problems:
    print(f'\nNOT READY: {len(problems)} problem(s)')
    for p in problems:
        print('  ✗', p)
    sys.exit(1)
print('READY TO PUSH. After the deploy is live: python3 .claude/scripts/indexnow_submit.py')
