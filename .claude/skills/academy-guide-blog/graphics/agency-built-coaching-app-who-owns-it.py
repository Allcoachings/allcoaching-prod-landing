"""Graphics for /blog/agency-built-coaching-app-who-owns-it.

Run:  python .claude/skills/academy-guide-blog/graphics/agency-built-coaching-app-who-owns-it.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/agency-built-coaching-app-who-owns-it

Real screens (assets/x/shots, real product code rendered with sample data, captured 1-4 Dec 2026):
  studio/app-build-steps.webp          Own branding > App, steps 1-3 (cover, own-app)
  studio/app-google-play-steps.webp    Own branding > App, step 4 Live on Google Play (own-app)
  studio/domain-list.webp              Own branding > Domain (studio-domain)
  studio/domain-dns-records.webp       DNS records for a domain in "Needs setup" (studio-domain)
  studio/integrations.webp             Integrations header (connect-yours)
  studio/payments-get-paid.webp        Settings > Get paid (connect-yours)
  studio/analytics-sales-register-export.webp  Reports > Sales register + Export (export)
  studio/plan-picker-yearly.webp       Settings > Plan > Change your plan, Yearly (plans)
  student/home-m, course-buy-m, my-library-m   student website on a phone (student-app)
Crops are given in CSS pixels of the 1600 x 1000 capture (the files are 2x).
No agency, competitor or third-party logo is drawn; logos visible inside the Integrations screenshot belong to their owners.
"""
import base64, io, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from PIL import Image

SLUG = 'agency-built-coaching-app-who-owns-it'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
SHOTS = os.path.join(ROOT, 'assets', 'x', 'shots')
def S(n): return os.path.join(SHOTS, 'studio', n + '.webp')
def T(n): return os.path.join(SHOTS, 'student', n + '.webp')

ICONS['lock'] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3M12 15v2"/>'
ICONS['code'] = '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>'
ICONS['apple'] = '<path d="M16 3c0 2-1.5 3.5-3.4 3.6C12.4 4.7 14 3 16 3z"/><path d="M12 8c-1.3 0-2.4-.8-3.6-.8C6.2 7.2 4.5 9.2 4.5 12.4c0 4.4 3 8.6 4.7 8.6 1.2 0 1.6-.7 2.8-.7s1.6.7 2.8.7c1.8 0 4.1-3.8 4.7-5.7-2.2-1-2.8-4.6-.4-6.2-1-1.4-2.4-1.9-3.4-1.9C14.4 7.2 13.3 8 12 8z"/>'

_n = [0]


def save(name, doc):
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', name)


def _crop_data(path, crop=None, maxw=2216):
    """Crop (x, y, w, h in CSS px of the 1600-wide capture; the file is 2x) and return (data-uri, w, h)."""
    im = Image.open(path).convert('RGB')
    if crop:
        k = im.size[0] / 1600 if im.size[0] > 1000 else 2
        cx, cy, cw, ch = [round(v * k) for v in crop]
        im = im.crop((cx, cy, cx + cw, cy + ch))
    if im.size[0] > maxw:
        im = im.resize((maxw, round(im.size[1] * maxw / im.size[0])), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=92, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), im.size[0], im.size[1]


def shot(x, y, w, path, crop=None, r=22):
    """A real screenshot crop on a white rounded panel. Returns (svg, height)."""
    _n[0] += 1
    cid = f'sp{_n[0]}'
    data, iw, ih = _crop_data(path, crop)
    h = round(w * ih / iw)
    s = (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
         f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/></g>'
         f'<image href="{data}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" clip-path="url(#{cid})"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{LINE}" stroke-width="2"/>')
    return s, h


def phone_web(x, y, w, path):
    """Phone frame around a 390 x 844 student-site capture, with a blank status strip so the camera pill covers nothing."""
    _n[0] += 1
    cid = f'ph{_n[0]}'
    data, iw, ih = _crop_data(path, None, 780)
    b, r = w * 0.045, w * 0.17
    sw = w - 2 * b
    top = w * 0.15
    sh = sw * ih / iw
    h = sh + top + 2 * b
    s = (f'<defs><clipPath id="{cid}"><rect x="{x + b}" y="{y + b}" width="{sw}" height="{h - 2 * b}" rx="{r - b}"/></clipPath></defs>'
         f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#121317"/></g>'
         f'<rect x="{x + 1.5}" y="{y + 1.5}" width="{w - 3}" height="{h - 3}" rx="{r - 1}" fill="none" stroke="#4A4D57" stroke-width="2"/>'
         f'<g clip-path="url(#{cid})"><rect x="{x + b}" y="{y + b}" width="{sw}" height="{h}" fill="#FBFAF7"/>'
         f'<image href="{data}" x="{x + b}" y="{y + b + top}" width="{sw}" height="{sh}" preserveAspectRatio="none"/></g>'
         f'<rect x="{x + w * .34}" y="{y + b + w * .035}" width="{w * .32}" height="{w * .085}" rx="{w * .0425}" fill="#000"/>')
    return s, h


def card(x, y, w, h, n, ic, title, rows, tint=False):
    s = (f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="{BLUE_TINT if tint else "#fff"}"/></g>'
         f'<rect x="{x + 24}" y="{y + 24}" width="56" height="56" rx="15" fill="{NAVY_TILE}"/>' + icon(ic, x + 38, y + 38, 28, '#fff'))
    s += text(x + w - 30, y + 58, f'{n:02d}', 22, '#A9AEC0', 600, 'end', F_MONO)
    s += text(x + 24, y + 116, title, 25, INK, 700, font=F_HEAD, ls=-0.6)
    s += lines(x + 24, y + 148, rows, 18, MUTED, 1.4)
    return s


# 1. cover ------------------------------------------------------------------------
W, H = 1600, 900
b = lockup(72, 60, 1.0)
b += headline(80, 290, ['An agency built', 'your coaching app.', '*Who owns it?*'], 72)
b += lines(82, 520, ['Domain, Play Console, students, payments, content', 'and code: check whose name is on each one.'], 25, MUTED, 1.4)
for i, t in enumerate(['Domain registered in your name', 'App on your own Play Console', 'Student records you can export']):
    b += check_row(82, 640 + i * 58, t, 25)
import tempfile
_cov = os.path.join(tempfile.mkdtemp(), 'cover-screen.webp')
with Image.open(S('app-build-steps')) as _im:
    _im.convert('RGB').crop((514, 36, 2210, 1096)).save(_cov, 'WEBP', quality=92)
b += laptop(870, 232, 640, _cov)
b += text(1190, 722, 'Studio preview · sample data', 19, MUTED, anchor='middle')
b += text(80, 852, '7-day free trial, no card needed. Yearly plans from ₹6,999 + a fee per sale, or monthly at 0% commission from ₹3,999. Prices + GST.', 18, MUTED)
save('cover', svg(W, H, b, 'Agency-built coaching app: who owns the domain, the Play Console listing and the student list', 'light'))

# 2. ownership map ----------------------------------------------------------------
W, H = 1220, 900
b = headline(56, 100, ['Six things to check.', '*Whose name is on each?*'], 48)
items = [
    ('globe', 'Domain registration', ['The registrant name and email in the', 'registrar account that holds it.']),
    ('phone', 'Google Play Console', ['The developer name under your app on', 'Google Play, and who can log in.']),
    ('apple', 'App Store account', ['The Apple developer Account Holder,', 'if you also have an iOS app.']),
    ('users', 'Students and payments', ['Who can export the student list, and', 'whose gateway account takes the fees.']),
    ('video', 'Content', ['Your videos, PDFs and tests: do you', 'hold the original files yourself?']),
    ('code', 'Source code', ['Usually stays with the builder unless', 'your contract says otherwise.']),
]
for i, (ic, t, rows) in enumerate(items):
    b += card(56 + (i % 2) * 568, 210 + (i // 2) * 208, 540, 188, i + 1, ic, t, rows)
save('ownership-map', svg(W, H, b + signature(W, H), 'Ownership checklist for an agency-built coaching app: domain registration, Play Console, App Store account, students and payments, content and source code'))

# 3. take or leave ----------------------------------------------------------------
W, H = 1220, 880
b = headline(56, 110, ['Usually stays', 'behind.'], 54)
for i, t in enumerate(['Source code', 'Listing in their account', 'Old app installs', 'Student passwords', 'Their gateway account']):
    b += tape(40 + (i % 2) * 22, 230 + i * 100, 520, t, -1.4 if i % 2 else 1.0, 28)
b += hand(250, 790, ['Unless they agree', 'to transfer it.'], 36, INK, -5)
b += lockup(1180, 50, 0.62, True, 'end')
b += headline(650, 230, ['Yours', '*to take.*'], 64)
for i, t in enumerate(['Your domain, once it is moved', 'Your student list, as a sheet', 'Your videos, PDFs and tests', 'Your name, logo and channels', 'Your students’ trust in you']):
    b += check_row(656, 400 + i * 74, t, 25)
save('take-or-leave', svg(W, H, b, 'What you can and cannot take from an agency-built coaching app', ('split', 600)))

# 4. studio domain ----------------------------------------------------------------
W = 1220
b = headline(56, 100, ['Your domain, bought by you.', '*Connected in the studio.*'], 46)
s, h = shot(56, 200, 1108, S('domain-list'), (416, 14, 1002, 310))
b += s
y2 = 200 + h + 34
s, h2 = shot(56, y2, 1108, S('domain-dns-records'), (484, 536, 896, 458))
b += s
yy = y2 + h2 + 66
for i, t in enumerate(['Buy it at any registrar', 'Two DNS records to add', 'Free address keeps working']):
    b += check_row(56 + i * 372, yy, t, 22)
b += text(56, yy + 70, 'Studio preview · sample data. Own branding > Domain. Record values are placeholders.', 18, MUTED)
H = yy + 110
save('studio-domain', svg(W, H, b + signature(W, H), 'AllCoaching studio Domains screen with an own domain and the free address connected, and the two DNS records to add at your registrar'))

# 5. own app ----------------------------------------------------------------------
b = headline(56, 100, ['Your app, published on', '*your own Play Console.*'], 46)
s, h = shot(56, 200, 1108, S('app-build-steps'), (372, 372, 728, 430))
b += s
y2 = 200 + h + 34
s, h2 = shot(56, y2, 1108, S('app-google-play-steps'), (372, 606, 728, 186))
b += s
yy = y2 + h2 + 66
for i, t in enumerate(['Own Android app on every plan', 'Google Play account in your name', 'iOS on Growth and Pro, after 30 days', 'Google and Apple review every app']):
    b += check_row(56 + (i % 2) * 560, yy + (i // 2) * 58, t, 22)
b += text(56, yy + 128, 'Studio preview · sample data. Own branding > App, steps 2 to 4.', 18, MUTED)
H = yy + 168
save('own-app', svg(W, H, b + signature(W, H), 'AllCoaching studio App screen: the app is built for you, the Google Play account is in your academy name, and you choose when a build is released'))

# 6. student view -----------------------------------------------------------------
b = headline(56, 100, ['What students open:', '*your name on every screen.*'], 46)
hh = 0
for i, n in enumerate(['home-m', 'course-buy-m', 'my-library-m']):
    s, hh = phone_web(56 + 34 + i * 370, 200, 300, T(n))
    b += s
b += text(56, 200 + hh + 62, 'Student view · sample data. The academy site on a phone; courses and prices are samples.', 18, MUTED)
H = round(200 + hh + 104)
save('student-app', svg(W, H, b + signature(W, H), 'Student view of an academy site on a phone: home, a course page and My library, each under the academy name (sample academy)'))

# 7. connect yours ----------------------------------------------------------------
b = headline(56, 100, ['Payments and connections,', '*in your own accounts.*'], 46)
s, h1 = shot(56, 200, 1108, S('payments-get-paid'), (440, 34, 1050, 460))
b += s
y2 = 200 + h1 + 34
s, h2 = shot(56, y2, 1108, S('integrations'), (376, 82, 1082, 266))
b += s
yy = y2 + h2 + 62
for i, t in enumerate(['Each sale goes to your own bank account', 'Your domain, your Play Console, your tags', 'You can disconnect any of them']):
    b += check_row(56, yy + i * 54, t, 21)
b += text(56, yy + 3 * 54 + 16, 'Studio preview · sample data. Settings > Get paid (before set-up), and Integrations.', 18, MUTED)
H = yy + 3 * 54 + 58
save('connect-yours', svg(W, H, b + signature(W, H), 'AllCoaching studio Get paid screen with its three bank account steps, and the Integrations header: connect the tools you already use'))

# 7b. export ----------------------------------------------------------------------
b = headline(56, 100, ['Your records are yours.', '*Export them as a file.*'], 46)
s, _ = shot(904, 62, 260, S('analytics-sales-register-export'), (1384, 8, 174, 52), 16)
b += s
s, h = shot(56, 200, 1108, S('analytics-sales-register-export'), (276, 100, 964, 388))
b += s
yy = 200 + h + 66
for i, t in enumerate(['Student name and email', 'Course and amount', 'Invoice and order ID']):
    b += check_row(56 + i * 372, yy, t, 22)
b += text(56, yy + 70, 'Studio preview · sample data. Analytics > Reports > Sales register. Students and orders are samples.', 18, MUTED)
H = yy + 110
save('export', svg(W, H, b + signature(W, H), 'AllCoaching studio Sales register report: every order with invoice number, student, email and course, and an Export button'))

# 8. plans ------------------------------------------------------------------------
b = headline(56, 100, ['A price you can read', '*before you sign up.*'], 46)
s, h = shot(56, 200, 1108, S('plan-picker-yearly'), (440, 100, 1050, 782))
b += s
b += text(56, 200 + h + 52, 'Studio preview · sample data. Yearly plans; monthly plans are ₹3,999, ₹5,999 or ₹7,999 a month at 0% commission.', 18, MUTED)
b += text(56, 200 + h + 78, 'Prices exclude 18% GST; payment-gateway charges are separate.', 18, MUTED)
H = 200 + h + 124
save('plans', svg(W, H, b + signature(W, H), 'AllCoaching yearly plans in the studio: Starter ₹6,999, Growth ₹12,999 and Pro ₹24,999 a year plus GST, with a 10%, 7.5% or 5% platform fee'))

# 9. move plan --------------------------------------------------------------------
W, H = 1220, 700
b = headline(56, 100, ['Seven steps to take', '*control back.*'], 48)
steps = [
    ('list', 'List every asset', ['and whose name', 'is on each one']),
    ('file', 'Read the contract', ['and every invoice', 'you have paid']),
    ('lock', 'Open accounts', ['registrar, Play', 'Console, Razorpay']),
    ('message', 'Ask in writing', ['for transfers and', 'a student export']),
    ('home', 'Build in your name', ['your academy, on a', '7-day free trial']),
    ('users', 'Run both', ['and move students', 'in a parallel run']),
    ('globe', 'Point and close', ['switch the domain,', 'keep the records']),
]
for i, (ic, t, rows) in enumerate(steps):
    b += card(56 + (i % 4) * 282, 210 + (i // 4) * 214, 262, 194, i + 1, ic, t, rows)
b += headline(916, 500, ['All in', '*your name.*'], 40)
save('move-plan', svg(W, H, b + signature(W, H), 'Seven steps to take back control of an agency-built coaching app, domain and student list'))
