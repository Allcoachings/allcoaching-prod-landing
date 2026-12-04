"""Graphics for /blog/student-management-software-for-coaching-institutes.

Run:  python .claude/skills/academy-guide-blog/graphics/student-management-software-for-coaching-institutes.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/student-management-software-for-coaching-institutes

Real screens (AllCoaching studio, real product code with sample data, captured 1-4 Dec 2026) come from
assets/x/shots/studio/: batches-create-course, batches-create-timetable, batches-attendance, transactions-list,
team-roles, team-invite, analytics-overview, course-student-detail. Each is cropped to the panel that matters so
its text stays readable at the 610 px column. The "typical coverage" table is a category comparison, labelled
illustrative. No competitor logos are drawn.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from brand_graphics import _img_data, _uid

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'student-management-software-for-coaching-institutes'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
SHOTS = os.path.join(ROOT, 'assets', 'x', 'shots', 'studio')

ICONS['lock'] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3M12 15v2"/>'
ICONS['upload'] = '<path d="M12 16V5M7 10l5-5 5 5M5 20h14"/>'
ICONS['eye'] = '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
ICONS['edit'] = '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>'
ICONS['key'] = '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3"/>'
ICONS['table'] = '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/>'


def save(name, doc):
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', name)


def crop_data(name, box):
    """Crop a 3200x2000 studio screenshot. box = (x0, y0, x1, y1) in CSS px of the 1600x1000 viewport."""
    import base64, io
    from PIL import Image
    im = Image.open(os.path.join(SHOTS, name + '.webp')).convert('RGB').crop(tuple(int(v * 2) for v in box))
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=92)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), im.size


def cshot(x, y, w, name, box, fade=False, r=20):
    """A cropped real studio screenshot in a white rounded window with a soft shadow.
    fade=True fades the right edge to white, to show the screen continues past the crop."""
    _uid[0] += 1
    cid = f'cs{_uid[0]}'
    data, (iw, ih) = crop_data(name, box)
    h = w * ih / iw
    out = (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}"/></clipPath>'
           f'<linearGradient id="{cid}f" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>'
           f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}" fill="#fff"/></g>'
           f'<image href="{data}" x="{x}" y="{y}" width="{w}" height="{h:.1f}" preserveAspectRatio="none" clip-path="url(#{cid})"/>')
    if fade:
        out += f'<rect x="{x + w - 90}" y="{y}" width="90" height="{h:.1f}" fill="url(#{cid}f)" clip-path="url(#{cid})"/>'
    return out + f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{r}" fill="none" stroke="#DDE0EC" stroke-width="2"/>'


def laptop169(x, y, w, data):
    """laptop() with a 16:9 screen; `data` is a 16:9 crop from crop_data()."""
    _uid[0] += 1
    cid = f'lw{_uid[0]}'
    bez = w * 0.022
    sw, sh = w - 2 * bez, (w - 2 * bez) * 0.5625
    h = sh + 2 * bez
    return (f'<defs><clipPath id="{cid}"><rect x="{x + bez}" y="{y + bez}" width="{sw}" height="{sh}" rx="{w * .006}"/></clipPath>'
            f'<linearGradient id="{cid}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9EAEE"/><stop offset="1" stop-color="#B9BCC6"/></linearGradient></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * .03}" fill="#16171C"/></g>'
            f'<image href="{data}" x="{x + bez}" y="{y + bez}" width="{sw}" height="{sh}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{cid})"/>'
            f'<circle cx="{x + w / 2}" cy="{y + bez / 2}" r="{bez * .18}" fill="#3A3C44"/>'
            f'<path d="M{x - w * .08} {y + h} H {x + w * 1.08} v {w * .012} q 0 {w * .022} -{w * .03} {w * .022} H {x - w * .05} q -{w * .03} 0 -{w * .03} -{w * .022} z" fill="url(#{cid}b)"/>'
            f'<rect x="{x + w * .42}" y="{y + h}" width="{w * .16}" height="{w * .008}" rx="{w * .004}" fill="#9EA1AB"/>')


def note(x, y, t):
    return text(x, y, t, 17, MUTED)


# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 286, ['Student management', 'for a coaching', '*institute.*'], 68)
b += lines(84, 508, ['Batches, who paid, who has access,', 'and a login for every teacher.'], 27, MUTED)
b += check_row(84, 640, 'One student list, not five Excel sheets', 25)
b += check_row(84, 698, 'Course access tied to payment', 25)
b += check_row(84, 756, 'Owner, Editor and Analyst roles', 25)
b += laptop169(900, 196, 600, crop_data('batches-attendance', (500, 300, 1553, 892))[0])
b += text(1200, 608, 'Batches ▸ Attendance in the AllCoaching studio · sample data', 16, MUTED, anchor='middle')
b += feature_tile(1010, 650, 'Batches', 'calendar')
b += feature_tile(1200, 650, 'Team roles', 'shield')
b += feature_tile(1390, 650, 'Who paid', 'card')
save('cover', svg(1600, 900, b, 'Student management software for coaching institutes: batches, payments, access and teacher logins'))

# 2. Excel + WhatsApp vs one record --------------------------------------------------
W, H = 1220, 900
b = headline(56, 110, ['Excel and', 'WhatsApp.'], 54)
for i, t in enumerate(['Who paid for which course?', 'Which batch is she in?', 'Old students still in group', 'Three copies of the sheet', 'One teacher has the list']):
    b += tape(40 + (i % 2) * 22, 230 + i * 100, 520, t, -1.4 if i % 2 else 1.0, 28)
b += hand(300, 790, ['Nobody knows', 'for sure.'], 38, INK, -6)
b += lockup(1180, 50, 0.62, True, 'end')
b += headline(650, 230, ['One student', '*record.*'], 64)
for i, t in enumerate(['One list of every student', 'Course access tied to payment', 'Batch, timetable, attendance', 'A login for each teacher', 'Sales and learning reports']):
    b += check_row(656, 400 + i * 74, t, 25)
save('excel-vs-one-record', svg(W, H, b, 'Student records in Excel sheets and WhatsApp groups versus one student record in student management software for a coaching institute', ('split', 600)))

# 3. six parts --------------------------------------------------------------------
W, H = 1220, 720
b = headline(60, 100, ['Six parts of *student management*'], 50)
b += lines(62, 150, ['For a coaching institute that sells courses, online or alongside the classroom'], 22)
items = [('Student list', 'Name, phone, courses bought', 'users'),
         ('Enrolment and access', 'Who can open which course', 'lock'),
         ('Batches and timetable', 'Days, time, attendance', 'calendar'),
         ('Payments linked to students', 'Every order: paid, pending, failed', 'card'),
         ('Team roles', 'A login for each teacher', 'shield'),
         ('Analytics', 'Sales, growth and learning', 'chart')]
for i, (t, s, ic) in enumerate(items):
    col, row = i % 2, i // 2
    x, y = 60 + col * 560, 200 + row * 146
    b += pill_card(x, y, 540, t, s, ic, h=116, tile=BLUE if i in (1, 3) else NAVY_TILE, title_size=24)
    b += num_badge(x + 516, y + 6, i + 1, 20)
b += note(60, 672, 'Blue = the two parts a general ERP or an Excel sheet usually cannot do.')
b += signature(W, H)
save('six-parts', svg(W, H, b, 'Six parts of student management for a coaching institute: student list, enrolment and access, batches and timetable, payments linked to students, team roles and analytics'))

# 4. ERP vs LMS -------------------------------------------------------------------
W, H = 1220, 1040
b = headline(60, 100, ['School ERP or *LMS?*'], 54)
b += lines(62, 150, ['What each kind of software usually covers. Typical by category, illustrative.'], 22)
b += white_panel(40, 196, 1140, 740, 28, big=True)
cols = [('School ERP', 'Runs the campus', 'home', 700), ('LMS / academy platform', 'Sells and delivers courses', 'play', 990)]
for t, s1, ic, cx in cols:
    tile = BLUE if 'LMS' in t else NAVY_TILE
    b += f'<rect x="{cx - 30}" y="218" width="60" height="60" rx="16" fill="{tile}"/>' + icon(ic, cx - 15, 233, 30, '#fff', 2.1)
    b += text(cx, 312, t, 22, INK, 800, 'middle', F_HEAD, -0.5)
    b += text(cx, 338, s1, 16, MUTED, anchor='middle')
rows = [('Student list and contacts', 'Yes', 'Yes'),
        ('Sell a course online', 'Rarely', 'Yes'),
        ('Access opens after payment', 'No', 'Yes'),
        ('Video, notes, online tests', 'Add-on or none', 'Yes'),
        ('Batches and class timetable', 'Yes', 'Often'),
        ('Attendance register', 'Yes', 'Often'),
        ('Teacher logins and roles', 'Yes', 'Yes'),
        ('Fee instalments and dues', 'Yes', 'Varies'),
        ('Transport, hostel, payroll', 'Yes', 'No')]
for i, (lab, e_, l_) in enumerate(rows):
    y = 362 + i * 62
    if i % 2 == 0:
        b += f'<rect x="60" y="{y}" width="1100" height="56" rx="14" fill="#F5F6FC"/>'
    b += text(84, y + 36, lab, 21, INK, 700, font=F_HEAD, ls=-0.3)
    b += text(700, y + 36, e_, 20, INK, 500, 'middle')
    b += text(990, y + 36, l_, 20, BLUE, 700, 'middle', F_HEAD)
b += note(60, 972, 'Coverage differs by product, so check each one. AllCoaching is an academy platform: it has batches,')
b += note(60, 998, 'timetable and attendance; its feature list has no fee instalments, transport, hostel or payroll.')
b += signature(W, H)
save('erp-vs-lms', svg(W, H, b, 'School ERP versus LMS for a coaching institute: which covers student list, selling courses, access after payment, batches, attendance, teacher logins, fee instalments, transport and payroll'))

# 5. create a batch (real screens: steps 1 and 2) -------------------------------------
W, H = 1220, 1190
b = headline(60, 100, ['A batch is *three short steps*'], 54)
b += lines(62, 150, ['Batches ▸ Create batch in the AllCoaching studio: the course, then the timetable'], 22)
b += cshot(60, 200, 1100, 'batches-create-course', (276, 84, 1125, 534), fade=True)
h1 = 1100 * 450 / 849
y2 = 200 + h1 + 30
b += cshot(60, y2, 1100, 'batches-create-timetable', (276, 142, 1125, 350), fade=True)
b += note(60, 1136, 'Step 2 also sets the teacher for each subject. Studio preview · sample data.')
b += signature(W, H)
save('create-batch', svg(W, H, b, 'Create batch in the AllCoaching studio: step 1 picks the course, batch name, start date and where it runs; step 2 sets the timetable with subject, class days, time and length'))

# 6. attendance register (real screen) ----------------------------------------------
W, H = 1220, 740
b = headline(60, 100, ['The register, *saved with the batch*'], 52)
b += lines(62, 150, ['Present, late or absent for each student, for every class of the batch'], 22)
b += cshot(60, 200, 1100, 'batches-attendance', (500, 300, 1553, 712))
b += note(60, 686, 'Batches ▸ Attendance. Studio preview · sample data.')
b += signature(W, H)
save('attendance-register', svg(W, H, b, 'Attendance register for a coaching batch in the AllCoaching studio: present, late or absent for each student, Mark all present, Download register and minutes spent in the live class'))

# 6b. transactions (real screen) ------------------------------------------------------
W, H = 1220, 730
b = headline(60, 100, ['Who paid, *who has access*'], 54)
b += lines(62, 150, ['Transactions in the AllCoaching studio: one row per order'], 22)
b += cshot(60, 200, 433, 'transactions-list', (288, 150, 660, 192), r=12)
b += cshot(943, 200, 217, 'transactions-list', (1368, 16, 1554, 58), r=12)
b += cshot(60, 276, 1100, 'transactions-list', (612, 194, 1556, 468))
b += note(60, 676, 'Order and date columns cropped out. Studio preview · sample data.')
b += signature(W, H)
save('transactions', svg(W, H, b, 'Transactions in the AllCoaching studio: each order with student, course, payment method, total, payment status paid, pending or failed, access granted or not, and net to you, with filter tabs and Export'))

# 7. team roles (real screen) + seats ------------------------------------------------
W, H = 1220, 950
b = headline(60, 100, ['Three roles. *One owner.*'], 54)
b += lines(62, 150, ['Settings ▸ Team in the AllCoaching studio: what each login can and cannot do'], 22)
b += cshot(60, 200, 1100, 'team-roles', (435, 384, 1496, 786))
hs = 1100 * 402 / 1061
ys = 200 + hs + 62
b += text(60, ys, 'Team seats by plan (you included)', 24, INK, 800, font=F_HEAD, ls=-0.6)
seats = [('Starter', 'yearly', 1), ('Growth', 'yearly', 3), ('Pro', 'yearly', 5), ('Starter', 'monthly', 5), ('Growth', 'monthly', 10), ('Pro', 'monthly', 20)]
for i, (n, bill, k) in enumerate(seats):
    x = 60 + i * 186
    b += white_panel(x, ys + 26, 170, 130, 20)
    b += text(x + 85, ys + 80, str(k), 44, BLUE, 800, 'middle', F_HEAD, -1.5)
    b += text(x + 85, ys + 112, n, 19, INK, 700, 'middle', F_HEAD)
    b += text(x + 85, ys + 136, bill, 16, MUTED, anchor='middle')
b += note(60, H - 54, 'Studio preview · sample data.')
b += signature(W, H)
save('team-roles', svg(W, H, b, 'Teacher logins in the AllCoaching studio: Owner, Editor and Analyst roles, with team seats by plan: 1, 3 and 5 on yearly plans and 5, 10 and 20 on monthly plans'))

# 8. add a person (real screen) ------------------------------------------------------
W, H = 1220, 920
b = headline(60, 100, ['Add a teacher *by phone number*'], 52)
b += lines(62, 150, ['Settings ▸ Team ▸ Add a person in the AllCoaching studio'], 22)
b += cshot(60, 200, 540, 'team-invite', (541, 195, 1059, 805), r=26)
steps = [('Who is it?', 'Phone number, or an email'), ('What can they do?', 'Create and edit, or only view'), ('They sign in', 'With that same number'), ('Billing stays with you', 'Neither role sees payouts')]
for i, (t, s) in enumerate(steps):
    y = 200 + i * 150
    b += white_panel(650, y, 510, 124, 22)
    b += num_badge(702, y + 62, i + 1, 24)
    b += text(748, y + 56, t, 27, INK, 700, font=F_HEAD, ls=-0.5)
    b += text(748, y + 88, s, 20, MUTED)
b += note(60, 876, 'Studio preview · sample data.')
b += signature(W, H)
save('add-teacher', svg(W, H, b, 'Add a person in the AllCoaching studio: enter a phone number or email and choose a role, can create and edit (Editor) or can only view (Analyst)'))

# 9. money (real screen) -------------------------------------------------------------
W, H = 1220, 800
b = headline(60, 100, ['What was sold, *what reached you*'], 52)
b += lines(62, 150, ['Analytics ▸ Money in the AllCoaching studio'], 22)
b += cshot(60, 200, 500, 'analytics-overview', (1137, 521, 1550, 922))
b += cshot(600, 200, 560, 'analytics-overview', (284, 350, 910, 466))
b += cshot(600, 334, 560, 'analytics-overview', (284, 521, 1123, 922))
b += lines(600, 646, ['Gross sales, then refunds, platform fee,', 'GST on fees and payment gateway,', 'down to your earnings.'], 21)
b += note(60, 746, 'Studio preview · sample data, not real results.')
b += signature(W, H)
save('analytics-money', svg(W, H, b, 'Analytics in the AllCoaching studio: total sales breakdown from gross sales through refunds, platform fee, GST on fees and payment gateway to your earnings, with total sales over time'))

# 10. students of a course (real screen) ----------------------------------------------
W, H = 1220, 1250
b = headline(60, 100, ['Who bought, *who is studying*'], 52)
b += lines(62, 150, ['Courses ▸ a course ▸ Students in the AllCoaching studio'], 22)
b += cshot(60, 200, 1100, 'course-student-detail', (284, 474, 1125, 970))
hm = 1100 * 496 / 841
yi = 200 + hm + 34
b += cshot(60, yi, 500, 'course-student-detail', (1131, 574, 1538, 772))
b += lines(610, yi + 70, ['Open a student\'s row to see lessons done,', 'live classes attended, when they joined', 'and what they paid.'], 23)
b += note(60, H - 54, 'Studio preview · sample data, not real results.')
b += signature(W, H)
save('analytics-growth', svg(W, H, b, 'Students tab of a course in the AllCoaching studio: each student with progress and live classes attended, and an opened row showing lessons done, live class attendance, joined date and amount paid'))

# 11. seats and price by plan ---------------------------------------------------------
W, H = 1220, 920
b = headline(60, 100, ['Plans for an institute, *by team size*'], 52)
b += lines(62, 150, ['AllCoaching plans. Team seats include you, the Owner.'], 22)
b += white_panel(40, 196, 1140, 620, 28, big=True)
for t, x, a in [('Plan', 90, 'start'), ('Price', 480, 'middle'), ('Fee per sale', 690, 'middle'), ('Team seats', 880, 'middle'), ('Own iOS app', 1060, 'middle')]:
    b += text(x, 250, t, 20, MUTED, 700, a, F_HEAD)
plans = [('Starter · yearly', '₹6,999 / year', '10%', '1', 'No'),
         ('Growth · yearly', '₹12,999 / year', '7.5%', '3', 'After 30 days'),
         ('Pro · yearly', '₹24,999 / year', '5%', '5', 'After 30 days'),
         ('Starter · monthly', '₹3,999 / month', '0%', '5', 'No'),
         ('Growth · monthly', '₹5,999 / month', '0%', '10', 'After 30 days'),
         ('Pro · monthly', '₹7,999 / month', '0%', '20', 'After 30 days')]
for i, (n, p, f, s, ios) in enumerate(plans):
    y = 278 + i * 86
    if i % 2 == 0:
        b += f'<rect x="60" y="{y}" width="1100" height="76" rx="14" fill="#F5F6FC"/>'
    b += text(90, y + 47, n, 23, INK, 700, font=F_HEAD, ls=-0.4)
    b += text(480, y + 47, p, 22, INK, 500, 'middle')
    b += text(690, y + 47, f, 22, BLUE if f == '0%' else INK, 700, 'middle', F_HEAD)
    b += text(880, y + 49, s, 28, BLUE, 800, 'middle', F_HEAD)
    b += text(1060, y + 47, ios, 19, INK if ios != 'No' else MUTED, 500, 'middle')
b += note(60, 856, 'Prices exclude 18% GST; the yearly fee per sale is plus GST. Payment-gateway charges are separate.')
b += note(60, 882, 'Unlimited students on every plan. 7-day free trial, no card needed.')
b += signature(W, H)
save('plans-by-team-size', svg(W, H, b, 'AllCoaching plans for a coaching institute by team size: price, fee per sale, team seats and iOS app for Starter, Growth and Pro, yearly and monthly, excluding GST'))

# 12. move the Excel list in -----------------------------------------------------------
W, H = 1220, 830
b = headline(60, 100, ['From Excel to *one student list*'], 54)
b += lines(62, 150, ['Seven steps, one batch at a time'], 22)
items = [('Clean the sheet', 'One row per student', 'table'),
         ('List courses and batches', 'Course is sold, batch is a group', 'list'),
         ('Create the courses', 'In a 7-day free trial', 'book'),
         ('Bulk-import students', 'From Excel or Google Sheet', 'upload'),
         ('Create the batches', 'Days, time, students', 'calendar'),
         ('Add your teachers', 'Editor or Analyst role', 'users'),
         ('Move new admissions', 'Checkout opens access', 'card')]
for i, (t, s, ic) in enumerate(items):
    col, row = i % 2, i // 2
    x, y = 60 + col * 560, 196 + row * 146
    b += pill_card(x, y, 540, t, s, ic, h=116, tile=BLUE if i == 3 else NAVY_TILE, title_size=24)
    b += num_badge(x + 516, y + 6, i + 1, 20)
b += signature(W, H)
save('excel-to-studio', svg(W, H, b, 'How to move a coaching institute student list from Excel into student management software in seven steps'))
