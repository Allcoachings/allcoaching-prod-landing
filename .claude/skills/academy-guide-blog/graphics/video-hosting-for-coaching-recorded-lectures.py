"""Graphics for /blog/video-hosting-for-coaching-recorded-lectures.

Run:  python .claude/skills/academy-guide-blog/graphics/video-hosting-for-coaching-recorded-lectures.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/video-hosting-for-coaching-recorded-lectures

Real screens from assets/x/shots (real product code, sample data, captured 1 Dec 2026), cropped to the panel
that matters: studio Upload a video window, course Content tab, New course (price, access period), Settings > Plan
usage tiles, Settings > Video watermark; student website home and the lesson player on a phone. No competitor logos.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from brand_graphics import _img_data, _uid
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'video-hosting-for-coaching-recorded-lectures'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
STUDIO = os.path.join(ROOT, 'assets', 'x', 'shots', 'studio')
STUDENT = os.path.join(ROOT, 'assets', 'x', 'shots', 'student')
import tempfile
TMP = tempfile.mkdtemp(prefix='vh-crops-')
import atexit, shutil
atexit.register(shutil.rmtree, TMP, True)


def crop(src, box, name, max_w=1800):
    """Crop a library screenshot. box = (x0, y0, x1, y1) in 2000-px-wide display coordinates of a 3200 px file
    (or raw pixels for phone shots, when max(box) fits the file). Returns the path of the cropped WebP."""
    im = Image.open(src).convert('RGB')
    k = im.size[0] / 2000 if im.size[0] == 3200 else 1
    im = im.crop(tuple(int(round(v * k)) for v in box))
    if im.size[0] > max_w:
        im = im.resize((max_w, round(im.size[1] * max_w / im.size[0])), Image.LANCZOS)
    out = os.path.join(TMP, name + '.webp')
    im.save(out, 'WEBP', quality=90)
    return out


UP = os.path.join(STUDIO, 'videos-upload.webp')
UP_LAP = crop(UP, (488, 305, 1512, 945), 'up-lap', 1500)            # Upload a video window, 16:10 for the laptop
UP_WIN = crop(UP, (614, 319, 1386, 931), 'up-win')                  # the window alone
CUR = os.path.join(STUDIO, 'course-curriculum.webp')
CUR_L = crop(CUR, (368, 396, 1300, 1190), 'cur-l')                  # Course content: module 1 and its lessons
CUR_B = crop(CUR, (1596, 406, 1920, 460), 'cur-b', 700)             # Upload video / Add module buttons
NEW = os.path.join(STUDIO, 'courses-new-course.webp')
NEW_PRICE = crop(NEW, (407, 842, 1170, 1004), 'new-price')          # Price: Paid / Free, Your price, MRP
NEW_ORG = crop(NEW, (1197, 590, 1593, 923), 'new-org', 1000)        # Category, Teaching language, Access period
NEW_DONE = crop(NEW, (1197, 947, 1593, 1077), 'new-done', 1000)     # Done for you note
USAGE = crop(os.path.join(STUDIO, 'plan-usage.webp'), (556, 596, 1856, 818), 'usage')          # Usage tiles
WMARK = crop(os.path.join(STUDIO, 'settings-video-watermark.webp'), (570, 294, 1843, 771), 'wmark')
HOME = crop(os.path.join(STUDENT, 'home-d.webp'), (325, 95, 1572, 1005), 'home', 1500)         # academy home: hero and three course cards
PLAYER_M = os.path.join(STUDENT, 'video-player-m.webp')            # lesson player on a phone (780 x 1688)

ICONS['lock'] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3M12 15v2"/>'
ICONS['upload'] = '<path d="M12 16V5M7 10l5-5 5 5M5 20h14"/>'
ICONS['disk'] = '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>'
ICONS['folder'] = '<path d="M3 6h7l2 3h9v10H3z"/>'

SAMPLE = 'Studio preview · sample data'
STUDENT_SAMPLE = 'Student view · sample data'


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
    """Phone frame for a 780 x 1688 mobile-site screenshot with no status bar: the shot starts below the island
    and is shown whole. Returns (svg, height)."""
    _uid[0] += 1
    cid = f'pp{_uid[0]}'
    iw, ih = Image.open(path).size
    bz = w * 0.045
    r = w * 0.17
    top = w * 0.15
    sw = w - 2 * bz
    sh = sw * ih / iw
    h = sh + top + 2 * bz
    return (f'<defs><clipPath id="{cid}"><rect x="{x + bz}" y="{y + bz}" width="{sw}" height="{h - 2 * bz}" rx="{r - bz}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#121317"/></g>'
            f'<rect x="{x + bz}" y="{y + bz}" width="{sw}" height="{h - 2 * bz}" rx="{r - bz}" fill="#FAF9F6"/>'
            f'<image href="{_img_data(path)}" x="{x + bz}" y="{y + bz + top}" width="{sw}" height="{sh}" preserveAspectRatio="xMidYMin meet" clip-path="url(#{cid})"/>'
            f'<rect x="{x + w * .34}" y="{y + bz + w * .035}" width="{w * .32}" height="{w * .085}" rx="{w * .0425}" fill="#000"/>'), h


def note(x, y, w, n, title, rows, h=None):
    h = h or (74 + len(rows) * 26)
    s = white_panel(x, y, w, h, 22)
    s += num_badge(x + 40, y + 42, n, 20)
    s += text(x + 74, y + 50, title, 22, INK, 800, font=F_HEAD, ls=-0.5)
    s += lines(x + 26, y + 88, rows, 18, MUTED, 1.42)
    return s


def table(x, y, w, cols, head, rows, rh=84, blue_col=None, sizes=None):
    """White panel table. cols = x offsets; rows = list of tuples."""
    h = 70 + len(rows) * (rh + 6) + 20
    s = white_panel(x, y, w, h, 28, big=True)
    for cx, t in zip(cols, head):
        s += text(x + cx, y + 52, t, 19, MUTED, 700, font=F_HEAD)
    for i, r in enumerate(rows):
        ry = y + 76 + i * (rh + 6)
        if i % 2 == 0:
            s += f'<rect x="{x + 20}" y="{ry}" width="{w - 40}" height="{rh}" rx="14" fill="#F5F6FC"/>'
        for k, (cx, t) in enumerate(zip(cols, r)):
            sz = (sizes or [21] * len(cols))[k]
            if k == blue_col:
                s += text(x + cx, ry + rh / 2 + 8, t, sz + 1, BLUE, 800, font=F_HEAD, ls=-0.4)
            elif k == 0:
                s += text(x + cx, ry + rh / 2 + 8, t, sz, INK, 600, font=F_HEAD, ls=-0.3)
            else:
                s += text(x + cx, ry + rh / 2 + 8, t, sz, INK, 500)
    return s, h


# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 280, ['200 hours of', 'recorded lectures:', '*where to host them.*'], 66)
b += lines(84, 500, ['For a coaching whose lectures sit on a hard disk', 'and Google Drive, and should be for paid students only.'], 25, MUTED)
b += check_row(84, 626, 'Only paid students can watch', 25)
b += check_row(84, 684, 'Inside your own app and website', 25)
b += check_row(84, 742, 'Storage that fits your library', 25)
b += laptop(900, 200, 620, UP_LAP)
b += text(1210, 690, 'Upload a video in the AllCoaching studio', 19, INK, 600, 'middle')
b += text(1210, 720, SAMPLE, 16, MUTED, anchor='middle')
save('cover', svg(1600, 900, b, 'Video hosting for a coaching with 200 hours of recorded lectures: where to host them so only paid students can watch'))

# 2. disk and drive vs own academy --------------------------------------------------
W, H = 1220, 900
b = headline(56, 110, ['Hard disk, Drive', 'and loose links.'], 50)
for i, t in enumerate(['Link forwarded to a friend', 'Who paid? Check Excel', 'Drive is full again', 'File downloaded and shared', 'No app, no course page']):
    b += tape(40 + (i % 2) * 22, 240 + i * 100, 500, t, -1.4 if i % 2 else 1.0, 28)
b += hand(290, 800, ['Sir, link nahi', 'khul raha.'], 38, INK, -6)
b += lockup(1180, 50, 0.62, True, 'end')
b += headline(650, 230, ['Private hosting', '*in your academy.*'], 58)
for i, t in enumerate(['Plays only after login and enrolment', 'Payment opens the course by itself', 'Student name watermarked on video', 'Storage included in the plan', 'Your app, your website, your name']):
    b += check_row(656, 400 + i * 74, t, 24)
save('disk-vs-academy', svg(W, H, b, 'Recorded lectures on a hard disk and Google Drive links versus private video hosting inside your own coaching academy with login, payment-linked access and watermark', ('split', 600)))

# 3. four options ------------------------------------------------------------------
W, H = 1220, 980
b = headline(60, 100, ['Four places to keep *paid lectures*'], 52)
b += lines(62, 150, ['What each one can and cannot do for a coaching that sells recorded lectures'], 22)
opts = [('Unlisted YouTube', 'play', NAVY_TILE, [(False, 'Anyone with the link can watch'), (False, 'Link can be reshared'), (True, 'No storage cost, plays anywhere')], 'Fine for free lessons'),
        ('Google Drive links', 'folder', NAVY_TILE, [(False, 'No checkout, no course page'), (False, 'You add each student by hand'), (True, 'Access can be limited to named people')], 'Fine for a small private group'),
        ('Video host + your own site', 'server', NAVY_TILE, [(True, 'Private, embeddable player'), (False, 'You join login, payment and access'), (False, 'Several bills and tools to run')], 'Fine if you have a developer'),
        ('LMS with built-in hosting', 'shield', BLUE, [(True, 'Login, payment and access joined'), (True, 'Storage inside the plan'), (True, 'Your own app and website')], 'Fits paid recorded courses')]
for i, (t, ic, tile, pts, fit) in enumerate(opts):
    x, y = 60 + (i % 2) * 560, 200 + (i // 2) * 350
    b += white_panel(x, y, 540, 320, 26)
    b += f'<rect x="{x + 26}" y="{y + 26}" width="56" height="56" rx="15" fill="{tile}"/>' + icon(ic, x + 40, y + 40, 28, '#fff')
    b += text(x + 100, y + 64, t, 26, INK, 800, font=F_HEAD, ls=-0.7)
    for k, (ok, p) in enumerate(pts):
        b += check_row(x + 30, y + 132 + k * 50, p, 20, ok)
    b += f'<rect x="{x + 26}" y="{y + 262}" width="488" height="38" rx="19" fill="{BLUE_TINT if tile == BLUE else "#F1F2F6"}"/>'
    b += text(x + 270, y + 288, fit, 18, BLUE if tile == BLUE else MUTED, 700, 'middle', F_HEAD)
b += text(60, 940, 'General behaviour of each route. YouTube and Drive points are from Google help pages, checked 1 Dec 2026.', 17, MUTED)
b += signature(W, H)
save('four-options', svg(W, H, b, 'Four video hosting options for a coaching with recorded lectures: unlisted YouTube, Google Drive links, a standalone video host plus your own site, and an LMS with built-in private hosting'))

# 4. storage maths -----------------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['How much storage do *200 hours* need'], 52)
b += lines(62, 150, ['Size depends on how the lectures were recorded, not only on the hours'], 22)
b += white_panel(60, 196, 1100, 110, 24)
b += text(96, 262, 'GB', 30, BLUE, 800, font=F_HEAD)
b += text(152, 262, '≈  hours  ×  Mbps  ×  0.45', 30, INK, 800, font=F_HEAD, ls=-0.6)
b += text(1124, 262, '1 Mbps for 1 hour = 0.45 GB', 20, MUTED, 500, 'end')
t, th = table(60, 336, 1100, [44, 350, 590, 830], ['Recorded at', 'Bitrate', 'Per hour', '200 hours'],
              [('480p', '2.5 Mbps', '1.1 GB', '225 GB'), ('720p', '5 Mbps', '2.25 GB', '450 GB'), ('1080p', '8 Mbps', '3.6 GB', '720 GB')],
              rh=82, blue_col=3, sizes=[24, 22, 22, 24])
b += t
yy = 336 + th + 48
b += text(60, yy, 'Illustrative. Bitrates are the ones YouTube recommends for uploads at each size; many classroom and', 17, MUTED)
b += text(60, yy + 26, 'screen recordings are smaller. The real number is the size of your lectures folder on the hard disk.', 17, MUTED)
b += pill_card(60, yy + 60, 540, 'Under about 500 GB', 'Fits a 512 GB plan', 'disk', h=104, tile=BLUE, title_size=25)
b += pill_card(620, yy + 60, 540, '500 GB to 1 TB', 'Take 1 TB, or extend storage', 'disk', h=104, title_size=25)
H = int(yy + 60 + 104 + 90)
b += signature(W, H)
save('storage-maths', svg(W, H, b, 'How much video hosting storage 200 hours of recorded lectures need: about 225 GB at 480p, 450 GB at 720p and 720 GB at 1080p, illustrative'))

# 5. upload dialog -----------------------------------------------------------------
W = 1220
b = headline(60, 100, ['Three ways to add a lecture, *one is protected*'], 46)
b += lines(62, 150, ['The Upload a video window in the AllCoaching studio'], 22)
sx, sy, sw = 110, 196, 1000
s, sh = shot(sx, sy, sw, UP_WIN, r=26)
b += s
k = sw / (1386 - 614)
for n, px in enumerate([640, 884, 1129], 1):
    cx, cy = sx + (px - 614) * k, sy + (414 - 319) * k
    b += f'<circle cx="{cx}" cy="{cy}" r="24" fill="#fff"/>' + num_badge(cx, cy, n, 20)
ny = sy + sh + 40
b += note(60, ny, 350, 1, 'AllCoaching', ['Protected and watermarked;', 'uses your plan\'s storage'])
b += note(435, ny, 350, 2, 'My YouTube', ['Goes to your channel as', 'unlisted; uses no storage'])
b += note(810, ny, 350, 3, 'YouTube link', ['A video that is already', 'on your channel'])
b += text(610, ny + 164, SAMPLE, 16, MUTED, anchor='middle')
H = int(ny + 164 + 70)
b += signature(W, H)
save('upload-video', svg(W, H, b, 'Upload a video window in the AllCoaching studio with three choices: AllCoaching protected and watermarked hosting, My YouTube using no storage, or a YouTube link'))

# 6. course content ----------------------------------------------------------------
W = 1220
b = headline(60, 100, ['200 hours become *modules and lessons*'], 50)
b += lines(62, 150, ['The Content tab of one course in the AllCoaching studio'], 22)
s, sh = shot(60, 196, 1100, CUR_L, r=22)
b += s
ny = 196 + sh + 40
b += note(60, ny, 350, 1, 'Modules', ['One per chapter, week', 'or subject'], h=170)
b += note(435, ny, 350, 2, 'Lessons', ['Videos, documents, tests', 'and live classes, in the', 'order you drag them'], h=170)
b += note(810, ny, 350, 3, 'Upload video', ['From the course screen:'], h=170)
s2, s2h = shot(836, ny + 100, 298, CUR_B, r=10)
b += s2
b += text(610, ny + 206, SAMPLE, 16, MUTED, anchor='middle')
H = int(ny + 206 + 70)
b += signature(W, H)
save('course-content', svg(W, H, b, 'Course content in the AllCoaching studio: a module with video, document and test lessons, the Add to this module row and the Upload video button'))

# 7. price and access --------------------------------------------------------------
W = 1220
b = headline(60, 100, ['Payment decides *who can watch*'], 52)
b += lines(62, 150, ['Three parts of the New course screen in the AllCoaching studio'], 22)
s, h1 = shot(60, 200, 640, NEW_PRICE, r=18)
b += s
s, h2 = shot(60, 200 + h1 + 20, 640, NEW_DONE, r=18)
b += s
ow = 440
s, h3 = shot(720, 200, ow, NEW_ORG, r=18)
b += s
for n, (cx, cy) in enumerate([(60, 200), (720, 200), (60, 200 + h1 + 20)], 1):
    b += f'<circle cx="{cx + 6}" cy="{cy + 6}" r="24" fill="#fff"/>' + num_badge(cx + 6, cy + 6, n, 20)
ny = 200 + max(h1 + 20 + h2, h3) + 44
b += note(60, ny, 350, 1, 'Your price', ['Paid or free, with an', 'optional MRP struck', 'through'], h=160)
b += note(435, ny, 350, 2, 'Access period', ['How long a student', 'keeps the course;', 'shown here as 12 months'], h=160)
b += note(810, ny, 350, 3, 'Done for you', ['Course page, address', 'and checkout are made'], h=160)
b += text(610, ny + 196, SAMPLE, 16, MUTED, anchor='middle')
H = int(ny + 196 + 70)
b += signature(W, H)
save('price-access', svg(W, H, b, 'New course screen in the AllCoaching studio: the Price panel with Paid or Free, Your price and MRP, the Access period menu set to 12 months, and the Done for you note'))

# 8. student view -----------------------------------------------------------------
W = 1220
b = headline(60, 100, ['What students open: *your site, your lectures*'], 50)
b += lines(62, 150, ['An academy website and a lecture playing on a phone, built on AllCoaching'], 22)
ph, phh = phone2(850, 200, 290, PLAYER_M)
s1, s1h = shot(60, 200 + (phh - 525) / 2, 720, HOME, r=20)
b += s1 + ph
cy = 200 + phh + 44
b += text(420, cy, 'Academy website: your courses and prices', 19, INK, 600, 'middle')
b += text(995, cy, 'A lecture in the player', 19, INK, 600, 'middle')
b += text(610, cy + 40, STUDENT_SAMPLE + '. "Demo Academy" is a placeholder name.', 16, MUTED, anchor='middle')
for cx, lab, ic, sub in [(190, 'Own domain', 'globe', 'youracademy.in'), (470, 'Own Android app', 'phone', 'Your Play Console'),
                         (750, 'Sign in to watch', 'lock', 'Enrolled students'), (1030, 'UPI and card', 'card', 'Razorpay checkout')]:
    b += feature_tile(cx, cy + 90, lab, ic, sub, 76)
H = int(cy + 90 + 250)
b += signature(W, H)
save('student-view', svg(W, H, b, 'What students of a coaching see: an academy website with its courses and prices, and a recorded lecture playing in the player on a phone'))

# 8b. storage and streaming in the studio --------------------------------------------
W = 1220
b = headline(60, 100, ['Storage and streaming, *counted for you*'], 50)
b += lines(62, 150, ['The Usage tiles under Settings, Plan in the AllCoaching studio'], 22)
s, sh = shot(60, 196, 1100, USAGE, r=18)
b += s
ny = 196 + sh + 40
b += note(60, ny, 540, 1, 'Storage', ['What your uploaded lectures take, against', 'the plan. Extend adds more on any plan.'], h=150)
b += note(620, ny, 540, 2, 'Bandwidth, monthly', ['The streaming allowance: what students', 'watched this month, against the plan.'], h=150)
b += text(610, ny + 190, SAMPLE + '. The figures are placeholders on a sample Growth plan.', 16, MUTED, anchor='middle')
H = int(ny + 190 + 70)
b += signature(W, H)
save('storage-usage', svg(W, H, b, 'Usage tiles under Settings, Plan in the AllCoaching studio: Storage with an Extend button, Team seats, Live hours and monthly Bandwidth, each against the plan allowance'))

# 8c. logo watermark setting -----------------------------------------------------------
W = 1220
b = headline(60, 100, ['Your logo on *every upload*'], 52)
b += lines(62, 150, ['The Video watermark setting in the AllCoaching studio'], 22)
s, sh = shot(60, 196, 1100, WMARK, r=22)
b += s
ny = 196 + sh + 40
b += note(60, ny, 350, 1, 'One switch', ['Put your logo on every', 'video you upload'], h=140)
b += note(435, ny, 350, 2, 'Place and size', ['Drag it in the frame;', 'small, medium or large'], h=140)
b += note(810, ny, 350, 3, 'Set it first', ['It applies to new uploads', 'and stays in the video'], h=140)
b += text(610, ny + 180, SAMPLE, 16, MUTED, anchor='middle')
H = int(ny + 180 + 70)
b += signature(W, H)
save('logo-watermark', svg(W, H, b, 'Video watermark setting in the AllCoaching studio: a switch to put your logo on every video, a frame to position it and Small, Medium or Large size'))

# 9. plan pick ---------------------------------------------------------------------
W, H = 1220, 1010
b = headline(60, 100, ['Which plan fits *your lecture library*'], 52)
b += lines(62, 150, ['AllCoaching plans by the size of your folder and your monthly course sales'], 22)
rows = [('Under 500 GB, sales under about ₹20,000 a month', 'Starter yearly', '512 GB · ₹6,999 a year + 10%'),
        ('Under 500 GB, sales above about ₹39,000 a month', 'Starter monthly', '512 GB · ₹3,999 a month, 0%'),
        ('500 GB to 1 TB, or sales ₹20,000 to ₹39,000 a month', 'Growth yearly', '1 TB · ₹12,999 a year + 7.5%'),
        ('500 GB to 1 TB, and you want 0% commission', 'Growth monthly', '1 TB · ₹5,999 a month, 0%'),
        ('Above 1 TB, or lectures in 4K', 'Pro yearly', '3 TB · ₹24,999 a year + 5%'),
        ('Above 1 TB or 4K, and you want 0% commission', 'Pro monthly', '2 TB · ₹7,999 a month, 0%')]
t, th = table(40, 196, 1140, [44, 600, 800], ['Your library and sales', 'Pick', 'Storage and price'], rows, rh=84, blue_col=1, sizes=[20, 21, 19])
b += t
yy = 196 + th + 44
b += text(60, yy, 'Approximate sales thresholds, before 18% GST and payment-gateway charges. The fee per sale applies to yearly plans.', 17, MUTED)
b += text(60, yy + 26, 'Storage can be extended on any plan. Every plan starts with a 7-day free trial, no card needed.', 17, MUTED)
H = int(yy + 26 + 80)
b += signature(W, H)
save('plan-pick', svg(W, H, b, 'Which AllCoaching plan fits a coaching with recorded lectures, by library size and monthly course sales: Starter 512 GB, Growth 1 TB or Pro 2 to 3 TB'))
