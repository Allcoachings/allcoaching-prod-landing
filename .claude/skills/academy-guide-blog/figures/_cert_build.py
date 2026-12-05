"""Figures for course-completion-certificate-for-online-courses (premium style, 5 Dec 2026).

No studio screen shows a certificate, so the certificate itself is drawn as a clean,
clearly labelled illustrative sample. Course, content and branding figures use real
studio and student screens (sample data).
Run from the skill folder:  python3 figures/_cert_build.py
"""
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
SLUG = 'course-completion-certificate-for-online-courses'
P = f'figures/{SLUG}.json'

CK = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
X = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#FDECEC;display:grid;place-items:center">'
     '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#D64545" stroke-width="1.7" '
     'stroke-linecap="round"/></svg></span>')


def num(n, extra=''):
    return (f'<span style="display:inline-grid;place-items:center;width:17px;height:17px;border-radius:50%;background:#2B44FF;'
            f'color:#fff;font:700 9px/1 Inter;{extra}">{n}</span>')


def cert(w, marks=False, tag=True):
    """Illustrative sample certificate. w = card width; all sizes scale from 360."""
    s = w / 360
    f = lambda v: f'{v*s:.1f}px'
    m = (lambda n: num(n, f'position:absolute;left:{f(-28)};top:50%;transform:translateY(-50%)')) if marks else (lambda n: '')
    row = lambda n, inner, st='': f'<div style="position:relative;{st}">{m(n)}{inner}</div>'
    h = (f'<div style="position:relative;width:{w}px;background:#fff;border-radius:{f(10)};padding:{f(9)};'
         f'box-shadow:0 1px 2px rgba(21,21,21,.05),0 24px 50px -18px rgba(21,21,21,.35)">'
         f'<div style="border:1px solid #DADDF5;border-radius:{f(6)};padding:{f(22)} {f(26)} {f(18)};text-align:center;'
         f'background:linear-gradient(180deg,#FBFBFF,#fff)">'
         + row(1, f'<div style="display:flex;align-items:center;justify-content:center;gap:{f(7)}">'
                  f'<span style="width:{f(22)};height:{f(22)};border-radius:{f(6)};background:#2B44FF;color:#fff;display:grid;place-items:center;'
                  f'font:700 {f(12)}/1 Inter">Y</span><span style="font:700 {f(12.5)}/1 Inter;letter-spacing:-.01em">Your Academy</span></div>')
         + row(2, f'<div style="font:500 {f(8)}/1 JetBrains Mono;letter-spacing:.22em;color:#2B44FF;text-transform:uppercase">Certificate of Completion</div>',
               f'margin-top:{f(14)}')
         + f'<div style="font:400 {f(9)}/1 Inter;color:#8A8F9E;margin-top:{f(10)}">This is to certify that</div>'
         + row(3, f'<div style="font:700 {f(22)}/1.1 Inter;letter-spacing:-.03em;color:#151515">Student A</div>', f'margin-top:{f(6)}')
         + row(4, f'<div style="font:400 {f(9.5)}/1.35 Inter;color:#3A3D47">has completed <b style="font-weight:600;color:#151515">Spoken English: '
                  f'60-Day Speaking Course</b></div>', f'margin-top:{f(8)}')
         + row(5, f'<div style="font:400 {f(8.5)}/1.3 Inter;color:#6B7080">Completed 32 lessons and the final test · 1 Dec 2026</div>',
               f'margin-top:{f(5)}')
         + f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:{f(18)};text-align:left">'
         + row(6, f'<div style="font:500 {f(7.5)}/1.3 JetBrains Mono;color:#6B7080">Certificate ID<br><span style="color:#151515">YA-2026-000123</span></div>')
         + f'<div style="position:relative;text-align:right">{(num(7, "position:absolute;right:" + f(-28) + ";top:50%;transform:translateY(-50%)") if marks else "")}'
           f'<div style="width:{f(90)};border-top:1px solid #C9CCD6;margin-left:auto"></div>'
           f'<div style="font:400 {f(7.5)}/1.3 Inter;color:#6B7080;margin-top:{f(4)}">Issued by Your Academy</div></div></div>'
         + row(8, f'<div style="font:400 {f(7)}/1.35 Inter;color:#8A8F9E;margin-top:{f(12)};padding-top:{f(8)};border-top:1px solid #EEF0F4">'
                  f'Records completion of a course run by Your Academy. Not a government or university qualification.</div>')
         + '</div>')
    if tag:
        h += (f'<div style="position:absolute;top:{f(-10)};right:{f(14)};background:#151515;color:#fff;font:500 {f(7.5)}/1 JetBrains Mono;'
              f'letter-spacing:.12em;text-transform:uppercase;padding:{f(5)} {f(8)};border-radius:{f(5)}">Illustrative sample</div>')
    return h + '</div>'


def row(icon, t, col='#151515', last=False):
    return (f'<div style="display:flex;gap:10px;align-items:center;font:500 13px/1.3 Inter;color:{col};margin:0 0 {0 if last else 12}px">'
            f'{icon}<span>{t}</span></div>')


F = []

# cover
F.append({"name": "cover", "bg": "dark", "glows": [[72, 58, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Course completion certificate", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Certificates in <span class=bl>your academy's name.</span>", "x": 56, "y": 92, "size": 38, "weight": 700,
     "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Issued automatically when a student completes the course, with a unique ID to download and share.",
     "x": 56, "y": 232, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 300},
    {"type": "window", "src": "studio/course-curriculum", "crop": [296, 320, 640, 470], "x": 400, "y": 56, "w": 380},
    {"type": "phone", "src": "student/course-enrolled-m", "crop": [80, 640], "x": 372, "y": 196, "w": 160, "z": 3},
    {"type": "html", "x": 560, "y": 268, "z": 4, "html": cert(210, tag=True), "rot": -2},
]})

# is / is not
F.append({"name": "is-is-not", "h": 370, "glows": [[30, 50, 0.2, 420]], "layers": [
    {"type": "html", "x": 30, "y": 78, "html": cert(290)},
    {"type": "text", "font": "mono", "html": "It is", "x": 352, "y": 30, "size": 9.5, "ls": "0.12em", "color": "#2B44FF", "w": 220,
     "style": "text-transform:uppercase"},
    {"type": "card", "x": 352, "y": 52, "w": 232, "pad": 16,
     "html": row(CK, "Your academy's own proof that a student finished your course", last=True)},
    {"type": "text", "font": "mono", "html": "It is not", "x": 352, "y": 150, "size": 9.5, "ls": "0.12em", "color": "#6B7080", "w": 220,
     "style": "text-transform:uppercase"},
    {"type": "card", "x": 352, "y": 172, "w": 232, "pad": 16,
     "html": row(X, "A government certificate") + row(X, "A university degree") + row(X, "A licence to practise")
     + row(X, "A job guarantee", last=True)},
]})

# what to put: certificate with numbered marks + legend
items = ["Academy name and logo", "Certificate of Completion", "Student's full name", "Exact course name",
         "What completing meant, and the date", "Unique certificate ID", "Who issued it", "One honest line"]
legend = ''.join(f'<div style="display:flex;gap:9px;align-items:center;font:500 12px/1.3 Inter;margin:0 0 {0 if i == 7 else 11}px">'
                 f'{num(i + 1, "flex:none")}<span>{t}</span></div>' for i, t in enumerate(items))
F.append({"name": "what-to-put", "h": 360, "glows": [[35, 50, 0.2, 440]], "layers": [
    {"type": "html", "x": 52, "y": 60, "html": cert(320, marks=True)},
    {"type": "card", "x": 404, "y": 34, "w": 186, "pad": 16, "html": legend},
]})

# course setup (real studio screen)
F.append({"name": "course-setup", "h": 350, "glows": [[55, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/courses-new-course", "crop": [296, 120, 642, 300], "x": 24, "y": 34, "w": 420},
    {"type": "window", "src": "studio/courses-new-course", "crop": [956, 170, 320, 290], "chrome": False, "x": 380, "y": 120, "w": 206, "z": 2},
    {"type": "pill", "text": "A title students will show", "x": 40, "y": 296, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Your banner", "x": 470, "y": 80, "icon": "check", "z": 3},
]})

# modules (real studio screen)
F.append({"name": "modules-completion", "h": 470, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/course-curriculum", "crop": [296, 320, 640, 640], "x": 60, "y": 20, "w": 430},
    {"type": "pill", "text": "A test as the last lesson", "x": 400, "y": 300, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Video, document, test, live class", "x": 330, "y": 62, "icon": "check", "z": 3},
]})

# branding (real studio + student screens)
F.append({"name": "brand-profile", "h": 410, "glows": [[50, 50, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/domain-list", "crop": [440, 206, 330, 96], "x": 30, "y": 130, "w": 360},
    {"type": "phone", "src": "student/home-m", "crop": [0, 640], "x": 386, "y": 34, "w": 200, "z": 2},
    {"type": "pill", "text": "Your own domain", "x": 40, "y": 70, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "The same name on your academy site", "x": 60, "y": 300, "icon": "check", "z": 3},
]})

# student side (real student screens + illustrative certificate)
F.append({"name": "student-side", "h": 430, "glows": [[50, 55, 0.22, 480]], "layers": [
    {"type": "phone", "src": "student/course-modules-m", "crop": [0, 760], "x": 34, "y": 30, "w": 190},
    {"type": "phone", "src": "student/course-enrolled-m", "crop": [80, 700], "x": 200, "y": 62, "w": 190, "z": 2},
    {"type": "html", "x": 382, "y": 150, "z": 3, "rot": 2, "html": cert(210)},
    {"type": "pill", "text": "Your progress, module by module", "x": 380, "y": 30, "tone": "blue", "z": 4},
    {"type": "pill", "text": "Issued on completion", "x": 430, "y": 96, "icon": "check", "z": 4},
    {"type": "pill", "text": "Download and share", "x": 440, "y": 360, "icon": "check", "z": 4},
]})

json.dump({"slug": SLUG, "figures": F}, open(P, 'w'), indent=1, ensure_ascii=False)
print('wrote', P, [f['name'] for f in F])
