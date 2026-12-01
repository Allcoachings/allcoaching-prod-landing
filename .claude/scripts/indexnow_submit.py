#!/usr/bin/env python3
"""Tell IndexNow (Bing, and through it Copilot / ChatGPT search, plus Yandex, Naver, Seznam) which
URLs changed. Key file: /6bd4d4cb18e72145b1acb8c749fcc075.txt at the site root.

  python3 .claude/scripts/indexnow_submit.py            # every URL in sitemap.xml
  python3 .claude/scripts/indexnow_submit.py /pricing /blog/x   # only these paths

Run it after a deploy is live (IndexNow fetches the pages)."""
import json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOST, KEY = 'allcoaching.in', '6bd4d4cb18e72145b1acb8c749fcc075'
if len(sys.argv) > 1:
    urls = [f'https://{HOST}' + (p if p.startswith('/') else '/' + p) for p in sys.argv[1:]]
else:
    urls = re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read())
urls = [u for u in urls if u.startswith(f'https://{HOST}/')]
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f'IndexNow: HTTP {r.status} for {len(urls)} URLs')
except urllib.error.HTTPError as e:
    print(f'IndexNow: HTTP {e.code} {e.reason} for {len(urls)} URLs'); sys.exit(1)
