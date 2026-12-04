"""Graphics for /blog/cbt-test-portal-for-coaching-institutes.

Run:  python .claude/skills/academy-guide-blog/graphics/cbt-test-portal-for-coaching-institutes.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/cbt-test-portal-for-coaching-institutes

Real screens from the Dec 2026 screenshot library (real product code, sample data):
assets/x/shots/studio (tests-new-test, tests-editor-rules, tests-results-summary, tests-results-rank,
courses-new-course) and assets/x/shots/student (test-runner-m, test-runner-palette-m, test-result-breakdown-m,
test-leaderboard-m, test-analysis-m, test-solution-review-m, course-tests-m). Each is cropped to the panel
that matters so the text stays readable in the 610 px column. No competitor logos.
"""
import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from brand_graphics import _img_data, _uid
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'cbt-test-portal-for-coaching-institutes'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
STUDIO = os.path.join(ROOT, 'assets', 'x', 'shots', 'studio')
STUDENT = os.path.join(ROOT, 'assets', 'x', 'shots', 'student')
TMP = tempfile.mkdtemp(prefix='cbt-crops-')


def studio(name):
    return os.path.join(STUDIO, name + '.webp')


def student(name):
    return os.path.join(STUDENT, name + '.webp')


def crop(path, x0, y0, x1, y1):
    """Crop a 2x screenshot; the box is in CSS px of the 1600 x 1000 viewport. Returns a temp file path."""
    _uid[0] += 1
    out = os.path.join(TMP, f'c{_uid[0]}.webp')
    Image.open(path).convert('RGB').crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2)).save(out, 'WEBP', quality=90)
    return out


ICONS['clock'] = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
ICONS['minus'] = '<circle cx="12" cy="12" r="9"/><path d="M8 12h8"/>'
ICONS['lock'] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3M12 15v2"/>'
ICONS['upload'] = '<path d="M12 16V5M7 10l5-5 5 5M5 20h14"/>'
ICONS['rank'] = '<path d="M5 20v-6h4v6M10 20V8h4v12M15 20v-9h4v9M3 20h18"/>'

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


def phone3(x, y, w, path):
    """Phone frame sized to a 780 x 1688 student screenshot (no status bar): the shot starts below the island
    and is shown whole. Returns (svg, height)."""
    _uid[0] += 1
    cid = f'pp{_uid[0]}'
    im = Image.open(path).convert('RGB')
    bg = '#%02x%02x%02x' % im.getpixel((6, 6))
    bz = w * 0.045
    r = w * 0.17
    top = w * 0.14
    ih = (w - 2 * bz) * im.size[1] / im.size[0]
    h = 2 * bz + top + ih
    s = (f'<defs><clipPath id="{cid}"><rect x="{x + bz}" y="{y + bz}" width="{w - 2 * bz}" height="{h - 2 * bz}" rx="{r - bz}"/></clipPath></defs>'
         f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#121317"/></g>'
         f'<rect x="{x + bz}" y="{y + bz}" width="{w - 2 * bz}" height="{h - 2 * bz}" rx="{r - bz}" fill="{bg}"/>'
         f'<image href="{_img_data(path)}" x="{x + bz}" y="{y + bz + top}" width="{w - 2 * bz}" height="{ih}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{cid})"/>'
         f'<rect x="{x + w * .34}" y="{y + bz + w * .035}" width="{w * .32}" height="{w * .085}" rx="{w * .0425}" fill="#000"/>')
    return s, h


STUDENT_SAMPLE = 'Student view · sample data'


def two_phones(name, head, sub, a, cap_a, b_, cap_b, alt):
    """Two student phone screens side by side, each with a bold label and one muted line."""
    W = 1220
    b = headline(60, 100, head, 48)
    b += lines(62, 150, [sub], 22)
    pw = 360
    for x, path, (t, d) in [(170, a, cap_a), (690, b_, cap_b)]:
        s, ph = phone3(x, 200, pw, student(path))
        b += s
        b += text(x + pw / 2, 200 + ph + 52, t, 23, INK, 800, 'middle', F_HEAD, ls=-0.4)
        b += text(x + pw / 2, 200 + ph + 84, d, 19, MUTED, anchor='middle')
    H = int(200 + ph + 180)
    b += text(60, H - 34, STUDENT_SAMPLE, 17, MUTED)
    b += signature(W, H)
    save(name, svg(W, H, b, alt))


def note(x, y, w, n, title, rows, h=None):
    h = h or (74 + len(rows) * 26)
    s = white_panel(x, y, w, h, 22)
    s += num_badge(x + 40, y + 42, n, 20)
    s += text(x + 74, y + 50, title, 22, INK, 800, font=F_HEAD, ls=-0.5)
    s += lines(x + 26, y + 88, rows, 18, MUTED, 1.42)
    return s


# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 290, ['CBT test portal', 'for your coaching:', '*which one to take.*'], 68)
b += lines(84, 512, ['For institutes with 100 to 300 students moving', 'off test PDFs and Google Forms.'], 26, MUTED)
b += check_row(84, 630, 'Timer, negative marking, auto-grading', 25)
b += check_row(84, 688, 'Rank and percentile for every student', 25)
b += check_row(84, 746, 'Your brand, your domain, your app', 25)
b += laptop(900, 200, 620, crop(studio('tests-results-rank'), 330, 225, 950, 612))
b += text(1210, 690, 'Results and leaderboard in the AllCoaching studio', 19, INK, 600, 'middle')
b += text(1210, 720, SAMPLE, 16, MUTED, anchor='middle')
save('cover', svg(1600, 900, b, 'CBT test portal for coaching institutes: which one to take, with a studio leaderboard showing rank and percentile'))

# 2. pdf vs portal ----------------------------------------------------------------
W, H = 1220, 900
b = headline(56, 110, ['Test PDFs and', 'Google Forms.'], 52)
for i, t in enumerate(['PDF in the WhatsApp group', 'No timer on the form', 'Marks typed into Excel', 'No minus marks', 'No rank, no percentile']):
    b += tape(40 + (i % 2) * 22, 240 + i * 100, 500, t, -1.4 if i % 2 else 1.0, 28)
b += hand(290, 800, ['Sir, meri rank', 'kya hai?'], 38, INK, -6)
b += lockup(1180, 50, 0.62, True, 'end')
b += headline(650, 230, ['Your own', '*CBT portal.*'], 62)
for i, t in enumerate(['Timer and minus marks per test', 'Scored when the student submits', 'Rank and percentile on a leaderboard', 'Anti-cheat screen lock in the app', 'Your name, domain and app']):
    b += check_row(656, 400 + i * 74, t, 24)
save('pdf-vs-portal', svg(W, H, b, 'Test PDFs and Google Forms versus a CBT test portal for a coaching institute: timer, negative marking, auto-grading, rank and percentile under your own brand', ('split', 600)))

# 3. must-haves -------------------------------------------------------------------
W, H = 1220, 1120
b = headline(60, 100, ['12 things a *CBT portal* must do'], 52)
b += lines(62, 150, ['Run every option through this list before you pay for one'], 22)
items = [('Exam-pattern tests', 'Full mocks and chapter tests', 'list'),
         ('Timer', 'A time limit on every test', 'clock'),
         ('Negative marking', 'Minus marks set per test', 'minus'),
         ('Auto-grading', 'Scored on submit', 'check'),
         ('Rank and percentile', 'For every student', 'rank'),
         ('Leaderboard', 'Public or private', 'trophy'),
         ('Topic-wise analysis', 'Weak chapters show up', 'chart'),
         ('Cheating control', 'Screen lock in the app, attempt limits', 'lock'),
         ('Question paper upload', 'Word or CSV, not retyping', 'upload'),
         ('Own brand and domain', 'Your name, not the vendor\'s', 'globe'),
         ('Own app', 'Tests on the student\'s phone', 'phone'),
         ('Sell the test series', 'UPI and card checkout', 'card')]
for i, (t, s, ic) in enumerate(items):
    col, row = i % 2, i // 2
    x, y = 60 + col * 560, 196 + row * 146
    b += pill_card(x, y, 540, t, s, ic, h=116, tile=BLUE if i in (4, 9) else NAVY_TILE, title_size=24)
    b += num_badge(x + 516, y + 6, i + 1, 20)
b += text(60, 1080, 'Blue = the two that PDFs and form tools cannot give you.', 18, MUTED)
b += signature(W, H)
save('must-haves', svg(W, H, b, 'What a CBT test portal for a coaching institute needs: exam-pattern tests, timer, negative marking, auto-grading, rank and percentile, leaderboard, topic-wise analysis, cheating control, paper upload, own brand, own app and checkout'))

# 4. new test ---------------------------------------------------------------------
W = 1220
b = headline(60, 100, ['Start from the *paper you already have*'], 50)
b += lines(62, 150, ['The New test screen in the AllCoaching studio'], 22)
s1, h1 = shot(60, 196, 660, crop(studio('tests-new-test'), 330, 200, 950, 780))
s2, h2 = shot(760, 196, 400, crop(studio('tests-new-test'), 978, 335, 1275, 855))
b += s1 + s2
b += text(60, 196 + h1 + 44, SAMPLE, 17, MUTED)
ny = 196 + h2 + 44
b += note(60, ny, 350, 1, 'Drop the paper', ['A Word (.docx) or CSV file', 'written like the sample file'])
b += note(435, ny, 350, 2, 'Describe the test', ['Type, level, language', 'and topic or exam tags'])
b += note(810, ny, 350, 3, 'Set the rules', ['Time, marks each and', 'what a wrong answer costs'])
H = int(ny + 126 + 86)
b += signature(W, H)
save('new-test', svg(W, H, b, 'New test screen in the AllCoaching studio: question paper upload by Word or CSV, test type, level, language, time, marks each and wrong answer rule'))

# 5. questions and rules ----------------------------------------------------------
b = headline(60, 100, ['Every question, *checked before it goes live*'], 48)
b += lines(62, 150, ['Questions, Rules and After the test for one chapter test in the studio'], 22)
s1, h1 = shot(60, 196, 1100, crop(studio('tests-editor-rules'), 330, 100, 1285, 562))
b += s1
b += text(60, 196 + h1 + 40, SAMPLE, 17, MUTED)
ny = 196 + h1 + 66
b += note(60, ny, 350, 1, 'Per question', ['Marks, minus marks, options', 'and the correct answer'])
b += note(435, ny, 350, 2, 'Wrong answer', ['What a wrong answer costs,', 'here "-0.5 · half"'])
b += note(810, ny, 350, 3, 'Attempts', ['One, three (shown here)', 'or unlimited for practice'])
H = int(ny + 126 + 86)
b += signature(W, H)
save('questions-rules', svg(W, H, b, 'Questions and rules of a CBT chapter test in the AllCoaching studio: imported questions with marks, minus marks and correct option, wrong answer rule, attempts, show explanations and public leaderboard'))

# 6. results and rank -------------------------------------------------------------
b = headline(60, 100, ['Rank and percentile, *without a spreadsheet*'], 48)
b += lines(62, 150, ['The Results tab of a test in the AllCoaching studio'], 22)
s1, h1 = shot(60, 196, 700, crop(studio('tests-results-rank'), 330, 118, 950, 895))
s2, h2 = shot(800, 196, 360, crop(studio('tests-results-rank'), 978, 452, 1275, 618))
b += s1 + s2
ny = 196 + h2 + 30
for i, (t, rows) in enumerate([('Top three', ['Then every student by rank,', 'with city, score and time']),
                               ('Percentile', ['Next to score and accuracy', 'for every student']),
                               ('Export ranks', ['Filter by 24h, 7 days or', 'all-time, search a student']),
                               ('After the test', ['Explanations and public', 'leaderboard switches'])]):
    b += note(800, ny + i * 142, 360, i + 1, t, rows)
H = int(196 + h1 + 130)
b += text(60, 196 + h1 + 48, SAMPLE + '. Student names and scores are placeholders.', 17, MUTED)
b += signature(W, H)
save('results-rank', svg(W, H, b, 'Results of a CBT mock test in the AllCoaching studio: top three, rank table with city, score, accuracy, time and percentile, export ranks and public leaderboard switch'))

# 7. one test, inside your courses --------------------------------------------------
b = headline(60, 100, ['One test, *inside the courses you sell*'], 50)
b += lines(62, 150, ['A published test in the studio, with the course it belongs to'], 22)
s1, h1 = shot(60, 196, 700, crop(studio('tests-results-summary'), 330, 428, 950, 838))
s2, h2 = shot(800, 196, 360, crop(studio('tests-results-summary'), 978, 197, 1275, 425))
b += s1 + s2
ny = 196 + h2 + 30
b += note(800, ny, 360, 1, 'Published', ['Students in its courses', 'can take it'])
b += note(800, ny + 142, 360, 2, 'In courses', ['The same test can sit in', 'more than one course'])
b += note(60, 196 + h1 + 36, 700, 3, 'Results', ['Attempts, average score and top score, with a 14-day attempts graph'], h=118)
H = int(max(ny + 142 + 126, 196 + h1 + 36 + 118) + 96)
b += text(60, H - 34, SAMPLE, 17, MUTED)
b += signature(W, H)
save('test-in-courses', svg(W, H, b, 'A published CBT test in the AllCoaching studio showing the course it belongs to and its results tab with attempts, average score, top score and a 14-day attempts graph'))

# 7b-7d. what the student sees --------------------------------------------------------
two_phones('student-runner', ['The test, *on the student\'s phone*'], 'A timed mock on your academy\'s website, as a student sees it',
           'test-runner-m', ('The question', 'Timer on top; Mark, Clear, Save & next below'),
           'test-runner-palette-m', ('The question palette', 'Answered, marked, skipped, not visited'),
           'A CBT mock test on a student phone: countdown timer, one question with four options, and the question palette showing answered, marked, skipped and not visited questions')
two_phones('student-result', ['Rank and percentile, *the moment they submit*'], 'The result and the leaderboard, as a student sees them',
           'test-result-breakdown-m', ('The result', 'Rank, percentile and where the marks went'),
           'test-leaderboard-m', ('The leaderboard', 'Their standing, the top three, then the list'),
           'Student result of a CBT mock test with rank, percentile and marks lost to negative marking, and the leaderboard with the student\'s standing and the top three')
two_phones('student-analysis', ['After the test: *where the marks went*'], 'Section-wise analysis and the solution to each question',
           'test-analysis-m', ('Analysis', 'Score, accuracy and time for each section'),
           'test-solution-review-m', ('Solutions', 'The correct option, their answer, the working'),
           'Student analysis of a CBT mock test with section-wise score, accuracy and time, and the solution review screen with the correct option and written solution')

# 8. sell under your brand ------------------------------------------------------------
b = headline(60, 100, ['Sell the test series *in your name*'], 52)
b += lines(62, 150, ['Price it as a course in the studio; students open it on your own site and app'], 22)
s1, h1 = shot(60, 196, 1100, crop(studio('courses-new-course'), 330, 655, 1285, 872))
b += s1
b += text(60, 196 + h1 + 42, 'New course: your price, MRP and access period. ' + SAMPLE, 18, MUTED)
py = 196 + h1 + 80
s2, ph = phone3(110, py, 330, student('course-tests-m'))
b += s2
b += text(275, py + ph + 48, 'A test series course on a phone', 21, INK, 700, 'middle', F_HEAD)
b += text(275, py + ph + 78, STUDENT_SAMPLE, 17, MUTED, anchor='middle')
for i, (lab, ic, sub) in enumerate([('Own domain', 'globe', 'youracademy.in'), ('Own Android app', 'phone', 'Your Play Console'),
                                    ('UPI and card', 'card', 'Razorpay checkout'), ('Payout to bank', 'trend', 'Razorpay settlement')]):
    b += feature_tile(680 + (i % 2) * 300, py + 150 + (i // 2) * 250, lab, ic, sub, 76)
H = int(py + ph + 130)
b += signature(W, H)
save('sell-own-brand', svg(W, H, b, 'Selling a test series under your own brand: price, MRP and access period of a course in the AllCoaching studio, and a mock test series course on a student phone'))

# 9. plan pick ---------------------------------------------------------------------
W, H = 1220, 960
b = headline(60, 100, ['Which plan fits *your institute*'], 54)
b += lines(62, 150, ['AllCoaching plans for a coaching institute that needs a CBT test portal'], 22)
b += white_panel(40, 196, 1140, 640, 28, big=True)
b += text(84, 250, 'Your situation', 20, MUTED, 700, font=F_HEAD)
b += text(640, 250, 'Pick', 20, MUTED, 700, font=F_HEAD)
b += text(890, 250, 'Price', 20, MUTED, 700, font=F_HEAD)
rows = [('Tests are part of your coaching fee', 'Starter yearly', '₹6,999 a year + 10%'),
        ('Online sales under about ₹20,000 a month', 'Starter yearly', '₹6,999 a year + 10%'),
        ('About ₹20,000 to ₹39,000 a month', 'Growth yearly', '₹12,999 a year + 7.5%'),
        ('Above about ₹39,000 a month', 'Starter monthly', '₹3,999 a month, 0%'),
        ('Own iOS app, under about ₹40,000 a month', 'Growth yearly', '₹12,999 a year + 7.5%'),
        ('Own iOS app, above about ₹78,000 a month', 'Growth monthly', '₹5,999 a month, 0%')]
for i, (a, p, c) in enumerate(rows):
    y = 278 + i * 90
    if i % 2 == 0:
        b += f'<rect x="60" y="{y}" width="1100" height="80" rx="14" fill="#F5F6FC"/>'
    b += text(84, y + 49, a, 21, INK, 600, font=F_HEAD, ls=-0.3)
    b += text(640, y + 49, p, 22, BLUE, 800, font=F_HEAD, ls=-0.4)
    b += text(890, y + 49, c, 20, INK, 500)
b += text(60, 876, 'Approximate thresholds, before 18% GST and payment-gateway charges. The fee per sale applies to yearly plans.', 17, MUTED)
b += text(60, 902, 'Own iOS app: Growth and Pro, after 30 days. Every plan starts with a 7-day free trial, no card needed.', 17, MUTED)
b += signature(W, H)
save('plan-pick', svg(W, H, b, 'Which AllCoaching plan fits a coaching institute that needs a CBT test portal: Starter yearly, Growth yearly, Starter monthly or Growth monthly by online sales and iOS need'))
