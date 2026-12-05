"""Graphics for /blog/how-to-stop-cheating-in-online-coaching-tests.

Run:  python .claude/skills/academy-guide-blog/graphics/how-to-stop-cheating-in-online-coaching-tests.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/how-to-stop-cheating-in-online-coaching-tests

Real screens (captured late Nov 2026, sample data): studio Test series > New test (test-series-1), Questions and
Rules (test-series-2), Results and leaderboard (test-series-3), a published test with its courses (s-tests).
No competitor logos. Nothing here shows webcam or AI proctoring: the studio does not have it.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from brand_graphics import _img_data, _uid
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'how-to-stop-cheating-in-online-coaching-tests'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
T1 = os.path.join(ROOT, 'assets', 'x', 'f', 'test-series-1.webp')   # New test: paper upload, type, level, language, rules
T2 = os.path.join(ROOT, 'assets', 'x', 'f', 'test-series-2.webp')   # Questions list + rules (wrong answer, attempts)
T3 = os.path.join(ROOT, 'assets', 'x', 'f', 'test-series-3.webp')   # Results: podium, rank table, time, percentile, switches
ST = os.path.join(ROOT, 'assets', 'x', 's-tests.webp')              # Published test, In courses, Results tab

ICONS['clock'] = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
ICONS['lock'] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3M12 15v2"/>'
ICONS['shuffle'] = '<path d="M3 7h4l10 10h4M3 17h4l3-3M14 10l3-3h4M18 4l3 3-3 3M18 14l3 3-3 3"/>'
ICONS['one'] = '<circle cx="12" cy="12" r="9"/><path d="M10.5 9l2-1.5V16"/>'
ICONS['eye'] = '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
ICONS['pencil'] = '<path d="M4 20l1-4L16 5l3 3L8 19l-4 1zM14 7l3 3"/>'

SAMPLE = 'Studio preview · sample data'


def save(name, doc):
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', name)


def shot(x, y, w, path, r=18):
    """A real screenshot at its own ratio in a rounded, shadowed panel. Returns (svg, height)."""
    iw, ih = Image.open(path).size
    h = w * ih / iw
    _uid[0] += 1
    cid = f'sc{_uid[0]}'
    s = (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>' +
         white_panel(x, y, w, h, r, big=True) +
         f'<image href="{_img_data(path)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{cid})"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{LINE}" stroke-width="2"/>')
    return s, h


def note(x, y, w, n, title, rows, h=None):
    h = h or (74 + len(rows) * 26)
    s = white_panel(x, y, w, h, 22)
    s += num_badge(x + 40, y + 42, n, 20)
    s += text(x + 74, y + 50, title, 22, INK, 800, font=F_HEAD, ls=-0.5)
    s += lines(x + 26, y + 88, rows, 18, MUTED, 1.42)
    return s


# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 280, ['Students copying', 'in online tests:', '*what reduces it.*'], 68)
b += lines(84, 502, ['For educators whose students take weekly', 'tests from home.'], 26, MUTED)
b += check_row(84, 620, 'Random order, tight timer, one attempt', 25)
b += check_row(84, 678, 'A short window and late answer release', 25)
b += check_row(84, 736, 'And what no tool can stop', 25)
b += laptop(900, 200, 620, T3)
b += text(1210, 690, 'Results and leaderboard in the AllCoaching studio', 19, INK, 600, 'middle')
b += text(1210, 720, SAMPLE, 16, MUTED, anchor='middle')
save('cover', svg(1600, 900, b, 'How to stop cheating in online coaching tests: what reduces copying, with a studio leaderboard showing rank, time and percentile'))

# 2. how they copy ----------------------------------------------------------------
W, H = 1220, 900
b = headline(56, 110, ['How copying', 'happens at home.'], 50)
for i, t in enumerate(['Screenshot in the group', '"1-B, 2-C, 3-A"', 'Second phone on the desk', 'Friend who took it at 6 pm', 'Search in another tab']):
    b += tape(40 + (i % 2) * 22, 240 + i * 100, 500, t, -1.4 if i % 2 else 1.0, 28)
b += hand(300, 800, ['Sab ke 28/30', 'kaise aaye?'], 38, INK, -6)
b += lockup(1180, 50, 0.62, True, 'end')
b += headline(650, 230, ['What works', '*against each.*'], 58)
for i, t in enumerate(['Late answer release, short window', 'Random question order', 'Tight timer; no tool blocks the phone', 'Everyone starts at one time', 'Full-screen lock, own numbers']):
    b += check_row(656, 400 + i * 74, t, 23)
b += text(656, 800, 'Each line answers the label on its left.', 18, MUTED)
save('how-they-copy', svg(W, H, b, 'How students copy in online tests taken from home, and the setting that works against each way', ('split', 600)))

# 3. eight methods ----------------------------------------------------------------
W, H = 1220, 830
b = headline(60, 100, ['8 ways to *reduce copying*'], 54)
b += lines(62, 150, ['Use several together; each one closes a different route'], 22)
items = [('Random question order', 'A different sequence per student', 'shuffle'),
         ('Shuffled options or two sets', 'Breaks "the answer is C"', 'layers'),
         ('Tight time limit', 'No slack to ask or search', 'clock'),
         ('One attempt', 'No trial run to see the paper', 'one'),
         ('Short test window', 'Everyone starts together', 'calendar'),
         ('Late answer release', 'Key hidden until all finish', 'eye'),
         ('Paper design', 'Own numbers, two-step questions', 'pencil'),
         ('Low stakes', 'Practice at home, selection in class', 'users')]
for i, (t, s, ic) in enumerate(items):
    col, row = i % 2, i // 2
    x, y = 60 + col * 560, 196 + row * 146
    b += pill_card(x, y, 540, t, s, ic, h=116, tile=BLUE if i in (6, 7) else NAVY_TILE, title_size=24)
    b += num_badge(x + 516, y + 6, i + 1, 20)
b += text(60, 800, 'Blue = needs no software at all.', 18, MUTED)
b += signature(W, H)
save('eight-methods', svg(W, H, b, 'Eight practical methods to reduce cheating in online coaching tests'))

# 4. can and cannot ----------------------------------------------------------------
W, H = 1220, 760
b = headline(60, 100, ['What settings reduce, and *what they cannot*'], 46)
b += lines(62, 150, ['True for every online test taken from home, on any tool'], 22)
b += white_panel(40, 200, 550, 450, 28, big=True)
b += white_panel(630, 200, 550, 450, 28, big=True)
b += text(84, 262, 'Settings can reduce', 26, INK, 800, font=F_HEAD, ls=-0.5)
b += text(674, 262, 'No tool can stop', 26, INK, 800, font=F_HEAD, ls=-0.5)
for i, t in enumerate(['Answer strings by question number', 'Answers leaking while the test is open', 'Looking things up in another window', 'A trial attempt to see the paper', 'Blind guessing on forwarded answers']):
    b += check_row(84, 330 + i * 62, t, 21)
for i, t in enumerate(['A second phone beside the screen', 'A helper sitting next to the student', 'A photo of the screen', 'A friend logging in for the student', 'Students solving it together']):
    b += check_row(674, 330 + i * 62, t, 21, ok=False)
b += text(60, 700, 'So: home for practice, classroom for any test that decides a scholarship, a batch or a prize.', 19, INK, 600)
b += signature(W, H)
save('can-cannot', svg(W, H, b, 'What online test settings can reduce and what no tool can stop in a test taken from home'))

# 5. rules ---------------------------------------------------------------------------
W, H = 1220, 800
b = headline(60, 100, ['Time, minus marks and *attempts*, per test'], 48)
b += lines(62, 150, ['Questions and Rules for one test in the AllCoaching studio'], 22)
b += laptop(96, 210, 690, T2)
b += text(441, 700, SAMPLE, 16, MUTED, anchor='middle')
b += note(880, 200, 290, 1, 'Time (min)', ['Give what a prepared', 'student needs, not more'], h=134)
b += note(880, 354, 290, 2, 'Wrong answer', ['Shown here as', '"-1 (JEE Main, NEET)"'], h=134)
b += note(880, 508, 290, 3, 'Attempts', ['Shown as "Unlimited, for', 'practice"; set a fixed', 'number for a ranked test'], h=160)
b += signature(W, H)
save('rules', svg(W, H, b, 'Rules of an online test in the AllCoaching studio: time limit, marks each, wrong answer penalty and attempts, beside the question list'))

# 6. second set ----------------------------------------------------------------------
W, H = 1220, 1040
b = headline(60, 100, ['A *second set* from the same paper'], 52)
b += lines(62, 150, ['The New test screen in the AllCoaching studio'], 22)
b += laptop(210, 196, 800, T1)
b += text(610, 762, SAMPLE, 16, MUTED, anchor='middle')
b += note(60, 800, 350, 1, 'Copy your file', ['Word (.docx) or CSV,', 'written like the sample file'])
b += note(435, 800, 350, 2, 'Change it by hand', ['Reorder the options,', 'change a few numbers'])
b += note(810, 800, 350, 3, 'Upload as Set B', ['Same rules, a different', 'paper for the next group'])
b += signature(W, H)
save('second-set', svg(W, H, b, 'New test screen in the AllCoaching studio with Word or CSV question paper upload, used to make a second set of a paper'))

# 7. window ---------------------------------------------------------------------------
W, H = 1220, 800
b = headline(60, 100, ['Open the test *only for its slot*'], 52)
b += lines(62, 150, ['A published test in the studio, with the courses it belongs to'], 22)
b += note(60, 210, 310, 1, 'Status', ['"Published: students in its', 'courses can take it"'], h=134)
b += note(60, 364, 310, 2, 'In courses', ['Only students of these', 'courses see the test'], h=134)
b += note(60, 518, 310, 3, 'By hand', ['Publish at the start of the', 'slot, change it at the end'], h=134)
b += laptop(450, 200, 700, ST)
b += text(800, 706, SAMPLE, 16, MUTED, anchor='middle')
b += signature(W, H)
save('window', svg(W, H, b, 'A published test in the AllCoaching studio showing its status, the courses it belongs to and its results tab'))

# 8. results signals -------------------------------------------------------------------
W, H = 1220, 1090
b = headline(60, 100, ['Read *time taken* next to the score'], 50)
b += lines(62, 150, ['The Results tab of a test in the AllCoaching studio'], 22)
sx, sy, sw = 60, 196, 1100
s, sh = shot(sx, sy, sw, T3)
b += s
k = sw / 1600
for n, (px, py) in enumerate([(740, 762), (1031, 588), (1031, 513), (1546, 625)], 1):
    b += f'<circle cx="{sx + px * k}" cy="{sy + py * k}" r="25" fill="#fff"/>' + num_badge(sx + px * k, sy + py * k, n, 21)
ly = sy + sh + 56
leg = [('1', 'Time taken for each student, beside the score'), ('2', 'Rank, accuracy and percentile in one table'),
       ('3', 'Export ranks; filter 24h, 7 days or all-time'), ('4', 'Explanations and public leaderboard switches')]
for i, (n, t) in enumerate(leg):
    x, y = 60 + (i % 2) * 560, ly + (i // 2) * 60
    b += num_badge(x + 20, y - 8, n, 19) + text(x + 52, y, t, 20, INK, 500)
b += text(60, ly + 122, SAMPLE + '. Student names and scores are placeholders.', 17, MUTED)
b += signature(W, H)
save('results-signals', svg(W, H, b, 'Results of an online test in the AllCoaching studio: rank table with score, accuracy, time and percentile, export ranks and switches for explanations and public leaderboard'))

# 9. plan pick -------------------------------------------------------------------------
W, H = 1220, 960
b = headline(60, 100, ['Which option fits *your tests*'], 54)
b += lines(62, 150, ['By what the test decides and how much you sell online in a month'], 22)
b += white_panel(40, 196, 1140, 640, 28, big=True)
b += text(84, 250, 'Your situation', 20, MUTED, 700, font=F_HEAD)
b += text(610, 250, 'Pick', 20, MUTED, 700, font=F_HEAD)
b += text(880, 250, 'Price or reason', 20, MUTED, 700, font=F_HEAD)
rows = [('Weekly tests, part of your coaching fee', 'Starter yearly', '₹6,999 a year + 10%'),
        ('Online sales under about ₹20,000 a month', 'Starter yearly', '₹6,999 a year + 10%'),
        ('About ₹20,000 to ₹39,000 a month', 'Growth yearly', '₹12,999 a year + 7.5%'),
        ('Above about ₹39,000 a month', 'Starter monthly', '₹3,999 a month, 0%'),
        ('Scholarship or batch-selection test', 'Your classroom', 'No tool sees the room'),
        ('Webcam or AI proctoring is a must', 'A proctoring service', 'Not offered here')]
for i, (a, p, c) in enumerate(rows):
    y = 278 + i * 90
    if i % 2 == 0:
        b += f'<rect x="60" y="{y}" width="1100" height="80" rx="14" fill="#F5F6FC"/>'
    b += text(84, y + 49, a, 21, INK, 600, font=F_HEAD, ls=-0.3)
    b += text(610, y + 49, p, 22, BLUE if i < 4 else INK, 800, font=F_HEAD, ls=-0.4)
    b += text(880, y + 49, c, 20, INK, 500)
b += text(60, 876, 'Approximate thresholds, before 18% GST and payment-gateway charges. The fee per sale applies to yearly plans.', 17, MUTED)
b += text(60, 902, 'Own iOS app: Growth and Pro, after 30 days. Every plan starts with a 7-day free trial, no card needed.', 17, MUTED)
b += signature(W, H)
save('plan-pick', svg(W, H, b, 'Which option fits an educator who wants to reduce cheating in online tests: test settings, classroom tests and the AllCoaching plan by online sales'))
