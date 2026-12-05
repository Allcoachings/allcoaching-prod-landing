"""Graphics for /blog/course-completion-certificate-for-online-courses.

Run:  python .claude/skills/academy-guide-blog/graphics/course-completion-certificate-for-online-courses.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/course-completion-certificate-for-online-courses

Real screens (captured late Nov 2026, sample data): studio New course (courses-1), Course content with modules
(courses-3), Public profile with display name and logo (academy-website-1) and the student app course page
(m-course). The certificate itself is DRAWN as an illustrative layout and labelled so: there is no studio
screenshot of a certificate in the repo, so nothing here is presented as the studio's certificate template.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from brand_graphics import _img_data, _uid
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'course-completion-certificate-for-online-courses'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
C1 = os.path.join(ROOT, 'assets', 'x', 'f', 'courses-1.webp')           # New course: title, description, price, banner
C3 = os.path.join(ROOT, 'assets', 'x', 'f', 'courses-3.webp')           # Course content: modules, lessons, add video/document/test/live
AW = os.path.join(ROOT, 'assets', 'x', 'f', 'academy-website-1.webp')   # Public profile: display name, logo, handle
MC = os.path.join(ROOT, 'assets', 'x', 'm-course.webp')                 # Student app: course page, Modules tab, Enroll now

ICONS['award'] = '<circle cx="12" cy="9" r="6"/><path d="m8.5 14.5-1.5 7 5-3 5 3-1.5-7"/>'
ICONS['download'] = '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>'
ICONS['id'] = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 10h4M7 14h7M16 10h1"/>'

SAMPLE = 'Studio preview · sample data'
ILLUS = 'Illustrative layout, not a studio screenshot'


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


def phone2(x, y, w, path):
    """Phone frame for an app screenshot that has no status bar: the shot starts below the island."""
    _uid[0] += 1
    cid = f'pp{_uid[0]}'
    h = w * 2.07
    bz = w * 0.045
    r = w * 0.17
    top = w * 0.15
    return (f'<defs><clipPath id="{cid}"><rect x="{x + bz}" y="{y + bz}" width="{w - 2 * bz}" height="{h - 2 * bz}" rx="{r - bz}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#121317"/></g>'
            f'<rect x="{x + bz}" y="{y + bz}" width="{w - 2 * bz}" height="{h - 2 * bz}" rx="{r - bz}" fill="#fff"/>'
            f'<image href="{_img_data(path)}" x="{x + bz}" y="{y + bz + top}" width="{w - 2 * bz}" height="{h - 2 * bz - top}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{cid})"/>'
            f'<rect x="{x + w * .34}" y="{y + bz + w * .035}" width="{w * .32}" height="{w * .085}" rx="{w * .0425}" fill="#000"/>')


def note(x, y, w, n, title, rows, h=None):
    h = h or (74 + len(rows) * 26)
    s = white_panel(x, y, w, h, 22)
    s += num_badge(x + 40, y + 42, n, 20)
    s += text(x + 74, y + 50, title, 22, INK, 800, font=F_HEAD, ls=-0.5)
    s += lines(x + 26, y + 88, rows, 18, MUTED, 1.42)
    return s


def cert(x, y, w, course='Spoken English: 60-Day Speaking Course'):
    """An ILLUSTRATIVE completion certificate (landscape, 1.414:1). Returns (svg, height, anchor points)."""
    k = w / 700
    h = w / 1.414
    cx = x + w / 2
    s = white_panel(x, y, w, h, 14 * k, big=True)
    s += f'<rect x="{x + 16 * k}" y="{y + 16 * k}" width="{w - 32 * k}" height="{h - 32 * k}" rx="{6 * k}" fill="none" stroke="{BLUE}" stroke-width="{2 * k}" opacity=".55"/>'
    s += f'<rect x="{x + 24 * k}" y="{y + 24 * k}" width="{w - 48 * k}" height="{h - 48 * k}" rx="{3 * k}" fill="none" stroke="{LINE}" stroke-width="{1.5 * k}"/>'
    # academy logo + name
    s += f'<rect x="{cx - 122 * k}" y="{y + 50 * k}" width="{44 * k}" height="{44 * k}" rx="{11 * k}" fill="{BLUE}"/>'
    s += text(cx - 100 * k, y + 80 * k, 'YA', 20 * k, '#fff', 800, 'middle', F_HEAD)
    s += text(cx - 66 * k, y + 81 * k, 'Your Academy', 25 * k, INK, 800, font=F_HEAD, ls=-0.6 * k)
    s += text(cx, y + 136 * k, 'CERTIFICATE OF COMPLETION', 17 * k, BLUE, 700, 'middle', F_HEAD, 3.4 * k)
    s += text(cx, y + 176 * k, 'This is to certify that', 16 * k, MUTED, anchor='middle')
    s += text(cx, y + 226 * k, 'Student Name', 42 * k, INK, 800, 'middle', F_HEAD, -1.4 * k)
    s += f'<path d="M{cx - 170 * k} {y + 242 * k}h{340 * k}" stroke="{LINE}" stroke-width="{2 * k}"/>'
    s += text(cx, y + 274 * k, 'has completed the online course', 16 * k, MUTED, anchor='middle')
    s += text(cx, y + 310 * k, course, 23 * k, INK, 700, 'middle', F_HEAD, -0.5 * k)
    s += text(cx, y + 340 * k, '32 lessons · final test attempted · completed on 1 December 2026', 14 * k, MUTED, anchor='middle')
    # footer row
    fy = y + h - 92 * k
    s += text(x + 60 * k, fy, 'Certificate ID', 13 * k, MUTED)
    s += text(x + 60 * k, fy + 24 * k, 'YA-2026-000123', 17 * k, INK, 700, font=F_MONO)
    s += f'<path d="M{x + w - 230 * k} {fy + 6 * k}h{170 * k}" stroke="{INK}" stroke-width="{1.5 * k}"/>'
    s += text(x + w - 145 * k, fy + 28 * k, 'Educator name, Your Academy', 13 * k, MUTED, anchor='middle')
    s += text(cx, y + h - 40 * k, 'Records completion of a course run by Your Academy. Not a government or university qualification.', 11.5 * k, MUTED, anchor='middle')
    pts = {'brand': (cx - 150 * k, y + 72 * k), 'title': (cx + 190 * k, y + 130 * k), 'name': (cx - 190 * k, y + 212 * k),
           'course': (cx + 250 * k, y + 302 * k), 'detail': (cx - 262 * k, y + 335 * k), 'id': (x + 40 * k, fy + 10 * k),
           'sign': (x + w - 250 * k, fy + 6 * k), 'honest': (x + w - 50 * k, y + h - 44 * k)}
    return s, h, pts


# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 290, ['Course completion', 'certificate, *in your*', "*academy's name.*"], 68)
b += lines(84, 512, ['For skill educators: what it is, what it is not,', 'and what to print on it.'], 26, MUTED)
b += check_row(84, 630, "Your academy's own certificate", 25)
b += check_row(84, 688, 'Issued when a student completes the course', 25)
b += check_row(84, 746, 'Not a government or university award', 25)
s, ch, _ = cert(860, 220, 670)
b += s
b += text(1195, 220 + ch + 48, ILLUS, 17, MUTED, anchor='middle')
save('cover', svg(1600, 900, b, "Course completion certificate for online courses, issued in your own academy's name: an illustrative certificate layout"))

# 2. what it is, what it is not ----------------------------------------------------
W, H = 1220, 860
b = headline(56, 110, ['A completion', 'certificate is *not*'], 50)
for i, t in enumerate(['A government certificate', 'A university degree', 'A licence to practise', 'A job guarantee']):
    b += tape(44 + (i % 2) * 20, 250 + i * 110, 500, t, -1.4 if i % 2 else 1.0, 29)
b += hand(300, 760, ['Sir, is this', 'govt. approved?'], 36, INK, -5)
b += lockup(1180, 50, 0.62, True, 'end')
b += headline(650, 230, ['It is your', "*academy's own proof.*"], 54)
for i, t in enumerate(['A record that the student finished', "Issued in your academy's name", "Carries the student's name", 'A unique ID on every certificate', 'Useful in a CV or portfolio']):
    b += check_row(656, 400 + i * 74, t, 24)
save('is-is-not', svg(W, H, b, "What a course completion certificate is and is not: an academy's own proof of finishing a course, not a government certificate, university degree, licence or job guarantee", ('split', 600)))

# 3. what to put on it --------------------------------------------------------------
W, H = 1220, 1240
b = headline(60, 100, ['What a completion certificate *should say*'], 50)
b += lines(62, 150, ["Eight things, in the order a stranger reads them"], 22)
s, ch, p = cert(110, 200, 1000)
b += s
order = ['brand', 'title', 'name', 'course', 'detail', 'id', 'sign', 'honest']
for n, key in enumerate(order, 1):
    px, py = p[key]
    b += f'<circle cx="{px}" cy="{py}" r="25" fill="#fff"/>' + num_badge(px, py, n, 21)
ly = 200 + ch + 66
leg = ["Your academy's name and logo", 'The words "Certificate of Completion"', "The student's full name", 'The exact course name',
       'What completing meant, and the date', 'A unique certificate ID', 'Who issued it', 'One honest line on what it is not']
for i, t in enumerate(leg):
    x, y = 60 + (i % 2) * 570, ly + (i // 2) * 50
    b += num_badge(x + 20, y - 8, i + 1, 19) + text(x + 52, y, t, 20, INK, 500)
b += text(60, ly + 204, ILLUS + '. Academy, student and ID are placeholders.', 17, MUTED)
b += signature(W, H)
save('what-to-put', svg(W, H, b, "What to put on a course completion certificate: academy name and logo, the title, student name, course name, what completing meant and the date, unique certificate ID, issuer and an honest line"))

# 4. course setup -------------------------------------------------------------------
W, H = 1220, 1040
b = headline(60, 100, ['Name the course *as it should read*'], 50)
b += lines(62, 150, ['The New course screen in the AllCoaching studio'], 22)
b += laptop(210, 196, 800, C1)
b += text(610, 762, SAMPLE, 16, MUTED, anchor='middle')
b += note(60, 800, 350, 1, 'Title', ['The course name a student', 'will show to other people'])
b += note(435, 800, 350, 2, 'Description', ['Who it is for, what is covered', 'and how the course runs'])
b += note(810, 800, 350, 3, 'Price', ['Paid or free, your price', 'and an optional MRP'])
b += signature(W, H)
save('course-setup', svg(W, H, b, 'New course screen in the AllCoaching studio: course title, short description, description, price and banner, the details a completion certificate course is built from'))

# 5. modules -----------------------------------------------------------------------
W, H = 1220, 1010
b = headline(60, 100, ['Completion means *working through this*'], 50)
b += lines(62, 150, ['The Content tab of a course in the AllCoaching studio'], 22)
sx, sy, sw = 60, 196, 1100
s, sh = shot(sx, sy, sw, C3)
b += s
k = sw / 1600
for n, (px, py) in enumerate([(440, 258), (640, 400), (540, 637), (1296, 120)], 1):
    b += f'<circle cx="{sx + px * k}" cy="{sy + py * k}" r="25" fill="#fff"/>' + num_badge(sx + px * k, sy + py * k, n, 21)
ly = sy + sh + 56
leg = [('1', 'Modules, one for each chapter or week'), ('2', 'Lessons inside: videos, documents and tests'),
       ('3', 'Add a video, document, test or live class'), ('4', 'Add module, and drag to reorder')]
for i, (n, t) in enumerate(leg):
    x, y = 60 + (i % 2) * 560, ly + (i // 2) * 60
    b += num_badge(x + 20, y - 8, n, 19) + text(x + 52, y, t, 20, INK, 500)
b += text(60, ly + 122, SAMPLE + '. Course and lesson names are placeholders.', 17, MUTED)
b += signature(W, H)
save('modules-completion', svg(W, H, b, 'Course content in the AllCoaching studio: modules with video, document and test lessons that a student works through before a completion certificate is issued'))

# 6. brand profile -----------------------------------------------------------------
W, H = 1220, 800
b = headline(60, 100, ['The name on it is *your academy*'], 50)
b += lines(62, 150, ['Public profile in the AllCoaching studio: display name and logo'], 22)
b += laptop(96, 210, 690, AW)
b += text(441, 700, SAMPLE, 16, MUTED, anchor='middle')
b += note(880, 200, 290, 1, 'Display name', ['The academy name', 'students see'], h=134)
b += note(880, 354, 290, 2, 'Logo', ['Your mark, shown with', 'your academy name'], h=134)
b += note(880, 508, 290, 3, 'About', ['Say plainly what you', 'teach and who you are'], h=134)
b += signature(W, H)
save('brand-profile', svg(W, H, b, "Public profile in the AllCoaching studio with the academy's display name and logo, the brand a course completion certificate is issued under"))

# 7. student side ------------------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['What the *student* does'], 54)
b += lines(62, 150, ['From enrolling in your app to holding the certificate'], 22)
b += phone2(110, 200, 300, MC)
b += text(260, 862, 'Student app course page · sample data', 16, MUTED, anchor='middle')
steps = [('Enrols in your course', 'On your website or your own app', 'card'),
         ('Works through the modules', 'Videos, PDFs, tests and live classes', 'layers'),
         ('Completes the course', 'The certificate is issued automatically', 'award'),
         ('Downloads and shares it', "Your logo, the student's name, a unique ID", 'download')]
for i, (t, sub, ic) in enumerate(steps):
    y = 216 + i * 150
    b += pill_card(520, y, 640, t, sub, ic, h=116, tile=BLUE if i == 2 else NAVY_TILE, title_size=25)
    b += num_badge(1136, y + 6, i + 1, 20)
b += signature(W, H)
save('student-side', svg(W, H, b, "How a student gets a course completion certificate: enrol in the academy's app, work through the modules, complete the course, then download and share the certificate"))

# 8. plan pick ---------------------------------------------------------------------
W, H = 1220, 960
b = headline(60, 100, ['Which plan fits *your skill course*'], 54)
b += lines(62, 150, ['AllCoaching plans for an educator who wants certificates in their own name'], 22)
b += white_panel(40, 196, 1140, 640, 28, big=True)
b += text(84, 250, 'Your situation', 20, MUTED, 700, font=F_HEAD)
b += text(640, 250, 'Pick', 20, MUTED, 700, font=F_HEAD)
b += text(890, 250, 'Price', 20, MUTED, 700, font=F_HEAD)
rows = [('First batches, or sales under about ₹20,000 a month', 'Starter yearly', '₹6,999 a year + 10%'),
        ('About ₹20,000 to ₹39,000 a month', 'Growth yearly', '₹12,999 a year + 7.5%'),
        ('Above about ₹39,000 a month', 'Starter monthly', '₹3,999 a month, 0%'),
        ('Own iOS app, under about ₹40,000 a month', 'Growth yearly', '₹12,999 a year + 7.5%'),
        ('Own iOS app, about ₹40,000 to ₹78,000 a month', 'Pro yearly', '₹24,999 a year + 5%'),
        ('Own iOS app, above about ₹78,000 a month', 'Growth monthly', '₹5,999 a month, 0%')]
for i, (a, p_, c) in enumerate(rows):
    y = 278 + i * 90
    if i % 2 == 0:
        b += f'<rect x="60" y="{y}" width="1100" height="80" rx="14" fill="#F5F6FC"/>'
    b += text(84, y + 49, a, 20, INK, 600, font=F_HEAD, ls=-0.3)
    b += text(640, y + 49, p_, 22, BLUE, 800, font=F_HEAD, ls=-0.4)
    b += text(890, y + 49, c, 20, INK, 500)
b += text(60, 876, 'Approximate thresholds, before 18% GST and payment-gateway charges. The fee per sale applies to yearly plans.', 17, MUTED)
b += text(60, 902, 'Own iOS app: Growth and Pro, after 30 days. Every plan starts with a 7-day free trial, no card needed.', 17, MUTED)
b += signature(W, H)
save('plan-pick', svg(W, H, b, 'Which AllCoaching plan fits a skill educator who wants course completion certificates: Starter yearly, Growth yearly, Pro yearly, Starter monthly or Growth monthly by sales and iOS need'))
