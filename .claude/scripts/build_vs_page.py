"""Build vs/<slug>.html from .claude/skills/academy-guide-blog/vs/<slug>.json. The shell (head, header, footer, scripts)
comes from vs/graphy.html; every word about the competitor comes from the JSON. Yearly totals are computed here.
Usage: python .claude/scripts/build_vs_page.py <slug|all>
JSON keys: slug name date(checked, '28 December 2026') iso title description og_description keywords[] h1[light,bold] sub
 pub[[label,value]] pub_foot keys[html x6] calc{plans[[name, rupees_per_year, fee_as_fraction]], how} compare[[aspect, them, us, 'them'|'us'|'']]
 who[[question, html answer]] asks[[question, answer]] fit_them[html] fit_us[html] move{export, keep} faq[[q, plain text]] related[[path,text]] sources[[label,url]] index_line"""
import glob, html as H, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
SRC=".claude/skills/academy-guide-blog/vs/"; S="https://allcoaching.in"
AC=[["Starter yearly",6999,.10],["Growth yearly",12999,.075],["Pro yearly",24999,.05],["Starter monthly, 0%",47988,0],["Growth monthly, 0%",71988,0],["Pro monthly, 0%",95988,0]]
def inr(n):
    s=str(int(round(n))); h,t=s[:-3],s[-3:]; o=""
    while len(h)>2: o=","+h[-2:]+o; h=h[:-2]
    return "₹"+((h+o+",") if h else "")+t
best=lambda L,x: min(((p[1]+p[2]*x,p[0]) for p in L),key=lambda t:t[0])
ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+"</script>"
e=lambda t:H.escape(t,quote=True)
P='style="font-size:16.5px; line-height:1.7; color:#4A5063; max-width:40rem; margin:0 auto;"'
def head(k,a,b,p=""): return f'<div class="text-center mb-10 reveal">\n<p class="kicker">{k}</p>\n<h2 class="h-chap font-display mt-3 mb-3">{a} <span class="grad-text">{b}</span></h2>\n'+(f"<p {P}>{p}</p>\n" if p else "")+"</div>\n"
def build(slug):
    d=json.load(open(SRC+slug+".json",encoding="utf-8")); t=open("vs/graphy.html",encoding="utf-8").read(); n=d["name"]; u=f"{S}/vs/{slug}"
    img=f"{S}/assets/blog/vs-{slug}/vs.webp"; src=" · ".join(f'<a href="{x[1]}" target="_blank" rel="noopener nofollow">{x[0]}</a>' for x in d["sources"])
    # head
    t=re.sub(r"<title>.*?</title>",lambda m:f"<title>{H.escape(d['title'],quote=False)}</title>",t,1)
    def meta(k,v):
        nonlocal t
        t,c=re.subn(rf'(<meta (?:name|property)="{re.escape(k)}" content=")[^"]*',lambda m:m.group(1)+e(v),t); assert c,k
    for k,v in {"description":d["description"],"keywords":", ".join(d["keywords"]),"og:title":d["title"],"twitter:title":d["title"],"og:description":d["og_description"],"twitter:description":d["og_description"],"og:url":u,"og:image":img,"twitter:image":img,"og:image:alt":f"{n} compared with AllCoaching for educators in India","twitter:image:alt":f"{n} compared with AllCoaching","og:updated_time":d["iso"]+"T12:00:00+05:30","article:published_time":d["iso"],"article:modified_time":d["iso"]}.items(): meta(k,v)
    t=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m.group(1)+u,t,1); t=t.replace('<meta property="og:image:width" content="1600"','<meta property="og:image:width" content="1200"').replace('<meta property="og:image:height" content="900"','<meta property="og:image:height" content="675"')
    # schema: replace the six page blocks, keep Organization and Video
    a=t.index('<script type="application/ld+json">{"@context": "https://schema.org", "@type": ["Article"'); b=t.index('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Organization"')
    base=dict(datePublished=d["iso"],dateModified=d["iso"],inLanguage="en-IN"); C={"@context":"https://schema.org"}
    t=t[:a]+"\n".join(ld(x) for x in [
      {**C,"@type":["Article","TechArticle"],"@id":u+"#article","headline":d["title"],"description":d["description"],"image":{"@type":"ImageObject","url":img,"width":1200,"height":675},"author":{"@id":S+"/author/amit-ratan#person"},"publisher":{"@id":S+"/#organization"},**base,"mainEntityOfPage":{"@id":u+"#webpage"},"articleSection":"Platform Comparison","about":[{"@type":"SoftwareApplication","name":n,"url":d["sources"][0][1],"applicationCategory":"EducationalApplication"},{"@type":"SoftwareApplication","name":"AllCoaching","url":S,"applicationCategory":"EducationalApplication"}],"citation":[x[1] for x in d["sources"]],"isPartOf":{"@type":"WebSite","@id":S+"/#website"},"speakable":{"@type":"SpeakableSpecification","cssSelector":["h1","#tldr li","#who"]},"keywords":", ".join(d["keywords"])},
      {**C,"@type":"WebPage","@id":u+"#webpage","name":d["title"],"url":u,"isPartOf":{"@type":"WebSite","@id":S+"/#website"},"mainEntity":{"@id":u+"#article"},**base},
      {**C,"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":x,"item":y} for i,(x,y) in enumerate([("Home",S+"/"),("Compare",S+"/vs/"),(f"AllCoaching vs {n}",u)])]},
      {**C,"@type":"FAQPage","@id":u+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in d["faq"]]},
      {**C,"@type":"ItemList","@id":u+"#aspects","name":f"{n} vs AllCoaching: {len(d['compare'])} things to compare","numberOfItems":len(d["compare"]),"itemListElement":[{"@type":"ListItem","position":i+1,"name":re.sub("<[^>]+>","",x[0])} for i,x in enumerate(d["compare"])]}])+"\n"+t[b:]
    M=t[t.index("<main"):t.index("</main>")]
    vis=M[M.index('<div class="vis">'):M.index("</section>")]; us=M[M.index('<div class="pp us">'):M.index("<!-- TL;DR -->")]; vid=M[M.index("<!-- AUTO: founder-video -->"):M.index("<!-- /AUTO: founder-video -->")]+"<!-- /AUTO: founder-video -->"
    T=d["calc"]["plans"]; rows=""
    for x,l in [(0,"₹0 (no sales yet)"),(100000,"₹1 lakh"),(300000,"₹3 lakh"),(500000,"₹5 lakh"),(1000000,"₹10 lakh"),(2000000,"₹20 lakh")]:
        A,B=best(AC,x),best(T,x); w="AllCoaching" if A[0]<B[0] else n if B[0]<A[0] else "Equal"
        rows+=f'<tr><td>{l}</td><td>{inr(A[0])} <span style="color:#7A8094">({A[1]})</span></td><td>{inr(B[0])} <span style="color:#7A8094">({B[1]})</span></td><td class="{"win" if w=="AllCoaching" else ""}">{w}</td></tr>\n'
    LI='<ul style="margin-top:1rem; padding-left:1.25rem; list-style:disc; font-size:14.5px; line-height:1.75; color:#4A5063;">\n'
    st=[("Export your data",d["move"]["export"]),("Start the free trial","Sign up on AllCoaching. 7 days free, no card needed to start."),("Build your academy","Drag and drop your courses, tests, notes and live classes. Add your logo and colours."),("Connect domain and payments","Point your own domain to your academy and connect your own Razorpay for UPI and cards."),("Invite your students",d["move"]["keep"])]
    main=f'''<main id="main-content">

<!-- HERO -->
<section class="xphero vsh" id="top">
  <div class="xw">
    <div class="tx">
      <nav aria-label="Breadcrumb" class="vsh-crumb"><a href="/">Home</a> / <a href="/vs/">Compare</a> / <span>{n}</span></nav>
      <div class="xh-eye">Prices checked {d["date"]}</div>
      <h1>{d["h1"][0]} <span class="bd">{d["h1"][1]}</span></h1>
      <p class="sub">{d["sub"]}</p>
      <div class="xcta"><a class="xbtn xbtn-w" href="https://studio.allcoaching.in/">Start free trial</a><a class="xbtn xbtn-o" href="#who">Which one fits me?</a></div>
      <div class="xnote"><span>7 days free, no card needed</span><span>No setup fee</span><span>No sales call</span></div>
    </div>
    {vis}</section>
<div class="xlight">
<!-- PRICES -->
<section class="vsh-prices" id="prices">
<div class="max-w-4xl mx-auto px-5 reveal">
<div class="pp-grid">
<div class="pp">
<div class="pp-name">{n} · what its site shows</div>
{"".join(f'<div class="pp-row"><span>{x[0]}</span><span><b>{x[1]}</b></span></div>' for x in d["pub"])}
<p class="pp-foot">{d["pub_foot"]} Source: {src}, checked {d["date"]}.</p>
</div>
{us}<!-- TL;DR -->
<section class="pb-12 md:pb-16">
<div class="max-w-3xl mx-auto px-5 reveal">
<div class="tldr-strip" id="tldr">
<p class="kicker" style="margin:0;">Key takeaways</p>
<ul>
{"".join(f"<li>{x}</li>" for x in d["keys"])}
</ul>
</div>
{vid}
</div>
</section>
<!-- WHO -->
<section class="py-14 md:py-20 bg-white">
<div class="max-w-3xl mx-auto px-5" id="who">
{head("Your situation",f"{n} or AllCoaching:","which one fits me?","These are examples that show how we choose, not customer stories. We make AllCoaching, so we also say when it is not the pick.")}<div class="reveal">
{"".join(f'<h3 style="font-size:1.2rem; font-weight:600; color:#14161F; margin:1.8rem 0 .5rem; line-height:1.4;">{q}</h3>{a if a.startswith("<p") else "<p>"+a+"</p>"}'.replace("<p>",'<p style="font-size:16.5px; line-height:1.75; color:#4A5063; margin:0 0 .8rem;">') for q,a in d["who"])}
</div>
</div>
</section>
<!-- CALCULATOR -->
<section class="py-14 md:py-20 bg-cream">
<div class="max-w-4xl mx-auto px-5 reveal">
<p class="kicker text-center">Your sales, your answer</p>
<h2 class="h-chap font-display mt-3 mb-4 text-center">Which one costs you less? <span class="grad-text">Move the slider.</span></h2>
<p class="text-center" style="font-size:16.5px; line-height:1.7; color:#4A5063; max-width:40rem; margin:0 auto 2rem;">Enter what you expect to sell in a year. We pick the lowest-cost plan on each side for that amount, from published prices, before GST.</p>
<div class="calc" id="calc" data-mode="plans" data-them='{H.escape(json.dumps(T,ensure_ascii=False),quote=False).replace("'","&#39;")}' data-name="{e(n)}">
<label for="calc-s">Your course sales in a year</label>
<div class="calc-val" id="calc-v">₹1,00,000</div>
<input type="range" id="calc-s" min="0" max="2000000" step="10000" value="100000" aria-describedby="calc-verdict"/>
<div class="calc-out">
<div class="calc-box us"><div class="k">AllCoaching · <span id="calc-plan">Starter yearly</span></div><div class="v" id="calc-ac">₹16,999</div><div class="d" id="calc-ac-d"></div></div>
<div class="calc-box"><div class="k">{n} · <span id="calc-tplan"></span></div><div class="v" id="calc-th"></div><div class="d" id="calc-th-d">Lowest {n} plan for this amount, from its published prices.</div></div>
</div>
<p class="calc-verdict" id="calc-verdict"></p>
</div>
<div style="overflow-x:auto">
<table class="be-table" id="verdict">
<thead><tr><th>Sales in a year</th><th>AllCoaching (lowest plan)</th><th>{n} (lowest plan)</th><th>Lower on published prices</th></tr></thead>
<tbody>
{rows}</tbody>
</table>
</div>
<p class="src-line">How we calculate: AllCoaching total = yearly plan price + platform fee on sales (Starter 10%, Growth 7.5%, Pro 5%), or 12 months of a monthly 0% plan (Starter ₹47,988, Growth ₹71,988 or Pro ₹95,988), lowest-cost plan picked for each row. {d["calc"]["how"]} Before GST and payment-gateway charges.</p>
</div>
</section>
<!-- COMPARISON TABLE -->
<section class="py-12 md:py-16 bg-white">
<div class="max-w-6xl mx-auto px-5">
{head(f"{len(d['compare'])} things to compare","What each one gives,",f"and where {n} is stronger.",f"{n} column: only what its own website lists. AllCoaching column: what every plan includes, unless a plan is named. The stronger side is marked in each row.")}<div class="cmp-wrap reveal">
<table class="cmp-table">
<thead><tr><th style="min-width:200px;">Compare</th><th class="them">{n}</th><th class="us">AllCoaching</th></tr></thead>
<tbody>
{"".join(f'<tr><td><strong>{a}</strong></td><td{" class=\"cmp-yes\"" if w=="them" else ""}>{x}</td><td class="us{" cmp-yes" if w=="us" else ""}">{y}</td></tr>' for a,x,y,w in d["compare"])}
</tbody>
</table>
</div>
<p class="src-line" style="text-align:center; margin-top:1.5rem;">{n}: {src}, checked {d["date"]} · AllCoaching: <a href="/pricing">/pricing</a></p>
</div>
</section>
<!-- QUESTIONS TO ASK -->
<section class="py-14 md:py-20 bg-tint">
<div class="max-w-4xl mx-auto px-5">
{head("Before you pay anyone",f"Questions to ask {n}","in writing.","The price is only the start. These decide what you keep. Ask us the same; our answers are here.")}<div class="ask-grid reveal">
{"".join(f'<div class="ask"><b>{i+1}. {q}</b>{a}</div>' for i,(q,a) in enumerate(d["asks"]))}
</div>
</div>
</section>
<!-- USE CASE FIT -->
<section class="py-14 md:py-20">
<div class="max-w-4xl mx-auto px-5">
{head("Honest fit","Which one to pick","in one look.")}<div class="grid md:grid-cols-2 gap-6 reveal">
<div class="vs-card vs-card-them" style="text-align:left; padding:1.75rem;">
<div class="vs-name" style="font-size:1.4rem;">{n} may suit you when</div>
{LI}{"".join(f"<li>{x}</li>" for x in d["fit_them"])}</ul>
</div>
<div class="vs-card vs-card-us" style="text-align:left; padding:1.75rem;">
<div class="vs-name vs-name-us" style="font-size:1.4rem;">AllCoaching suits you when</div>
{LI}{"".join(f"<li>{x}</li>" for x in d["fit_us"])}</ul>
</div>
</div>
</div>
</section>
<!-- SWITCHING -->
<section class="py-14 md:py-20 bg-white">
<div class="max-w-4xl mx-auto px-5">
{head("Switching, step by step",f"Move from {n}","at your own pace.","No sales call and no technical team. You do it yourself, one course at a time.")}<div class="steps-grid reveal">
{"".join(f'<div class="step-card"><div class="step-n">0{i+1}</div><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(st))}
</div>
</div>
</section>
<!-- FAQ -->
<section class="py-14 md:py-20 bg-white">
<div class="max-w-3xl mx-auto px-5" id="faq">
{head(f"{n}, answered","Frequently asked","questions.")}<div class="reveal">
{"".join(f'<details class="faq-item">{chr(10)}<summary>{H.escape(q,quote=False)}</summary>{chr(10)}<p>{H.escape(a,quote=False)}</p>{chr(10)}</details>{chr(10)}' for q,a in d["faq"])}</div>
</div>
</section>
</div><!-- /.xlight -->
<!-- CTA -->
<section class="xfinal plain vsh-final">
  <div class="xw">
    <div class="xh-eye">Check the numbers yourself</div>
    <h2 class="xd">Try AllCoaching free for 7 days. <b>Then decide with real numbers.</b></h2>
    <p class="xlead">Build one course and open it on your own phone. No card needed to start, and nothing to pay during the trial.</p>
    <div class="xcta"><a class="xbtn xbtn-w" href="https://studio.allcoaching.in/">Start free trial</a><a class="xbtn xbtn-o" href="https://api.whatsapp.com/send/?phone=919889977262" target="_blank" rel="noopener">Ask on WhatsApp</a></div>
    <p class="vsh-related">More comparisons: <a href="/vs/">all comparisons</a> {" ".join(f'<a href="{x[0]}">{x[1]}</a>' for x in d["related"])}</p>
  </div>
</section>

'''
    i,j=t.index("<main"),t.index("</main>"); t=t[:i]+main+t[j:]
    left=[m for m in re.findall(r".{30}[Gg]raphy.{30}",t[t.index("<main"):t.index("</main>")])] if slug!="graphy" else []
    open(f"vs/{slug}.html","w",encoding="utf-8",newline="\n").write(t); print("built vs/"+slug+".html","title",len(d["title"]),"desc",len(d["description"]),"| Graphy mentions:",len(left)); print(re.sub("<[^>]+>"," ",rows))
assert sys.argv[1]!="graphy"
for s in ([os.path.basename(x)[:-5] for x in glob.glob(SRC+"*.json")] if sys.argv[1]=="all" else [sys.argv[1]]): build(s)
