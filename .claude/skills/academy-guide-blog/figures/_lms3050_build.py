"""Premium figures for blog/is-an-lms-worth-it-with-30-to-50-students.
Run from this folder: python3 _lms3050_build.py, then
python3 ../scripts/premium_figures.py is-an-lms-worth-it-with-30-to-50-students.json
Words and numbers come from the claim-checked SVG figures and the article."""
import json

SLUG = 'is-an-lms-worth-it-with-30-to-50-students'
CK = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
CKW = CK.replace('#EEF0FF', 'rgba(255,255,255,.18)').replace('#2B44FF', '#fff')
DASH = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EFEFF2;display:grid;place-items:center">'
        '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 5h4" stroke="#8A8F9E" stroke-width="1.8" stroke-linecap="round"/></svg></span>')
XR = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#FDECEC;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#D64545" stroke-width="1.7" stroke-linecap="round"/></svg></span>')


def row(icon, t, col='#151515', mb=11, size=12.5):
    return (f'<div style="display:flex;gap:10px;align-items:center;font:500 {size}px/1.3 Inter;color:{col};margin:0 0 {mb}px">'
            f'{icon}<span>{t}</span></div>')


def ey(t, col='#6B7080'):
    return f'<div style="font:500 9px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;color:{col};margin-bottom:12px">{t}</div>'


F = {}

# cover
F['cover'] = {"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "LMS · 30 to 50 students", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Too early for <span class=bl>your own LMS?</span>", "x": 56, "y": 92, "size": 40, "weight": 700,
     "lh": 1.08, "ls": "-0.03em", "w": 330},
    {"type": "text", "html": "Start now or wait. What you sell decides it, not the head count.", "x": 56, "y": 200, "size": 14,
     "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 300},
    {"type": "window", "src": "studio/dashboard-home", "crop": [530, 104, 776, 424], "x": 410, "y": 62, "w": 440},
    {"type": "phone", "src": "student/course-buy-m", "crop": [60, 740], "x": 378, "y": 176, "w": 170, "z": 3}]}

# 1 start or wait
start = ["You already collect fees by UPI or link", "You sell a recorded course or test series",
         "Students outside your city want to join", "You want your own name on site and app"]
wait = ["You sell nothing online, and plan not to", "Fees are all cash, with dues to chase",
        "Nothing is recorded or written down yet", "The plan price would strain this month"]
F['start-or-wait'] = {"name": "start-or-wait", "h": 360, "glows": [[30, 50, 0.2, 420]], "layers": [
    {"type": "card", "tone": "blue", "x": 24, "y": 30, "w": 300, "h": 300, "pad": 22, "html":
        '<div style="font:500 9px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.7);margin-bottom:10px">One line is enough</div>'
        '<div style="font:700 30px/1 Inter;letter-spacing:-.03em;margin-bottom:24px">Start now</div>'
        + ''.join(row(CKW, t, '#fff', 14) for t in start)},
    {"type": "card", "x": 340, "y": 54, "w": 246, "h": 276, "pad": 20, "html":
        ey('Only if none on the left')
        + '<div style="font:700 26px/1 Inter;letter-spacing:-.03em;margin-bottom:20px;color:#151515">Wait</div>'
        + ''.join(row(DASH, t, '#6B7080', 12, 11.5) for t in wait)}]}

# 2 student checkout
F['student-checkout'] = {"name": "student-checkout", "h": 490, "glows": [[50, 55, 0.22, 460]], "layers": [
    {"type": "phone", "src": "student/home-m", "crop": [0, 700], "x": 150, "y": 34, "w": 205},
    {"type": "phone", "src": "student/course-buy-m", "crop": [60, 740], "x": 345, "y": 62, "w": 205, "z": 2},
    {"type": "pill", "text": "Your academy, your name", "x": 24, "y": 84, "z": 3},
    {"type": "pill", "text": "Your price, MRP struck through", "x": 112, "y": 412, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "UPI, cards, net banking or wallets", "x": 24, "y": 290, "icon": "check", "z": 3}]}

# 3 course price
F['course-price'] = {"name": "course-price", "h": 400, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/courses-new-course", "crop": [306, 112, 632, 244], "x": 22, "y": 28, "w": 410},
    {"type": "window", "src": "studio/courses-new-course", "crop": [324, 672, 614, 136], "chrome": False, "x": 60, "y": 236, "w": 410, "z": 2},
    {"type": "window", "src": "studio/courses-new-course", "crop": [956, 756, 320, 108], "chrome": False, "x": 398, "y": 100, "w": 200, "z": 3},
    {"type": "pill", "text": "Course page and checkout, made for you", "x": 300, "y": 56, "tone": "blue", "icon": "check", "z": 4},
    {"type": "pill", "text": "Your price and an optional MRP", "x": 74, "y": 352, "icon": "check", "z": 4}]}

# 4 test setup
F['test-setup'] = {"name": "test-setup", "h": 420, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/tests-new-test", "crop": [324, 424, 634, 300], "x": 22, "y": 40, "w": 400},
    {"type": "window", "src": "studio/tests-editor-rules", "crop": [976, 106, 300, 450], "chrome": False, "x": 386, "y": 70, "w": 200, "z": 2},
    {"type": "pill", "text": "Upload a Word or CSV paper", "x": 40, "y": 330, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Time, marks, minus marks, attempts", "x": 330, "y": 30, "icon": "check", "z": 3}]}

# 5 student test
F['student-test'] = {"name": "student-test", "h": 420, "glows": [[50, 55, 0.22, 460]], "layers": [
    {"type": "phone", "src": "student/test-runner-m", "crop": [0, 760], "x": 178, "y": 34, "w": 205},
    {"type": "phone", "src": "student/test-result-m", "crop": [80, 700], "x": 382, "y": 66, "w": 205, "z": 2},
    {"type": "pill", "text": "Live countdown", "x": 22, "y": 66, "tone": "blue", "z": 3},
    {"type": "pill", "text": "+2 right · −0.5 wrong", "x": 14, "y": 114, "z": 3},
    {"type": "pill", "text": "Rank and percentile on submit", "x": 250, "y": 372, "icon": "check", "z": 3}]}

# 6 cost small
cost = [("Nothing yet", "no sales", "₹6,999", "₹12,999", "₹47,988", 0),
        ("₹5,000", "₹60,000 a year", "₹12,999", "₹17,499", "₹47,988", 0),
        ("₹10,000", "₹1,20,000 a year", "₹18,999", "₹21,999", "₹47,988", 0),
        ("₹15,000", "₹1,80,000 a year", "₹24,999", "₹26,499", "₹47,988", 0),
        ("₹25,000", "₹3,00,000 a year", "₹36,999", "₹35,499", "₹47,988", 1),
        ("₹40,000", "₹4,80,000 a year", "₹54,999", "₹48,999", "₹47,988", 2),
        ("₹60,000", "₹7,20,000 a year", "₹78,999", "₹66,999", "₹47,988", 2)]
G = 'display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;align-items:center'
h = (f'<div style="{G};padding:0 4px 12px;border-bottom:1px solid #ECEDF1">'
     '<span style="font:500 9px/1.3 JetBrains Mono;letter-spacing:.1em;color:#8A8F9E;text-transform:uppercase">Sold a month</span>'
     + ''.join(f'<span style="text-align:right"><span style="display:block;font:700 12px/1.2 Inter;color:#151515">{a}</span>'
               f'<span style="display:block;font:400 10px/1.3 Inter;color:#6B7080;margin-top:3px">{b}</span></span>'
               for a, b in [("Starter yearly", "₹6,999 + 10%"), ("Growth yearly", "₹12,999 + 7.5%"), ("Starter monthly", "₹3,999 × 12, 0%")])
     + '</div>')


def cell(v, on):
    if on:
        return (f'<span style="text-align:right"><span style="display:inline-block;font:700 12px/1 Inter;padding:6px 9px;border-radius:11px;'
                f'background:#2B44FF;color:#fff">{v}</span></span>')
    return f'<span style="text-align:right;font:500 12px/1 Inter;color:#3A3D46;padding-right:9px">{v}</span>'


for i, (a, b, s, g, m, best) in enumerate(cost):
    h += (f'<div style="{G};padding:9px 4px;{"border-bottom:1px solid #F1F2F5" if i < 6 else ""}">'
          f'<span><span style="display:block;font:600 12.5px/1.2 Inter">{a}</span>'
          f'<span style="display:block;font:400 10px/1.3 Inter;color:#8A8F9E;margin-top:2px">{b}</span></span>'
          + cell(s, best == 0) + cell(g, best == 1) + cell(m, best == 2) + '</div>')
h += ('<div style="padding:12px 4px 0;font:400 10.5px/1.45 Inter;color:#6B7080">Cost for a year. Illustrative. Blue = lowest cost in that row. '
      'Before 18% GST and payment-gateway charges; the yearly platform fee is plus GST.</div>')
F['cost-small'] = {"name": "cost-small", "h": 500, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 26, "w": 554, "pad": 20, "html": h}]}

# 7 per student
ps = [("30", "₹45,000", "₹5,40,000", "₹60,999", "₹133", "8.9%"),
      ("40", "₹60,000", "₹7,20,000", "₹78,999", "₹100", "6.7%"),
      ("50", "₹75,000", "₹9,00,000", "₹96,999", "₹80", "5.3%")]
L = []
for i, (n, mo, yr, sy, per, pct) in enumerate(ps):
    L.append({"type": "card", "x": 24 + i * 190, "y": 28, "w": 178, "h": 268, "pad": 16, "tone": "blue" if i == 1 else "", "html":
              f'<div style="font:500 9px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;opacity:.65;margin-bottom:8px">{n} students</div>'
              f'<div style="font:400 10.5px/1.45 Inter;opacity:.75;margin-bottom:16px">{mo} a month<br>{yr} in a year</div>'
              f'<div style="font:700 40px/1 Inter;letter-spacing:-.04em">{per}</div>'
              f'<div style="font:500 11px/1.3 Inter;opacity:.8;margin:6px 0 18px">a student, a month, on Starter monthly</div>'
              f'<div style="border-top:1px solid {"rgba(255,255,255,.22)" if i == 1 else "#ECEDF1"};padding-top:12px;font:400 10px/1.6 Inter">'
              f'<div style="display:flex;justify-content:space-between"><span style="opacity:.75">Starter monthly, 0%</span><b>₹47,988</b></div>'
              f'<div style="display:flex;justify-content:space-between"><span style="opacity:.75">Starter yearly + 10%</span><b>{sy}</b></div>'
              f'<div style="display:flex;justify-content:space-between;margin-top:6px"><span style="opacity:.75">Share of fees</span><b>{pct}</b></div></div>'})
L.append({"type": "text", "html": "Illustrative: each student pays ₹1,500 a month through your academy checkout, for 12 months. "
          "Above about ₹39,000 of sales a month, Starter monthly costs less. Before 18% GST and payment-gateway charges; fees taken in cash stay outside the checkout.",
          "x": 28, "y": 312, "w": 554, "size": 10.5, "lh": 1.5, "color": "#6B7080"})
F['per-student'] = {"name": "per-student", "h": 372, "glows": [[50, 45, 0.18, 520]], "layers": L}

# 8 get paid
F['get-paid'] = {"name": "get-paid", "h": 370, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/payments-get-paid", "crop": [440, 36, 650, 420], "x": 22, "y": 30, "w": 440},
    {"type": "window", "src": "studio/payments-get-paid", "crop": [1290, 224, 184, 64], "chrome": False, "x": 372, "y": 176, "w": 156, "z": 2},
    {"type": "pill", "text": "Each sale goes to your bank", "x": 360, "y": 318, "tone": "blue", "icon": "check", "z": 3}]}

# 9 which fits
rows = [("Nothing sold online, no plan to", "Wait", "WhatsApp and a sheet are enough"),
        ("Selling a course or test series, under about ₹20,000 a month", "Starter yearly", "₹6,999 a year + 10% per sale"),
        ("Want your own site and Android app first, sales still small", "Starter yearly", "₹6,999 a year + 10% per sale"),
        ("Online sales of about ₹20,000 to ₹39,000 a month", "Growth yearly", "₹12,999 a year + 7.5% per sale"),
        ("All fees through the academy, above about ₹39,000 a month", "Starter monthly", "₹3,999 a month, 0% commission"),
        ("Need your own iOS app, sales under about ₹40,000 a month", "Growth yearly", "₹12,999 a year + 7.5%, iOS after 30 days")]
GG = 'display:grid;grid-template-columns:1fr 112px 172px;gap:10px;align-items:center'
h = (f'<div style="{GG};font:500 9px/1 JetBrains Mono;letter-spacing:.12em;color:#8A8F9E;text-transform:uppercase;padding:0 4px 12px;border-bottom:1px solid #ECEDF1">'
     '<span>Your situation</span><span>Pick</span><span style="text-align:right">Price</span></div>')
for i, (a, b, c) in enumerate(rows):
    st = ("background:#2B44FF;color:#fff" if i in (1, 2) else "background:#F1F2F6;color:#6B7080" if b == 'Wait' else "background:#F1F2F6;color:#151515")
    h += (f'<div style="{GG};padding:11px 4px;{"border-bottom:1px solid #F1F2F5" if i < 5 else ""}">'
          f'<span style="font:500 12px/1.35 Inter">{a}</span>'
          f'<span><span style="display:inline-block;font:600 11px/1 Inter;padding:6px 10px;border-radius:12px;{st}">{b}</span></span>'
          f'<span style="text-align:right;font:500 11px/1.35 Inter;color:#3A3D46">{c}</span></div>')
h += ('<div style="padding:14px 4px 0;font:400 10.5px/1.45 Inter;color:#6B7080">Approximate, before 18% GST and payment-gateway charges. '
      'The yearly platform fee is plus GST.</div>')
F['which-fits'] = {"name": "which-fits", "h": 480, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 26, "w": 554, "pad": 20, "html": h}]}

# 10 starter yearly
also = ["3 team seats, you included", "Courses, PDF notes and test series", "Android app on your own Play Console",
        "YouTube Live and Zoom classes: unlimited", "Storage can be extended"]
F['starter-yearly'] = {"name": "starter-yearly", "h": 530, "glows": [[35, 50, 0.22, 480]], "layers": [
    # crop ends above the card's "1 team seat" line: the screenshot predates 11 Dec 2026, when Starter went to 3 seats
    {"type": "window", "src": "studio/plan-picker-yearly", "crop": [456, 212, 330, 570], "x": 30, "y": 28, "w": 252},
    {"type": "card", "x": 304, "y": 116, "w": 278, "pad": 20, "html":
        ey('Also true on Starter')
        + ''.join(row(CK, t, '#151515', 12, 12) for t in also)
        + '<div style="border-top:1px solid #ECEDF1;margin:16px 0 14px"></div>'
        + row(XR, 'No iOS app on Starter', '#6B7080', 10, 12)
        + '<div style="font:400 10.5px/1.45 Inter;color:#6B7080;margin-top:6px">With GST: about ₹8,259 a year.</div>'},
    {"type": "pill", "text": "Starter · Yearly", "x": 304, "y": 66, "tone": "blue", "z": 3}]}

# 11 trial week
days = [("Day 1", "Start the trial", "Name, logo, free address"), ("Day 2", "Add one paid thing", "A course or a test series"),
        ("Day 3", "Set up Get paid", "Add your bank account"), ("Day 4", "Invite five students", "Share the course link"),
        ("Day 5–6", "Run one class or test", "Watch what they open"), ("Day 7", "Count and decide", "Would ten of them pay?")]
L = []
for i, (d, t, s) in enumerate(days):
    c, r = i % 3, i // 3
    last = i == 5
    L.append({"type": "card", "x": 24 + c * 190, "y": 26 + r * 106, "w": 178, "h": 92, "pad": 15, "tone": "blue" if last else "", "html":
              f'<div style="font:500 9px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;color:{"rgba(255,255,255,.7)" if last else "#2B44FF"};margin-bottom:12px">{d}</div>'
              f'<div style="font:700 14px/1.2 Inter;letter-spacing:-.01em;margin-bottom:5px">{t}</div>'
              f'<div style="font:400 11px/1.35 Inter;color:{"rgba(255,255,255,.8)" if last else "#6B7080"}">{s}</div>'})
L.append({"type": "text", "html": "7-day free trial, no card. A trial is not a free plan: after day 7 the academy needs a paid plan to stay live.",
          "x": 28, "y": 250, "w": 554, "size": 10.5, "lh": 1.5, "color": "#6B7080"})
F['trial-week'] = {"name": "trial-week", "h": 288, "glows": [[70, 60, 0.18, 480]], "layers": L}

order = ['cover', 'start-or-wait', 'student-checkout', 'course-price', 'test-setup', 'student-test', 'cost-small', 'per-student',
         'get-paid', 'which-fits', 'starter-yearly', 'trial-week']
json.dump({"slug": SLUG, "figures": [F[n] for n in order]}, open(SLUG + '.json', 'w'), indent=1, ensure_ascii=False)
print('wrote', SLUG + '.json')
