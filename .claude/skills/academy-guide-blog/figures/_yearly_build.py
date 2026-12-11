"""Premium figures for yearly-vs-monthly-lms-plan-for-coaching.
Run from .claude/skills/academy-guide-blog/:  python3 figures/_yearly_build.py
then:  python3 scripts/premium_figures.py figures/yearly-vs-monthly-lms-plan-for-coaching.json
Every price and threshold comes from the claim-checked SVG figures and the article; the chart
lines are the plan formulas (yearly price + fee x 12 x monthly sales; monthly price x 12).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'yearly-vs-monthly-lms-plan-for-coaching'
BLUE, INK, MUT, LINE = '#2B44FF', '#151515', '#6B7080', '#ECEDF1'


def inr(n):
    s = str(int(round(n)))
    if len(s) <= 3:
        return '₹' + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return '₹' + ','.join(parts) + ',' + tail


def ey(t, col=MUT, mb=14):
    return f'<div style="font:500 9.5px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;color:{col};margin-bottom:{mb}px">{t}</div>'


def foot(t, mt=14):
    return f'<div style="margin-top:{mt}px;font:400 10.5px/1.45 Inter;color:{MUT}">{t}</div>'


F = []

# ---------------------------------------------------------------- cover
F.append({"name": "cover", "bg": "dark", "glows": [[72, 60, 0.55, 520]], "layers": [
    {"type": "text", "font": "mono", "html": "LMS plan · yearly or monthly", "x": 56, "y": 64, "size": 11, "ls": "0.16em",
     "color": "rgba(255,255,255,.6)", "w": 360, "style": "text-transform:uppercase"},
    {"type": "text", "html": "Yearly with a fee, or <span class=bl>monthly at 0%?</span>", "x": 56, "y": 92, "size": 38,
     "weight": 700, "lh": 1.08, "ls": "-0.03em", "w": 330},
    {"type": "text", "html": "The break-even maths for an LMS plan, worked out at your own course sales.",
     "x": 56, "y": 244, "size": 14, "weight": 300, "lh": 1.45, "color": "rgba(255,255,255,.72)", "w": 300},
    {"type": "window", "src": "studio/transactions-detail", "crop": [416, 322, 690, 280], "x": 398, "y": 62, "w": 380},
    {"type": "window", "src": "studio/plan-picker-yearly", "crop": [1204, 125, 272, 62], "chrome": False, "x": 412, "y": 290,
     "w": 196, "z": 2, "style": "border-radius:17px"},
    {"type": "phone", "src": "student/course-buy-m", "crop": [0, 790], "x": 608, "y": 236, "w": 172, "z": 3, "sb": "#FBFAF3"},
]})

# ---------------------------------------------------------------- worked-30k
rows = [("Growth yearly", "₹12,999 + 7.5%", 12999, 27000, True), ("Starter yearly", "₹6,999 + 10%", 6999, 36000, False),
        ("Pro yearly", "₹24,999 + 5%", 24999, 18000, False), ("Starter monthly", "₹3,999 × 12, 0%", 47988, 0, False),
        ("Growth monthly", "₹5,999 × 12, 0%", 71988, 0, False), ("Pro monthly", "₹7,999 × 12, 0%", 95988, 0, False)]
BW = 250
h = (ey('₹3,60,000 of course sales in a year') +
     '<div style="display:flex;gap:16px;margin:-2px 0 16px;font:500 10.5px/1 Inter;color:#6B7080">'
     '<span style="display:flex;align-items:center;gap:6px"><i style="width:10px;height:10px;border-radius:3px;background:#151515;display:block"></i>Plan price</span>'
     f'<span style="display:flex;align-items:center;gap:6px"><i style="width:10px;height:10px;border-radius:3px;background:{BLUE};display:block"></i>Fee on your sales</span></div>')
for i, (n, sub, p, fee, best) in enumerate(rows):
    tot = p + fee
    wp, wf = BW * p / 95988, BW * fee / 95988
    h += (f'<div style="display:grid;grid-template-columns:130px {BW + 10}px 1fr;align-items:center;padding:10px 0;{"border-top:1px solid #F1F2F5" if i else ""}">'
          f'<div><div style="font:700 12.5px/1.2 Inter;letter-spacing:-.01em">{n}</div><div style="font:400 10.5px/1.3 Inter;color:{MUT};margin-top:2px">{sub}</div></div>'
          f'<div style="display:flex;height:14px"><i style="display:block;width:{wp:.1f}px;background:#151515;border-radius:4px 0 0 4px;{"border-radius:4px" if not fee else ""}"></i>'
          + (f'<i style="display:block;width:{wf:.1f}px;background:{BLUE};border-radius:0 4px 4px 0"></i>' if fee else '') + '</div>'
          f'<div style="text-align:right;display:flex;justify-content:flex-end;align-items:center;gap:8px">'
          + ('<span style="font:600 9.5px/1 Inter;padding:4px 7px;border-radius:9px;background:#EEF0FF;color:#2B44FF">lowest</span>' if best else '')
          + f'<span style="font:700 14px/1 Inter;letter-spacing:-.01em;color:{BLUE if best else INK}">{inr(tot)}</span></div></div>')
h += foot('Illustrative, before 18% GST and payment-gateway charges.', 8)
F.append({"name": "worked-30k", "h": 454, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 26, "w": 554, "pad": 22, "html": h}]})

# ---------------------------------------------------------------- plan-picker (two windows)
F.append({"name": "plan-picker", "h": 398, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/plan-picker-yearly", "crop": [455, 212, 1020, 230], "x": 22, "y": 40, "w": 480},
    {"type": "window", "src": "studio/plan-picker-monthly", "crop": [455, 212, 1020, 230], "x": 108, "y": 222, "w": 480, "z": 2},
    {"type": "window", "src": "studio/plan-picker-yearly", "crop": [1204, 125, 272, 62], "chrome": False, "x": 380, "y": 22,
     "w": 170, "z": 3, "style": "border-radius:15px"},
    {"type": "window", "src": "studio/plan-picker-monthly", "crop": [1204, 125, 272, 62], "chrome": False, "x": 30, "y": 206,
     "w": 170, "z": 3, "style": "border-radius:15px"},
]})

# ---------------------------------------------------------------- order breakdown
F.append({"name": "order-breakdown", "h": 346, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/transactions-detail", "crop": [416, 325, 690, 280], "x": 22, "y": 50, "w": 500},
    {"type": "pill", "text": "Your plan’s fee: 7.5% here", "x": 384, "y": 24, "tone": "blue", "z": 3},
    {"type": "pill", "text": "GST: 18% of the fee, not the sale", "x": 330, "y": 292, "z": 3},
]})

# ---------------------------------------------------------------- payouts
F.append({"name": "payouts", "h": 414, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/payouts", "crop": [438, 545, 1039, 405], "x": 22, "y": 130, "w": 500},
    {"type": "window", "src": "studio/payouts", "crop": [456, 192, 1020, 236], "chrome": False, "x": 150, "y": 22, "w": 438,
     "z": 2},
    {"type": "pill", "text": "Razorpay settlement, usually T+2", "x": 330, "y": 368, "tone": "blue", "z": 3},
]})

# ---------------------------------------------------------------- formula
tiers = [("Starter", "(₹47,988 − ₹6,999)<br>÷ 10%", "₹34,158", "₹4,09,890"),
         ("Growth", "(₹71,988 − ₹12,999)<br>÷ 7.5%", "₹65,543", "₹7,86,520"),
         ("Pro", "(₹95,988 − ₹24,999)<br>÷ 5%", "₹1,18,315", "₹14,19,780")]
top = (ey('Break-even sales in a year')
       + f'<div style="font:700 22px/1.25 Inter;letter-spacing:-.025em">Price gap in a year <span style="color:{BLUE}">÷</span> fee % '
       f'<span style="color:{BLUE}">=</span> break-even sales</div>'
       + f'<div style="margin-top:10px;font:400 12px/1.4 Inter;color:{MUT}">Price gap = 12 × monthly price − yearly price</div>')
L = [{"type": "card", "x": 28, "y": 26, "w": 554, "pad": 22, "html": top}]
for i, (t, f, m, y) in enumerate(tiers):
    L.append({"type": "card", "x": 28 + i * 188, "y": 162, "w": 178, "h": 160, "pad": 18, "tone": "blue" if i == 1 else "",
              "html": f'<div style="font:500 9.5px/1 JetBrains Mono;letter-spacing:.12em;text-transform:uppercase;'
                      f'color:{"rgba(255,255,255,.7)" if i == 1 else BLUE};margin-bottom:12px">{t}</div>'
                      f'<div style="font:500 11.5px/1.45 Inter;color:{"rgba(255,255,255,.8)" if i == 1 else MUT};margin-bottom:16px">{f}</div>'
                      f'<div style="font:700 22px/1 Inter;letter-spacing:-.025em;white-space:nowrap">{m}<span style="font:500 11px Inter;letter-spacing:0;margin-left:5px;color:{"rgba(255,255,255,.8)" if i == 1 else MUT}">a month</span></div>'
                      f'<div style="font:500 11px/1.3 Inter;margin-top:6px;color:{"rgba(255,255,255,.8)" if i == 1 else MUT}">{y} a year</div>'})
L.append({"type": "text", "x": 30, "y": 340, "w": 550, "size": 11, "lh": 1.45, "color": MUT,
          "html": "Below that figure, the yearly plan of that tier costs less. Above it, the monthly plan does. "
                  "Before 18% GST and payment-gateway charges."})
F.append({"name": "formula", "h": 386, "glows": [[50, 55, 0.16, 520]], "layers": L})

# ---------------------------------------------------------------- cost chart (svg)
W, Hc = 520, 300
x0, x1, y0, y1 = 52, 370, 16, 262          # plot box
sx = lambda s: x0 + (x1 - x0) * s / 60000
sy = lambda c: y1 - (y1 - y0) * c / 80000
plans = [("Starter yearly", lambda s: 6999 + 12 * 0.10 * s), ("Growth yearly", lambda s: 12999 + 12 * 0.075 * s),
         ("Pro yearly", lambda s: 24999 + 12 * 0.05 * s), ("Starter monthly", lambda s: 47988)]
svg = f'<svg width="{W}" height="{Hc}" viewBox="0 0 {W} {Hc}" style="display:block;font-family:Inter">'
for c in range(0, 80001, 20000):
    svg += (f'<line x1="{x0}" x2="{x1}" y1="{sy(c):.1f}" y2="{sy(c):.1f}" stroke="{LINE}"/>'
            f'<text x="{x0 - 8}" y="{sy(c) + 3.5:.1f}" text-anchor="end" font-size="9.5" fill="#8A8F9E">{inr(c)}</text>')
for s in range(0, 60001, 20000):
    svg += f'<text x="{sx(s):.1f}" y="{y1 + 16}" text-anchor="middle" font-size="9.5" fill="#8A8F9E">{inr(s)}</text>'
svg += f'<text x="{(x0 + x1) / 2:.1f}" y="{y1 + 34}" text-anchor="middle" font-size="10" font-weight="500" fill="{MUT}">Course sales in a month</text>'
for n, f in plans:
    svg += f'<line x1="{sx(0):.1f}" y1="{sy(f(0)):.1f}" x2="{sx(60000):.1f}" y2="{sy(f(60000)):.1f}" stroke="#C3C6D1" stroke-width="1.6"/>'
be2 = (47988 - 12999) / 0.9
env = [(0, 6999), (20000, 30999), (be2, 47988), (60000, 47988)]
svg += '<polyline fill="none" stroke="' + BLUE + '" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" points="' + \
       ' '.join(f'{sx(s):.1f},{sy(c):.1f}' for s, c in env) + '"/>'
for s, c, lab1, lab2, ly in [(20000, 30999, '₹20,000 a month', 'Growth yearly|takes over', 12000),
                             (be2, 47988, 'about ₹39,000 a month', 'Starter monthly|takes over', 26000)]:
    X, Y = sx(s), sy(c)
    LY = sy(ly)
    svg += (f'<line x1="{X:.1f}" x2="{X:.1f}" y1="{Y:.1f}" y2="{y1}" stroke="{BLUE}" stroke-dasharray="3 3" stroke-width="1"/>'
            f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="4.5" fill="#fff" stroke="{BLUE}" stroke-width="2.2"/>'
            f'<text x="{X + 7:.1f}" y="{LY:.1f}" font-size="10.5" font-weight="700" fill="{INK}">{lab1}</text>'
            + ''.join(f'<text x="{X + 7:.1f}" y="{LY + 13 * (k + 1):.1f}" font-size="9.5" fill="{MUT}">{t}</text>' for k, t in enumerate(lab2.split('|'))))
ends = {"Starter yearly": 78999, "Growth yearly": 66999, "Pro yearly": 60999, "Starter monthly": 47988}
nudge = {"Starter yearly": 0, "Growth yearly": -5, "Pro yearly": 7, "Starter monthly": 0}
for n, v in ends.items():
    Y = sy(v) + nudge[n]
    blue = n == "Starter monthly"
    svg += (f'<text x="{x1 + 10}" y="{Y + 3.5:.1f}" font-size="10.5" font-weight="700" fill="{BLUE if blue else INK}">{n}</text>'
            f'<text x="{x1 + 96 if not blue else x1 + 102}" y="{Y + 3.5:.1f}" font-size="10" fill="{MUT}">{inr(v)}</text>')
svg += '</svg>'
legend = (f'<div style="display:flex;gap:18px;align-items:center;margin-top:6px;font:500 10.5px/1.3 Inter;color:{MUT}">'
          f'<span style="display:flex;align-items:center;gap:7px"><i style="width:18px;height:3.4px;border-radius:2px;background:{BLUE};display:block"></i>Lowest-cost plan at that sales level</span>'
          f'<span style="display:flex;align-items:center;gap:7px"><i style="width:18px;height:1.6px;background:#C3C6D1;display:block"></i>Cost in a year · value at ₹60,000</span></div>')
F.append({"name": "cost-chart", "h": 430, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 24, "w": 554, "pad": 18,
     "html": ey('Plan price + fee on sales, in a year · no iOS app needed', MUT, 10) + svg + legend
             + foot('Before 18% GST and gateway charges.', 6)}]})

# ---------------------------------------------------------------- cash flow (svg)
W, Hc = 520, 280
x0, x1, y0, y1 = 52, 392, 14, 244
sx = lambda m: x0 + (x1 - x0) * (m - 1) / 11
sy = lambda c: y1 - (y1 - y0) * c / 50000
svg = f'<svg width="{W}" height="{Hc}" viewBox="0 0 {W} {Hc}" style="display:block;font-family:Inter">'
for c in range(0, 50001, 10000):
    svg += (f'<line x1="{x0}" x2="{x1}" y1="{sy(c):.1f}" y2="{sy(c):.1f}" stroke="{LINE}"/>'
            f'<text x="{x0 - 8}" y="{sy(c) + 3.5:.1f}" text-anchor="end" font-size="9.5" fill="#8A8F9E">{inr(c)}</text>')
for m in range(1, 13):
    svg += f'<text x="{sx(m):.1f}" y="{y1 + 16}" text-anchor="middle" font-size="9.5" fill="#8A8F9E">{m}</text>'
svg += f'<text x="{(x0 + x1) / 2:.1f}" y="{y1 + 33}" text-anchor="middle" font-size="10" font-weight="500" fill="{MUT}">Month</text>'
gy = [(m, 12999 + 2250 * m) for m in range(1, 13)]
sm = [(m, 3999 * m) for m in range(1, 13)]
svg += ('<polyline fill="none" stroke="#151515" stroke-width="2.4" stroke-linejoin="round" points="' +
        ' '.join(f'{sx(m):.1f},{sy(c):.1f}' for m, c in sm) + '"/>')
svg += (f'<polyline fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linejoin="round" points="' +
        ' '.join(f'{sx(m):.1f},{sy(c):.1f}' for m, c in gy) + '"/>')
for m, c in gy:
    svg += f'<circle cx="{sx(m):.1f}" cy="{sy(c):.1f}" r="2.6" fill="{BLUE}"/>'
for m, c in sm:
    svg += f'<circle cx="{sx(m):.1f}" cy="{sy(c):.1f}" r="2.4" fill="#151515"/>'
X = sx(8)
svg += (f'<rect x="{X - 13:.1f}" y="{y0}" width="26" height="{y1 - y0}" rx="6" fill="{BLUE}" opacity=".07"/>'
        f'<text x="{X:.1f}" y="{sy(30999) + 66:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">From month 8,</text>'
        f'<text x="{X:.1f}" y="{sy(30999) + 79:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">yearly has cost less</text>')
svg += (f'<text x="{x1 + 12}" y="{sy(39999) + 4:.1f}" font-size="10.5" font-weight="700" fill="{BLUE}">Growth yearly</text>'
        f'<text x="{x1 + 12}" y="{sy(39999) + 17:.1f}" font-size="10" fill="{MUT}">₹39,999 by month 12</text>'
        f'<text x="{x1 + 12}" y="{sy(47988) - 6:.1f}" font-size="10.5" font-weight="700" fill="{INK}">Starter monthly</text>'
        f'<text x="{x1 + 12}" y="{sy(47988) + 7:.1f}" font-size="10" fill="{MUT}">₹47,988 by month 12</text>'
        f'<text x="{sx(1) + 2:.1f}" y="{sy(15249) - 38:.1f}" font-size="10" font-weight="700" fill="{BLUE}">₹12,999</text>'
        f'<text x="{sx(1) + 2:.1f}" y="{sy(15249) - 26:.1f}" font-size="9.5" fill="{BLUE}">on day one</text>')
svg += '</svg>'
F.append({"name": "cash-flow", "h": 410, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 24, "w": 554, "pad": 18,
     "html": ey('Paid so far, month by month · ₹30,000 of sales a month', MUT, 10) + svg
             + foot('Illustrative: ₹12,999 once + ₹2,250 a month in fees, against ₹3,999 every month. Before 18% GST and payment-gateway charges.', 4)}]})

# ---------------------------------------------------------------- plan differences
cols = ["Yearly", "Monthly"] * 3
data = [("Plan price", ["₹6,999", "₹3,999", "₹12,999", "₹5,999", "₹24,999", "₹7,999"]),
        ("Fee per sale", ["10%", "0%", "7.5%", "0%", "5%", "0%"]),
        ("Private video hosting", ["512 GB", "512 GB", "1 TB", "1 TB", "3 TB", "2 TB"]),
        ("Video quality", ["1080p", "1080p", "1080p", "1080p", "4K", "4K"]),
        ("Built-in live room", ["5 h", "20 h", "10 h", "50 h", "15 h", "90 h"]),
        ("Team seats", ["3", "3", "5", "5", "7", "7"]),
        ("Own iOS app", ["No", "No", "After 30 days", "After 30 days", "After 30 days", "After 30 days"])]
G = 'display:grid;grid-template-columns:118px repeat(6,1fr);align-items:stretch'
h = (f'<div style="{G};padding-bottom:8px"><span></span>'
     + ''.join(f'<span style="grid-column:span 2;text-align:center;font:700 13px/1 Inter;letter-spacing:-.01em;'
               f'{"color:" + BLUE if t == "Growth" else ""}">{t}</span>' for t in ["Starter", "Growth", "Pro"]) + '</div>')
h += (f'<div style="{G};padding:0 0 9px;border-bottom:1px solid {LINE}"><span></span>'
      + ''.join(f'<span style="text-align:center;font:500 8.5px/1 JetBrains Mono;letter-spacing:.08em;text-transform:uppercase;color:#8A8F9E">{c}</span>' for c in cols) + '</div>')
for i, (lab, vals) in enumerate(data):
    cells = ''
    for j, v in enumerate(vals):
        diff = vals[j - j % 2] != vals[j - j % 2 + 1]
        small = 'After' in v
        cells += (f'<span style="display:flex;align-items:center;justify-content:center;text-align:center;font:{700 if diff else 400} {9.5 if small else 11.5}px/1.2 Inter;'
                  f'color:{INK if diff else "#8A8F9E"};{"background:#F6F6F7;" if j % 2 == 0 else ""}padding:11px 2px;'
                  f'{"border-radius:0" if True else ""}">{v.replace("After 30 days", "After<br>30 days")}</span>')
    h += (f'<div style="{G};{"border-bottom:1px solid #F1F2F5" if i < len(data) - 1 else ""}">'
          f'<span style="display:flex;align-items:center;font:500 11.5px/1.25 Inter;color:{INK}">{lab}</span>{cells}</div>')
h += foot('Bold = differs between yearly and monthly of the same plan. Live room in hours a month. Prices + 18% GST. Storage can be extended on any plan.', 12)
F.append({"name": "plan-differences", "h": 446, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 22, "y": 22, "w": 566, "pad": 18, "html": h}]})

# ---------------------------------------------------------------- plan usage
F.append({"name": "plan-usage", "h": 372, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/plan-usage", "crop": [455, 172, 560, 284], "x": 22, "y": 26, "w": 400},
    {"type": "window", "src": "studio/plan-usage", "crop": [1300, 232, 170, 170], "chrome": False, "x": 446, "y": 70, "w": 130,
     "z": 2},
    # Usage tiles without the Team seats tile: the screenshot shows "2 / 3" seats on Growth, the limit before seats
    # changed to 3 / 5 / 7 on 11 Dec 2026, so only the Storage, Live hours and Bandwidth tiles are shown, one crop each.
    {"type": "window", "src": "studio/plan-usage", "crop": [455, 540, 247, 106], "chrome": False, "x": 124, "y": 272, "w": 148,
     "z": 2},
    {"type": "window", "src": "studio/plan-usage", "crop": [971, 540, 247, 106], "chrome": False, "x": 282, "y": 272, "w": 148,
     "z": 2},
    {"type": "window", "src": "studio/plan-usage", "crop": [1229, 540, 247, 106], "chrome": False, "x": 440, "y": 272, "w": 148,
     "z": 2},
]})

# ---------------------------------------------------------------- which plan fits
def lane(title, segs, mark):
    out = ey(title, MUT, 10) + '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px">'
    for k, (rng, plan, price) in enumerate(segs):
        on = k == mark
        out += (f'<div style="position:relative;border-radius:12px;padding:13px 13px 12px;'
                f'{"background:" + BLUE + ";color:#fff" if on else "background:#F6F6F7"}">'
                f'<div style="font:500 9.5px/1.3 Inter;white-space:nowrap;letter-spacing:-.01em;{"color:rgba(255,255,255,.8)" if on else "color:" + MUT};margin-bottom:8px">{rng}</div>'
                f'<div style="font:700 14px/1.15 Inter;letter-spacing:-.015em">{plan}</div>'
                f'<div style="font:500 10.5px/1.3 Inter;margin-top:4px;{"color:rgba(255,255,255,.85)" if on else "color:" + MUT}">{price}</div>'
                + ('<div style="position:absolute;top:-9px;right:10px;background:#151515;color:#fff;font:600 9.5px/1 Inter;'
                   'padding:5px 8px;border-radius:9px">₹30,000 here</div>' if on else '') + '</div>')
    return out + '</div>'
h = (lane('No iOS app needed', [("Under about ₹20,000 a month", "Starter yearly", "₹6,999 a year + 10%"),
                                ("₹20,000 to ₹39,000 a month", "Growth yearly", "₹12,999 a year + 7.5%"),
                                ("Above about ₹39,000 a month", "Starter monthly", "₹3,999 a month, 0%")], 1)
     + '<div style="height:22px"></div>'
     + lane('Own iOS app needed', [("Under about ₹40,000 a month", "Growth yearly", "₹12,999 a year + 7.5%"),
                                   ("₹40,000 to ₹78,000 a month", "Pro yearly", "₹24,999 a year + 5%"),
                                   ("Above about ₹78,000 a month", "Growth monthly", "₹5,999 a month, 0%")], 0)
     + f'<div style="display:flex;align-items:center;gap:8px;margin-top:18px;font:500 10px/1 Inter;color:#8A8F9E">'
       f'<span>Lower sales</span><i style="flex:1;height:1px;background:linear-gradient(90deg,#D5D7E0,{BLUE});display:block"></i><span>Higher sales</span></div>'
     + foot('Approximate, before 18% GST and payment-gateway charges. The yearly platform fee is plus GST. Own iOS app: Growth and Pro, after 30 days.', 12))
F.append({"name": "which-plan-fits", "h": 388, "glows": [[50, 50, 0.16, 520]], "layers": [
    {"type": "card", "x": 28, "y": 24, "w": 554, "pad": 20, "html": h}]})

# ---------------------------------------------------------------- get paid
F.append({"name": "get-paid", "h": 338, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/payments-get-paid", "crop": [440, 40, 1050, 450], "x": 22, "y": 30, "w": 566},
    {"type": "pill", "text": "Same on yearly and monthly", "x": 380, "y": 14, "tone": "blue", "icon": "check", "z": 3},
]})

# ---------------------------------------------------------------- studio home
F.append({"name": "studio-home", "h": 430, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/dashboard-home", "crop": [528, 104, 780, 425], "x": 22, "y": 74, "w": 520},
    {"type": "window", "src": "studio/dashboard-home", "crop": [712, 18, 464, 60], "chrome": False, "x": 236, "y": 22, "w": 352,
     "z": 2},
    {"type": "pill", "text": "Use your real sales, not a guess", "x": 330, "y": 380, "tone": "blue", "icon": "check", "z": 3},
]})

# ---------------------------------------------------------------- transactions
F.append({"name": "transactions", "h": 322, "glows": [[55, 45, 0.2, 520]], "layers": [
    {"type": "window", "src": "studio/transactions-list", "crop": [600, 190, 950, 318], "x": 22, "y": 82, "w": 540},
    {"type": "window", "src": "studio/transactions-list", "crop": [585, 66, 965, 68], "chrome": False, "x": 70, "y": 24, "w": 518,
     "z": 2},
]})

json.dump({"slug": SLUG, "figures": F}, open(os.path.join(HERE, SLUG + '.json'), 'w'), indent=1, ensure_ascii=False)
print('wrote', len(F), 'figures')
