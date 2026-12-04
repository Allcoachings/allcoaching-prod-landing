"""Graphics for /blog/yearly-vs-monthly-lms-plan-for-coaching.

Run:  python .claude/skills/academy-guide-blog/graphics/yearly-vs-monthly-lms-plan-for-coaching.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/yearly-vs-monthly-lms-plan-for-coaching

Real screens (studio code rendered with sample data, captured 1 Dec 2026): assets/x/shots/studio/
transactions-detail, payouts, plan-picker-yearly, plan-picker-monthly, plan-usage, payments-get-paid,
dashboard-home, transactions-list. Each is cropped to the panel that matters so its text stays readable
in the 610 px reading column. Every rupee figure is computed here from PLANS in .claude/scripts/x_plans.py
(before 18% GST and payment-gateway charges); nothing is typed by hand.
"""
import base64, io, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'yearly-vs-monthly-lms-plan-for-coaching'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
SHOTS = os.path.join(ROOT, 'assets', 'x', 'shots', 'studio')


def crop(name, x0, y0, x1, y1, out_w=2200):
    """Crop a studio screenshot. Coordinates are in the 1600 x 1000 viewport (files are 2x).
    Returns (data URI, height / width)."""
    im = Image.open(os.path.join(SHOTS, name + '.webp')).convert('RGB')
    k = im.width / 1600
    im = im.crop((round(x0 * k), round(y0 * k), round(x1 * k), round(y1 * k)))
    if im.width > out_w:
        im = im.resize((out_w, round(im.height * out_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=90, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), (y1 - y0) / (x1 - x0)

# plans: read the PLANS dict only (running x_plans.py would rewrite site pages)
_src = open(os.path.join(ROOT, '.claude', 'scripts', 'x_plans.py'), encoding='utf-8').read()
_ns = {}
exec(_src[_src.index('PLANS = {'):_src.index('CHECK = ')], _ns)
PL = _ns['PLANS']
Y = {p['name']: p for p in PL['yearly']}
M = {p['name']: p for p in PL['monthly']}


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


def yc(n, sales_year):
    return Y[n]['price'] + Y[n]['fee'] / 100 * sales_year


def mc(n):
    return M[n]['price'] * 12


def pct(v):
    return f'{v:g}%'


def save(name, doc):
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', name)


_w = [0]


def window(x, y, w, shot, bar=True):
    """A cropped real screenshot in a plain browser-style window. shot = crop(...)."""
    _w[0] += 1
    cid = f'w{_w[0]}'
    bh = 34 if bar else 0
    data, ar = shot
    h = w * ar
    s = (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h + bh}" rx="16"/></clipPath></defs>'
         f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h + bh}" rx="16" fill="#fff"/></g>'
         f'<g clip-path="url(#{cid})">')
    if bar:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{bh}" fill="#ECEDF2"/>'
        for i, c in enumerate(('#FF5F57', '#FEBC2E', '#28C840')):
            s += f'<circle cx="{x + 22 + i * 20}" cy="{y + 17}" r="6" fill="{c}"/>'
    s += f'<image href="{data}" x="{x}" y="{y + bh}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/></g>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h + bh}" rx="16" fill="none" stroke="#D9DCE6" stroke-width="1.5"/>'
    return s, h + bh


def sample(x, y, t='Studio preview · sample data', anchor='start'):
    return text(x, y, t, 17, MUTED, 500, anchor)


S30 = 30000 * 12   # the reader's sales: ₹30,000 a month

# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 290, ['Yearly with a fee,', 'or *monthly at 0%?*'], 74)
b += lines(84, 430, ['The break-even maths for an LMS plan,', 'worked out at your own course sales.'], 27, MUTED)
b += check_row(84, 560, f'Yearly: from {inr(Y["Starter"]["price"])} a year + {pct(Y["Starter"]["fee"])} per sale', 25)
b += check_row(84, 618, f'Monthly: from {inr(M["Starter"]["price"])} a month, 0% commission', 25)
b += check_row(84, 676, 'One formula tells you which costs less', 25)
b += text(84, 760, 'Prices + 18% GST · 7-day free trial, no card', 21, MUTED)
ws, wh = window(850, 190, 680, crop('transactions-detail', 405, 140, 1115, 600))
b += ws
b += sample(850, 190 + wh + 36, 'Studio preview · sample data: one order on a 7.5% fee plan')
save('cover', svg(1600, 900, b, 'Yearly LMS plan with a fee per sale or monthly plan at 0% commission: which costs less'))

# 2. formula ----------------------------------------------------------------------
W, H = 1220, 800
b = headline(60, 100, ['The *break-even* formula'], 54)
b += lines(62, 150, ['The yearly sales at which a fee plan and a 0% plan cost the same'], 22)
b += white_panel(40, 196, 1140, 190, 28, big=True)
b += text(610, 262, 'Price gap in a year  ÷  fee %', 40, INK, 800, 'middle', F_HEAD, -1.4)
b += text(610, 318, '=  break-even sales in a year', 40, BLUE, 800, 'middle', F_HEAD, -1.4)
b += text(610, 358, 'Price gap = 12 × monthly price − yearly price', 20, MUTED, 500, 'middle')
for i, n in enumerate(Y):
    y = 420 + i * 96
    gap = mc(n) - Y[n]['price']
    be = gap / (Y[n]['fee'] / 100)
    b += white_panel(40, y, 1140, 80, 22)
    b += f'<rect x="60" y="{y + 16}" width="120" height="48" rx="14" fill="{NAVY_TILE}"/>' + text(120, y + 48, n, 21, '#fff', 700, 'middle', F_HEAD)
    b += text(204, y + 49, f'({inr(mc(n))} − {inr(Y[n]["price"])})  ÷  {pct(Y[n]["fee"])}', 24, INK, 600, font=F_HEAD, ls=-0.4)
    b += text(640, y + 49, '=', 24, MUTED, 600)
    b += text(672, y + 49, f'{inr(be)} a year', 24, BLUE, 800, font=F_HEAD, ls=-0.4)
    b += text(1158, y + 49, f'{inr(be / 12)} a month', 21, INK, 600, 'end')
b += text(60, 736, 'Below that figure, the yearly plan of that tier costs less. Above it, the monthly plan does.', 19, MUTED)
b += text(60, 764, 'Before 18% GST and payment-gateway charges.', 19, MUTED)
b += signature(W, H)
save('formula', svg(W, H, b, 'Break-even formula for a yearly LMS plan with a fee per sale versus a monthly plan at 0% commission'))

# 3. cost chart (no iOS needed) ---------------------------------------------------
W, H = 1220, 920
b = headline(60, 100, ['What each plan costs *in a year*'], 54)
b += lines(62, 150, ['Plan price + fee on sales, at your monthly course sales. No iOS app needed.'], 22)
b += white_panel(40, 196, 1140, 640, 28, big=True)
x0, x1, y0, y1 = 150, 960, 760, 250       # plot area
XM, YM = 60000, 80000


def px(sm):
    return x0 + (x1 - x0) * sm / XM


def py(c):
    return y0 - (y0 - y1) * c / YM


for c in range(0, YM + 1, 20000):
    b += f'<line x1="{x0}" y1="{py(c)}" x2="{x1}" y2="{py(c)}" stroke="{LINE}" stroke-width="1.5"/>'
    b += text(x0 - 14, py(c) + 6, inr(c), 17, MUTED, anchor='end')
for sm in range(0, XM + 1, 10000):
    b += text(px(sm), y0 + 32, inr(sm), 17, MUTED, anchor='middle')
b += text((x0 + x1) / 2, y0 + 62, 'Course sales in a month', 18, MUTED, 600, 'middle')
series = [('Starter yearly', lambda s: yc('Starter', s * 12)), ('Growth yearly', lambda s: yc('Growth', s * 12)),
          ('Pro yearly', lambda s: yc('Pro', s * 12)), ('Starter monthly', lambda s: mc('Starter'))]
for nm, fn in series:
    b += f'<line x1="{px(0)}" y1="{py(fn(0))}" x2="{px(XM)}" y2="{py(fn(XM))}" stroke="#B9BECC" stroke-width="3" stroke-linecap="round"/>'
be1 = (Y['Growth']['price'] - Y['Starter']['price']) / ((Y['Starter']['fee'] - Y['Growth']['fee']) / 100) / 12
be2 = (mc('Starter') - Y['Growth']['price']) / (Y['Growth']['fee'] / 100) / 12
env = [(0, yc('Starter', 0)), (be1, yc('Starter', be1 * 12)), (be2, mc('Starter')), (XM, mc('Starter'))]
b += '<path d="M' + ' L'.join(f'{px(a):.1f} {py(c):.1f}' for a, c in env) + f'" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
for a, c in env[1:3]:
    b += f'<circle cx="{px(a)}" cy="{py(c)}" r="10" fill="#fff" stroke="{BLUE}" stroke-width="5"/>'
# end labels (right of the plot)
ends = sorted(((fn(XM), nm) for nm, fn in series), reverse=True)
ly_prev = 0
for c, nm in ends:
    ly_ = max(py(c), ly_prev + 56)
    ly_prev = ly_
    b += text(x1 + 16, ly_ + 7, nm, 19, BLUE if nm == 'Starter monthly' else INK, 700, font=F_HEAD, ls=-0.3)
    b += text(x1 + 16, ly_ + 29, inr(c) + f' at {inr(XM)}', 15, MUTED)
b += text(px(be1) + 22, py(yc('Starter', be1 * 12)) + 40, f'{inr(be1)} a month', 18, BLUE, 700)
b += text(px(be1) + 22, py(yc('Starter', be1 * 12)) + 62, 'Growth yearly takes over', 16, MUTED)
b += text(px(be2) + 14, py(mc('Starter')) + 40, f'about {inr(round(be2, -3))} a month', 18, BLUE, 700)
b += text(px(be2) + 14, py(mc('Starter')) + 62, 'Starter monthly takes over', 16, MUTED)
b += f'<line x1="70" y1="878" x2="120" y2="878" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>' + text(134, 884, 'Lowest-cost plan at that sales level. Before 18% GST and gateway charges.', 18, MUTED)
b += signature(W, H)
save('cost-chart', svg(W, H, b, 'Yearly cost of each AllCoaching plan by monthly course sales, with the lowest-cost plan highlighted'))

# 4. the reader's numbers: ₹30,000 a month ----------------------------------------
W, H = 1220, 800
b = headline(60, 100, [f'At *{inr(30000)} a month* of sales'], 54)
b += lines(62, 150, [f'{inr(S30)} of course sales in a year: what each plan costs in that year'], 22)
b += white_panel(40, 196, 1140, 500, 28, big=True)
rows = sorted([(yc(n, S30), n + ' yearly', Y[n]['price'], f'{inr(Y[n]["price"])} + {pct(Y[n]["fee"])}') for n in Y] +
              [(mc(n), n + ' monthly', mc(n), f'{inr(M[n]["price"])} × 12, 0%') for n in M], key=lambda r: (r[0], r[1] != 'Starter yearly'))
bx, bw = 330, 620
mx = rows[-1][0]
for i, (tot, nm, fixed, how) in enumerate(rows):
    y = 228 + i * 76
    if i == 0:
        b += f'<rect x="56" y="{y - 6}" width="1108" height="70" rx="16" fill="{BLUE_TINT}"/>'
    b += text(76, y + 26, nm, 22, INK, 700, font=F_HEAD, ls=-0.4)
    b += text(76, y + 50, how, 16, MUTED)
    fw, tw = bw * fixed / mx, bw * tot / mx
    b += f'<rect x="{bx}" y="{y + 10}" width="{tw:.1f}" height="38" rx="10" fill="{BLUE}" opacity=".55"/>'
    b += f'<rect x="{bx}" y="{y + 10}" width="{fw:.1f}" height="38" rx="10" fill="{NAVY_TILE}"/>'
    b += text(bx + tw + 14, y + 37, inr(tot), 23, BLUE if i == 0 else INK, 800, font=F_HEAD, ls=-0.4)
    if i == 0:
        b += text(bx + tw + 120, y + 37, 'lowest', 17, BLUE, 700)
b += f'<rect x="60" y="722" width="26" height="18" rx="5" fill="{NAVY_TILE}"/>' + text(96, 737, 'Plan price', 18, MUTED)
b += f'<rect x="216" y="722" width="26" height="18" rx="5" fill="{BLUE}" opacity=".55"/>' + text(252, 737, 'Fee on your sales', 18, MUTED)
b += text(60, 770, 'Illustrative, before 18% GST and payment-gateway charges.', 18, MUTED)
b += signature(W, H)
save('worked-30k', svg(W, H, b, 'Yearly versus monthly LMS plan cost at 30,000 rupees of course sales a month on all six AllCoaching plans'))

# 5. order breakdown (real screenshot) --------------------------------------------
W, H = 1220, 1240
b = headline(60, 100, ['Where *each rupee* of a sale goes'], 54)
b += lines(62, 150, ['One order in the studio, on a yearly plan with a 7.5% fee'], 22)
OX0, OY0, OX1, OY1 = 380, 60, 1120, 600
ws, wh = window(60, 190, 1100, crop('transactions-detail', OX0, OY0, OX1, OY1))
b += ws
k = 1100 / (OX1 - OX0)
for n, iy in ((1, 415), (2, 448), (3, 481), (4, 517)):
    b += num_badge(60 + (399 - OX0) * k, 190 + 34 + (iy - OY0) * k, n, 19)
ly = 190 + wh + 56
leg = [(1, 'Platform fee', 'Your plan\'s fee: 10%, 7.5% or 5% on yearly, 0% on monthly'), (2, 'GST on fee', '18% of the platform fee, not of the sale'),
       (3, 'Payment gateway', 'Razorpay\'s charge for that payment, on any plan'), (4, 'Net to you', 'What is yours from this order')]
for i, (n, t, s_) in enumerate(leg):
    cx, cy = 60 + (i % 2) * 560, ly + (i // 2) * 62
    b += num_badge(cx + 19, cy, n, 19) + text(cx + 52, cy - 2, t, 21, INK, 700, font=F_HEAD, ls=-0.3) + text(cx + 52, cy + 22, s_, 16, MUTED)
b += sample(60, H - 30)
b += signature(W, H)
save('order-breakdown', svg(W, H, b, 'AllCoaching studio order breakdown: subtotal, platform fee, GST on fee, payment gateway charge and net to the educator'))

# 6. payouts (real screenshot) ----------------------------------------------------
W = 1220
b = headline(60, 100, ['See *what came off* every sale'], 54)
b += lines(62, 150, ['Payout in the studio: sales collected, the fee, GST on the fee, the gateway charge'], 22)
ws, wh = window(60, 190, 1100, crop('payouts', 440, 190, 1490, 952))
b += ws
H = round(190 + wh + 90)
b += sample(60, H - 30)
b += signature(W, H)
save('payouts', svg(W, H, b, 'AllCoaching studio Payout screen showing sales collected, AllCoaching fee, GST on fee and payment gateway charge'))

# 6b. plan picker, yearly and monthly (real screenshots) ---------------------------
b = headline(60, 100, ['Two ways to pay for *the same studio*'], 54)
b += lines(62, 150, ['The plan picker in the studio: Yearly with a fee per sale, Monthly at 0%'], 22)
ws, wh = window(60, 190, 1100, crop('plan-picker-yearly', 440, 100, 1490, 446))
b += ws
y2 = 190 + wh + 34
ws, wh2 = window(60, y2, 1100, crop('plan-picker-monthly', 440, 100, 1490, 446))
b += ws
H = round(y2 + wh2 + 90)
b += sample(60, H - 30)
b += signature(W, H)
save('plan-picker', svg(W, H, b, 'AllCoaching studio plan picker on Yearly and on Monthly: Starter, Growth and Pro prices and the share of each sale you keep'))

# 7. get paid (real screenshot) ---------------------------------------------------
b = headline(60, 100, ['Same checkout on *every plan*'], 54)
b += lines(62, 150, ['Get paid in the studio: add your bank account once, in three steps'], 22)
ws, wh = window(60, 190, 1100, crop('payments-get-paid', 440, 30, 1490, 500))
b += ws
H = round(190 + wh + 90)
b += sample(60, H - 30)
b += signature(W, H)
save('get-paid', svg(W, H, b, 'AllCoaching studio Get paid screen: add your bank details, Razorpay verifies the account, payouts start'))

# 7b. plan and usage (real screenshot) --------------------------------------------
b = headline(60, 100, ['Your limits, *as you use them*'], 54)
b += lines(62, 150, ['Settings, Plan: the plan you are on, then storage, team seats and live hours used'], 22)
ws, wh = window(60, 190, 1100, crop('plan-usage', 440, 130, 1490, 660))
b += ws
H = round(190 + wh + 90)
b += sample(60, H - 30)
b += signature(W, H)
save('plan-usage', svg(W, H, b, 'AllCoaching studio Plan screen: current plan, share of each sale you keep, and usage of storage, team seats, live hours and bandwidth'))

# 8. what else differs ------------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['What changes *besides the price*'], 54)
b += lines(62, 150, ['Yearly and monthly are not the same plan with a different bill'], 22)
b += white_panel(40, 196, 1140, 580, 28, big=True)
cols = [(Y, 'Starter'), (M, 'Starter'), (Y, 'Growth'), (M, 'Growth'), (Y, 'Pro'), (M, 'Pro')]
cxs = [330 + i * 148 + (i // 2) * 14 for i in range(6)]
for i in range(3):
    gx = cxs[i * 2] - 70
    b += f'<rect x="{gx}" y="216" width="288" height="540" rx="18" fill="#F5F6FC"/>'
    b += text(gx + 144, 252, ['Starter', 'Growth', 'Pro'][i], 23, INK, 800, 'middle', F_HEAD, -0.5)
for (d, n), cx in zip(cols, cxs):
    yr = d is Y
    b += text(cx, 284, 'Yearly' if yr else 'Monthly', 17, BLUE if yr else MUTED, 700, 'middle')
rws = [('Plan price', lambda d, n: inr(d[n]['price'])), ('Fee per sale', lambda d, n: pct(d[n]['fee'])),
       ('Private video hosting', lambda d, n: d[n]['storage']), ('Video quality', lambda d, n: d[n]['video']),
       ('Built-in live room', lambda d, n: f'{d[n]["live"]} h/month'), ('Team seats', lambda d, n: str(d[n]['seats'])),
       ('Own iOS app', lambda d, n: 'After 30 days' if d[n]['ios'] else 'No')]
for r, (lab, fn) in enumerate(rws):
    y = 312 + r * 62
    b += f'<line x1="60" y1="{y}" x2="1160" y2="{y}" stroke="{LINE}" stroke-width="1.5"/>'
    b += text(64, y + 39, lab, 19, INK, 700, font=F_HEAD, ls=-0.3)
    for (d, n), cx in zip(cols, cxs):
        v = fn(d, n)
        other = fn(M if d is Y else Y, n)
        strong = v != other and lab not in ('Plan price', 'Fee per sale')
        b += text(cx, y + 39, v, 16 if len(v) > 9 else 18, INK, 700 if strong else 400, 'middle')
b += text(60, 816, 'Bold = differs between yearly and monthly of the same plan.', 18, MUTED)
b += text(60, 844, 'Prices + 18% GST. Storage can be extended on any plan.', 18, MUTED)
b += signature(W, H)
save('plan-differences', svg(W, H, b, 'Yearly versus monthly AllCoaching plans compared on storage, video quality, live-room hours, team seats and iOS app'))

# 9. cash flow --------------------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['Total cost vs *cash each month*'], 54)
b += lines(62, 150, [f'Paid so far, month by month, at {inr(30000)} of sales a month'], 22)
b += white_panel(40, 196, 1140, 580, 28, big=True)
x0, x1, y0, y1 = 150, 900, 700, 250
YM = 50000


def cx_(m):
    return x0 + (x1 - x0) * m / 12


def cy_(c):
    return y0 - (y0 - y1) * c / YM


for c in range(0, YM + 1, 10000):
    b += f'<line x1="{x0}" y1="{cy_(c)}" x2="{x1}" y2="{cy_(c)}" stroke="{LINE}" stroke-width="1.5"/>' + text(x0 - 14, cy_(c) + 6, inr(c), 17, MUTED, anchor='end')
for m in range(1, 13):
    b += text(cx_(m), y0 + 32, str(m), 17, MUTED, anchor='middle')
b += text((x0 + x1) / 2, y0 + 62, 'Month', 18, MUTED, 600, 'middle')
gp, gf = Y['Growth']['price'], Y['Growth']['fee'] / 100 * 30000
sp = M['Starter']['price']
ya = [(m, gp + gf * m) for m in range(0, 13)]
ma = [(m, sp * m) for m in range(1, 13)]
b += '<path d="M' + ' L'.join(f'{cx_(m):.1f} {cy_(c):.1f}' for m, c in ya) + f'" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
b += '<path d="M' + ' L'.join(f'{cx_(m):.1f} {cy_(c):.1f}' for m, c in [(0, 0)] + ma) + f'" fill="none" stroke="{NAVY_TILE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
for m, c in ya[1:]:
    b += f'<circle cx="{cx_(m)}" cy="{cy_(c)}" r="6" fill="#fff" stroke="{BLUE}" stroke-width="3.5"/>'
for m, c in ma:
    b += f'<circle cx="{cx_(m)}" cy="{cy_(c)}" r="6" fill="#fff" stroke="{NAVY_TILE}" stroke-width="3.5"/>'
cross = gp / (sp - gf)
first = next(m for m in range(1, 13) if gp + gf * m < sp * m)
b += f'<line x1="{cx_(cross)}" y1="{y1}" x2="{cx_(cross)}" y2="{y0}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 7"/>'
b += text(cx_(cross) - 14, y1 + 22, f'From month {first},', 18, BLUE, 700, 'end')
b += text(cx_(cross) - 14, y1 + 46, 'yearly has cost less', 18, BLUE, 700, 'end')
b += text(x1 + 18, cy_(ya[-1][1]) + 4, 'Growth yearly', 20, BLUE, 800, font=F_HEAD, ls=-0.3)
b += text(x1 + 18, cy_(ya[-1][1]) + 28, f'{inr(ya[-1][1])} by month 12', 16, MUTED)
b += text(x1 + 18, cy_(ma[-1][1]) + 4, 'Starter monthly', 20, INK, 800, font=F_HEAD, ls=-0.3)
b += text(x1 + 18, cy_(ma[-1][1]) + 28, f'{inr(ma[-1][1])} by month 12', 16, MUTED)
b += text(cx_(0) + 16, cy_(gp) - 72, f'{inr(gp)} on day one', 17, BLUE, 700)
b += text(60, 816, f'Illustrative: {inr(gp)} once + {inr(gf)} a month in fees, against {inr(sp)} every month.', 18, MUTED)
b += text(60, 844, 'Before 18% GST and payment-gateway charges.', 18, MUTED)
b += signature(W, H)
save('cash-flow', svg(W, H, b, 'Cumulative cost of a yearly LMS plan with a fee versus a monthly plan at 0% commission over twelve months'))

# 10. which plan fits -------------------------------------------------------------
W, H = 1220, 800
b = headline(60, 100, ['Which plan *fits your sales*'], 54)
b += lines(62, 150, ['Lowest yearly cost by course sales in a month. Lanes are not drawn to scale.'], 22)
be_a = round(be1, -3)
be_b = round(be2, -3)
be_c = round((Y['Pro']['price'] - Y['Growth']['price']) / ((Y['Growth']['fee'] - Y['Pro']['fee']) / 100) / 12, -3)
be_d = round((mc('Growth') - Y['Pro']['price']) / (Y['Pro']['fee'] / 100) / 12, -3)
lanes = [('No iOS app needed', [(f'Under about {inr(be_a)}', 'Starter yearly', f'{inr(Y["Starter"]["price"])} a year + {pct(Y["Starter"]["fee"])}'),
                                (f'{inr(be_a)} to {inr(be_b)}', 'Growth yearly', f'{inr(Y["Growth"]["price"])} a year + {pct(Y["Growth"]["fee"])}'),
                                (f'Above about {inr(be_b)}', 'Starter monthly', f'{inr(M["Starter"]["price"])} a month, 0%')], 1),
         ('Own iOS app needed', [(f'Under about {inr(be_c)}', 'Growth yearly', f'{inr(Y["Growth"]["price"])} a year + {pct(Y["Growth"]["fee"])}'),
                                 (f'{inr(be_c)} to {inr(be_d)}', 'Pro yearly', f'{inr(Y["Pro"]["price"])} a year + {pct(Y["Pro"]["fee"])}'),
                                 (f'Above about {inr(be_d)}', 'Growth monthly', f'{inr(M["Growth"]["price"])} a month, 0%')], 0)]
for li, (title, segs, you) in enumerate(lanes):
    y = 200 + li * 262
    b += white_panel(40, y, 1140, 236, 28, big=True)
    b += f'<rect x="64" y="{y + 22}" width="{len(title) * 11.6 + 36:.0f}" height="40" rx="20" fill="{NAVY_TILE}"/>' + text(82, y + 49, title, 19, '#fff', 700, font=F_HEAD)
    for si, (rng, plan, price) in enumerate(segs):
        sx = 64 + si * 366
        hot = si == you
        b += f'<rect x="{sx}" y="{y + 84}" width="354" height="128" rx="18" fill="{BLUE_TINT if hot else "#F5F6FC"}"' + (f' stroke="{BLUE}" stroke-width="3"' if hot else '') + '/>'
        b += text(sx + 22, y + 116, rng + ' a month', 17, BLUE if hot else MUTED, 700)
        b += text(sx + 22, y + 156, plan, 29, INK, 800, font=F_HEAD, ls=-0.9)
        b += text(sx + 22, y + 188, price, 18, MUTED)
        if hot:
            b += f'<rect x="{sx + 226}" y="{y + 162}" width="112" height="32" rx="16" fill="{BLUE}"/>' + text(sx + 282, y + 184, f'{inr(30000)} here', 15, '#fff', 700, 'middle')
b += text(60, 752, 'Approximate, before 18% GST and payment-gateway charges. The yearly platform fee is plus GST.', 18, MUTED)
b += signature(W, H)
save('which-plan-fits', svg(W, H, b, 'Which AllCoaching plan fits by monthly course sales, with and without an iOS app'))

# 11. studio home (real screenshot) ------------------------------------------------
W = 1220
b = headline(60, 100, ['Use your *real sales*, not a guess'], 54)
b += lines(62, 150, ['Studio home: revenue for the period you choose, opened as a chart'], 22)
ws, wh = window(60, 190, 1100, crop('dashboard-home', 529, 12, 1306, 524))
b += ws
H = round(190 + wh + 90)
b += sample(60, H - 30)
b += signature(W, H)
save('studio-home', svg(W, H, b, 'AllCoaching studio home with revenue for the last 30 days opened as a chart'))

# 12. transactions (real screenshot) ------------------------------------------------
b = headline(60, 100, ['Every order, *with its net*'], 54)
b += lines(62, 150, ['Transactions in the studio: gross sales, platform fee and net to you for the period'], 22)
ws, wh = window(60, 190, 1100, crop('transactions-list', 590, 62, 1556, 138))      # period tiles
b += ws
y2 = 190 + wh + 26
ws, wh2 = window(60, y2, 1100, crop('transactions-list', 590, 194, 1556, 468), bar=False)   # order rows
b += ws
H = round(y2 + wh2 + 90)
b += sample(60, H - 30)
b += signature(W, H)
save('transactions', svg(W, H, b, 'AllCoaching studio Transactions list with gross sales, platform fee, net to you and one row per order'))
