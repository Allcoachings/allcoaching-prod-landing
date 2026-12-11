"""Builds figures/student-management-software-for-coaching-institutes.json for premium_figures.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'student-management-software-for-coaching-institutes'
P = os.path.join(HERE, SLUG + '.json')

CK = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
X = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#FDECEC;display:grid;place-items:center">'
     '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#D64545" stroke-width="1.7" '
     'stroke-linecap="round"/></svg></span>')
ARROW = ('<div style="width:40px;height:40px;border-radius:50%;background:#2B44FF;display:grid;place-items:center;'
         'box-shadow:0 8px 20px -6px rgba(43,68,255,.6)"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M3 8h10M9 4l4 4-4 4" '
         'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
SB = '#FBFAF3'


def row(icon, t, col='#151515', last=False):
    return (f'<div style="display:flex;gap:9px;align-items:center;font:500 12px/1.3 Inter;color:{col};'
            f'margin:0 0 {0 if last else 10}px">{icon}<span>{t}</span></div>')


def ey(t, col='#6B7080'):
    return (f'<div style="font:500 9px/1 JetBrains Mono,monospace;letter-spacing:.12em;text-transform:uppercase;'
            f'color:{col};margin-bottom:12px">{t}</div>')


F = []

# cover
F.append({"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Student management · coaching", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "One student list for your <span class=bl>coaching institute.</span>", "x": 56, "y": 92, "size": 38,
     "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Batches, who paid, who has access, and a login for every teacher.", "x": 56, "y": 236, "size": 14,
     "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/batches-attendance", "crop": [284, 40, 660, 420], "x": 400, "y": 70, "w": 440},
    {"type": "phone", "src": "student/my-library-m", "crop": [0, 700], "x": 372, "y": 186, "w": 170, "z": 3, "sb": SB}]})

# six parts
parts = [("Student list", "Name, phone, courses bought", False), ("Enrolment and access", "Who can open which course", True),
         ("Batches and timetable", "Days, time, attendance", False), ("Payments linked to students", "Every order: paid, pending, failed", True),
         ("Team roles", "A login for each teacher", False), ("Analytics", "Sales, growth and learning", False)]
L = []
for i, (t, s, blue) in enumerate(parts):
    c, r = i % 3, i // 3
    tone = "blue" if blue else ""
    nc = "rgba(255,255,255,.7)" if blue else "#2B44FF"
    sc = "rgba(255,255,255,.78)" if blue else "#6B7080"
    L.append({"type": "card", "tone": tone, "x": 24 + c * 190, "y": 28 + r * 128, "w": 178, "h": 116, "pad": 16, "html":
              f'<div style="font:500 9px/1 JetBrains Mono,monospace;color:{nc};letter-spacing:.08em;margin-bottom:12px">{i+1:02d}</div>'
              f'<div style="font:700 14px/1.2 Inter;letter-spacing:-.015em;margin-bottom:5px">{t}</div>'
              f'<div style="font:400 11px/1.35 Inter;color:{sc}">{s}</div>'})
L.append({"type": "text", "html": '<span style="display:inline-block;width:9px;height:9px;border-radius:3px;background:#2B44FF;margin-right:7px;vertical-align:-1px"></span>'
          'Blue = the two parts a general ERP or an Excel sheet usually cannot do.', "x": 24, "y": 302, "size": 11, "color": "#6B7080", "w": 560})
F.append({"name": "six-parts", "h": 336, "glows": [[50, 50, 0.16, 520]], "layers": L})

# excel vs one record
sheet = ('<div style="display:flex;align-items:center;gap:7px;font:600 10px/1 Inter;margin-bottom:10px">'
         '<span style="background:#1D7044;color:#fff;font:700 8px/1 Inter;padding:4px 5px;border-radius:4px">XLS</span>students_final_v3.xlsx</div>'
         + ''.join('<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:4px;margin-bottom:4px">'
                   + ''.join(f'<div style="height:9px;border-radius:2px;background:{"#E3E5EB" if k == 0 else "#F0F1F4"}"></div>' for _ in range(3))
                   + '</div>' for k in range(7)))
bub = lambda t, tm: ('<div style="background:#DCF8C6;border-radius:12px 12px 2px 12px;padding:8px 11px;font:500 11.5px/1.3 Inter;color:#151515;'
                     f'box-shadow:0 6px 16px -6px rgba(21,21,21,.25);white-space:nowrap">{t}<span style="font:400 8.5px Inter;color:#6B8A6B;margin-left:8px">{tm}</span></div>')
rec = (ey('One student record', '#2B44FF')
       + row(CK, 'One list of every student') + row(CK, 'Course access tied to payment') + row(CK, 'Batch, timetable, attendance')
       + row(CK, 'A login for each teacher') + row(CK, 'Sales and learning reports', last=True))
F.append({"name": "excel-vs-one-record", "h": 400, "glows": [[78, 50, 0.22, 380]], "layers": [
    {"type": "text", "font": "mono", "html": "Before · Excel and WhatsApp", "x": 30, "y": 28, "size": 9.5, "ls": "0.08em", "color": "#6B7080", "w": 260, "style": "text-transform:uppercase"},
    {"type": "text", "font": "mono", "html": "After · one record", "x": 346, "y": 28, "size": 9.5, "ls": "0.08em", "color": "#2B44FF", "w": 240, "style": "text-transform:uppercase"},
    {"type": "card", "x": 36, "y": 66, "w": 220, "pad": 14, "rot": -3, "html": sheet},
    {"type": "html", "x": 34, "y": 186, "z": 3, "html": bub('Who paid for which course?', '9:12 pm')},
    {"type": "html", "x": 84, "y": 230, "z": 3, "html": bub('Which batch is she in?', '9:14 pm')},
    {"type": "card", "x": 30, "y": 288, "w": 240, "pad": 14, "html": row(X, 'Old students still in group', '#6B7080') + row(X, 'Three copies of the sheet', '#6B7080')
     + row(X, 'One teacher has the list', '#6B7080', last=True)},
    {"type": "html", "x": 288, "y": 196, "z": 4, "html": ARROW},
    {"type": "card", "x": 340, "y": 66, "w": 244, "pad": 20, "html":
     '<div style="display:flex;align-items:center;gap:10px;margin-bottom:16px;padding-bottom:14px;border-bottom:1px solid #F0F1F4">'
     '<span style="width:34px;height:34px;border-radius:50%;background:#2B44FF;color:#fff;display:grid;place-items:center;font:700 13px Inter">S</span>'
     '<span><span style="display:block;font:700 13.5px/1.2 Inter">Student A</span><span style="font:400 10.5px/1.3 Inter;color:#8A8F9E">Sample student</span></span></div>' + rec},
]})

# ERP vs LMS
rows = [("Student list and contacts", "Yes", "Yes"), ("Sell a course online", "Rarely", "Yes"), ("Access opens after payment", "", "Yes"),
        ("Video, notes, online tests", "Add-on or none", "Yes"), ("Batches and class timetable", "Yes", "Often"), ("Attendance register", "Yes", "Often"),
        ("Teacher logins and roles", "Yes", "Yes"), ("Fee instalments and dues", "Yes", "Varies"), ("Transport, hostel, payroll", "Yes", "")]


def cell(v, blue):
    if not v:
        return '<span style="color:#C4C7D0;font:500 12px Inter">—</span>'
    if v == 'Yes':
        bg, col = ('#2B44FF', '#fff') if blue else ('#EDEEF2', '#151515')
        return f'<span style="display:inline-block;font:600 11px/1 Inter;padding:6px 11px;border-radius:12px;background:{bg};color:{col}">Yes</span>'
    return f'<span style="font:500 11.5px/1 Inter;color:#6B7080">{v}</span>'


G = 'display:grid;grid-template-columns:1fr 128px 178px;align-items:center'
h = (f'<div style="{G};padding:0 4px 14px;border-bottom:1px solid #ECEDF1">'
     '<span style="font:500 9px/1 JetBrains Mono,monospace;letter-spacing:.12em;color:#8A8F9E;text-transform:uppercase">What it covers</span>'
     '<span><span style="display:block;font:700 13px/1.2 Inter">School ERP</span><span style="font:400 10px Inter;color:#8A8F9E">Runs the campus</span></span>'
     '<span><span style="display:block;font:700 13px/1.2 Inter;color:#2B44FF">LMS / academy platform</span><span style="font:400 10px Inter;color:#8A8F9E">Sells and delivers courses</span></span></div>')
for i, (a, b, c) in enumerate(rows):
    h += (f'<div style="{G};padding:9px 4px;{"border-bottom:1px solid #F1F2F5" if i < len(rows) - 1 else ""}">'
          f'<span style="font:500 12.5px/1.3 Inter">{a}</span><span>{cell(b, False)}</span><span>{cell(c, True)}</span></div>')
h += ('<div style="padding:14px 4px 0;font:400 10.5px/1.45 Inter;color:#6B7080">Typical by category, illustrative. Coverage differs by product, so check each one. '
      'AllCoaching is an academy platform: it has batches, timetable and attendance; its feature list has no fee instalments, transport, hostel or payroll.</div>')
F.append({"name": "erp-vs-lms", "h": 556, "glows": [[50, 50, 0.16, 520]], "layers": [{"type": "card", "x": 28, "y": 28, "w": 554, "pad": 20, "html": h}]})

# create batch
F.append({"name": "create-batch", "h": 398, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/batches-create-course", "crop": [284, 88, 640, 445], "x": 22, "y": 24, "w": 400},
    {"type": "window", "src": "studio/batches-create-timetable", "crop": [290, 150, 750, 200], "chrome": False, "x": 186, "y": 262, "w": 404, "z": 2},
    {"type": "pill", "text": "Step 1 · the course", "x": 446, "y": 70, "tone": "white", "icon": "dot", "z": 3},
    {"type": "pill", "text": "Step 2 · the timetable", "x": 446, "y": 220, "tone": "blue", "icon": "check", "z": 3}]})

# attendance register
F.append({"name": "attendance-register", "h": 400, "glows": [[60, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/batches-attendance", "crop": [290, 300, 640, 420], "x": 22, "y": 34, "w": 420},
    {"type": "window", "src": "studio/batches-attendance", "crop": [1318, 312, 216, 32], "chrome": False, "x": 420, "y": 64, "w": 166, "z": 2},
    {"type": "window", "src": "studio/batches-attendance", "crop": [1330, 435, 206, 285], "chrome": False, "x": 426, "y": 116, "w": 160, "z": 2},
    {"type": "pill", "text": "Marked from time in the live class", "x": 40, "y": 350, "tone": "blue", "icon": "check", "z": 3}]})

# transactions
F.append({"name": "transactions", "h": 360, "glows": [[55, 50, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/transactions-list", "crop": [610, 195, 822, 282], "x": 34, "y": 70, "w": 546},
    {"type": "window", "src": "studio/transactions-list", "crop": [292, 152, 370, 36], "chrome": False, "x": 22, "y": 30, "w": 300, "z": 2},
    {"type": "window", "src": "studio/transactions-list", "crop": [1370, 18, 184, 40], "chrome": False, "x": 470, "y": 30, "w": 120, "z": 2},
    {"type": "pill", "text": "Payment status and access, side by side", "x": 160, "y": 314, "tone": "blue", "icon": "check", "z": 3}]})

# analytics money
F.append({"name": "analytics-money", "h": 404, "glows": [[60, 50, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/analytics-overview", "crop": [285, 525, 840, 395], "x": 22, "y": 36, "w": 380},
    {"type": "window", "src": "studio/analytics-overview", "crop": [1138, 522, 412, 400], "chrome": False, "x": 300, "y": 96, "w": 288, "z": 2},
    {"type": "pill", "text": "Gross sales down to your earnings", "x": 30, "y": 300, "tone": "blue", "icon": "check", "z": 3}]})

# course students tab, one row opened
F.append({"name": "analytics-growth", "h": 400, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/course-student-detail", "crop": [290, 478, 650, 300], "x": 22, "y": 30, "w": 420},
    {"type": "window", "src": "studio/course-student-detail", "crop": [1132, 576, 405, 196], "chrome": False, "x": 300, "y": 220, "w": 288, "z": 2},
    {"type": "pill", "text": "Progress, live classes and payment per student", "x": 22, "y": 352, "tone": "blue", "icon": "check", "z": 3}]})

# team roles: three role cards + seats by plan
L = []
for i, cx in enumerate([462, 806, 1150]):
    L.append({"type": "window", "src": "studio/team-roles", "crop": [cx, 446, 318, 236], "chrome": False, "x": 24 + i * 190, "y": 28, "w": 178})
# team seats are the same on yearly and monthly billing (owner, 11 Dec 2026): Starter 3, Growth 5, Pro 7
seats = [("3", "Starter", "yearly or monthly"), ("5", "Growth", "yearly or monthly"), ("7", "Pro", "yearly or monthly")]
cells = ''.join(f'<div style="text-align:center;padding:4px 0;{"border-left:1px solid #F0F1F4" if i else ""}">'
                f'<div style="font:700 26px/1 Inter;letter-spacing:-.03em;color:#2B44FF">{n}</div>'
                f'<div style="font:600 10.5px/1.2 Inter;margin-top:8px">{p}</div><div style="font:400 10px/1.2 Inter;color:#8A8F9E">{b}</div></div>'
                for i, (n, p, b) in enumerate(seats))
L.append({"type": "card", "x": 24, "y": 190, "w": 558, "pad": 18, "html": ey('Team seats by plan · you included')
          + f'<div style="display:grid;grid-template-columns:repeat(3,1fr)">{cells}</div>'})
F.append({"name": "team-roles", "h": 326, "glows": [[50, 40, 0.18, 520]], "layers": L})

# add a teacher
F.append({"name": "add-teacher", "h": 440, "glows": [[50, 50, 0.22, 460]], "layers": [
    {"type": "window", "src": "studio/team-invite", "crop": [540, 194, 520, 612], "chrome": False, "x": 52, "y": 26, "w": 330},
    {"type": "pill", "text": "They sign in with their number", "x": 372, "y": 138, "tone": "white", "icon": "check", "z": 3},
    {"type": "pill", "text": "Billing and payouts stay with you", "x": 366, "y": 312, "tone": "blue", "icon": "check", "z": 3}]})

# plans by team size
plans = [("Starter · yearly", "₹6,999 / year", "10%", "3", "No"), ("Growth · yearly", "₹12,999 / year", "7.5%", "5", "After 30 days"),
         ("Pro · yearly", "₹24,999 / year", "5%", "7", "After 30 days"), ("Starter · monthly", "₹3,999 / month", "0%", "3", "No"),
         ("Growth · monthly", "₹5,999 / month", "0%", "5", "After 30 days"), ("Pro · monthly", "₹7,999 / month", "0%", "7", "After 30 days")]
G = 'display:grid;grid-template-columns:1.2fr 1.15fr .85fr .85fr 1fr;align-items:center'
h = (f'<div style="{G};font:500 8.5px/1 JetBrains Mono,monospace;letter-spacing:.06em;color:#8A8F9E;text-transform:uppercase;padding:0 4px 12px;border-bottom:1px solid #ECEDF1">'
     '<span>Plan</span><span>Price</span><span>Fee per sale</span><span>Team seats</span><span>Own iOS app</span></div>')
for i, (a, b, c, d, e) in enumerate(plans):
    if i == 3:
        h += '<div style="height:8px;border-bottom:1px solid #ECEDF1;margin-bottom:0"></div>'
    pre, per = a.split(' · ')
    h += (f'<div style="{G};padding:11px 4px;{"border-bottom:1px solid #F1F2F5" if i not in (2, 5) else ""}">'
          f'<span style="font:700 12.5px/1.2 Inter">{pre} <span style="font-weight:400;color:#8A8F9E">· {per}</span></span>'
          f'<span style="font:600 12px/1 Inter">{b}</span><span style="font:500 12px/1 Inter;color:#6B7080">{c}</span>'
          f'<span><span style="display:inline-grid;place-items:center;min-width:30px;height:24px;padding:0 8px;border-radius:12px;font:700 12px/1 Inter;background:#2B44FF;color:#fff">{d}</span></span>'
          f'<span style="font:500 11.5px/1 Inter;color:{"#151515" if e != "No" else "#A0A4B0"}">{e}</span></div>')
h += ('<div style="padding:14px 4px 0;font:400 10.5px/1.5 Inter;color:#6B7080">Team seats include you, the Owner, and are the same on yearly and monthly. Prices exclude 18% GST; the yearly fee per sale is plus GST. '
      'Payment-gateway charges are separate. Unlimited students on every plan. 7-day free trial, no card needed.</div>')
F.append({"name": "plans-by-team-size", "h": 462, "glows": [[50, 50, 0.16, 520]], "layers": [{"type": "card", "x": 28, "y": 28, "w": 554, "pad": 20, "html": h}]})

# excel to studio: seven steps
steps = [("Clean the sheet", "One row per student"), ("List courses and batches", "Course is sold, batch is a group"), ("Create the courses", "In a 7-day free trial"),
         ("Bulk-import students", "From Excel or Google Sheet"), ("Create the batches", "Days, time, students"), ("Add your teachers", "Editor or Analyst role"),
         ("Move new admissions", "Checkout opens access")]
L = []
for i, (t, s) in enumerate(steps):
    c, r = i % 4, i // 4
    L.append({"type": "card", "x": 24 + c * 142, "y": 28 + r * 140, "w": 132, "h": 128, "pad": 14, "html":
              f'<div style="width:24px;height:24px;border-radius:50%;background:#EEF0FF;color:#2B44FF;display:grid;place-items:center;font:700 11px Inter;margin-bottom:12px">{i+1}</div>'
              f'<div style="font:700 12.5px/1.2 Inter;letter-spacing:-.01em;margin-bottom:4px">{t}</div><div style="font:400 10.5px/1.35 Inter;color:#6B7080">{s}</div>'})
L.append({"type": "card", "tone": "blue", "x": 24 + 3 * 142, "y": 28 + 140, "w": 132, "h": 128, "pad": 14, "html":
          '<div style="width:24px;height:24px;border-radius:50%;background:#fff;display:grid;place-items:center;margin-bottom:12px">'
          '<svg width="11" height="11" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
          '<div style="font:700 12.5px/1.2 Inter;margin-bottom:4px">One student list</div><div style="font:400 10.5px/1.35 Inter;color:rgba(255,255,255,.8)">One batch at a time</div>'})
F.append({"name": "excel-to-studio", "h": 324, "glows": [[50, 50, 0.16, 520]], "layers": L})

json.dump({"slug": SLUG, "figures": F}, open(P, 'w'), indent=1, ensure_ascii=False)
print('wrote', P)
