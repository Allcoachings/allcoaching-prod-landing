import json
p='figures/cbt-test-portal-for-coaching-institutes.json'; d=json.load(open(p))
keep={f['name']:f for f in d['figures']}
CK='<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
X='<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#FDECEC;display:grid;place-items:center"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#D64545" stroke-width="1.7" stroke-linecap="round"/></svg></span>'
def row(icon,t,col='#151515'): return f'<div style="display:flex;gap:9px;align-items:center;font:500 12px/1.3 Inter;color:{col};margin:0 0 9px">{icon}<span>{t}</span></div>'

# 1 pdf vs portal
paper=('<div style="font:600 10px/1 Inter;color:#151515;display:flex;align-items:center;gap:7px;margin-bottom:12px">'
 '<span style="background:#E5484D;color:#fff;font:700 8px/1 Inter;padding:4px 5px;border-radius:4px">PDF</span>Mock_Test_07_final.pdf</div>'
 + ''.join(f'<div style="height:6px;border-radius:3px;background:#ECEDF1;margin:0 0 8px;width:{w}%"></div>' for w in [92,78,86,60,90,70,82,55])
 + '<div style="margin-top:12px;font:400 10px/1.4 Inter;color:#8A8F9E">Answer key will be shared tomorrow.</div>')
chat=('<div style="background:#DCF8C6;border-radius:12px 12px 2px 12px;padding:8px 11px;font:500 11.5px/1.3 Inter;color:#151515;box-shadow:0 6px 16px -6px rgba(21,21,21,.25)">'
 'Sir, meri rank kya hai?<span style="font:400 8.5px Inter;color:#6B8A6B;margin-left:8px">9:12 pm</span></div>')
keep['pdf-vs-portal']={"name":"pdf-vs-portal","h":430,"glows":[[78,50,0.22,380]],"layers":[
 {"type":"text","font":"mono","html":"Before · PDF and form","x":34,"y":28,"size":9.5,"ls":"0.08em","color":"#6B7080","w":240,"style":"text-transform:uppercase"},
 {"type":"text","font":"mono","html":"After · your own CBT portal","x":338,"y":28,"size":9.5,"ls":"0.08em","color":"#2B44FF","w":260,"style":"text-transform:uppercase"},
 {"type":"card","x":40,"y":70,"w":215,"h":205,"pad":18,"rot":-3,"html":paper},
 {"type":"html","x":110,"y":262,"z":3,"html":chat},
 {"type":"card","x":34,"y":318,"w":230,"pad":14,"html":row(X,'No timer, no minus marks','#6B7080')+row(X,'Marks typed into Excel','#6B7080')+row(X,'No rank, no percentile','#6B7080').replace('margin:0 0 9px','margin:0')},
 {"type":"html","x":283,"y":196,"z":4,"html":'<div style="width:40px;height:40px;border-radius:50%;background:#2B44FF;display:grid;place-items:center;box-shadow:0 8px 20px -6px rgba(43,68,255,.6)"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'},
 {"type":"phone","src":"student/test-result-m","crop":[80,560],"x":348,"y":62,"w":200},
 {"type":"pill","text":"Scored the moment they submit","x":330,"y":330,"tone":"blue","icon":"check","z":3},
 {"type":"pill","text":"Rank and percentile for all","x":380,"y":372,"icon":"check","z":3}]}

# 2 must-haves
items=[("Exam-pattern tests","Full mocks and chapter tests"),("Timer","A time limit on every test"),("Negative marking","Minus marks set per test"),
 ("Auto-grading","Scored on submit"),("Rank and percentile","For every student"),("Leaderboard","Public or private"),
 ("Topic-wise analysis","Weak chapters show up"),("Cheating control","Screen lock in the app, attempt limits"),("Question paper upload","Word or CSV, not retyping"),
 ("Own brand and domain","Your name, not the vendor's"),("Own app","Tests on the student's phone"),("Sell the test series","UPI and card checkout")]
L=[]
for i,(t,s) in enumerate(items):
  c,r=i%3,i//3
  L.append({"type":"card","x":24+c*190,"y":24+r*94,"w":178,"h":82,"pad":14,"html":
   f'<div style="font:500 9px/1 JetBrains Mono;color:#2B44FF;letter-spacing:.08em;margin-bottom:9px">{i+1:02d}</div>'
   f'<div style="font:700 13px/1.2 Inter;letter-spacing:-.01em;margin-bottom:4px">{t}</div><div style="font:400 10.5px/1.35 Inter;color:#6B7080">{s}</div>'})
keep['must-haves']={"name":"must-haves","h":410,"glows":[[50,50,0.16,520]],"layers":L}

# 3 plan pick
rows=[("Tests are part of your coaching fee","Starter yearly","₹6,999 a year + 10%"),("Online sales under about ₹20,000 a month","Starter yearly","₹6,999 a year + 10%"),
 ("About ₹20,000 to ₹39,000 a month","Growth yearly","₹12,999 a year + 7.5%"),("Above about ₹39,000 a month","Starter monthly","₹3,999 a month, 0%"),
 ("Own iOS app, under about ₹40,000 a month","Growth yearly","₹12,999 a year + 7.5%"),("Own iOS app, above about ₹78,000 a month","Growth monthly","₹5,999 a month, 0%")]
h='<div style="display:grid;grid-template-columns:1fr 128px 132px;font:500 9px/1 JetBrains Mono;letter-spacing:.12em;color:#8A8F9E;text-transform:uppercase;padding:0 4px 12px;border-bottom:1px solid #ECEDF1"><span>Your situation</span><span>Pick</span><span style="text-align:right">Price</span></div>'
for i,(a,b,c) in enumerate(rows):
  blue='Growth' in b
  h+=(f'<div style="display:grid;grid-template-columns:1fr 128px 132px;align-items:center;padding:12px 4px;{"border-bottom:1px solid #F1F2F5" if i<5 else ""}">'
      f'<span style="font:500 12.5px/1.3 Inter">{a}</span>'
      f'<span><span style="display:inline-block;font:600 11px/1 Inter;padding:6px 10px;border-radius:12px;{"background:#2B44FF;color:#fff" if blue else "background:#F1F2F6;color:#151515"}">{b}</span></span>'
      f'<span style="text-align:right;font:600 12px/1 Inter;color:#151515">{c}</span></div>')
h+='<div style="padding:14px 4px 0;font:400 10.5px/1.4 Inter;color:#6B7080">Before 18% GST and gateway charges. Own iOS app: Growth and Pro, after 30 days on the plan.</div>'
keep['plan-pick']={"name":"plan-pick","h":470,"glows":[[50,50,0.16,520]],"layers":[
 {"type":"card","x":28,"y":28,"w":554,"pad":20,"html":h}]}

# 4 new test
keep['new-test']={"name":"new-test","h":380,"glows":[[60,45,0.2,500]],"layers":[
 {"type":"window","src":"studio/tests-new-test","crop":[324,424,634,360],"x":24,"y":30,"w":420},
 {"type":"window","src":"studio/tests-new-test","crop":[976,672,300,226],"chrome":False,"x":372,"y":150,"w":214,"z":2},
 {"type":"pill","text":"Drop a Word or CSV paper","x":40,"y":326,"tone":"blue","icon":"check","z":3},
 {"type":"pill","text":"Time, marks and minus marks","x":372,"y":110,"z":3,"icon":"check"}]}

# 5 questions + rules
keep['questions-rules']={"name":"questions-rules","h":450,"glows":[[55,45,0.2,500]],"layers":[
 {"type":"window","src":"studio/tests-editor-questions","crop":[324,440,634,430],"x":22,"y":30,"w":400},
 {"type":"window","src":"studio/tests-results-rank","crop":[976,170,300,450],"chrome":False,"x":384,"y":96,"w":204,"z":2},
 {"type":"pill","text":"Correct option on every question","x":36,"y":398,"tone":"blue","icon":"check","z":3},
 {"type":"pill","text":"Attempts and explanations","x":392,"y":58,"z":3,"icon":"check"}]}

# 6 test in courses
keep['test-in-courses']={"name":"test-in-courses","h":380,"glows":[[60,45,0.2,500]],"layers":[
 {"type":"window","src":"studio/tests-results-summary","crop":[324,425,634,320],"x":22,"y":40,"w":420},
 {"type":"window","src":"studio/tests-results-summary","crop":[976,195,300,230],"chrome":False,"x":390,"y":160,"w":198,"z":2},
 {"type":"pill","text":"Published inside the course","x":372,"y":118,"tone":"blue","icon":"check","z":3},
 {"type":"pill","text":"Attempts, average and top score","x":40,"y":320,"icon":"check","z":3}]}

# 7-8 student phones
keep['student-result']={"name":"student-result","h":420,"glows":[[50,55,0.22,460]],"layers":[
 {"type":"phone","src":"student/test-result-breakdown-m","crop":[78,760],"x":150,"y":34,"w":205,"sb":"#FBF7EE"},
 {"type":"phone","src":"student/test-leaderboard-m","crop":[40,760],"x":345,"y":66,"w":205,"z":2},
 {"type":"pill","text":"Rank #37 · 97.12 percentile","x":22,"y":300,"tone":"blue","z":3},
 {"type":"pill","text":"Marks lost to minus marking","x":16,"y":350,"z":3},
 {"type":"pill","text":"Leaderboard","x":478,"y":30,"icon":"check","z":3}]}
keep['student-analysis']={"name":"student-analysis","h":420,"glows":[[50,55,0.22,460]],"layers":[
 {"type":"phone","src":"student/test-analysis-m","crop":[40,760],"x":150,"y":34,"w":205},
 {"type":"phone","src":"student/test-solution-review-m","crop":[0,720],"x":345,"y":66,"w":205,"z":2},
 {"type":"pill","text":"Score and time by section","x":20,"y":330,"tone":"blue","z":3},
 {"type":"pill","text":"Solution after the test","x":432,"y":30,"icon":"check","z":3}]}

# 9 sell under own brand
keep['sell-own-brand']={"name":"sell-own-brand","h":430,"glows":[[60,50,0.2,500]],"layers":[
 {"type":"window","src":"studio/courses-new-course","crop":[324,676,614,140],"x":22,"y":66,"w":380},
 {"type":"window","src":"studio/courses-new-course","crop":[956,660,320,80],"chrome":False,"x":60,"y":250,"w":250,"z":2},
 {"type":"phone","src":"student/course-buy-m","crop":[0,700],"x":382,"y":40,"w":205,"z":3},
 {"type":"pill","text":"Your price, your brand","x":40,"y":20,"tone":"blue","icon":"check","z":4},
 {"type":"pill","text":"Students buy with UPI or card","x":60,"y":350,"icon":"check","z":4}]}

order=['cover','pdf-vs-portal','must-haves','plan-pick','new-test','questions-rules','results-rank','test-in-courses','student-runner','student-result','student-analysis','sell-own-brand']
d['figures']=[keep[n] for n in order]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
