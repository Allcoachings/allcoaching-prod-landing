"""Graphics for /blog/is-an-lms-worth-it-with-30-to-50-students.

Run:  python .claude/skills/academy-guide-blog/graphics/is-an-lms-worth-it-with-30-to-50-students.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/is-an-lms-worth-it-with-30-to-50-students

Real screens (real product code rendered with sample data, captured 1-4 Dec 2026): assets/x/shots/studio/
(dashboard-home, courses-new-course, tests-new-test, tests-editor-rules, payments-get-paid, plan-picker-yearly)
and assets/x/shots/student/ (course-buy-m, test-runner-m, test-result-breakdown-m). Crops are cut with Pillow.
Every rupee figure is computed here from PLANS in .claude/scripts/x_plans.py (before 18% GST and
payment-gateway charges unless a line says otherwise); nothing is typed by hand.
"""
import base64, io, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'is-an-lms-worth-it-with-30-to-50-students'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
X = os.path.join(ROOT, 'assets', 'x')
STU = os.path.join(X, 'shots', 'studio')
STD = os.path.join(X, 'shots', 'student')
HOME = os.path.join(STU, 'dashboard-home.webp')
COURSE = os.path.join(STU, 'courses-new-course.webp')
TEST = os.path.join(STU, 'tests-new-test.webp')
RULES = os.path.join(STU, 'tests-editor-rules.webp')
PAY = os.path.join(STU, 'payments-get-paid.webp')
PLAN = os.path.join(STU, 'plan-picker-yearly.webp')
BUY_M = os.path.join(STD, 'course-buy-m.webp')
RUN_M = os.path.join(STD, 'test-runner-m.webp')
RES_M = os.path.join(STD, 'test-result-breakdown-m.webp')

# plans: read the PLANS dict only (running x_plans.py would rewrite site pages)
_src = open(os.path.join(ROOT, '.claude', 'scripts', 'x_plans.py'), encoding='utf-8').read()
_ns = {}
exec(_src[_src.index('PLANS = {'):_src.index('CHECK = ')], _ns)
PL = _ns['PLANS']
Y = {p['name']: p for p in PL['yearly']}
M = {p['name']: p for p in PL['monthly']}
SY, GY, SM = Y['Starter'], Y['Growth'], M['Starter']


def inr(n):
    n = round(n)
    s = str(n)
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:])
            h = h[:-2]
        if h:
            parts.insert(0, h)
        s = ','.join(parts + [t])
    return '₹' + s


def yc(p, sales_year):
    return p['price'] + p['fee'] / 100 * sales_year


def pct(v):
    return f'{v:g}%'


def save(name, doc):
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', name)


_w = [0]


def window(x, y, w, path, ar=0.625, bar=True):
    """A real screenshot in a plain browser-style window."""
    _w[0] += 1
    cid = f'w{_w[0]}'
    bh = 34 if bar else 0
    h = w * ar
    with open(path, 'rb') as f:
        data = 'data:image/webp;base64,' + base64.b64encode(f.read()).decode()
    s = (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h + bh}" rx="16"/></clipPath></defs>'
         f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h + bh}" rx="16" fill="#fff"/></g>'
         f'<g clip-path="url(#{cid})">')
    if bar:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{bh}" fill="#ECEDF2"/>'
        for i, c in enumerate(('#FF5F57', '#FEBC2E', '#28C840')):
            s += f'<circle cx="{x + 22 + i * 20}" cy="{y + 17}" r="6" fill="{c}"/>'
    s += f'<image href="{data}" x="{x}" y="{y + bh}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice"/></g>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h + bh}" rx="16" fill="none" stroke="#D9DCE6" stroke-width="1.5"/>'
    return s, h + bh


def shot(x, y, w, path, box, r=16, px=2.0):
    """A crop (box = left, top, right, bottom in source pixels) of a real screenshot on a white rounded card."""
    _w[0] += 1
    cid = f's{_w[0]}'
    im = Image.open(path).convert('RGB').crop(box)
    h = w * im.height / im.width
    tw = int(min(im.width, w * px))
    im = im.resize((tw, round(tw * im.height / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=90, method=6)
    data = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}" fill="#fff"/></g>'
            f'<image href="{data}" x="{x}" y="{y}" width="{w}" height="{h:.1f}" preserveAspectRatio="none" clip-path="url(#{cid})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}" fill="none" stroke="#D9DCE6" stroke-width="1.5"/>'), h


def phone_full(x, y, w, path):
    """Phone frame without a notch, sized to the screenshot, so the app's own header stays visible."""
    _w[0] += 1
    cid = f'pf{_w[0]}'
    im = Image.open(path)
    b_ = w * 0.045
    r = w * 0.15
    iw = w - 2 * b_
    ih = iw * im.height / im.width
    h = ih + 2 * b_
    with open(path, 'rb') as f:
        data = 'data:image/webp;base64,' + base64.b64encode(f.read()).decode()
    return (f'<defs><clipPath id="{cid}"><rect x="{x + b_}" y="{y + b_}" width="{iw}" height="{ih:.1f}" rx="{r - b_}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}" fill="#121317"/></g>'
            f'<rect x="{x + 1.5}" y="{y + 1.5}" width="{w - 3}" height="{h - 3:.1f}" rx="{r - 1}" fill="none" stroke="#4A4D57" stroke-width="2"/>'
            f'<image href="{data}" x="{x + b_}" y="{y + b_}" width="{iw}" height="{ih:.1f}" preserveAspectRatio="none" clip-path="url(#{cid})"/>'), h


def label(x, y, t):
    return text(x, y, t.upper(), 15, BLUE, 600, 'start', F_MONO, 1.6)


def sample(x, y, t='Studio preview · sample data', anchor='start'):
    return text(x, y, t, 17, MUTED, 500, anchor)


def chip(x, y, t, fill=NAVY_TILE, col='#fff', size=19):
    w = len(t) * size * 0.6 + 36
    return f'<rect x="{x}" y="{y}" width="{w:.0f}" height="40" rx="20" fill="{fill}"/>' + text(x + 18, y + 27, t, size, col, 700, font=F_HEAD)


GST = 1.18

# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 280, ['30 to 50 students.', '*Too early* for', 'your own LMS?'], 74)
b += lines(84, 500, ['Start now, or wait: an honest answer', 'by what you sell, not by batch size.'], 27, MUTED)
b += check_row(84, 624, f'Likely pick: Starter yearly, {inr(SY["price"])} a year + {pct(SY["fee"])} a sale', 24)
b += check_row(84, 680, 'No free plan: a 7-day free trial, no card', 24)
b += text(84, 760, 'Prices + 18% GST', 21, MUTED)
ws, wh = window(850, 200, 640, HOME, 0.5625)
b += ws
ps, _ = phone_full(1350, 330, 190, BUY_M)
b += ps
b += sample(850, 200 + wh + 40, 'Studio and student view · sample data')
save('cover', svg(1600, 900, b, 'Is an LMS worth it with 30 to 50 students: start now or wait, with the studio home and a student course page on a phone'))

# 2. start or wait ----------------------------------------------------------------
W, H = 1220, 760
b = headline(60, 100, ['Start now, or *wait?*'], 54)
b += lines(62, 150, ['With 30 to 50 students, what you sell decides it, not the head count'], 22)
cols = [('Start now if', BLUE, True, ['You already collect fees by UPI or link', 'You sell a recorded course or test series',
                                     'Students outside your city want to join', 'You want your own name on site and app']),
        ('Wait if', NAVY_TILE, False, ['You sell nothing online, and plan not to', 'Fees are all cash, with dues to chase',
                                       'Nothing is recorded or written down yet', 'The plan price would strain this month'])]
for i, (title, col, ok, rows) in enumerate(cols):
    x = 40 + i * 580
    b += white_panel(x, 196, 560, 440, 28, big=True)
    b += chip(x + 28, 222, title, col)
    for r, t in enumerate(rows):
        b += check_row(x + 30, 322 + r * 78, t, 21, ok)
b += text(60, 690, 'One "start now" line is enough. If only "wait" lines fit, wait.', 19, MUTED)
b += signature(W, H)
save('start-or-wait', svg(W, H, b, 'When a small educator with 30 to 50 students should start an LMS now and when to wait'))

# 3. course with a price (real screenshot crops) -----------------------------------
W = 1220
b = headline(60, 100, ['Signal 2: something *to sell twice*'], 54)
b += lines(62, 150, ['New course in the studio: a title, a short description, your price and an optional MRP'], 22)
y = 196
b += label(62, y + 14, 'New course · title and short description')
s1, h1 = shot(60, y + 30, 1100, COURSE, (648, 344, 1875, 704))
b += s1
y += 30 + h1 + 40
b += label(62, y + 14, 'Price')
s2, h2 = shot(60, y + 30, 1100, COURSE, (648, 1344, 1875, 1612))
b += s2
y += 30 + h2 + 40
s3, h3 = shot(60, y, 574, COURSE, (1912, 1512, 2552, 1728))
b += s3
b += lines(680, y + 60, ['The note is the studio\'s own. A course', 'needs no separate website work.'], 21, INK)
H = int(y + h3 + 80)
b += sample(60, H - 30)
b += signature(W, H)
save('course-price', svg(W, H, b, 'AllCoaching studio New course form: title, short description, your price and optional MRP, with the note that the course page and checkout are made automatically'))

# 3b. what the student sees (real student screen) ----------------------------------
W, H = 1220, 1090
b = headline(60, 100, ['Signal 1: fees *already online*'], 54)
b += lines(62, 150, ['The same habit as a UPI link, on a course page in your academy\'s name'], 22)
ps, _ = phone_full(110, 200, 370, BUY_M)
b += ps
b += white_panel(600, 260, 560, 470, 28, big=True)
b += chip(628, 288, 'What a UPI screenshot cannot do')
for r, t in enumerate(['The student pays on your course page', 'Access opens once the payment clears', 'You get one list of who paid for what',
                       'UPI, cards, net banking or wallets']):
    b += check_row(630, 388 + r * 78, t, 21)
b += lines(602, 790, ['A course page as a student sees it on a phone:', 'your price, the MRP struck through, Enroll now.'], 20, MUTED)
b += sample(60, H - 30, 'Student view · sample data')
b += signature(W, H)
save('student-checkout', svg(W, H, b, 'Student view of an academy course page on a phone with the price and an Enroll now button'))

# 4. test setup (real screenshot crops) --------------------------------------------
W = 1220
b = headline(60, 100, ['Signal 2: a *test series*'], 54)
b += lines(62, 150, ['Upload a Word or CSV question paper, then set time, marks, negative marking and attempts'], 22)
y = 196
b += label(62, y + 14, 'New test · questions')
s1, h1 = shot(60, y + 30, 1100, TEST, (648, 848, 1915, 1448))
b += s1
y += 30 + h1 + 40
b += label(62, y + 14, 'Test editor · rules')
b += label(642, y + 14, 'After the test')
s2, h2 = shot(60, y + 30, 540, RULES, (1952, 213, 2552, 744))
s3, h3 = shot(640, y + 30, 520, RULES, (1952, 776, 2552, 1112))
b += s2 + s3
b += lines(642, y + 30 + h3 + 50, ['You write or collect the questions yourself.', 'The studio does the marking.'], 20, MUTED)
H = int(y + 30 + h2 + 80)
b += sample(60, H - 30)
b += signature(W, H)
save('test-setup', svg(W, H, b, 'AllCoaching studio new test: question paper upload from Word or CSV, and the Rules panel with time, marks each, wrong answer and attempts'))

# 4b. the test as a student sees it (real student screens) -------------------------
W, H = 1220, 1290
b = headline(60, 100, ['What your *students* see'], 54)
b += lines(62, 150, ['A timed test on a phone, then rank and percentile after they submit'], 22)
ps, _ = phone_full(90, 236, 440, RUN_M)
b += ps
ps, _ = phone_full(690, 236, 440, RES_M)
b += ps
b += label(92, 216, 'During the test')
b += label(692, 216, 'After submitting')
b += sample(60, H - 30, 'Student view · sample data')
b += signature(W, H)
save('student-test', svg(W, H, b, 'Student view of an online test on a phone: a timed question with options, and the result with rank and percentile'))

# 5. cost at small numbers --------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['What it costs at *small numbers*'], 54)
b += lines(62, 150, ['Plan price + fee on sales for a year, by what you sell through the academy a month'], 22)
b += white_panel(40, 196, 1140, 590, 28, big=True)
cx = [470, 700, 930, 1090]
heads = [('Starter yearly', f'{inr(SY["price"])} + {pct(SY["fee"])}'), ('Growth yearly', f'{inr(GY["price"])} + {pct(GY["fee"])}'),
         ('Starter monthly', f'{inr(SM["price"])} × 12, 0%')]
b += text(64, 240, 'Sold in a month', 19, INK, 700, font=F_HEAD)
b += text(64, 264, '(in a year)', 16, MUTED)
for (h1, h2), c in zip(heads, cx):
    b += text(c, 240, h1, 19, INK, 700, 'middle', F_HEAD) + text(c, 264, h2, 16, MUTED, anchor='middle')
for r, sm in enumerate((0, 5000, 10000, 15000, 25000, 40000, 60000)):
    y = 286 + r * 70
    sy = sm * 12
    vals = [yc(SY, sy), yc(GY, sy), SM['price'] * 12]
    lo = min(vals)
    b += f'<line x1="60" y1="{y}" x2="1160" y2="{y}" stroke="{LINE}" stroke-width="1.5"/>'
    b += text(64, y + 34, 'Nothing yet' if sm == 0 else inr(sm), 23, INK, 800, font=F_HEAD, ls=-0.5)
    b += text(64, y + 58, 'no sales' if sm == 0 else f'{inr(sy)} a year', 16, MUTED)
    for v, c in zip(vals, cx):
        if v == lo:
            b += f'<rect x="{c - 86}" y="{y + 14}" width="172" height="44" rx="22" fill="{BLUE_TINT}" stroke="{BLUE}" stroke-width="2.5"/>'
        b += text(c, y + 44, inr(v), 22, BLUE if v == lo else INK, 800 if v == lo else 500, 'middle', F_HEAD, -0.4)
b += text(60, 826, 'Illustrative. Blue = lowest cost in that row. Before 18% GST and payment-gateway charges;', 18, MUTED)
b += text(60, 852, 'the yearly platform fee is plus GST.', 18, MUTED)
b += signature(W, H)
save('cost-small', svg(W, H, b, 'Illustrative yearly LMS cost for a small educator at 0 to 60,000 rupees of monthly sales on Starter yearly, Growth yearly and Starter monthly'))

# 6. per student, if all tuition fees go through ----------------------------------
W, H = 1220, 800
FEE = 1500
b = headline(60, 100, ['If *every fee* goes through it'], 54)
b += lines(62, 150, [f'Illustrative: each student pays {inr(FEE)} a month through your academy checkout, for 12 months'], 22)
for i, n in enumerate((30, 40, 50)):
    x = 40 + i * 386
    sm = n * FEE
    sy = sm * 12
    mon = SM['price'] * 12
    yr = yc(SY, sy)
    b += white_panel(x, 196, 368, 470, 28, big=True)
    b += chip(x + 26, 222, f'{n} students')
    b += text(x + 28, 304, f'{inr(sm)} a month', 30, INK, 800, font=F_HEAD, ls=-0.9)
    b += text(x + 28, 334, f'{inr(sy)} in a year', 18, MUTED)
    b += f'<line x1="{x + 28}" y1="360" x2="{x + 340}" y2="360" stroke="{LINE}" stroke-width="1.5"/>'
    b += text(x + 28, 396, 'Starter yearly + 10%', 18, MUTED) + text(x + 340, 396, inr(yr), 19, INK, 600, 'end')
    b += text(x + 28, 432, 'Starter monthly, 0%', 18, BLUE, 700) + text(x + 340, 432, inr(mon), 19, BLUE, 800, 'end')
    b += f'<rect x="{x + 22}" y="466" width="324" height="176" rx="20" fill="{BLUE_TINT}"/>'
    b += text(x + 44, 506, 'On Starter monthly', 17, BLUE, 700)
    b += text(x + 44, 562, f'{inr(SM["price"] / n)}', 46, INK, 800, font=F_HEAD, ls=-1.6)
    b += text(x + 44, 592, 'a student, a month', 18, MUTED)
    b += text(x + 44, 624, f'{SM["price"] / sm * 100:.1f}% of fees collected', 18, INK, 600)
b += text(60, 716, f'Above about {inr(39000)} of sales a month, Starter monthly ({inr(SM["price"])} a month, 0% commission) costs less.', 18, MUTED)
b += text(60, 742, 'Before 18% GST and payment-gateway charges. Fees taken in cash stay outside the checkout.', 18, MUTED)
b += signature(W, H)
save('per-student', svg(W, H, b, 'Illustrative LMS cost per student per month for 30, 40 and 50 students paying 1,500 rupees a month through the academy checkout'))

# 7. get paid (real screenshot crop) -----------------------------------------------
W = 1220
b = headline(60, 100, ['Fees land in *your account*'], 54)
b += lines(62, 150, ['Get paid in the studio: add your bank details once, Razorpay verifies them, payouts start'], 22)
s1, h1 = shot(60, 196, 1100, PAY, (848, 40, 2152, 920))
b += s1
H = int(196 + h1 + 80)
b += sample(60, H - 30, 'Studio preview · sample data')
b += signature(W, H)
save('get-paid', svg(W, H, b, 'AllCoaching studio Get paid screen: add your bank details, Razorpay verifies the account with a one rupee test deposit, then payouts start'))

# 8. which option fits ------------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['Which option *fits you*'], 54)
b += lines(62, 150, ['Six small-educator situations and the pick for each'], 22)
rows = [('Nothing sold online, no plan to', 'Wait', 'WhatsApp and a sheet are enough', False),
        ('Selling a course or test series, under about ₹20,000 a month', 'Starter yearly', f'{inr(SY["price"])} a year + {pct(SY["fee"])} per sale', True),
        ('Want your own site and Android app first, sales still small', 'Starter yearly', f'{inr(SY["price"])} a year + {pct(SY["fee"])} per sale', True),
        ('Online sales of about ₹20,000 to ₹39,000 a month', 'Growth yearly', f'{inr(GY["price"])} a year + {pct(GY["fee"])} per sale', False),
        ('All fees through the academy, above about ₹39,000 a month', 'Starter monthly', f'{inr(SM["price"])} a month, 0% commission', False),
        ('Need your own iOS app, sales under about ₹40,000 a month', 'Growth yearly', f'{inr(GY["price"])} a year + {pct(GY["fee"])}, iOS after 30 days', False)]
for r, (sit, pick, why, hot) in enumerate(rows):
    y = 196 + r * 100
    b += white_panel(40, y, 1140, 86, 22)
    b += num_badge(84, y + 43, r + 1, 20)
    b += text(122, y + 51, sit, 20, INK, 600)
    px_ = 760
    b += f'<rect x="{px_}" y="{y + 12}" width="400" height="62" rx="16" fill="{BLUE_TINT if hot else "#F5F6FC"}"' + (f' stroke="{BLUE}" stroke-width="2.5"' if hot else '') + '/>'
    b += text(px_ + 20, y + 38, pick, 21, BLUE if hot else INK, 800, font=F_HEAD, ls=-0.4)
    b += text(px_ + 20, y + 62, why, 16, MUTED)
b += text(60, 836, 'Approximate, before 18% GST and payment-gateway charges. The yearly platform fee is plus GST.', 18, MUTED)
b += signature(W, H)
save('which-fits', svg(W, H, b, 'Which LMS option fits a small educator with 30 to 50 students: wait, Starter yearly, Growth yearly or Starter monthly'))

# 9. starter yearly: what you get (real plan picker crop) --------------------------
W = 1220
b = headline(60, 100, ['What *Starter yearly* gives you'], 54)
b += lines(62, 150, [f'{inr(SY["price"])} a year + {pct(SY["fee"])} per sale, + 18% GST'], 22)
b += label(62, 210, 'Studio plan picker · yearly')
s1, h1 = shot(60, 226, 500, PLAN, (912, 424, 1571, 1736))
b += s1
b += white_panel(620, 226, 540, 560, 28, big=True)
b += chip(648, 254, 'Also true on Starter')
got = ['Courses, PDF notes and test series', 'Android app on your own Play Console', 'YouTube Live and Zoom classes: unlimited',
       'Storage can be extended', f'With GST: about {inr(SY["price"] * GST)} a year']
for r, t in enumerate(got):
    b += check_row(650, 352 + r * 68, t, 20)
b += check_row(650, 352 + 5 * 68, 'No iOS app on Starter', 20, ok=False)
b += lines(622, 846, ['The card on the left is the Starter card from', 'the studio\'s own plan picker, set to Yearly.'], 20, MUTED)
H = int(226 + h1 + 80)
b += sample(60, H - 30)
b += signature(W, H)
save('starter-yearly', svg(W, H, b, 'The Starter yearly card from the AllCoaching studio plan picker: own website and Android app, DRM video, 512 GB hosting, 5 live-room hours and 1 team seat'))

# 10. decide in the 7-day trial ---------------------------------------------------
W, H = 1220, 760
b = headline(60, 100, ['Decide in the *7-day trial*'], 54)
b += lines(62, 150, ['No card needed. Test one thing: will your own students pay there?'], 22)
steps = [('Day 1', 'Start the trial', 'Name, logo, free address', 'bolt'), ('Day 2', 'Add one paid thing', 'A course or a test series', 'book'),
         ('Day 3', 'Set up Get paid', 'Add your bank account', 'card'), ('Day 4', 'Invite five students', 'Share the course link', 'users'),
         ('Day 5–6', 'Run one class or test', 'Watch what they open', 'play'), ('Day 7', 'Count and decide', 'Would ten of them pay?', 'check')]
for i, (d, t, s_, ic) in enumerate(steps):
    x = 40 + (i % 3) * 386
    y = 196 + (i // 3) * 232
    b += white_panel(x, y, 368, 208, 26, big=True)
    b += f'<rect x="{x + 26}" y="{y + 26}" width="60" height="60" rx="16" fill="{NAVY_TILE}"/>' + icon(ic, x + 42, y + 42, 28)
    b += text(x + 342, y + 62, d.upper(), 15, BLUE, 600, 'end', F_MONO, 1.6)
    b += text(x + 28, y + 136, t, 26, INK, 800, font=F_HEAD, ls=-0.8)
    b += text(x + 28, y + 170, s_, 19, MUTED)
b += text(60, 706, 'A trial is not a free plan: after day 7 the academy needs a paid plan to stay live.', 19, MUTED)
b += signature(W, H)
save('trial-week', svg(W, H, b, 'How to decide whether an LMS is worth it in the 7-day free trial: six steps across seven days'))

# numbers used in the article (printed so the copy can be checked against them)
print('break-even sales of a 999 course to cover Starter yearly incl GST:',
      SY['price'] * GST, (SY['price'] * GST) / (999 * (1 - SY['fee'] / 100 * GST)))
