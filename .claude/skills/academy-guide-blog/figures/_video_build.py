import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'video-hosting-for-coaching-recorded-lectures'
p = os.path.join(HERE, SLUG + '.json')

CK = '<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
X = '<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#FDECEC;display:grid;place-items:center"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#D64545" stroke-width="1.7" stroke-linecap="round"/></svg></span>'
DOT = '<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#F1F2F6;display:grid;place-items:center"><span style="width:6px;height:6px;border-radius:50%;background:#8A8F9E"></span></span>'


def row(icon, t, col='#151515', last=False):
    m = '0' if last else '0 0 9px'
    return f'<div style="display:flex;gap:9px;align-items:center;font:500 12px/1.3 Inter;color:{col};margin:{m}">{icon}<span>{t}</span></div>'


def badge(n):
    return (f'<div style="width:26px;height:26px;border-radius:50%;background:#2B44FF;color:#fff;font:700 12px/26px Inter;text-align:center;'
            f'box-shadow:0 6px 16px -4px rgba(43,68,255,.6),0 0 0 3px #fff">{n}</div>')


F = {}
DARKSB = '.ph .sb{color:#fff}.ph .sb .ic i{background:#fff}'

# cover
F['cover'] = {"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Video hosting · coaching", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "200 hours of lectures, <span class=bl>for paid students only.</span>", "x": 56, "y": 92, "size": 38,
     "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 330},
    {"type": "text", "html": "Off the hard disk and Drive links, into your own app and website, with storage that fits your library.",
     "x": 56, "y": 240, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 300},
    {"type": "window", "src": "studio/videos-upload", "crop": [490, 254, 620, 492], "x": 400, "y": 60, "w": 440},
    {"type": "phone", "src": "student/video-player-m", "crop": [36, 450], "x": 372, "y": 196, "w": 176, "z": 3, "sb": "#000"}], "css": DARKSB}

# disk vs academy
folder = ('<div style="font:600 10.5px/1 Inter;color:#151515;display:flex;align-items:center;gap:8px;margin-bottom:13px">'
          '<svg width="16" height="13" viewBox="0 0 16 13"><path d="M1 2.5A1.5 1.5 0 012.5 1h3.3l1.6 1.8h6.1A1.5 1.5 0 0115 4.3v6.2a1.5 1.5 0 01-1.5 1.5h-11A1.5 1.5 0 011 10.5z" fill="#F5B83D"/></svg>'
          'Lectures_ALL (Hard disk)</div>'
          + ''.join(f'<div style="display:flex;align-items:center;gap:7px;margin:0 0 8px;font:500 9.5px/1 JetBrains Mono;color:#6B7080">'
                    f'<span style="width:14px;height:10px;border-radius:2px;background:#ECEDF1"></span>{n}</div>'
                    for n in ['ch01_final.mp4', 'ch01_final_v2.mp4', 'ch02_raw.mov', 'ch03_new.mp4', 'drive_link.txt', 'who_paid.xlsx']))
chat = ('<div style="background:#DCF8C6;border-radius:12px 12px 2px 12px;padding:8px 11px;font:500 11.5px/1.3 Inter;color:#151515;'
        'box-shadow:0 6px 16px -6px rgba(21,21,21,.25)">Sir, link nahi khul raha.<span style="font:400 8.5px Inter;color:#6B8A6B;margin-left:8px">9:12 pm</span></div>')
F['disk-vs-academy'] = {"name": "disk-vs-academy", "h": 440, "glows": [[78, 50, 0.22, 380]], "layers": [
    {"type": "text", "font": "mono", "html": "Before · hard disk and links", "x": 34, "y": 28, "size": 9.5, "ls": "0.08em", "color": "#6B7080", "w": 260,
     "style": "text-transform:uppercase"},
    {"type": "text", "font": "mono", "html": "After · your own academy", "x": 352, "y": 28, "size": 9.5, "ls": "0.08em", "color": "#2B44FF", "w": 240,
     "style": "text-transform:uppercase"},
    {"type": "card", "x": 40, "y": 74, "w": 215, "h": 180, "pad": 18, "rot": -3, "html": folder},
    {"type": "html", "x": 104, "y": 250, "z": 3, "html": chat},
    {"type": "card", "x": 34, "y": 310, "w": 238, "pad": 14, "html":
        row(X, 'Link forwarded to a friend', '#6B7080') + row(X, 'Who paid? Check Excel', '#6B7080') + row(X, 'Drive is full again', '#6B7080', True)},
    {"type": "html", "x": 288, "y": 196, "z": 4, "html": '<div style="width:40px;height:40px;border-radius:50%;background:#2B44FF;display:grid;place-items:center;box-shadow:0 8px 20px -6px rgba(43,68,255,.6)"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'},
    {"type": "phone", "src": "student/video-player-m", "crop": [36, 450], "x": 352, "y": 66, "w": 216, "sb": "#000"},
    {"type": "pill", "text": "Plays only after login and enrolment", "x": 330, "y": 340, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Student name watermarked", "x": 372, "y": 382, "icon": "check", "z": 3}], "css": DARKSB}

# four options
opts = [("Unlisted YouTube", "Fine for free lessons", [(X, "Anyone with the link can watch"), (X, "Link can be reshared"), (CK, "No storage cost, plays anywhere")], False),
        ("Google Drive links", "Fine for a small private group", [(X, "No checkout, no course page"), (X, "You add each student by hand"), (CK, "Can be limited to named people")], False),
        ("Video host + your own site", "Fine if you have a developer", [(CK, "Private, embeddable player"), (X, "You join login, payment and access"), (X, "Several bills and tools to run")], False),
        ("LMS with built-in hosting", "Fits paid recorded courses", [(CK, "Login, payment and access joined"), (CK, "Storage inside the plan"), (CK, "Your own app and website")], True)]
L = []
for i, (t, fit, pts, hi) in enumerate(opts):
    c, r = i % 2, i // 2
    body = (f'<div style="font:500 9px/1 JetBrains Mono;color:#2B44FF;letter-spacing:.08em;margin-bottom:9px">{i+1:02d}</div>'
            f'<div style="font:700 15px/1.2 Inter;letter-spacing:-.015em;margin-bottom:14px">{t}</div>'
            + ''.join(row(ic, s, '#151515' if ic == CK else '#6B7080', k == 2) for k, (ic, s) in enumerate(pts))
            + f'<div style="margin-top:14px;padding-top:12px;border-top:1px solid #F0F1F4;display:flex"><span style="font:600 11px/1 Inter;padding:6px 10px;border-radius:12px;'
            + ('background:#2B44FF;color:#fff' if hi else 'background:#F1F2F6;color:#151515') + f'">{fit}</span></div>')
    L.append({"type": "card", "x": 26 + c * 284, "y": 26 + r * 222, "w": 274, "h": 210, "pad": 18, "html": body,
              **({"style": "border:1.5px solid #2B44FF;box-shadow:0 18px 40px -16px rgba(43,68,255,.35)"} if hi else {})})
L.append({"type": "text", "html": "General behaviour of each route. YouTube and Drive points are from Google help pages, checked 1 Dec 2026.",
          "x": 26, "y": 476, "size": 10.5, "color": "#6B7080", "w": 560})
F['four-options'] = {"name": "four-options", "h": 506, "glows": [[70, 75, 0.16, 460]], "layers": L}

# storage maths
cols = '96px 1fr 1fr 1fr'
tbl = (f'<div style="display:grid;grid-template-columns:{cols};font:500 9px/1 JetBrains Mono;letter-spacing:.12em;color:#8A8F9E;text-transform:uppercase;padding:0 4px 11px;border-bottom:1px solid #ECEDF1">'
       '<span>Recorded at</span><span>Bitrate</span><span>Per hour</span><span style="text-align:right">200 hours</span></div>')
for i, (a, b, c, d) in enumerate([("480p", "2.5 Mbps", "1.1 GB", "225 GB"), ("720p", "5 Mbps", "2.25 GB", "450 GB"), ("1080p", "8 Mbps", "3.6 GB", "720 GB")]):
    tbl += (f'<div style="display:grid;grid-template-columns:{cols};align-items:center;padding:12px 4px;{"border-bottom:1px solid #F1F2F5" if i < 2 else ""}">'
            f'<span style="font:700 13px/1 Inter">{a}</span><span style="font:400 12.5px/1 Inter;color:#6B7080">{b}</span>'
            f'<span style="font:400 12.5px/1 Inter;color:#6B7080">{c}</span><span style="text-align:right;font:700 17px/1 Inter;letter-spacing:-.02em;color:#2B44FF">{d}</span></div>')
formula = ('<div style="font:500 9px/1 JetBrains Mono;letter-spacing:.12em;color:rgba(255,255,255,.55);text-transform:uppercase;margin-bottom:12px">Storage in GB</div>'
           '<div style="font:700 23px/1.1 Inter;letter-spacing:-.02em">≈ hours × Mbps × <span style="color:#7C8CFF">0.45</span></div>'
           '<div style="font:400 11px/1.4 Inter;color:rgba(255,255,255,.6);margin-top:9px">1 Mbps for 1 hour = 0.45 GB</div>')
fit = lambda a, b: (f'<div style="font:500 9px/1 JetBrains Mono;letter-spacing:.1em;color:#8A8F9E;text-transform:uppercase;margin-bottom:7px">{a}</div>'
                    f'<div style="font:700 13px/1.25 Inter;letter-spacing:-.01em">{b}</div>')
F['storage-maths'] = {"name": "storage-maths", "h": 484, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "tone": "dark", "x": 28, "y": 28, "w": 554, "pad": 22, "html": formula},
    {"type": "card", "x": 28, "y": 156, "w": 554, "pad": 20, "html": tbl},
    {"type": "card", "x": 28, "y": 356, "w": 270, "pad": 16, "html": fit("Under about 500 GB", "Fits a 512 GB plan")},
    {"type": "card", "x": 312, "y": 356, "w": 270, "pad": 16, "html": fit("500 GB to 1 TB", "Take 1 TB, or extend storage")},
    {"type": "text", "html": "Illustrative. Bitrates are YouTube's recommended upload bitrates; many classroom and screen recordings are smaller. Your folder size is the real number.",
     "x": 28, "y": 436, "size": 10.5, "lh": 1.4, "color": "#6B7080", "w": 554}]}

# storage usage
F['storage-usage'] = {"name": "storage-usage", "h": 340, "glows": [[55, 50, 0.2, 500]], "layers": [
    # crop stops after the Storage tile: the next tile (Team seats, sample 2 / 3) is left out
    {"type": "window", "src": "studio/plan-usage", "crop": [440, 478, 272, 178], "x": 30, "y": 34, "w": 300},
    {"type": "window", "src": "studio/plan-usage", "crop": [1220, 532, 262, 120], "chrome": False, "x": 296, "y": 150, "w": 290, "z": 2},
    {"type": "pill", "text": "Extend storage on any plan", "x": 44, "y": 282, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Streaming, counted monthly", "x": 356, "y": 108, "icon": "check", "z": 3}]}

# plan pick
rows = [("Under 500 GB, sales under about ₹20,000 a month", "Starter yearly", "512 GB · ₹6,999 a year + 10%"),
        ("Under 500 GB, sales above about ₹39,000 a month", "Starter monthly", "512 GB · ₹3,999 a month, 0%"),
        ("500 GB to 1 TB, or sales ₹20,000 to ₹39,000 a month", "Growth yearly", "1 TB · ₹12,999 a year + 7.5%"),
        ("500 GB to 1 TB, and you want 0% commission", "Growth monthly", "1 TB · ₹5,999 a month, 0%"),
        ("Above 1 TB, or lectures in 4K", "Pro yearly", "3 TB · ₹24,999 a year + 5%"),
        ("Above 1 TB or 4K, and you want 0% commission", "Pro monthly", "2 TB · ₹7,999 a month, 0%")]
g = '1fr 112px 168px'
h = (f'<div style="display:grid;grid-template-columns:{g};gap:10px;font:500 9px/1 JetBrains Mono;letter-spacing:.12em;color:#8A8F9E;text-transform:uppercase;padding:0 4px 12px;border-bottom:1px solid #ECEDF1">'
     '<span>Your library and sales</span><span>Pick</span><span style="text-align:right">Storage and price</span></div>')
for i, (a, b, c) in enumerate(rows):
    blue = 'Growth' in b
    h += (f'<div style="display:grid;grid-template-columns:{g};gap:10px;align-items:center;padding:11px 4px;{"border-bottom:1px solid #F1F2F5" if i < 5 else ""}">'
          f'<span style="font:500 12px/1.3 Inter">{a}</span>'
          f'<span><span style="display:inline-block;white-space:nowrap;font:600 10.5px/1 Inter;padding:6px 9px;border-radius:12px;{"background:#2B44FF;color:#fff" if blue else "background:#F1F2F6;color:#151515"}">{b}</span></span>'
          f'<span style="text-align:right;font:600 11.5px/1.3 Inter;color:#151515">{c}</span></div>')
h += ('<div style="padding:14px 4px 0;font:400 10.5px/1.45 Inter;color:#6B7080">Approximate sales thresholds, before 18% GST and payment-gateway charges. The fee per sale applies to yearly plans. '
      'Storage can be extended on any plan. Every plan starts with a 7-day free trial, no card needed.</div>')
F['plan-pick'] = {"name": "plan-pick", "h": 482, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 24, "y": 26, "w": 562, "pad": 20, "html": h}]}

# upload video
F['upload-video'] = {"name": "upload-video", "h": 480, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/videos-upload", "crop": [490, 254, 620, 446], "x": 45, "y": 46, "w": 520},
    {"type": "html", "x": 59, "y": 136, "z": 3, "html": badge(1)},
    {"type": "html", "x": 223, "y": 136, "z": 3, "html": badge(2)},
    {"type": "html", "x": 387, "y": 136, "z": 3, "html": badge(3)},
    {"type": "pill", "text": "1 · Protected and watermarked, for paid lectures", "x": 140, "y": 436, "tone": "blue", "icon": "none", "z": 3},
    {"type": "pill", "text": "2 · My YouTube uses no storage", "x": 376, "y": 18, "icon": "none", "z": 3}]}

# logo watermark
F['logo-watermark'] = {"name": "logo-watermark", "h": 420, "glows": [[55, 50, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/settings-video-watermark", "crop": [455, 245, 470, 370], "x": 24, "y": 40, "w": 360},
    {"type": "window", "src": "studio/settings-video-watermark", "crop": [919, 318, 557, 102], "chrome": False, "x": 300, "y": 238, "w": 290, "z": 2},
    {"type": "window", "src": "studio/settings-video-watermark", "crop": [919, 422, 361, 96], "chrome": False, "x": 300, "y": 306, "w": 290, "z": 2},
    {"type": "pill", "text": "Drag the logo into place", "x": 40, "y": 370, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Set it before you upload", "x": 404, "y": 64, "icon": "check", "z": 3}]}

# course content
F['course-content'] = {"name": "course-content", "h": 470, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/course-curriculum", "crop": [286, 322, 620, 500], "x": 24, "y": 30, "w": 410},
    {"type": "window", "src": "studio/course-curriculum", "crop": [1272, 322, 270, 50], "chrome": False, "x": 380, "y": 92, "w": 206, "z": 2},
    {"type": "window", "src": "studio/course-curriculum", "crop": [304, 900, 490, 56], "chrome": False, "x": 230, "y": 398, "w": 356, "z": 2},
    {"type": "pill", "text": "One module per chapter", "x": 430, "y": 216, "tone": "blue", "icon": "check", "z": 3}]}

# student view
F['student-view'] = {"name": "student-view", "h": 472, "glows": [[50, 55, 0.22, 480]], "layers": [
    {"type": "window", "src": "student/home-d", "crop": [262, 90, 660, 710], "x": 22, "y": 24, "w": 370, "url": "www.demoacademy.example"},
    {"type": "phone", "src": "student/video-player-m", "crop": [36, 450], "x": 372, "y": 76, "w": 216, "z": 2, "sb": "#000"},
    {"type": "pill", "text": "Sign in to watch", "x": 440, "y": 30, "icon": "check", "z": 3},
    {"type": "pill", "text": "Your site, your domain", "x": 400, "y": 368, "tone": "blue", "icon": "check", "z": 3}], "css": DARKSB}

# price access
F['price-access'] = {"name": "price-access", "h": 396, "glows": [[60, 50, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/courses-new-course", "crop": [324, 676, 614, 136], "x": 22, "y": 60, "w": 390},
    {"type": "window", "src": "studio/courses-new-course", "crop": [956, 660, 320, 80], "chrome": False, "x": 300, "y": 206, "w": 288, "z": 2},
    {"type": "window", "src": "studio/courses-new-course", "crop": [956, 758, 320, 104], "chrome": False, "x": 50, "y": 252, "w": 300, "z": 3},
    {"type": "pill", "text": "Your price and MRP", "x": 40, "y": 20, "tone": "blue", "icon": "check", "z": 4},
    {"type": "pill", "text": "Access period per course", "x": 390, "y": 176, "icon": "check", "z": 4}]}

order = ['cover', 'disk-vs-academy', 'four-options', 'storage-maths', 'storage-usage', 'plan-pick', 'upload-video', 'logo-watermark',
         'course-content', 'student-view', 'price-access']
json.dump({"slug": SLUG, "figures": [F[n] for n in order]}, open(p, 'w'), indent=1, ensure_ascii=False)
print('wrote', p)
