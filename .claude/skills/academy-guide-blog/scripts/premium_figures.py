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
"""
import json, os, shutil, subprocess, sys, tempfile, html as H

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
.card{border-radius:16px;background:#fff;border:1px solid #E7E8EE;box-shadow:0 1px 2px rgba(21,21,21,.04),0 14px 34px -14px rgba(21,21,21,.16)}
.card.dark{background:#1F1F22;border-color:rgba(255,255,255,.08);color:#fff}
.card.blue{background:#2B44FF;border-color:#2B44FF;color:#fff}
.mono{font-family:'JetBrains Mono',monospace}
.serif{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400}
.ey{font:500 9.5px/1 'JetBrains Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:#6B7080}
.bg-dark .ey{color:rgba(255,255,255,.55)}
b.bl,.bl{color:#2B44FF}
.bg-dark .bl{color:#7C8CFF}
"""

CHECK = '<svg viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def src_path(s):
    if s.startswith('/'):
        s = s[1:]
    if not s.startswith('assets/'):
        s = 'assets/x/shots/' + s
    if not s.endswith('.webp') and not s.endswith('.png'):
        s += '.webp'
    p = os.path.join(ROOT, s)
    if not os.path.exists(p):
        sys.exit('missing screenshot: ' + p)
    return 'file://' + p


def crop_html(src, cx, cy, cw, ch, w, basis):
    """basis = css width of the full screenshot (1600 desktop, 390 phone)."""
    s = w / cw
    h = ch * s
    return (f'<div class="crop" style="width:{w}px;height:{h:.1f}px">'
            f'<img src="{src_path(src)}" style="left:{-cx*s:.1f}px;top:{-cy*s:.1f}px;width:{basis*s:.1f}px"></div>'), h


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
    W, Hh = (800, 450) if cover else (610, fig['h'])
    bg = fig.get('bg', 'light')
    glows = ''
    for g in fig.get('glows', [[50, 45, 0.18]] if bg in ('light', 'white') else [[60, 55, 0.45]]):
        gx, gy, a = g[:3]
        size = g[3] if len(g) > 3 else 420
        glows += (f'<div class="glow" style="left:calc({gx}% - {size/2}px);top:calc({gy}% - {size/2}px);'
                  f'width:{size}px;height:{size}px;background:rgba(43,68,255,{a})"></div>')
    grid = '<div class="grid"></div>' if fig.get('grid', True) else ''
    body = ''.join(layer(L) for L in fig['layers'])
    return (f'<html><head><link href="{FONTS}" rel="stylesheet"><style>{CSS}{fig.get("css", "")}</style></head>'
            f'<body><div id="cv" class="cv bg-{bg}" style="width:{W}px;height:{Hh}px">{glows}{grid}{body}</div></body></html>'), W, Hh


JS = r"""
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({deviceScaleFactor:2,viewport:{width:900,height:600}});
for(const j of jobs){await p.setViewportSize({width:j.w,height:j.h});
 await p.goto('file://'+j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 const bad=await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src));
 if(bad.length){console.log('BROKEN',bad);process.exitCode=1}
 await (await p.$('#cv')).screenshot({path:j.png});console.log('ok',j.png.split('/').pop())}
await b.close()})();
"""


def main():
    spec = json.load(open(sys.argv[1]))
    only = set(sys.argv[2:])
    slug = spec['slug']
    out = os.path.join(ROOT, 'assets', 'blog', slug)
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='pf-')
    jobs = []
    for fig in spec['figures']:
        if only and fig['name'] not in only:
            continue
        cover = fig['name'] == 'cover'
        doc, W, Hh = page(fig, cover)
        hp = os.path.join(tmp, fig['name'] + '.html')
        open(hp, 'w').write(doc)
        jobs.append({'html': hp, 'w': W, 'h': Hh, 'png': os.path.join(tmp, fig['name'] + '.png'), 'name': fig['name']})
    jp = os.path.join(tmp, 'jobs.json')
    json.dump(jobs, open(jp, 'w'))
    js = os.path.join(tmp, 'r.js')
    open(js, 'w').write(JS)
    subprocess.run(['node', js, jp], check=True, cwd=tmp,
                   env={**os.environ, 'NODE_PATH': subprocess.run([shutil.which('npm') or 'npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()})
    from PIL import Image
    for j in jobs:
        im = Image.open(j['png']).convert('RGB')
        dst = os.path.join(out, j['name'] + '.webp')
        im.save(dst, 'WEBP', quality=90, method=6)
        print(dst, im.size, os.path.getsize(dst) // 1024, 'KB')


if __name__ == '__main__':
    main()
