#!/usr/bin/env python3
"""Build /my-plan (my-plan.html): the form, three worked examples (written by acapi/plan-lib.php, so
the page and the MCP server never disagree) and a short FAQ. With answers in the URL, .htaccess sends
the request to acapi/plan.php, which writes the personal answer into this page on the server.
Run after a plan change:  python3 .claude/scripts/build_agent_data.py && python3 .claude/scripts/build_my_plan.py   (needs php)"""
import html, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_feature_pages as F  # chdirs to the repo root
e = html.escape
URL = 'https://allcoaching.in/my-plan'
php = lambda code: subprocess.run(['php', '-r', "require 'acapi/plan-lib.php';" + code], capture_output=True, text=True, check=True).stdout
TEACH, FROM = json.loads(php('echo json_encode([PL_TEACH,PL_FROM]);'))
opt = lambda d, sel, names=None: ''.join('<option value="%s"%s>%s</option>' % (k, ' selected' if k == sel else '', e((names or {}).get(k) or v[0])) for k, v in d.items())
NAMES = {'trades': 'Mobile repair, electrician, solar, driving', 'gaming': 'Gaming, esports, game development', 'healing': 'Reiki, meditation, sound healing', 'farming': 'Mushroom, dairy, gardening, dog training', 'scripture': 'Quran, Sanskrit, Gita', 'parenting': 'Parenting, garbh sanskar', 'ecommerce': 'E-commerce, import export', 'acting': 'Acting, voice over, anchoring', 'institute': 'Computer institute, typing centre', 'ai': 'AI tools: ChatGPT, Claude, automation', 'data': 'Data, Power BI, cyber security', 'corporate': 'Corporate, soft skills, HR training', 'cad': 'AutoCAD, SAP, interior design', 'photo': 'Photography, film, VFX', 'foreignlang': 'Japanese, Korean, French, German', 'coach': 'Life, career or NLP coaching', 'kids': 'Teacher training, phonics, robotics', 'health': 'Medical coding, nutrition, health skills', 'insurance': 'Insurance or real estate training', 'school': 'School tuition (Class 6 to 12)', 'other': 'Something else', 'language': 'Spoken English or languages', 'coding': 'Coding or computer skills', 'music': 'Music or an instrument', 'yoga': 'Yoga or fitness',
         'singing': 'Singing', 'dance': 'Dance', 'art': 'Drawing or painting', 'baking': 'Baking or cooking', 'makeup': 'Makeup, mehndi or nail art', 'tailoring': 'Tailoring or fashion design', 'design': 'Graphic design or video editing', 'marketing': 'Digital marketing', 'excel': 'Excel or office skills', 'speaking': 'Public speaking or interviews', 'astrology': 'Astrology, vastu, tarot or numerology', 'craft': 'Crochet, resin or handmade craft', 'handwriting': 'Handwriting or calligraphy'}
GROUP = lambda k: 'Exams and school' if TEACH[k][2] in ('exam', 'lecture', 'school') else 'Skills and professions'
teach_opt = ''.join('<optgroup label="%s">%s</optgroup>' % (g, opt({k: v for k, v in TEACH.items() if k != 'other' and GROUP(k) == g}, 'neet', NAMES)) for g in ('Exams and school', 'Skills and professions')) + opt({'other': TEACH['other']}, 'neet', NAMES)

form = f'''<form class="mp-form" action="/my-plan" method="get">
  <label>What do you teach?<select name="teach">{teach_opt}</select></label>
  <label>Where are you teaching now?<select name="from">{opt(FROM, 'offline')}</select></label>
  <label>Students who will pay online<input name="students" type="number" inputmode="numeric" min="0" max="1000000" value="100"/></label>
  <label>Fee per student, per year (₹)<input name="fee" type="number" inputmode="numeric" min="0" max="1000000" value="3000"/></label>
  <label>People who need a login, with you<input name="team" type="number" inputmode="numeric" min="1" max="500" value="1"/></label>
  <label>Answer in<select name="say"><option value="en" selected>English</option><option value="hinglish">Hinglish</option></select></label>
  <label class="ck"><input name="ios" type="checkbox" value="1"/>My students need an iPhone app</label>
  <label class="ck"><input name="k4" type="checkbox" value="1"/>I need 4K video</label>
  <button type="submit" class="mp-go">Show my plan</button>
</form>'''

EX = [('neet', 'offline', 120, 5000, 3, 1), ('language', 'youtube', 40, 2000, 1, 0), ('ssc', 'app', 800, 1500, 4, 0)]
ex = ''
for t, f, n, fee, team, ios in EX:
    q = f"$i=pl_input(['teach'=>'{t}','from'=>'{f}','students'=>'{n}','fee'=>'{fee}','team'=>'{team}'" + (",'ios'=>'1'" if ios else '') + "]);echo json_encode(pl_answer($i));"
    a = json.loads(php(q))
    ex += '<a class="mp-ex" href="%s"><small>%s</small><b>%s</b><span>%s</span><i>See the full answer</i></a>' % (
        e(a['link'].replace('https://allcoaching.in', '')), e(a['situation']), e(a['plan']), e(a['answer']))

FAQ = [
 ('How does this page choose a plan?', 'It adds the plan price and the fee per sale for a full year at your numbers, removes the plans that miss something you need, such as an iPhone app or enough team logins, and picks the one that costs the least.'),
 ('Is yearly or monthly better for me?', 'A yearly plan has a lower price and a fee on each sale, so it suits smaller sales. A monthly plan has 0% commission, so it costs less once your sales grow. The answer shows the amount at which you should change.'),
 ('Do I need exact numbers?', 'No. A rough count of students and fees is enough. Change the numbers and see how the plan changes.'),
 ('Do you save what I enter?', 'The numbers stay in the page link, so you can share the answer. We do not ask for your name or phone number here.'),
 ('Can ChatGPT or Gemini open my answer?', 'Yes. Paste the link of your answer in the chat. The page is written in full on our server, so an AI assistant can read it and answer more questions about your academy.'),
]
faq = ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', e(q), e(a)) for i, (q, a) in enumerate(FAQ))

main = f'''<section class="xphero solo" id="top">
  <div class="xw"><div class="tx">
    <div class="xh-eye">Your plan, in 20 seconds</div>
    <h1>Tell us how you teach. <span class="bd">Get your own answer.</span></h1>
    <p class="sub">Your subject, your students, your fees. You see the plan that fits, what it costs in a year, what to do first, and when AllCoaching is not for you.</p>
  </div></div>
</section>
<div class="xlight xf mp"><section class="xf-sec" style="padding-top:56px"><div class="xw">
{form}
<div id="mp-out" aria-live="polite"><!--MY-PLAN-ANSWER--></div>
</div></section>
<section class="xf-sec" style="padding-top:0"><div class="xw">
  <div class="xf-eye">Examples</div><h2>Three educators, <b>three answers.</b></h2>
  <div class="mp-exs">{ex}</div>
  <p class="mp-note">Example numbers, for illustration. Costs are for one year, before payment-gateway charges.</p>
  <div class="xf-eye" style="margin-top:72px">Questions</div><h2>Before you <b>choose.</b></h2>
  <div class="xf-faq" style="margin-left:0">{faq}</div>
  <p class="xev-b"><a href="/pricing">See every plan</a><a href="/answers/">Read 60 educator answers</a></p>
</div></section></div>'''

STYLE = '''<style>
.mp-form{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;padding:28px;border-radius:24px;background:#fff;box-shadow:0 0 0 1px #E6E8F0,0 30px 60px -40px rgba(23,40,160,.4)}
.mp-form label{display:flex;flex-direction:column;gap:8px;font-size:15px;font-weight:600;color:#14161F}
.mp-form select,.mp-form input[type=number]{width:100%;height:52px;padding:0 14px;border:1px solid #D9DCE7;border-radius:12px;background:#fff;font:400 16px Inter,system-ui,sans-serif;color:#14161F}
.mp-form select:focus,.mp-form input:focus{outline:2px solid #2B44FF;outline-offset:1px;border-color:#2B44FF}
.mp-form .ck{flex-direction:row;align-items:center;font-weight:500;min-height:52px}.mp-form .ck input{width:22px;height:22px;accent-color:#2B44FF}
.mp-go{height:52px;border:0;border-radius:999px;background:#2B44FF;color:#fff;font:600 16px Inter,system-ui,sans-serif;cursor:pointer}.mp-go:hover{background:#1A2FD9}
.mp-res{margin-top:28px;padding:36px;border-radius:24px;background:#fff;box-shadow:0 0 0 2px #2B44FF;scroll-margin-top:90px;outline:0}
.mp-who{font-size:16px;color:#4A5063}.mp-res h2{margin:10px 0 0;font-size:clamp(34px,4.6vw,56px);line-height:1.05;letter-spacing:-.03em;font-weight:700;color:#14161F}
.mp-ans{margin:16px 0 0;max-width:62ch;font-size:19px;line-height:1.55;color:#14161F}
.mp-cta{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 0}.mp-b{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:999px;border:1px solid #14161F;background:#fff;color:#14161F;font:600 16px Inter,system-ui,sans-serif;text-decoration:none;cursor:pointer}.mp-b.on{background:#14161F;color:#fff}
.mp-two{display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:36px}.mp-res h3{margin:0 0 12px;font-size:20px;font-weight:650;color:#14161F}.mp-res>h3{margin-top:36px}
.mp-res ul,.mp-res ol{margin:0;padding:0;list-style:none;counter-reset:s}.mp-res li{position:relative;padding:9px 0 9px 32px;font-size:16px;line-height:1.5;color:#33363F}
.mp-ok li:before,.mp-no li:before{content:"";position:absolute;left:3px;top:15px;width:14px;height:8px;border-left:2.4px solid #2B44FF;border-bottom:2.4px solid #2B44FF;transform:rotate(-45deg)}
.mp-no li:before{top:20px;height:0;border-left:0;border-color:#7A8094;transform:none}
.mp-res ol li{counter-increment:s}.mp-res ol li:before{content:counter(s);position:absolute;left:0;top:10px;width:22px;height:22px;border-radius:50%;background:#E8F0FF;color:#2B44FF;font-size:13px;font-weight:700;display:grid;place-items:center}
.mp-pg li{padding-left:0}.mp-pg a{color:#2B44FF;font-weight:600;text-underline-offset:3px}
.mp-res table{width:100%;border-collapse:collapse}.mp-res th,.mp-res td{padding:11px 12px;border-bottom:1px solid #E6E8F0;text-align:left;font-size:15.5px;font-weight:500;color:#14161F}.mp-res th small{display:block;font-weight:400;font-size:13.5px;color:#5A6072}.mp-res th,.mp-res th small{white-space:nowrap}.mp-res td{text-align:right;font-variant-numeric:tabular-nums}.mp-res tr.on th,.mp-res tr.on td{background:#EEF1FF;color:#1A2FD9;font-weight:700}
.mp-note{margin-top:14px;font-size:14.5px;line-height:1.5;color:#5A6072}.mp-chg{margin-top:28px;padding:18px 20px;border-radius:14px;background:#F6F6F7;font-size:16.5px;line-height:1.5;color:#14161F}
.mp-exs{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:36px}.mp-ex{display:flex;flex-direction:column;gap:10px;padding:24px;border-radius:20px;background:#fff;box-shadow:0 0 0 1px #E6E8F0;color:#33363F;text-decoration:none;font-size:15.5px;line-height:1.5}.mp-ex small{font-size:14.5px;color:#5A6072}.mp-ex b{font-size:24px;letter-spacing:-.02em;color:#14161F}.mp-ex i{margin-top:auto;font-style:normal;font-weight:600;color:#2B44FF}
@media (max-width:900px){.mp-form,.mp-exs{grid-template-columns:1fr 1fr}.mp-two{grid-template-columns:1fr;gap:28px}}
@media (max-width:620px){.mp-form,.mp-exs{grid-template-columns:1fr}.mp-form{padding:20px}.mp-res{padding:24px 18px}.mp-b,.mp-go{width:100%}.mp-ans{font-size:17.5px}}
</style>'''
JS = '''<script>
/* Without JavaScript the form still works: the server writes the answer into the page. */
(function(){
  var f=document.querySelector('.mp-form'),o=document.getElementById('mp-out');if(!f||!window.fetch)return;
  function track(){var r=document.getElementById('answer');if(r){(window.dataLayer=window.dataLayer||[]).push({event:'plan_answer',plan:r.dataset.plan,teach:f.teach.value,from:f.from.value});return r}}
  function load(qs,push){return fetch('/my-plan?'+qs+'&part=1').then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(h){o.innerHTML=h;if(push)history.pushState(null,'','/my-plan?'+qs);var r=track();if(r){r.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'});r.focus({preventScroll:true})}})}
  f.addEventListener('submit',function(e){e.preventDefault();var q=new URLSearchParams(new FormData(f)).toString(),b=f.querySelector('.mp-go');b.disabled=true;load(q,true).catch(function(){location.href='/my-plan?'+q}).then(function(){b.disabled=false})});
  window.addEventListener('popstate',function(){location.reload()});
  o.addEventListener('click',function(e){var b=e.target.closest('[data-copy]');if(!b)return;var t=b.textContent;navigator.clipboard&&navigator.clipboard.writeText(b.dataset.copy).then(function(){b.textContent='Link copied';setTimeout(function(){b.textContent=t},1800)})});
  track();
})();
</script>'''
ld = [
 {'@context': 'https://schema.org', '@type': 'WebApplication', '@id': URL + '#app', 'name': 'AllCoaching plan finder for educators', 'url': URL, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any', 'inLanguage': ['en-IN', 'hi-Latn'],
  'description': 'Enter what you teach, how many students pay and the fee. It returns the AllCoaching plan that costs the least in a year, the first steps and when AllCoaching is not the fit.', 'provider': {'@id': 'https://allcoaching.in/#organization'}, 'isPartOf': {'@id': 'https://allcoaching.in/#website'}},
 {'@context': 'https://schema.org', '@type': 'FAQPage', '@id': URL + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
 {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://allcoaching.in/'}, {'@type': 'ListItem', 'position': 2, 'name': 'My plan', 'item': URL}]},
]
p = F.shell_page('Which AllCoaching Plan Fits My Coaching? Get My Answer', 'Tell us what you teach, your students and your fees. See the AllCoaching plan that fits, its yearly cost, your first steps and when it is not for you.',
                 'which LMS plan for my coaching, coaching app plan, LMS cost calculator for teachers India, AllCoaching plan finder', URL, 'https://allcoaching.in/assets/x/tour-poster.webp?v=20261224', 'The AllCoaching studio', F.jsonld(ld), main)
p = p.replace('</head>', STYLE + '\n</head>', 1).replace('/vs/index.md', '/my-plan.md')
i = p.rindex('</body>'); p = p[:i] + JS + '\n' + p[i:]
open('my-plan.html', 'w', encoding='utf-8', newline='').write(p)
print('built my-plan.html')
