"""Graphics for /blog/what-happens-to-students-and-data-if-you-leave-lms.

Run:  python .claude/skills/academy-guide-blog/graphics/what-happens-to-students-and-data-if-you-leave-lms.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/what-happens-to-students-and-data-if-you-leave-lms

Real screens: the studio's own code rendered with sample data (assets/x/shots/studio/, captured 1-4 Dec 2026):
transactions-list (cover), domain-list, app-google-play-steps, analytics-overview (sales breakdown),
transactions-detail (one order), analytics-reports, analytics-sales-register-export. Each is cropped to the
panel that matters so its text stays readable in the 610 px column. No competitor is named or drawn.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from brand_graphics import _img_data, _uid

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'what-happens-to-students-and-data-if-you-leave-lms'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
SHOTS = os.path.join(ROOT, 'assets', 'x', 'shots', 'studio')
TXN = os.path.join(SHOTS, 'transactions-list.webp')
DOMAIN = os.path.join(SHOTS, 'domain-list.webp')
APP = os.path.join(SHOTS, 'app-google-play-steps.webp')
MONEY = os.path.join(SHOTS, 'analytics-overview.webp')
ORDER = os.path.join(SHOTS, 'transactions-detail.webp')
REPORTS = os.path.join(SHOTS, 'analytics-reports.webp')
REGISTER = os.path.join(SHOTS, 'analytics-sales-register-export.webp')

ICONS['lock'] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3M12 15v2"/>'
ICONS['download'] = '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>'
ICONS['door'] = '<path d="M6 21V4h10v17M4 21h16"/><path d="M13 12h.01"/>'
ICONS['wallet'] = '<rect x="3" y="6" width="18" height="14" rx="2"/><path d="M3 10h18M16 15h2"/>'
ICONS['clock'] = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
ICONS['folder'] = '<path d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2z"/>'
ICONS['trash'] = '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v6M14 11v6"/>'
ICONS['refund'] = '<path d="M4 9h12a4 4 0 010 8H9"/><path d="M8 5L4 9l4 4"/>'


def save(name, doc):
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', name)


def shot(x, y, w, h, path, r=18, align='xMidYMin'):
    """A real screenshot in a white rounded panel (cropped from the top)."""
    _uid[0] += 1
    cid = f'sc{_uid[0]}'
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/></g>'
            f'<image href="{_img_data(path)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{align} slice" clip-path="url(#{cid})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{LINE}" stroke-width="2"/>')


def crop(x, y, w, path, box, r=18):
    """A crop (box = left, top, right, bottom in source pixels) of a real screenshot in a white rounded panel.
    Height follows the crop, so nothing is stretched. Returns (svg, height)."""
    import base64, io
    from PIL import Image
    im = Image.open(path).convert('RGB').crop(box)
    h = round(w * im.height / im.width)
    if im.width > w * 2:
        im = im.resize((w * 2, h * 2), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=90)
    data = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
    _uid[0] += 1
    cid = f'cr{_uid[0]}'
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/></g>'
            f'<image href="{data}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" clip-path="url(#{cid})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{LINE}" stroke-width="2"/>'), h


def chip(x, y, t, w=None, fill=BLUE, col='#fff', size=17):
    w = w or (len(t) * size * .58 + 32)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="{fill}"/>' +
            text(x + w / 2, y + 24, t, size, col, 700, 'middle', F_HEAD))


def tile(x, y, ic, fill=NAVY_TILE, s=56, col='#fff'):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .27}" fill="{fill}"/>' + icon(ic, x + s * .25, y + s * .25, s * .5, col, 2.1)


def note(x, y, t):
    return text(x, y, t, 16, MUTED)


# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 290, ['Before you sign up,', 'ask *how you leave.*'], 68)
b += lines(84, 420, ['Students, videos, payments, domain and app:', 'what goes with you, and what does not.'], 26, MUTED)
b += check_row(84, 545, 'Student list and payment records export', 25)
b += check_row(84, 603, 'Domain and app listing in your own name', 25)
b += check_row(84, 661, 'A written grace period before anything is deleted', 25)
b += check_row(84, 719, 'Contract length and refund terms in plain words', 25)
b += laptop(880, 200, 640, TXN).replace('xMidYMin', 'xMinYMin')
b += text(1200, 680, 'Studio preview · sample data', 17, MUTED, anchor='middle')
b += text(84, 820, '8 exit questions for any LMS or coaching app platform', 22, INK, 700, font=F_HEAD)
save('cover', svg(1600, 900, b, 'What happens to your students and data if you leave an LMS: the exit questions to ask before you sign up'))

# 2. what goes with you / what stays ----------------------------------------------
W, H = 1220, 980
b = headline(60, 100, ['What leaves *with you*, and what stays'], 50)
b += lines(62, 148, ['True for most platforms. The details are what you ask about.'], 22)
b += white_panel(40, 196, 555, 690, 28, big=True) + white_panel(625, 196, 555, 690, 28, big=True)
b += chip(70, 226, 'Normally goes with you') + chip(655, 226, 'Normally stays behind', fill=NAVY_TILE)
left = [('users', 'Student list', 'Names, phone numbers, emails, enrolments'),
        ('wallet', 'Payment records', 'Orders, invoices, payout statements'),
        ('video', 'Your original files', 'Videos, PDFs and question sheets you made'),
        ('globe', 'Your domain', 'If it is registered in your name'),
        ('phone', 'Your app listing', 'If it is on your own developer account'),
        ('message', 'Your direct channels', 'YouTube, WhatsApp, Telegram, email list')]
right = [('server', 'The platform software', 'The studio, player and app code'),
         ('lock', 'Student logins', 'Passwords and sessions do not move'),
         ('chart', 'Progress inside the platform', 'Watch history and attempts, unless exported'),
         ('link', 'A free sub-address', 'yourname.platform.in belongs to the platform'),
         ('phone', 'An app on their account', 'Listing, reviews and installs stay with them'),
         ('shield', 'Protected video copies', 'Encrypted streams are not your master files')]
for col, x0, tf in ((left, 70, BLUE), (right, 655, '#7C8597')):
    for i, (ic, t, s) in enumerate(col):
        y = 290 + i * 96
        b += tile(x0, y, ic, tf)
        b += text(x0 + 74, y + 24, t, 22, INK, 700, font=F_HEAD, ls=-0.4)
        b += text(x0 + 74, y + 50, s, 16.5, MUTED)
b += note(60, 930, 'A general picture, not any one platform\'s terms. Ask each platform in writing.')
b += signature(W, H)
save('what-goes-with-you', svg(W, H, b, 'What you can take when you leave an LMS and what stays behind'))

# 3. eight exit questions ---------------------------------------------------------
W, H = 1220, 1010
b = headline(60, 100, ['*8 exit questions* to ask before you sign up'], 48)
b += lines(62, 148, ['Ask for the answers in writing, with a link to the terms page.'], 22)
qs = [('users', 'Student list', 'Can I export every student', 'with phone and email?'),
      ('wallet', 'Payment records', 'Can I download every order,', 'invoice and payout?'),
      ('globe', 'Domain', 'Whose name is the', 'domain registered in?'),
      ('phone', 'App listing', 'Whose developer account', 'publishes the app?'),
      ('video', 'Uploaded videos', 'What happens to them', 'after I stop?'),
      ('clock', 'Notice and grace', 'How many days do I get', 'before deletion?'),
      ('calendar', 'Contract length', 'Can I stop any month,', 'or is it a fixed term?'),
      ('refund', 'Refund terms', 'What is refunded if I', 'leave part-way?')]
for i, (ic, t, s1, s2) in enumerate(qs):
    cx, cy = 40 + (i % 2) * 585, 196 + (i // 2) * 180
    b += white_panel(cx, cy, 555, 156, 24)
    b += tile(cx + 24, cy + 26, ic, BLUE if i in (2, 3) else NAVY_TILE, 60)
    b += num_badge(cx + 515, cy + 40, i + 1, 20)
    b += text(cx + 104, cy + 52, t, 25, INK, 800, font=F_HEAD, ls=-0.6)
    b += text(cx + 104, cy + 86, s1, 19, MUTED) + text(cx + 104, cy + 112, s2, 19, MUTED)
b += note(60, 960, 'Questions 3 and 4 (blue) decide who really owns the address and the app.')
b += signature(W, H)
save('eight-exit-questions', svg(W, H, b, 'Eight exit questions to ask an LMS or coaching app platform before signing up'))

# 4. domain in your name (real studio screen: Own branding > Domain) ------------------
W = 1220
b = headline(60, 100, ['The domain stays *with your registrar*'], 50)
b += lines(62, 148, ['You buy it anywhere; the studio only connects it.'], 22)
c, ch = crop(40, 196, 1140, DOMAIN, (800, 30, 2860, 650))
b += c
y = 196 + ch + 30
b += white_panel(40, y, 555, 88, 22) + tile(58, y + 16, 'globe', BLUE, 56)
b += text(130, y + 42, 'Bought by you, from any registrar', 20, INK, 700, font=F_HEAD)
b += text(130, y + 68, 'Leave, and you point it somewhere else', 16.5, MUTED)
b += white_panel(625, y, 555, 88, 22) + tile(643, y + 16, 'link', NAVY_TILE, 56)
b += text(715, y + 42, 'The free address is the platform\'s', 20, INK, 700, font=F_HEAD)
b += text(715, y + 68, 'It does not move with you', 16.5, MUTED)
H = y + 88 + 120
b += note(60, H - 76, 'Studio preview · sample data. Own branding > Domain in the AllCoaching studio.')
b += signature(W, H)
save('domain-in-your-name', svg(W, H, b, 'AllCoaching studio Domains screen: the educator\'s own domain as primary, the free allcoaching.in address under it, and Connect existing domain'))

# 5. AllCoaching exit timeline ------------------------------------------------------
W, H = 1220, 760
b = headline(60, 100, ['If you stop on AllCoaching: *the timeline*'], 48)
b += lines(62, 148, ['From the terms page, clause 5A(e). The same on every plan.'], 22)
b += white_panel(40, 196, 1140, 440, 28, big=True)
steps = [('door', 'You stop', ['Stop autopay, or do', 'not renew a yearly plan'], NAVY_TILE),
         ('calendar', 'Paid period ends', ['The academy goes', 'offline to students'], NAVY_TILE),
         ('download', '30 days', ['Export your content', 'and data, or renew'], BLUE),
         ('trash', 'After 30 days', ['The videos you', 'uploaded are deleted'], RED)]
b += f'<path d="M185 300 H 1035" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
b += f'<path d="M610 300 H 895" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>'
for i, (ic, t, sub, fill) in enumerate(steps):
    cx = 185 + i * 283
    b += f'<circle cx="{cx}" cy="300" r="44" fill="{fill}"/>' + icon(ic, cx - 20, 280, 40, '#fff', 2.1)
    b += text(cx, 392, t, 25, INK, 800, 'middle', F_HEAD, -0.6)
    b += text(cx, 426, sub[0], 18, MUTED, anchor='middle') + text(cx, 452, sub[1], 18, MUTED, anchor='middle')
b += f'<rect x="80" y="500" width="1060" height="100" rx="20" fill="#F5F6FC"/>'
b += text(110, 542, 'Renew inside the 30 days and the academy comes back online.', 20, INK, 600)
b += text(110, 574, 'No refund on paid plans; a monthly plan runs to the end of the month you paid for.', 18, MUTED)
b += note(60, 690, 'Source: allcoaching.in/terms and /refund-policy, checked 1 December 2026.')
b += signature(W, H)
save('exit-timeline', svg(W, H, b, 'What happens if you stop paying AllCoaching: offline at the end of the paid period, 30 days to export or renew, then uploaded videos are deleted'))

# 6. sales records (real Analytics breakdown + one order in Transactions) -------------
W = 1220
b = headline(60, 100, ['Payment records: *line by line*'], 50)
b += lines(62, 148, ['What to look for on any platform: every order, its fee and what reached you.'], 22)
c, ch = crop(40, 196, 500, MONEY, (2280, 1050, 3090, 1836))
b += c
b += white_panel(570, 196, 610, ch, 24)
b += text(604, 252, 'In the sales breakdown', 23, INK, 800, font=F_HEAD, ls=-0.4)
b += check_row(604, 304, 'Gross sales and refunds', 20)
b += check_row(604, 352, 'Platform fee and GST on it', 20)
b += check_row(604, 400, 'Gateway charge, your earnings', 20)
b += text(604, 468, 'On every order', 23, INK, 800, font=F_HEAD, ls=-0.4)
b += check_row(604, 520, 'Payment ID and invoice number', 20)
b += check_row(604, 568, 'Student contact, how they paid', 20)
b += text(604, 196 + ch - 34, 'Reports and transactions export to a spreadsheet', 16.5, MUTED)
y = 196 + ch + 34
c, ch2 = crop(40, y, 1140, ORDER, (820, 290, 2850, 1184))
b += c
H = y + ch2 + 124
b += note(60, H - 76, 'Studio preview · sample data (a sample academy on a plan with a 7.5% fee per sale).')
b += signature(W, H)
save('payment-records', svg(W, H, b, 'AllCoaching studio payment records: the total sales breakdown in Analytics and one order with platform fee, GST on the fee, gateway charge, net amount, student contact and payment ID'))

# 7. app listing (real Own branding > App, step 3) ------------------------------------
W = 1220
b = headline(60, 100, ['The app listing: *whose account?*'], 50)
b += lines(62, 148, ['The developer account that publishes the app owns the listing.'], 22)
c, ch = crop(40, 196, 1140, APP, (866, 196, 2190, 826))
b += c
y = 196 + ch + 30
cards = [('phone', BLUE, 'Listing', 'In your own Google Play', 'developer account'),
         ('star', NAVY_TILE, 'Reviews, installs', 'Stay in the account that', 'published the app'),
         ('server', '#7C8597', 'The app itself', 'Runs on the platform that', 'built it. It does not move.')]
for i, (ic, fill, t, s1, s2) in enumerate(cards):
    cx = 40 + i * 385
    b += white_panel(cx, y, 370, 150, 22) + tile(cx + 22, y + 22, ic, fill, 56)
    b += text(cx + 94, y + 58, t, 22, INK, 800, font=F_HEAD)
    b += text(cx + 22, y + 108, s1, 17, MUTED) + text(cx + 22, y + 132, s2, 17, MUTED)
H = y + 150 + 140
b += note(60, H - 100, 'Studio preview · sample data. Own branding > App, step 3, in the AllCoaching studio.')
b += note(60, H - 74, 'Google reviews every app; the US$25 account fee is paid to Google by the educator.')
b += signature(W, H)
save('app-listing-account', svg(W, H, b, 'AllCoaching studio app screen, step 3, Your Google Play account: the app is created in the educator\'s own Play Console with a fixed package name'))

# 8. keep your own copies -------------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['Your *day-one backup* kit'], 52)
b += lines(62, 148, ['Six things to keep outside any platform, from the first week.'], 22)
kit = [('folder', 'Master files', 'Original videos, PDFs, question', 'sheets on a drive you control'),
       ('users', 'Student sheet', 'Export the list every month;', 'name, phone, email, course'),
       ('wallet', 'Money records', 'Monthly sales statement and', 'payout record for your CA'),
       ('globe', 'Domain login', 'Registrar account in your name,', 'with your own email and phone'),
       ('phone', 'Store accounts', 'Play Console and Apple account', 'owned by you, not a vendor'),
       ('message', 'A direct channel', 'WhatsApp, Telegram or email', 'list you can reach students on')]
for i, (ic, t, s1, s2) in enumerate(kit):
    cx, cy = 40 + (i % 3) * 385, 200 + (i // 3) * 290
    b += white_panel(cx, cy, 370, 262, 26)
    b += tile(cx + 28, cy + 28, ic, BLUE if i < 3 else NAVY_TILE, 64)
    b += text(cx + 28, cy + 136, t, 25, INK, 800, font=F_HEAD, ls=-0.6)
    b += text(cx + 28, cy + 174, s1, 18, MUTED) + text(cx + 28, cy + 200, s2, 18, MUTED)
b += note(60, 836, 'With these six, changing platform is a few weeks of work, not a rescue.')
b += signature(W, H)
save('day-one-backup-kit', svg(W, H, b, 'Day-one backup kit for an educator on any LMS: master files, student sheet, money records, domain login, store accounts and a direct channel'))

# 9. reports that export (real Analytics > Reports) ------------------------------------
W = 1220
b = headline(60, 100, ['The reports to *download every month*'], 50)
b += lines(62, 148, ['Sales, tax and student reports sit in one list. Each opens as a table you can export.'], 22)
c, ch = crop(40, 196, 1140, REPORTS, (566, 1258, 2500, 1992))
b += c
H = 196 + ch + 124
b += note(60, H - 76, 'Studio preview · sample data. Analytics > Reports in the AllCoaching studio.')
b += signature(W, H)
save('reports-to-export', svg(W, H, b, 'AllCoaching studio Reports list: Monthly sales statement, Sales register, Refunds, Students overview, Students by course and Students by city'))

# 10. sales register with Export (real report screen) -----------------------------------
W = 1220
b = headline(60, 100, ['Every order, *one Export button*'], 50)
b += lines(62, 148, ['The Sales register: invoice number, order ID, student, email, course and fees.'], 22)
c, ch = crop(40, 196, 1140, REGISTER, (566, 16, 2476, 1010))
b += c
y = 196 + ch + 30
c, ch2 = crop(40, y, 330, REGISTER, (2760, 16, 3120, 122), r=14)
b += c
b += text(400, y + ch2 / 2 - 6, 'Top right of the same screen', 20, INK, 700, font=F_HEAD)
b += text(400, y + ch2 / 2 + 20, 'Export downloads the table exactly as it is shown.', 16.5, MUTED)
H = y + ch2 + 124
b += note(60, H - 76, 'Studio preview · sample data. Analytics > Reports > Sales register.')
b += signature(W, H)
save('sales-register-export', svg(W, H, b, 'AllCoaching studio Sales register report with date, invoice number, order ID, student, email and course columns, and its Export button'))
