"""Builds figures/what-happens-to-students-and-data-if-you-leave-lms.json for premium_figures.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'what-happens-to-students-and-data-if-you-leave-lms'
P = os.path.join(HERE, SLUG + '.json')

CK = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#EEF0FF;display:grid;place-items:center">'
      '<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 5.2l2 2L8 3" fill="none" stroke="#2B44FF" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
DOT = ('<span style="flex:none;width:18px;height:18px;border-radius:50%;background:#F1F2F5;display:grid;place-items:center">'
       '<span style="width:6px;height:6px;border-radius:50%;background:#A0A4B0"></span></span>')
SB = '#FBFAF3'


def ey(t, col='#6B7080'):
    return (f'<div style="font:500 9px/1 JetBrains Mono,monospace;letter-spacing:.12em;text-transform:uppercase;'
            f'color:{col};margin-bottom:14px">{t}</div>')


def item(icon, t, s, last=False, tc='#151515'):
    return (f'<div style="display:flex;gap:10px;align-items:flex-start;margin:0 0 {0 if last else 13}px">{icon}'
            f'<span><span style="display:block;font:700 12.5px/1.25 Inter;color:{tc}">{t}</span>'
            f'<span style="display:block;font:400 10.5px/1.35 Inter;color:#6B7080;margin-top:2px">{s}</span></span></div>')


F = []

# cover
F.append({"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "Leaving an LMS · exit checks", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Before you sign up, ask <span class=bl>how you leave.</span>", "x": 56, "y": 92, "size": 38,
     "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 320},
    {"type": "text", "html": "Students, videos, payments, domain and app: what goes with you, and what does not.", "x": 56, "y": 236,
     "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 290},
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [284, 186, 660, 420], "x": 400, "y": 70, "w": 440},
    {"type": "phone", "src": "student/my-library-m", "crop": [0, 700], "x": 372, "y": 186, "w": 170, "z": 3, "sb": SB}]})

# what goes with you
go = [("Student list", "Names, phone numbers, emails, enrolments"), ("Payment records", "Orders, invoices, payout statements"),
      ("Your original files", "Videos, PDFs and question sheets you made"), ("Your domain", "If it is registered in your name"),
      ("Your app listing", "If it is on your own developer account"), ("Your direct channels", "YouTube, WhatsApp, Telegram, email list")]
stay = [("The platform software", "The studio, player and app code"), ("Student logins", "Passwords and sessions do not move"),
        ("Progress inside the platform", "Watch history and attempts, unless exported"), ("A free sub-address", "yourname.platform.in belongs to the platform"),
        ("An app on their account", "Listing, reviews and installs stay with them"), ("Protected video copies", "Encrypted streams are not your master files")]
F.append({"name": "what-goes-with-you", "h": 420, "glows": [[30, 50, 0.2, 420]], "layers": [
    {"type": "card", "x": 24, "y": 28, "w": 274, "pad": 20, "html": ey('Normally goes with you', '#2B44FF')
     + ''.join(item(CK, t, s, i == 5) for i, (t, s) in enumerate(go))},
    {"type": "card", "x": 312, "y": 28, "w": 274, "pad": 20, "style": "background:#FAFAFB", "html": ey('Normally stays behind')
     + ''.join(item(DOT, t, s, i == 5, '#4A4E5A') for i, (t, s) in enumerate(stay))},
    {"type": "text", "html": "A general picture, not any one platform's terms. Ask each platform in writing.", "x": 24, "y": 388,
     "size": 11, "color": "#6B7080", "w": 560}]})

# eight exit questions
qs = [("Student list", "Can I export every student with phone and email?"), ("Payment records", "Can I download every order, invoice and payout?"),
      ("Domain", "Whose name is the domain registered in?"), ("App listing", "Whose developer account publishes the app?"),
      ("Uploaded videos", "What happens to them after I stop?"), ("Notice and grace", "How many days do I get before deletion?"),
      ("Contract length", "Can I stop any month, or is it a fixed term?"), ("Refund terms", "What is refunded if I leave part-way?")]
L = []
for i, (t, s) in enumerate(qs):
    c, r = i % 4, i // 4
    blue = i in (2, 3)
    L.append({"type": "card", "tone": "blue" if blue else "", "x": 24 + c * 142, "y": 28 + r * 150, "w": 132, "h": 138, "pad": 14, "html":
              f'<div style="font:700 22px/1 Inter;letter-spacing:-.03em;color:{"#fff" if blue else "#2B44FF"};margin-bottom:14px">{i+1}</div>'
              f'<div style="font:700 12.5px/1.2 Inter;margin-bottom:5px">{t}</div>'
              f'<div style="font:400 10.5px/1.35 Inter;color:{"rgba(255,255,255,.8)" if blue else "#6B7080"}">{s}</div>'})
L.append({"type": "text", "html": '<span style="display:inline-block;width:9px;height:9px;border-radius:3px;background:#2B44FF;margin-right:7px;vertical-align:-1px"></span>'
          'Questions 3 and 4 decide who really owns the address and the app. Ask for the answers in writing, with a link to the terms page.',
          "x": 24, "y": 336, "size": 11, "lh": 1.45, "color": "#6B7080", "w": 560})
F.append({"name": "eight-exit-questions", "h": 380, "glows": [[50, 45, 0.16, 520]], "layers": L})

# domain
F.append({"name": "domain-in-your-name", "h": 330, "glows": [[55, 50, 0.2, 480]], "layers": [
    {"type": "window", "src": "studio/domain-list", "crop": [410, 82, 846, 244], "x": 24, "y": 30, "w": 562},
    {"type": "pill", "text": "Your domain: bought by you, from any registrar", "x": 40, "y": 236, "tone": "blue", "icon": "check", "z": 3},
    {"type": "pill", "text": "The free address stays with the platform", "x": 300, "y": 276, "icon": "dot", "z": 3}]})

# app listing account
F.append({"name": "app-listing-account", "h": 420, "glows": [[55, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/app-google-play-steps", "crop": [432, 100, 662, 500], "x": 22, "y": 30, "w": 404},
    {"type": "window", "src": "studio/app-google-play-steps", "crop": [1113, 48, 340, 490], "chrome": False, "x": 434, "y": 78, "w": 154, "z": 2},
    {"type": "pill", "text": "Listing in your own Play Console", "x": 40, "y": 372, "tone": "blue", "icon": "check", "z": 3}]})

# day-one backup kit
IC = {
    'files': '<path d="M3 5.5h4l1.5 1.5H13v5.5H3z"/>',
    'sheet': '<rect x="3" y="3" width="10" height="10" rx="1.5"/><path d="M3 6.5h10M3 9.5h10M7 3v10"/>',
    'money': '<rect x="2.5" y="4.5" width="11" height="7" rx="1.5"/><circle cx="8" cy="8" r="1.6"/>',
    'domain': '<circle cx="8" cy="8" r="5.5"/><path d="M2.5 8h11M8 2.5c2 2.2 2 8.8 0 11M8 2.5c-2 2.2-2 8.8 0 11"/>',
    'store': '<rect x="4.5" y="2.5" width="7" height="11" rx="1.5"/><path d="M7 11.2h2"/>',
    'chat': '<path d="M3 4.5h10v6H7l-3 2.5v-2.5H3z"/>'}


def icon(k):
    return ('<div style="width:32px;height:32px;border-radius:9px;background:#EEF0FF;display:grid;place-items:center;margin-bottom:14px">'
            f'<svg width="17" height="17" viewBox="0 0 16 16" fill="none" stroke="#2B44FF" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg></div>')


kit = [("files", "Master files", "Original videos, PDFs, question sheets on a drive you control"),
       ("sheet", "Student sheet", "Export the list every month; name, phone, email, course"),
       ("money", "Money records", "Monthly sales statement and payout record for your CA"),
       ("domain", "Domain login", "Registrar account in your name, with your own email and phone"),
       ("store", "Store accounts", "Play Console and Apple account owned by you, not a vendor"),
       ("chat", "A direct channel", "WhatsApp, Telegram or email list you can reach students on")]
L = []
for i, (k, t, s) in enumerate(kit):
    c, r = i % 3, i // 3
    L.append({"type": "card", "x": 24 + c * 190, "y": 28 + r * 162, "w": 178, "h": 150, "pad": 16, "html":
              icon(k) + f'<div style="font:700 13.5px/1.2 Inter;letter-spacing:-.01em;margin-bottom:5px">{t}</div>'
              f'<div style="font:400 10.5px/1.4 Inter;color:#6B7080">{s}</div>'})
L.append({"type": "text", "html": "With these six, changing platform is a few weeks of work, not a rescue.", "x": 24, "y": 364,
          "size": 11, "color": "#6B7080", "w": 560})
F.append({"name": "day-one-backup-kit", "h": 396, "glows": [[50, 45, 0.16, 520]], "layers": L})

# reports to export
F.append({"name": "reports-to-export", "h": 456, "glows": [[55, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/analytics-reports", "crop": [284, 630, 650, 370], "x": 40, "y": 62, "w": 500},
    {"type": "window", "src": "studio/analytics-reports", "crop": [282, 118, 728, 38], "chrome": False, "x": 22, "y": 30, "w": 440, "z": 2},
    {"type": "pill", "text": "Each one opens as a table you can export", "x": 150, "y": 410, "tone": "blue", "icon": "check", "z": 3}]})

# exit timeline
steps = [("You stop", "Stop autopay, or do not renew a yearly plan", False), ("Paid period ends", "The academy goes offline to students", False),
         ("30 days", "Export your content and data, or renew", True), ("After 30 days", "The videos you uploaded are deleted", False)]
L = [{"type": "html", "x": 62, "y": 61, "html": '<div style="width:426px;height:2px;background:linear-gradient(90deg,#D5D8E2,#2B44FF 60%,#D5D8E2)"></div>'}]
for i, (t, s, blue) in enumerate(steps):
    x = 24 + i * 142
    L.append({"type": "html", "x": x + 26, "y": 50, "z": 2, "html":
              f'<div style="width:24px;height:24px;border-radius:50%;background:{"#2B44FF" if blue else "#fff"};border:2px solid {"#2B44FF" if blue else "#C9CCD6"};'
              f'display:grid;place-items:center;font:700 10px Inter;color:{"#fff" if blue else "#151515"};box-shadow:0 0 0 5px #F6F6F7">{i+1}</div>'})
    L.append({"type": "card", "tone": "blue" if blue else "", "x": x, "y": 96, "w": 132, "h": 132, "pad": 15, "html":
              f'<div style="font:700 {20 if blue else 14}px/1.15 Inter;letter-spacing:-.02em;margin-bottom:8px">{t}</div>'
              f'<div style="font:400 11px/1.4 Inter;color:{"rgba(255,255,255,.82)" if blue else "#6B7080"}">{s}</div>'})
L.append({"type": "card", "x": 24, "y": 246, "w": 558, "pad": 16, "html":
          '<div style="display:flex;gap:10px;align-items:center;font:600 12px/1.35 Inter;margin-bottom:8px">' + CK +
          '<span>Renew inside the 30 days and the academy comes back online.</span></div>'
          '<div style="display:flex;gap:10px;align-items:center;font:500 12px/1.35 Inter;color:#4A4E5A">' + DOT +
          '<span>No refund on paid plans; a monthly plan runs to the end of the month you paid for.</span></div>'})
L.append({"type": "text", "html": "From the terms page, clause 5A(e). The same on every plan. Source: allcoaching.in/terms and /refund-policy, checked 1 December 2026.",
          "x": 24, "y": 336, "size": 10.5, "lh": 1.45, "color": "#8A8F9E", "w": 560})
F.append({"name": "exit-timeline", "h": 380, "glows": [[62, 40, 0.18, 480]], "layers": L})

# payment records
F.append({"name": "payment-records", "h": 462, "glows": [[55, 50, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/analytics-overview", "crop": [1138, 522, 412, 400], "x": 24, "y": 24, "w": 260},
    {"type": "window", "src": "studio/transactions-detail", "crop": [1126, 340, 292, 128], "chrome": False, "x": 300, "y": 44, "w": 286, "z": 2},
    {"type": "pill", "text": "Payment ID and invoice on every order", "x": 318, "y": 196, "tone": "white", "icon": "check", "z": 3},
    {"type": "window", "src": "studio/transactions-detail", "crop": [416, 365, 690, 170], "chrome": False, "x": 24, "y": 300, "w": 562, "z": 2}]})

# sales register export
F.append({"name": "sales-register-export", "h": 354, "glows": [[55, 45, 0.2, 500]], "layers": [
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [284, 186, 670, 342], "x": 22, "y": 40, "w": 430},
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [1252, 112, 296, 400], "chrome": False, "x": 420, "y": 100, "w": 166, "z": 2},
    {"type": "window", "src": "studio/analytics-sales-register-export", "crop": [1386, 10, 170, 48], "chrome": False, "x": 452, "y": 36, "w": 124, "z": 3},
    {"type": "pill", "text": "Exports the table as it is shown", "x": 40, "y": 304, "tone": "blue", "icon": "check", "z": 3}]})

json.dump({"slug": SLUG, "figures": F}, open(P, 'w'), indent=1, ensure_ascii=False)
print('wrote', P)
