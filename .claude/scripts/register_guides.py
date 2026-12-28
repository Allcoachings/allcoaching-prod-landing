"""Register new blog guides built by build_v3_post.py: sitemap.xml, llms.txt, blog/index.html. Safe to run twice.
Usage: python .claude/scripts/register_guides.py <guides.json>
guides.json: [{"slug": "...", "teaches": "line for the profession list", "asked": "everyday Hindi and Hinglish words"}]
Afterwards: build_agent_data.py, build_llms_full.py, build_feed_xml.py (prepush_check.py runs them)."""
import html as H, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
C=".claude/skills/academy-guide-blog/content/"; S="https://allcoaching.in"
rd=lambda p: open(p,encoding="utf-8",newline="").read()
def wr(p,t): open(p,"w",encoding="utf-8",newline="").write(t)
plain=lambda t: re.sub(r"\s+"," ",H.unescape(re.sub(r"<[^>]+>"," ",t))).strip()
sm,ll,ix=rd("sitemap.xml"),rd("llms.txt"),rd("blog/index.html"); nl="\r\n" if "\r\n" in ix else "\n"
anchor="blog/excel-trainer-sell-course-online"
for g in reversed(json.load(open(sys.argv[1],encoding="utf-8"))):
    s=g["slug"]; d=json.load(open(C+s+".json",encoding="utf-8")); u=f"{S}/blog/{s}"; t=H.escape(d["title"],quote=False); day=d["date_published"]
    mins=re.search(r"(\d+) min read",rd(f"blog/{s}.html")).group(1)
    sm=re.sub(rf"  <url>\s*<loc>{re.escape(u)}</loc>.*?</url>\r?\n","",sm,flags=re.S)
    i=sm.rindex("  <url>",0,sm.index(f"<loc>{S}/{anchor}</loc>"))
    sm=sm[:i]+f'''  <url>
    <loc>{u}</loc>
    <lastmod>{d['date_modified']}T09:00:00+05:30</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.95</priority>
    <xhtml:link rel="alternate" hreflang="en-IN" href="{u}" />
    <image:image>
      <image:loc>{S}/assets/blog/{s}/cover.webp</image:loc>
      <image:title>{t}</image:title>
    </image:image>
  </url>
'''.replace("\n","\r\n" if "\r\n" in sm else "\n")+sm[i:]
    sit=next(x for x in d["sections"] if x["id"]=="your-situation"); hs=[plain(x) for x in re.findall(r"<h3>(.*?)</h3>",sit["html"],re.S)]
    line=f"- [{d['title']}]({u}): {d['description']} Situations answered on the page: {' '.join(hs)} Also covers: {', '.join(d['keywords'][:6])}. Also asked as: {g['asked']}."
    ll=re.sub(rf"- \[[^\n]*\]\({re.escape(u)}\)[^\n]*\n","",ll); ll=re.sub(rf"- [^\n]*: {re.escape(u)}\r?\n","",ll)
    m=re.search(rf"- \[[^\n]*\]\({S}/{anchor}\)",ll); ll=ll[:m.start()]+line+"\n"+ll[m.start():]
    m=re.search(rf"- [^\n\[]*: {S}/{anchor}\r?\n",ll); ll=ll[:m.start()]+f"- {g['teaches']}: {u}\n"+ll[m.start():]
    # blog index: schema lists and card
    ix=re.sub(rf'      \{{"@type":"(?:BlogPosting|ListItem)"[^\n]*"{re.escape(u)}"[^\n]*\n',"",ix); ix=re.sub(rf'    <a href="/blog/{s}" class="blog-card".*?</a>\r?\n(?:\r?\n)?',"",ix,flags=re.S)
    j=json.dumps(d["title"],ensure_ascii=False)
    k=ix.index('      {"@type":"BlogPosting"'); ix=ix[:k]+f'      {{"@type":"BlogPosting","headline":{j},"url":"{u}","datePublished":"{day}"}},'+nl+ix[k:]
    k=ix.index('      {"@type":"ListItem","position":',ix.index("ItemListOrderDescending")); ix=ix[:k]+f'      {{"@type":"ListItem","position":0,"url":"{u}","name":{j}}},'+nl+ix[k:]
    k=ix.index('    <a href="/blog/',ix.index('class="blog-card"')-400); q=H.escape(d["title"],quote=True)
    ix=ix[:k]+f'''    <a href="/blog/{s}" class="blog-card" aria-label="Read: {q}">
      <div class="blog-card-img">
        <img src="/assets/blog/{s}/cover.webp?v={d['cover_v']}" alt="{H.escape(d['cover_alt'],quote=True)}" width="1600" height="900" decoding="async" loading="lazy" />
      </div>
      <div class="blog-card-body">
        <span class="blog-card-tag">{H.escape(d['category'])} &middot; 2026</span>
        <h3>{t}</h3>
        <p>{H.escape(d['description'],quote=False)}</p>
        <div class="blog-card-meta">
          <span>By Amit Ratan</span><span class="dot"></span><span>{mins} min read</span>
        </div>
        <div class="blog-card-cta">Read guide</div>
      </div>
    </a>

'''.replace("\n",nl)+ix[k:]
# renumber the ItemList
a=ix.index('"itemListElement":[',ix.index("ItemListOrderDescending")); b=ix.index("]",a); n=[0]
def num(m): n[0]+=1; return f'"@type":"ListItem","position":{n[0]},'
ix=ix[:a]+re.sub(r'"@type":"ListItem","position":\d+,',num,ix[a:b])+ix[b:]
old=re.search(r'"numberOfItems":(\d+)',ix); ix=ix.replace(old.group(0),f'"numberOfItems":{n[0]}',1)
wr("sitemap.xml",sm); wr("llms.txt",ll); wr("blog/index.html",ix); print("registered; index items",n[0],"was",old.group(1))
