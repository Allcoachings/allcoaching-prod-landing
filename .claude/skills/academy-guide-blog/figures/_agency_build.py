"""Premium figures for agency-built-coaching-app-who-owns-it.
Run from .claude/skills/academy-guide-blog/:  python3 figures/_agency_build.py
then:  python3 scripts/premium_figures.py figures/agency-built-coaching-app-who-owns-it.json
Words and numbers come from the claim-checked SVG figures and the article.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'agency-built-coaching-app-who-owns-it'

CK = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
CKW = CK.replace('#EEF0FF', 'rgba(255,255,255,.18)').replace('#2B44FF', '#fff')
X = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#F1F2F5;display:grid;place-items:center">'
     '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#8A8F9E" stroke-width="1.7" '
     'stroke-linecap="round"/></svg></span>')


def row(icon, t, col='#151515', last=False, size=13):
    return (f'<div style="display:flex;gap:10px;align-items:center;font:500 {size}px/1.3 Inter;color:{col};'
            f'margin:0 0 {0 if last else 13}px">{icon}<span>{t}</span></div>')


def eyebrow(t, col='#6B7080'):
    return f'<div style="font:500 9.5px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;color:{col};margin-bottom:16px">{t}</div>'


F = []

# cover
F.append({"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Agency-built app · ownership", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "An agency built your app. <span class=bl>Who owns it?</span>", "x": 56, "y": 92, "size": 38,
     "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Domain, Play Console, students, payments, content and code: check whose name is on each one.",
     "x": 56, "y": 244, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 300},
    {"type": "window", "src": "studio/app-build-steps", "crop": [432, 92, 1022, 620], "x": 400, "y": 70, "w": 450},
    {"type": "phone", "src": "student/home-m", "crop": [0, 700], "x": 372, "y": 196, "w": 166, "z": 3, "sb": "#FBF9F4"},
]})

# ownership map: six cards
items = [("Domain registration", "The registrant name and email in the registrar account that holds it."),
         ("Google Play Console", "The developer name under your app on Google Play, and who can log in."),
         ("App Store account", "The Apple developer Account Holder, if you also have an iOS app."),
         ("Students and payments", "Who can export the student list, and whose gateway account takes the fees."),
         ("Content", "Your videos, PDFs and tests: do you hold the original files yourself?"),
         ("Source code", "Usually stays with the builder unless your contract says otherwise.")]
L = []
for i, (t, s) in enumerate(items):
    c, r = i % 3, i // 3
    L.append({"type": "card", "x": 24 + c * 190, "y": 24 + r * 170, "w": 178, "h": 158, "pad": 16, "html":
              f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">'
              f'<span style="font:500 9.5px/1 JetBrains Mono;color:#2B44FF;letter-spacing:.08em">{i + 1:02d}</span>'
              f'<span style="font:500 8.5px/1 JetBrains Mono;color:#8A8F9E;letter-spacing:.08em;border:1px dashed #D5D7E0;border-radius:6px;padding:4px 6px">Whose name?</span></div>'
              f'<div style="font:700 14px/1.2 Inter;letter-spacing:-.015em;margin-bottom:6px">{t}</div>'
              f'<div style="font:400 11px/1.4 Inter;color:#6B7080">{s}</div>'})
F.append({"name": "ownership-map", "h": 376, "glows": [[50, 50, 0.16, 520]], "layers": L})

# take or leave
left = (eyebrow('Usually stays behind')
        + row(X, 'Source code', '#6B7080') + row(X, 'The listing in their account', '#6B7080')
        + row(X, 'Old app installs', '#6B7080') + row(X, 'Student passwords', '#6B7080')
        + row(X, 'Their gateway account', '#6B7080', True)
        + '<div style="margin-top:18px;padding-top:14px;border-top:1px solid #F1F2F5;font:400 11px/1.4 Inter;color:#8A8F9E">Unless they agree to transfer it.</div>')
right = (eyebrow('Yours to take', 'rgba(255,255,255,.7)')
         + row(CKW, 'Your domain, once it is moved', '#fff') + row(CKW, 'Your student list, as a sheet', '#fff')
         + row(CKW, 'Your videos, PDFs and tests', '#fff') + row(CKW, 'Your name, logo and channels', '#fff')
         + row(CKW, 'Your students’ trust in you', '#fff', True)
         + '<div style="margin-top:18px;padding-top:14px;border-top:1px solid rgba(255,255,255,.2);font:400 11px/1.4 Inter;color:rgba(255,255,255,.75)">Ask for them in writing, with a date.</div>')
F.append({"name": "take-or-leave", "h": 330, "glows": [[72, 50, 0.22, 420]], "layers": [
    {"type": "card", "x": 30, "y": 40, "w": 262, "h": 250, "pad": 22, "html": left},
    {"type": "card", "x": 312, "y": 40, "w": 270, "h": 250, "pad": 24, "tone": "blue", "html": right,
     "style": "box-shadow:0 24px 50px -18px rgba(43,68,255,.55)"},
]})

# studio domain
F.append({"name": "studio-domain", "h": 444, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/domain-list", "crop": [408, 78, 1008, 240], "x": 22, "y": 28, "w": 540},
    {"type": "window", "src": "studio/domain-dns-records", "crop": [510, 700, 875, 290], "chrome": False, "x": 128, "y": 214,
     "w": 460, "z": 2},
    {"type": "pill", "text": "Bought at any registrar, in your name", "x": 24, "y": 392, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Two DNS records", "x": 446, "y": 192, "z": 3, "icon": "check"},
]})

# own app
F.append({"name": "own-app", "h": 432, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/app-build-steps", "crop": [370, 380, 724, 330], "x": 22, "y": 40, "w": 440},
    {"type": "window", "src": "studio/app-google-play-steps", "crop": [432, 100, 662, 82], "chrome": False, "x": 110, "y": 284,
     "w": 460, "z": 2},
    {"type": "window", "src": "studio/app-google-play-steps", "crop": [432, 615, 662, 82], "chrome": False, "x": 110, "y": 352,
     "w": 460, "z": 2},
    {"type": "pill", "text": "Own Android app on every plan", "x": 386, "y": 22, "tone": "blue", "icon": "check", "z": 3},
]})

# student app: three phones
F.append({"name": "student-app", "h": 440, "glows": [[50, 55, 0.22, 480]], "layers": [
    {"type": "phone", "src": "student/home-m", "crop": [0, 700], "x": 30, "y": 62, "w": 180, "sb": "#FBF9F4"},
    {"type": "phone", "src": "student/course-buy-m", "crop": [0, 700], "x": 215, "y": 26, "w": 180, "z": 2, "sb": "#FBF9F4"},
    {"type": "phone", "src": "student/my-library-m", "crop": [0, 700], "x": 400, "y": 62, "w": 180, "sb": "#FBF9F4"},
    {"type": "pill", "text": "Your academy’s name on every screen", "x": 178, "y": 396, "tone": "blue", "icon": "check", "z": 3},
]})

# connect yours
F.append({"name": "connect-yours", "h": 432, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/payments-get-paid", "crop": [440, 40, 680, 410], "x": 22, "y": 24, "w": 420},
    {"type": "window", "src": "studio/integrations", "crop": [376, 82, 1082, 268], "chrome": False, "x": 166, "y": 300,
     "w": 424, "z": 2},
    {"type": "pill", "text": "Each sale to your own bank", "x": 396, "y": 64, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Disconnect any time", "x": 446, "y": 262, "z": 3, "icon": "check"},
]})

# export
F.append({"name": "export", "h": 344, "glows": [[60, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [284, 186, 960, 420], "x": 22, "y": 40, "w": 460},
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [1250, 110, 300, 410], "chrome": False,
     "x": 424, "y": 92, "w": 164, "z": 2},
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [1390, 12, 166, 44], "chrome": False,
     "x": 440, "y": 30, "w": 132, "z": 3},
    {"type": "pill", "text": "Your records, as a file", "x": 36, "y": 286, "tone": "blue", "icon": "check", "z": 3},
]})

# move plan: seven steps
steps = [("List every asset", "and whose name is on each one"), ("Read the contract", "and every invoice you have paid"),
         ("Open accounts", "registrar, Play Console, Razorpay"), ("Ask in writing", "for transfers and a student export"),
         ("Build in your name", "your academy, on a 7-day free trial"), ("Run both", "and move students in a parallel run"),
         ("Point and close", "switch the domain, keep the records")]
L = []
for i, (t, s) in enumerate(steps):
    col, r = (0, i) if i < 4 else (1, i - 4)
    x, y = 24 + col * 286, 24 + r * 78
    L.append({"type": "card", "x": x, "y": y, "w": 276, "h": 66, "pad": 14, "html":
              f'<div style="display:flex;gap:12px;align-items:center">'
              f'<span style="flex:none;width:34px;height:34px;border-radius:50%;background:{"#2B44FF" if i in (2, 4) else "#F1F2F6"};'
              f'color:{"#fff" if i in (2, 4) else "#151515"};display:grid;place-items:center;font:700 13px/1 Inter">{i + 1}</span>'
              f'<div><div style="font:700 13.5px/1.2 Inter;letter-spacing:-.01em;margin-bottom:3px">{t}</div>'
              f'<div style="font:400 11px/1.3 Inter;color:#6B7080">{s}</div></div></div>'})
L.append({"type": "card", "tone": "dark", "x": 310, "y": 258, "w": 276, "h": 66, "pad": 14, "html":
          '<div style="display:flex;align-items:center;justify-content:space-between;height:100%">'
          '<span style="font:500 9.5px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.55)">Result</span>'
          '<span style="font:700 16px/1 Inter;letter-spacing:-.02em">All in <span style="color:#7C8CFF">your name.</span></span></div>'})
F.append({"name": "move-plan", "h": 352, "glows": [[50, 50, 0.16, 520]], "layers": L})

# plans
F.append({"name": "plans", "h": 296, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/plan-picker-yearly", "crop": [455, 212, 1020, 330], "x": 22, "y": 46, "w": 566},
    {"type": "window", "src": "studio/plan-picker-yearly", "crop": [1204, 125, 272, 62], "chrome": False, "x": 398, "y": 18,
     "w": 178, "z": 2, "style": "border-radius:16px"},
    {"type": "pill", "text": "7-day free trial, no card", "x": 30, "y": 22, "tone": "blue", "icon": "check", "z": 3},
]})

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figures')
