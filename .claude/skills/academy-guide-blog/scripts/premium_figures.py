"""Premium blog figures: real screenshots, framed and lit, rendered from HTML.

Usage:  python3 premium_figures.py <spec.json> [figure-name ...]

A spec lists figures for one post. Each figure is a canvas (610 css px wide,
cover 800x450) with absolutely placed layers, rendered by Playwright at
deviceScaleFactor 2 and saved as WebP into assets/blog/<slug>/<name>.webp
(1220 px wide; the cover 1600x900).

Layer types (all x / y / w in css px of the canvas):
  window  real desktop screenshot crop. src, crop [x,y,w,h] in 1600-wide
          screenshot coordinates, chrome (browser bar, default true), url.
  phone   real phone screenshot. src, crop [y,h] in 390-wide coordinates.
  pill    floating label. text, tone blue|white|dark, icon dot|check|none.
  text    html, size, weight, color, w, align, font (inter|mono|serif).
  card    a plain rounded card for illustrations: w, h, html, tone white|dark|blue.
  html    raw html at x,y (for one-off illustration pieces).
Figure keys: name, h, bg light|dark|white|blue, glow [x%,y%] optional.
No headline goes inside an in-article image: the caption carries it.

Colour (owner, 2026-12-24): every figure sits on a colourful wash in the hue the
studio's own Home cards use for that feature (HUES below). The hue is picked from
the first screen in the figure; set "hue" on a figure to choose another. Dull
sample thumbnails inside studio screenshots are swapped for the colourful sample
course covers in assets/x/shots/covers/ (PATCH below).
Extra layer type: panel, a borderless floating crop of one card (src, crop, w).
"""
import json, os, shutil, subprocess, sys, tempfile, html as H

# The studio's own card colours (ArtTile.tsx / studio Home cards): (hue, partner hue)
HUES = {'blue': ('#2B44FF', '#22C3F5'), 'course': ('#7C3AED', '#EC4899'), 'video': ('#E11D48', '#FB923C'),
        'pdf': ('#0891B2', '#34D399'), 'tests': ('#EA7A0B', '#FACC15'), 'live': ('#E5383B', '#F472B6'),
        'free': ('#0D9488', '#84CC16'), 'pay': ('#16A34A', '#22D3EE'), 'coupon': ('#EA580C', '#FACC15'),
        'batch': ('#0EA5E9', '#818CF8'), 'data': ('#9333EA', '#38BDF8'), 'link': ('#4F46E5', '#F472B6'),
        'team': ('#7C3AED', '#38BDF8')}
HUE_OF = [('test', 'tests'), ('pdf', 'pdf'), ('video', 'video'), ('live', 'live'), ('batch', 'batch'), ('discount', 'coupon'),
          ('transaction', 'pay'), ('pay', 'pay'), ('billing', 'pay'), ('plan', 'link'), ('storage', 'video'), ('team', 'team'),
          ('analytics-sales', 'pay'), ('analytics', 'data'), ('overview-insights', 'data'), ('domain', 'blue'), ('app-', 'blue'),
          ('integrations', 'link'), ('dashboard', 'blue'), ('course-doubts', 'live'), ('course-reviews', 'tests'),
          ('students', 'batch'), ('student-detail', 'batch'), ('pricing', 'pay'), ('course', 'course'), ('library', 'course'), ('home', 'blue')]
_hd = ('ssc', 282, 57, 138, 78)
_vid = [('maths', 332, 237 + round(i * 58.1), 73, 43) for i in range(6)] + [('physics', 332, 237 + round(i * 58.1), 73, 43) for i in range(6, 9)] \
    + [('english', 332, 237 + round(i * 58.1), 73, 43) for i in range(9, 11)] + [('maths', 332, 237 + round(11 * 58.1), 73, 43)]
PATCH = {'studio/' + k: [_hd] for k in ('course-overview-insights', 'course-reviews', 'course-doubts', 'course-students-list', 'course-student-detail')}
PATCH['studio/course-curriculum'] = [_hd] + [('maths', 377, 525 + round(i * 77.6), 93, 53) for i in range(3)]
PATCH['studio/course-settings-pricing'] = [_hd, ('ssc', 968, 535, 289, 162)]
PATCH['studio/courses-list'] = [('ssc', 306, 268, 283, 159), ('physics', 619, 268, 283, 159), ('english', 932, 268, 283, 159), ('maths', 1245, 268, 283, 159), ('polity', 306, 614, 283, 159)]
PATCH['studio/live-classes'] = [('maths', 300, 211, 295, 167), ('physics', 613, 211, 295, 167), ('ssc', 926, 211, 295, 167), ('english', 1239, 211, 295, 167),
                                ('ssc', 300, 492, 295, 167), ('polity', 613, 492, 295, 167)]
PATCH['studio/videos-library'] = _vid
PATCH['studio/live-new-class'] = [('#fff', 800, 484, 132, 38)]  # the sample account's plan and hours left: never shown


def rgba(h, a):
    return f'rgba({int(h[1:3], 16)},{int(h[3:5], 16)},{int(h[5:7], 16)},{a})'


def hue_for(fig):
    if fig.get('hue'):
        return HUES[fig['hue']]
    for L in fig['layers']:
        if L.get('src'):
            for k, v in HUE_OF:
                if k in L['src'].split('/')[-1]:
                    return HUES[v]
    return HUES['blue']


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
FONTS = ('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1'
         '&family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap')

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;color:#151515}
.cv{position:relative;overflow:hidden}
.bg-light{background:#F6F6F7}
.bg-white{background:#fff}
.bg-dark{background:#151515;color:#fff}
.bg-blue{background:#2B44FF;color:#fff}
.glow{position:absolute;border-radius:50%;filter:blur(60px);pointer-events:none}
.grid{position:absolute;inset:0;background-image:radial-gradient(rgba(21,21,21,.07) 1px,transparent 1.2px);background-size:18px 18px;
 -webkit-mask-image:radial-gradient(ellipse at 50% 40%,#000 30%,transparent 75%)}
.bg-dark .grid{background-image:radial-gradient(rgba(255,255,255,.07) 1px,transparent 1.2px)}
.L{position:absolute}
.win{border-radius:14px;overflow:hidden;background:#fff;border:1px solid rgba(21,21,21,.08);
 box-shadow:0 1px 2px rgba(21,21,21,.06),0 8px 24px -6px rgba(21,21,21,.12),0 30px 60px -20px rgba(21,21,21,.22)}
.bg-dark .win{border-color:rgba(255,255,255,.12);box-shadow:0 30px 80px -20px rgba(0,0,0,.7),0 0 0 1px rgba(255,255,255,.04)}
.bar{height:26px;background:#FAFAFB;border-bottom:1px solid #ECEDF1;display:flex;align-items:center;padding:0 10px;gap:5px}
.bar i{width:8px;height:8px;border-radius:50%;background:#E1E3EA;display:block}
.bar .u{margin-left:10px;flex:1;max-width:230px;height:15px;border-radius:8px;background:#F0F1F5;font:500 8px/15px Inter;color:#8A8F9E;padding-left:9px;letter-spacing:.01em}
.crop{position:relative;overflow:hidden}
.crop img{position:absolute;display:block;max-width:none}
.ph{border-radius:30px;padding:5px;background:#0E0E10;
 box-shadow:0 0 0 1px rgba(255,255,255,.06) inset,0 2px 4px rgba(0,0,0,.15),0 20px 40px -10px rgba(21,21,21,.35),0 40px 70px -30px rgba(21,21,21,.35)}
.bg-dark .ph{box-shadow:0 0 0 1px rgba(255,255,255,.14),0 40px 80px -20px rgba(0,0,0,.8)}
.ph .crop{border-radius:25px}
.ph .scr{border-radius:25px;overflow:hidden;background:#fff;position:relative}
.ph .crop{border-radius:0}
.ph .sb{height:26px;display:flex;align-items:center;justify-content:space-between;padding:2px 20px 0 24px;font:600 9.5px/1 Inter;color:#151515;background:var(--sb,#fff)}
.ph .sb .ic{display:flex;gap:3px;align-items:center}
.ph .sb .ic i{display:block;background:#151515;border-radius:1px}
.ph .nt{position:absolute;top:7px;left:50%;transform:translateX(-50%);width:58px;height:16px;border-radius:9px;background:#0E0E10;z-index:2}
.ph.pro{border-radius:42px;padding:2.5px;background:linear-gradient(150deg,#8a8c93 0%,#3b3c42 14%,#1c1d21 45%,#2c2d32 80%,#7c7e85 100%);
 box-shadow:0 0 0 .6px rgba(255,255,255,.18) inset,0 50px 90px -24px rgba(0,0,0,.85),0 18px 36px -12px rgba(0,0,0,.6),0 0 60px -10px rgba(43,68,255,.35)}
.ph.pro .bz{border-radius:39.5px;padding:6.5px;background:#030304;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.ph.pro .scr{border-radius:33px}
.ph.pro .nt{top:9px;width:54px;height:17px;border-radius:12px;background:#000;box-shadow:inset 0 0 0 1px rgba(255,255,255,.04)}
.ph.pro .nt:after{content:"";position:absolute;right:7px;top:5px;width:7px;height:7px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#2a3550,#05070c 70%)}
.ph.pro .sb{height:36px;padding:2px 13px 0 24px;font:600 11px/1 Inter;letter-spacing:-.01em}
.ph.pro .sb svg{display:block}
.ph.pro .btn{position:absolute;width:3px;background:linear-gradient(90deg,#5a5c63,#26272c);border-radius:2px 0 0 2px}
.ph.pro .btn.r{border-radius:0 2px 2px 0;background:linear-gradient(90deg,#26272c,#5a5c63)}
.ph.pro .glare{position:absolute;inset:0;border-radius:33px;pointer-events:none;z-index:4;
 background:linear-gradient(115deg,rgba(255,255,255,.16) 0%,rgba(255,255,255,.04) 22%,rgba(255,255,255,0) 40%)}
.pill{display:inline-flex;align-items:center;gap:7px;white-space:nowrap;height:30px;padding:0 13px 0 10px;border-radius:15px;
 font:600 11.5px/1 Inter;letter-spacing:-.005em;background:#fff;color:#151515;
 box-shadow:0 0 0 1px rgba(21,21,21,.06),0 6px 18px -4px rgba(21,21,21,.18)}
.pill.blue{background:#2B44FF;color:#fff;box-shadow:0 8px 22px -6px rgba(43,68,255,.55)}
.pill.dark{background:#151515;color:#fff}
.pill .d{width:7px;height:7px;border-radius:50%;background:#2B44FF}
.pill.blue .d,.pill.dark .d{background:#fff}
.pill .c{width:16px;height:16px;border-radius:50%;background:#2B44FF;display:grid;place-items:center}
.pill.blue .c{background:#fff}
.pill .c svg{width:9px;height:9px}
.pan{border-radius:14px;overflow:hidden;background:#fff;border:3px solid #fff;box-shadow:0 0 0 1px rgba(21,21,21,.05),0 18px 40px -12px rgba(21,21,21,.35)}
.card{border-radius:16px;background:#fff;border:1px solid #E7E8EE;box-shadow:0 1px 2px rgba(21,21,21,.04),0 14px 34px -14px rgba(21,21,21,.16)}
.card.dark{background:#1F1F22;border-color:rgba(255,255,255,.08);color:#fff}
.card.blue{background:#2B44FF;border-color:#2B44FF;color:#fff}
.mono{font-family:'JetBrains Mono',monospace}
.serif{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400}
.ey{font:500 9.5px/1 'JetBrains Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:#6B7080}
.bg-dark .ey{color:rgba(255,255,255,.55)}
b.bl,.bl{color:#2B44FF}
.bg-dark .bl{color:var(--tint)}
"""

CHECK = '<svg viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def src_path(s):
    if s.startswith('/'):
        s = s[1:]
    if not s.startswith('assets/'):
        s = ('assets/x/' if s.startswith('f/') else 'assets/x/shots/') + s
    if not s.endswith('.webp') and not s.endswith('.png'):
        s += '.webp'
    p = os.path.join(ROOT, s)
    if not os.path.exists(p):
        sys.exit('missing screenshot: ' + p)
    return 'file:///' + p.replace(os.sep, '/').lstrip('/')


def crop_html(src, cx, cy, cw, ch, w, basis):
    """basis = css width of the full screenshot (1600 desktop, 390 phone)."""
    s = w / cw
    h = ch * s
    pat = ''
    for c, px, py, pw, ph in PATCH.get(src.replace('.webp', ''), []):
        if c[0] == '#':
            pat += f'<div style="position:absolute;left:{(px-cx)*s:.1f}px;top:{(py-cy)*s:.1f}px;width:{pw*s:.1f}px;height:{ph*s:.1f}px;background:{c}"></div>'
            continue
        pat += (f'<img src="{src_path("assets/x/shots/covers/" + c)}" style="left:{(px-cx)*s:.1f}px;top:{(py-cy)*s:.1f}px;'
                f'width:{pw*s:.1f}px;height:{ph*s:.1f}px;object-fit:cover;border-radius:{(12 if pw > 200 else 7)*s:.1f}px">')
    return (f'<div class="crop" style="width:{w}px;height:{h:.1f}px">'
            f'<img src="{src_path(src)}" style="left:{-cx*s:.1f}px;top:{-cy*s:.1f}px;width:{basis*s:.1f}px">{pat}</div>'), h


def layer(L):
    t = L['type']
    x, y = L.get('x', 0), L.get('y', 0)
    rot = L.get('rot', 0)
    z = L.get('z', 1)
    style = f'left:{x}px;top:{y}px;z-index:{z};' + (f'transform:rotate({rot}deg);' if rot else '') + L.get('style', '')
    if t == 'window':
        cx, cy, cw, ch = L['crop']
        w = L['w']
        inner, h = crop_html(L['src'], cx, cy, cw, ch, w, L.get('basis', 1600))
        bar = ''
        if L.get('chrome', True):
            bar = f'<div class="bar"><i></i><i></i><i></i><span class="u">{H.escape(L.get("url", "studio.allcoaching.in"))}</span></div>'
        return f'<div class="L win" style="{style}width:{w}px">{bar}{inner}</div>'
    if t == 'panel':
        cx, cy, cw, ch = L['crop']
        inner, h = crop_html(L['src'], cx, cy, cw, ch, L['w'], L.get('basis', 1600))
        return f'<div class="L pan" style="{style}width:{L["w"]+6}px">{inner}</div>'
    if t == 'phone':
        cy, ch = L.get('crop', [0, 844])
        w = L['w']
        inner, h = crop_html(L['src'], 0, cy, 390, ch, w - 10, 390)
        sb = ('<div class="sb"><span>9:41</span><span class="ic"><i style="width:3px;height:4px"></i><i style="width:3px;height:6px"></i>'
              '<i style="width:3px;height:8px"></i><i style="width:15px;height:7px;border-radius:2px;margin-left:3px"></i></span></div>')
        sbc = f'--sb:{L["sb"]};' if 'sb' in L else ''
        if L.get('frame') == 'pro':
            inner, h = crop_html(L['src'], 0, cy, 390, ch, w - 18, 390)
            sb = ('<div class="sb"><span>9:41</span><span class="ic" style="gap:3px">'
                  '<svg width="14" height="9" viewBox="0 0 16 10"><rect x="0" y="6.5" width="3" height="3.5" rx=".8" fill="#151515"/><rect x="4.3" y="4.5" width="3" height="5.5" rx=".8" fill="#151515"/><rect x="8.6" y="2.3" width="3" height="7.7" rx=".8" fill="#151515"/><rect x="12.9" y="0" width="3" height="10" rx=".8" fill="#151515"/></svg>'
                  '<svg width="12" height="9" viewBox="0 0 14 10"><path d="M7 2.2c2 0 3.8.8 5.1 2l1-1C11.5 1.6 9.4.7 7 .7S2.5 1.6.9 3.2l1 1C3.2 3 5 2.2 7 2.2zm0 3c1.1 0 2.1.4 2.9 1.1l1-1C9.8 4.3 8.5 3.7 7 3.7s-2.8.6-3.9 1.6l1 1C4.9 5.6 5.9 5.2 7 5.2zM7 8.1l1.6-1.6C8.2 6.1 7.6 5.9 7 5.9s-1.2.2-1.6.6L7 8.1z" fill="#151515"/></svg>'
                  '<svg width="21" height="10" viewBox="0 0 24 11"><rect x=".5" y=".5" width="20.5" height="10" rx="3" fill="none" stroke="#151515" stroke-opacity=".4"/><rect x="2" y="2" width="15" height="7" rx="1.8" fill="#151515"/><path d="M22.3 3.8v3.4c.7-.3 1.2-1 1.2-1.7s-.5-1.4-1.2-1.7z" fill="#151515" fill-opacity=".45"/></svg>'
                  '</span></div>')
            btns = ('<i class="btn" style="left:-3px;top:96px;height:22px"></i><i class="btn" style="left:-3px;top:136px;height:42px"></i>'
                    '<i class="btn" style="left:-3px;top:188px;height:42px"></i><i class="btn r" style="right:-3px;top:156px;height:66px"></i>')
            return (f'<div class="L ph pro" style="{style}width:{w}px;{sbc}">{btns}<div class="bz"><div class="scr">'
                    f'<div class="nt"></div>{sb}{inner}<div class="glare"></div></div></div></div>')
        return f'<div class="L ph" style="{style}width:{w}px;{sbc}"><div class="scr"><div class="nt"></div>{sb}{inner}</div></div>'
    if t == 'pill':
        tone = L.get('tone', 'white')
        ic = L.get('icon', 'dot')
        icon = '' if ic == 'none' else ('<span class="d"></span>' if ic == 'dot' else
                                        '<span class="c">' + CHECK.format(c='#2B44FF' if tone == 'blue' else '#fff') + '</span>')
        return f'<div class="L pill {tone}" style="{style}">{icon}{L["text"]}</div>'
    if t == 'text':
        if L.get('color') in ('#6B7080', '#8A8F9E'):   # muted grey is too faint on the coloured wash
            L = {**L, 'color': '#2A2E45'}
        font = {'mono': "'JetBrains Mono',monospace", 'serif': "'Instrument Serif',serif"}.get(L.get('font'), 'Inter')
        fs = 'italic' if L.get('font') == 'serif' else 'normal'
        return (f'<div class="L" style="{style}width:{L.get("w", 500)}px;font-family:{font};font-style:{fs};'
                f'font-size:{L.get("size", 14)}px;font-weight:{L.get("weight", 400)};line-height:{L.get("lh", 1.25)};'
                f'letter-spacing:{L.get("ls", "-0.01em")};color:{L.get("color", "inherit")};text-align:{L.get("align", "left")}">{L["html"]}</div>')
    if t == 'card':
        return (f'<div class="L card {L.get("tone", "")}" style="{style}width:{L["w"]}px;'
                + (f'height:{L["h"]}px;' if 'h' in L else '') + f'padding:{L.get("pad", 16)}px">{L.get("html", "")}</div>')
    if t == 'html':
        return f'<div class="L" style="{style}">{L["html"]}</div>'
    sys.exit('unknown layer ' + t)


def page(fig, cover):
    W, Hh = (800, 450) if cover else (fig.get('w', 610), fig['h'])
    bg = fig.get('bg', 'light')
    a, b = hue_for(fig)
    if bg in ('light', 'white'):
        wash = (f'radial-gradient(70% 75% at 96% 0%,{rgba(b, .62)},transparent 70%),radial-gradient(75% 80% at 0% 100%,{rgba(a, .60)},transparent 72%),'
                f'radial-gradient(60% 60% at 60% 60%,{rgba(b, .22)},transparent 75%),linear-gradient(135deg,{rgba(a, .24)},{rgba(b, .20)}),#fff')
    else:
        wash = (f'radial-gradient(60% 85% at 100% 0%,{rgba(b, .85)},transparent 68%),radial-gradient(70% 90% at 62% 108%,{rgba(b, .45)},transparent 70%),'
                f'linear-gradient(115deg,rgba(8,8,24,.42) 0%,rgba(8,8,24,.10) 58%,transparent 100%),{a}')
    glows = f'<div style="position:absolute;inset:0;background:{wash}"></div>'
    grid = ''
    body = ''.join(layer(L) for L in fig['layers'])
    return (f'<html><head><link href="{FONTS}" rel="stylesheet"><style>{CSS}{fig.get("css", "")}</style></head>'
            f'<body><div id="cv" class="cv bg-{bg}" style="width:{W}px;height:{Hh}px;--tint:color-mix(in srgb,{b} 38%,#fff)">{glows}{grid}{body}</div></body></html>'), W, Hh


JS = r"""
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({deviceScaleFactor:2,viewport:{width:900,height:600}});
for(const j of jobs){await p.setViewportSize({width:j.w,height:j.h});
 await p.goto('file:///'+j.html.replace(/\\/g,'/').replace(/^\//,''),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 const bad=await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src));
 if(bad.length){console.log('BROKEN',bad);process.exitCode=1}
 await (await p.$('#cv')).screenshot({path:j.png});console.log('ok',j.png.split(/[\\/]/).pop())}
await b.close()})();
"""


def main():
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    only = set(sys.argv[2:])
    slug = spec['slug']
    out = os.path.join(ROOT, 'assets', 'blog', slug)
    if slug != '_covers':
        os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='pf-')
    jobs = []
    for fig in spec['figures']:
        if only and fig['name'] not in only and fig.get('slug') not in only:
            continue
        cover = fig['name'] == 'cover'
        doc, W, Hh = page(fig, cover)
        key = fig.get('slug', '') + fig['name']
        hp = os.path.join(tmp, key + '.html')
        open(hp, 'w', encoding='utf-8').write(doc)
        jobs.append({'html': hp, 'w': W, 'h': Hh, 'png': os.path.join(tmp, key + '.png'), 'name': fig['name'], 'slug': fig.get('slug'), 'out': fig.get('out')})
    jp = os.path.join(tmp, 'jobs.json')
    json.dump(jobs, open(jp, 'w'))
    js = os.path.join(tmp, 'r.js')
    open(js, 'w').write(JS)
    subprocess.run(['node', js, jp], check=True, cwd=tmp,
                   env={**os.environ, 'NODE_PATH': subprocess.run([shutil.which('npm') or 'npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()})
    from PIL import Image
    for j in jobs:
        im = Image.open(j['png']).convert('RGB')
        dst = os.path.join(ROOT, 'assets', 'blog', j['slug'] or slug, j['name'] + '.webp')
        if j['out']:
            dst = os.path.join(ROOT, j['out'] + '.webp')
        im.save(dst, 'WEBP', quality=90, method=6)
        print(dst, im.size, os.path.getsize(dst) // 1024, 'KB')


if __name__ == '__main__':
    main()
