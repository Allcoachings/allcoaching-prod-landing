"""Register comparison pages built by build_vs_page.py: vs/index.html (cards + ItemList), sitemap.xml, llms.txt. Safe to run twice.
Usage: python .claude/scripts/register_vs.py learnyst edmingle ..."""
import html as H, json, re, sys
S="https://allcoaching.in"; rd=lambda p: open(p,encoding="utf-8",newline="").read()
def wr(p,t): open(p,"w",encoding="utf-8",newline="").write(t)
ix,sm,ll=rd("vs/index.html"),rd("sitemap.xml"),rd("llms.txt")
for s in sys.argv[1:]:
    d=json.load(open(f".claude/skills/academy-guide-blog/vs/{s}.json",encoding="utf-8")); u=f"{S}/vs/{s}"; n=d["name"]
    ix=re.sub(rf'<a class="vsx" href="/vs/{s}">.*?</a>\r?\n',"",ix,flags=re.S); k=ix.index('</div>\n<h2 class="vsx-h2">') if '</div>\n<h2 class="vsx-h2">' in ix else ix.index('</div>\r\n<h2 class="vsx-h2">')
    ix=ix[:k]+f'<a class="vsx" href="/vs/{s}"><span class="vsx-k">AllCoaching vs</span><b>{n}</b><p>{H.escape(d["index_line"],quote=False)}</p><span class="vsx-go">See the comparison →</span></a>\n'+ix[k:]
    sm=re.sub(rf"  <url>\s*<loc>{re.escape(u)}</loc>.*?</url>\r?\n","",sm,flags=re.S); i=sm.rindex("  <url>",0,sm.index(f"<loc>{S}/vs/graphy</loc>")); e="\r\n" if "\r\n" in sm else "\n"
    sm=sm[:i]+f'''  <url>
    <loc>{u}</loc>
    <lastmod>{d["iso"]}T09:00:00+05:30</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
    <image:image>
      <image:loc>{S}/assets/blog/vs-{s}/vs.webp</image:loc>
      <image:title>{H.escape(d["title"],quote=False)}</image:title>
    </image:image>
  </url>
'''.replace("\n",e)+sm[i:]
    q=" ".join(re.sub("<[^>]+>","",x[0]) for x in d["who"]); line=f"- [{d['title']}]({u}): {d['description']} Situations answered on the page: {q}\n"
    ll=re.sub(rf"- \[[^\n]*\]\({re.escape(u)}\)[^\n]*\n","",ll); m=re.search(rf"- \[[^\n]*\]\({S}/vs/graphy\)",ll); ll=ll[:m.start()]+line+ll[m.start():]
m=re.search(r'<script type="application/ld\+json">(\{[^\n]*"@id": "https://allcoaching.in/vs/#list".*?\})</script>',ix,re.S); o=json.loads(m.group(1))
C=re.findall(r'<a class="vsx" href="(/vs/[a-z]+)"><span class="vsx-k">[^<]*</span><b>([^<]*)</b>',ix); o["numberOfItems"]=len(C); o["itemListElement"]=[{"@type":"ListItem","position":i+1,"name":f"AllCoaching vs {b}","url":S+a} for i,(a,b) in enumerate(C)]
ix=ix[:m.start(1)]+json.dumps(o,ensure_ascii=False)+ix[m.end(1):]
wr("vs/index.html",ix); wr("sitemap.xml",sm); wr("llms.txt",ll); print("vs pages listed:",len(C),[b for _,b in C])
