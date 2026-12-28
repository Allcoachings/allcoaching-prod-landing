"""Showcase figures (dark navy look approved for WhatsApp, 28 Dec 2026).
Usage: python showcase_figures.py <slug|all> [cover app path flow grid]
Data: showcase/<slug>.json. Every screen is drawn, with sample names, so captions must end "Illustration, sample data".
Never put a price, plan, seat count or iOS rule in the data: facts_check cannot read images."""
import io,json,pathlib,subprocess,sys
from PIL import Image
S=pathlib.Path(__file__).resolve().parents[1]/"showcase"; ROOT=pathlib.Path(__file__).resolve().parents[4]
SIZE={"cover":(1600,900),"app":(1220,740),"path":(1220,620),"flow":(1220,640),"grid":(1220,660),"vs":(1200,675)}
a=sys.argv[1:]; slugs=[p.stem for p in S.glob("*.json")] if a[0]=="all" else [a[0]]; kinds=a[1:] or [k for k in SIZE if k!="vs"]
jobs=[]
for s in slugs:
    d=json.loads((S/f"{s}.json").read_text(encoding="utf8")); (ROOT/"assets/blog"/s).mkdir(parents=True,exist_ok=True)
    jobs+=[dict(d=d,k=k,w=SIZE[k][0],h=SIZE[k][1],o=str(ROOT/"assets/blog"/s/f"{k}.png")) for k in kinds]
js='''const {chromium}=require("playwright");(async()=>{const J=JSON.parse(require("fs").readFileSync(0,"utf8"));const b=await chromium.launch();const run=async j=>{const p=await b.newPage({viewport:{width:j.w,height:j.h},deviceScaleFactor:1});p.on("pageerror",e=>console.log("JS ERROR",e.message));await p.addInitScript(x=>{window.DATA=x.d;window.KIND=x.k},j);await p.goto(process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);const c=await p.evaluate(()=>[...document.querySelectorAll(".gl,.u,h1.a")].filter(e=>e.scrollWidth>e.clientWidth+2||(e.classList.contains("gl")&&e.scrollHeight>e.clientHeight+2)).map(e=>e.innerText.slice(0,40)));if(c.length)console.log("OVERFLOW",j.o.slice(-60),c);await p.screenshot({path:j.o});await p.close()};while(J.length)await Promise.all(J.splice(0,5).map(run));await b.close()})()'''
import os
env=dict(os.environ); env.setdefault("NODE_PATH",subprocess.run("npm root -g",shell=True,capture_output=True,text=True).stdout.strip())
r=subprocess.run(["node","-e",js,(S/"showcase.html").as_uri()],input=json.dumps(jobs),text=True,encoding="utf8",capture_output=True,env=env); print(r.stdout,r.stderr[-1500:])
for j in jobs:
    p=pathlib.Path(j["o"]); Image.open(p).convert("RGB").save(p.with_suffix(".webp"),quality=86,method=6); p.unlink()
print(len(jobs),"figures")
