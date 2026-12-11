"""Premium figures for blog/separate-teacher-logins-for-coaching-institute.
Run from this folder: python3 _teamlogins_build.py, then
python3 ../scripts/premium_figures.py separate-teacher-logins-for-coaching-institute.json
Words and numbers come from the claim-checked SVG figures and the article.
Team seats: Starter 3, Growth 5, Pro 7, the same on yearly and monthly, owner included (owner, 11 Dec 2026).
Roles: Owner, Editor, Analyst."""
import json

SLUG = 'separate-teacher-logins-for-coaching-institute'
CK = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
XR = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#FDECEC;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M3 3l4 4M7 3l-4 4" stroke="#D64545" stroke-width="1.7" stroke-linecap="round"/></svg></span>')
LOCK = ('<span style="flex:none;width:30px;height:30px;border-radius:9px;background:#151515;display:grid;place-items:center">'
        '<svg width="13" height="13" viewBox="0 0 14 14"><rect x="2.5" y="6" width="9" height="6.5" rx="1.6" fill="#fff"/>'
        '<path d="M4.6 6V4.4a2.4 2.4 0 014.8 0V6" fill="none" stroke="#fff" stroke-width="1.5"/></svg></span>')


def row(icon, t, col='#151515', mb=11, size=12.5):
    return (f'<div style="display:flex;gap:10px;align-items:center;font:500 {size}px/1.3 Inter;color:{col};margin:0 0 {mb}px">'
            f'{icon}<span>{t}</span></div>')


def ey(t, col='#6B7080', mb=12):
    return f'<div style="font:500 9px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;color:{col};margin-bottom:{mb}px">{t}</div>'


F = {}

# cover
F['cover'] = {"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Teacher logins · coaching", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "A separate login <span class=bl>for every teacher.</span>", "x": 56, "y": 92, "size": 38, "weight": 700,
     "lh": 1.08, "ls": "-0.03em", "w": 330},
    {"type": "text", "html": "They upload classes and tests. Plan, billing and payouts stay with you.", "x": 56, "y": 196, "size": 14,
     "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 300},
    {"type": "window", "src": "studio/team-roles", "crop": [440, 40, 1040, 340], "x": 410, "y": 62, "w": 440},
    {"type": "window", "src": "studio/team-invite", "crop": [556, 442, 488, 260], "chrome": False, "x": 392, "y": 236, "w": 270, "z": 3}]}

# 1 shared password vs logins
bad = ["Everyone sees the payouts", "Who deleted that test?", "Teacher left, still logged in",
       "OTP goes to your phone", "Password on a WhatsApp group"]
good = ["Each teacher signs in as themselves", "A role decides what they can do", "Plan, billing, payouts: Owner only",
        "Only the Owner adds people", "Remove one person, others stay"]
F['shared-password-vs-logins'] = {"name": "shared-password-vs-logins", "h": 340, "glows": [[75, 50, 0.22, 420]], "layers": [
    {"type": "card", "x": 24, "y": 44, "w": 250, "h": 262, "pad": 20, "rot": -2, "html":
        ey('One shared password')
        + '<div style="display:flex;align-items:center;gap:8px;background:#F3F4F7;border-radius:10px;padding:10px 12px;margin-bottom:18px">'
          '<span style="font:600 11px/1 Inter;color:#6B7080">Password</span>'
          '<span style="font:700 14px/1 JetBrains Mono;letter-spacing:.2em;color:#151515">••••••••</span></div>'
        + ''.join(row(XR, t, '#6B7080', 10, 12) for t in bad)},
    {"type": "html", "x": 282, "y": 156, "z": 4, "html": '<div style="width:40px;height:40px;border-radius:50%;background:#2B44FF;display:grid;place-items:center;box-shadow:0 8px 20px -6px rgba(43,68,255,.6)"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'},
    {"type": "card", "x": 330, "y": 30, "w": 256, "h": 280, "pad": 20, "html":
        ey('A login for each person', '#2B44FF')
        + '<div style="display:flex;gap:6px;margin-bottom:18px">'
        + ''.join(f'<span style="font:600 10.5px/1 Inter;padding:6px 9px;border-radius:11px;{st}">{r}</span>'
                  for r, st in [("Owner", "background:#151515;color:#fff"), ("Editor", "background:#2B44FF;color:#fff"),
                                ("Analyst", "background:#F1F2F6;color:#151515")])
        + '</div>' + ''.join(row(CK, t, '#151515', 10, 12) for t in good)}]}

# 2 team roles
F['team-roles'] = {"name": "team-roles", "h": 380, "glows": [[50, 55, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/team-roles", "crop": [800, 436, 331, 308], "chrome": False, "x": 24, "y": 70, "w": 278},
    {"type": "window", "src": "studio/team-roles", "crop": [1144, 436, 331, 308], "chrome": False, "x": 308, "y": 70, "w": 278},
    {"type": "pill", "text": "Owner · can do everything · that is you", "x": 24, "y": 22, "tone": "dark", "icon": "dot", "z": 3},
    {"type": "pill", "text": "Your teachers", "x": 190, "y": 340, "tone": "blue", "z": 3},
    {"type": "pill", "text": "Accountant or partner", "x": 400, "y": 340, "z": 3}]}

# 3 editor work
F['editor-work'] = {"name": "editor-work", "h": 470, "glows": [[60, 50, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/course-curriculum", "crop": [292, 318, 652, 356], "x": 22, "y": 40, "w": 410},
    {"type": "window", "src": "studio/tests-editor-questions", "crop": [318, 436, 644, 336], "chrome": False, "x": 236, "y": 250, "w": 352, "z": 2},
    {"type": "pill", "text": "Videos, documents and tests in modules", "x": 300, "y": 20, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Questions from a Word or CSV file", "x": 24, "y": 420, "icon": "check", "z": 3}]}

# 4 owner keeps
keeps = [("Plan", "Which plan, and changing it"), ("Billing", "What you pay AllCoaching"),
         ("Payouts", "Student money to your bank"), ("People", "Adding and removing logins")]
F['owner-keeps'] = {"name": "owner-keeps", "h": 360, "glows": [[40, 50, 0.2, 480]], "layers": [
    {"type": "window", "src": "studio/payouts", "crop": [438, 40, 660, 390], "x": 22, "y": 30, "w": 360},
    {"type": "card", "x": 340, "y": 70, "w": 246, "pad": 18, "z": 2, "html":
        ey('Owner only')
        + ''.join(f'<div style="display:flex;gap:11px;align-items:center;margin:0 0 {0 if i == 3 else 13}px">{LOCK}'
                  f'<span><span style="display:block;font:700 13px/1.2 Inter">{a}</span>'
                  f'<span style="display:block;font:400 10.5px/1.3 Inter;color:#6B7080">{b}</span></span></div>'
                  for i, (a, b) in enumerate(keeps))},
    {"type": "pill", "text": "Editors and Analysts cannot open these", "x": 300, "y": 312, "tone": "blue", "icon": "check", "z": 3}]}

# 5 seats by team size
rows = [("You + 1 or 2 teachers", "2 to 3", "Starter yearly", "₹6,999 / yr + 10%", 0), ("You + 4 teachers", "5", "Growth monthly", "₹5,999 / mo, 0%", 1),
        ("You + 4, low sales", "5", "Growth yearly", "₹12,999 / yr + 7.5%", 0), ("You + 5 or 6 people", "6 to 7", "Pro monthly", "₹7,999 / mo, 0%", 1),
        ("You + 5–6, low sales", "6 to 7", "Pro yearly", "₹24,999 / yr + 5%", 0), ("You + 7 or more", "8+", "Ask AllCoaching first", "contact@allcoaching.in", 0)]
GG = 'display:grid;grid-template-columns:1fr 74px 132px 128px;gap:8px;align-items:center'
h = (f'<div style="{GG};font:500 9px/1 JetBrains Mono;letter-spacing:.12em;color:#8A8F9E;text-transform:uppercase;padding:0 8px 12px;border-bottom:1px solid #ECEDF1">'
     '<span>Who needs a login</span><span>Seats</span><span>Plan that fits</span><span style="text-align:right">Price</span></div>')
for i, (a, s, p, pr, hl) in enumerate(rows):
    h += (f'<div style="{GG};padding:12px 8px;border-radius:10px;margin-top:4px;{"background:#EEF0FF" if hl else ""}">'
          f'<span style="font:600 12.5px/1.3 Inter">{a}</span>'
          f'<span style="font:700 15px/1 Inter;color:#2B44FF;letter-spacing:-.02em">{s}</span>'
          f'<span><span style="display:inline-block;font:600 11px/1 Inter;padding:6px 10px;border-radius:12px;'
          f'{"background:#2B44FF;color:#fff" if hl else "background:#F1F2F6;color:#151515"}">{p}</span></span>'
          f'<span style="text-align:right;font:500 11.5px/1.3 Inter;color:#3A3D46">{pr}</span></div>')
h += ('<div style="padding:14px 8px 0;font:400 10.5px/1.45 Inter;color:#6B7080">Seats include you, the Owner: Starter 3, Growth 5, Pro 7, yearly or monthly. '
      'Blue = an institute with 4 to 6 teachers. Prices exclude 18% GST; the yearly fee per sale is plus GST.</div>')
F['seats-by-team-size'] = {"name": "seats-by-team-size", "h": 460, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 26, "w": 554, "pad": 20, "html": h}]}

# 6 seats in use
F['seats-in-use'] = {"name": "seats-in-use", "h": 390, "glows": [[65, 55, 0.22, 480]], "layers": [
    # Team screen, People list (Owner + one Editor). Cropped at x 1367 (crop [440, 128, 927, 250]) so the screenshot's old "2 of 3 seats used"
    # counter (a 3-seat Growth limit, before seats changed on 11 Dec 2026) is not shown.
    {"type": "window", "src": "studio/team-roles", "crop": [440, 128, 927, 250], "x": 22, "y": 30, "w": 460},
    {"type": "window", "src": "studio/plan-usage", "crop": [455, 172, 540, 270], "chrome": False, "x": 270, "y": 186, "w": 318, "z": 2},
    {"type": "pill", "text": "Each teacher uses one team seat", "x": 30, "y": 214, "tone": "blue", "icon": "check", "z": 3}]}

# 7 who gets which role
people = [("Institute owner", "Owner", "Everything, only one"), ("Subject teachers", "Editor", "Courses, videos, PDFs, tests"),
          ("Academic head", "Editor", "Checks and edits content"), ("Content or typing staff", "Editor", "Uploads for teachers"),
          ("Accountant", "Analyst", "Sees analytics and sales"), ("Partner or investor", "Analyst", "Views, changes nothing")]
ST = {"Owner": "background:#151515;color:#fff", "Editor": "background:#2B44FF;color:#fff", "Analyst": "background:#F1F2F6;color:#151515"}
G3 = 'display:grid;grid-template-columns:1fr 92px 1fr;gap:10px;align-items:center'
h = (f'<div style="{G3};font:500 9px/1 JetBrains Mono;letter-spacing:.12em;color:#8A8F9E;text-transform:uppercase;padding:0 4px 12px;border-bottom:1px solid #ECEDF1">'
     '<span>Person</span><span>Role</span><span>What they do</span></div>')
for i, (a, r, w) in enumerate(people):
    h += (f'<div style="{G3};padding:12px 4px;{"border-bottom:1px solid #F1F2F5" if i < 5 else ""}">'
          f'<span style="font:600 12.5px/1.3 Inter">{a}</span>'
          f'<span><span style="display:inline-block;font:600 11px/1 Inter;padding:6px 10px;border-radius:12px;{ST[r]}">{r}</span></span>'
          f'<span style="font:400 11.5px/1.3 Inter;color:#3A3D46">{w}</span></div>')
h += ('<div style="padding:14px 4px 0;font:400 10.5px/1.45 Inter;color:#6B7080">Illustrative: owner, five teachers, one accountant = 7 seats, the most on any plan (Pro). '
      'Every Editor and Analyst uses one team seat.</div>')
F['who-gets-which-role'] = {"name": "who-gets-which-role", "h": 440, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 26, "w": 554, "pad": 20, "html": h}]}

# 8 add teacher
F['add-teacher'] = {"name": "add-teacher", "h": 440, "glows": [[45, 50, 0.22, 480]], "layers": [
    {"type": "window", "src": "studio/team-invite", "crop": [548, 206, 504, 530], "x": 30, "y": 26, "w": 360},
    {"type": "pill", "text": "Phone number or email", "x": 404, "y": 120, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Billing stays with you", "x": 410, "y": 330, "z": 3, "icon": "check"}]}

# 9 remove teacher
F['remove-teacher'] = {"name": "remove-teacher", "h": 330, "glows": [[65, 55, 0.22, 480]], "layers": [
    {"type": "window", "src": "studio/team-roles", "crop": [440, 40, 680, 350], "x": 22, "y": 26, "w": 400},
    {"type": "window", "src": "studio/team-roles", "crop": [1156, 258, 314, 54], "chrome": False, "x": 300, "y": 176, "w": 290, "z": 2},
    {"type": "pill", "text": "Access ends straight away", "x": 380, "y": 130, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "Other logins stay", "x": 420, "y": 250, "z": 3, "icon": "check"}]}

order = ['cover', 'shared-password-vs-logins', 'team-roles', 'editor-work', 'owner-keeps', 'seats-by-team-size', 'seats-in-use',
         'who-gets-which-role', 'add-teacher', 'remove-teacher']
json.dump({"slug": SLUG, "figures": [F[n] for n in order]}, open(SLUG + '.json', 'w'), indent=1, ensure_ascii=False)
print('wrote', SLUG + '.json')
