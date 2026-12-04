"""Graphics for /blog/separate-teacher-logins-for-coaching-institute.

Run:  python .claude/skills/academy-guide-blog/graphics/separate-teacher-logins-for-coaching-institute.py
Then: python .claude/skills/academy-guide-blog/scripts/export_graphics.py assets/blog/separate-teacher-logins-for-coaching-institute

Real screens (AllCoaching studio code rendered with sample data, captured 1 Dec 2026): assets/x/shots/studio/
team-roles (People list + What each role can do), team-invite (Add a person), course-curriculum (Course content),
tests-editor-questions (test editor), payouts (Settings > Payout), plan-usage (Usage tiles with Team seats).
Crop boxes are in 1600 x 1000 viewport units. No competitor logos are drawn.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from brand_graphics import *  # noqa
from brand_graphics import _img_data, _uid

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SLUG = 'separate-teacher-logins-for-coaching-institute'
OUT = os.path.join(ROOT, 'assets', 'blog', SLUG)
os.makedirs(OUT, exist_ok=True)
F = lambda n: os.path.join(ROOT, 'assets', 'x', 'shots', 'studio', n + '.webp')
TEAM, ADD_PERSON = F('team-roles'), F('team-invite')
COURSE, TEST, PAYOUT, USAGE = F('course-curriculum'), F('tests-editor-questions'), F('payouts'), F('plan-usage')
ROLE_CARDS = (444, 396, 1040, 388)   # "What each role can do" + the three cards + the change-role line
PEOPLE = (444, 128, 1040, 252)       # People list: seats used, Owner row, Editor row with Remove

ICONS['lock'] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3M12 15v2"/>'
ICONS['eye'] = '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
ICONS['edit'] = '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>'
ICONS['key'] = '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3"/>'


def save(name, doc):
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', name)


def shot(x, y, w, path, ratio=0.625, r=22):
    """A real studio screenshot in a white rounded window; shows the top `ratio` of the width."""
    _uid[0] += 1
    cid = f'sc{_uid[0]}'
    h = w * ratio
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/></g>'
            f'<image href="{_img_data(path)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{cid})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="#DDE0EC" stroke-width="2"/>')


def crop(x, y, w, path, box, r=22, src=(1600, 1000)):
    """A real screenshot cropped to box=(sx, sy, sw, sh) in source pixels, drawn w wide."""
    _uid[0] += 1
    cid = f'cr{_uid[0]}'
    sx, sy, sw, sh = box
    h = w * sh / sw
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
            f'<g filter="url(#shL)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/></g>'
            f'<g clip-path="url(#{cid})"><svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{sx} {sy} {sw} {sh}" preserveAspectRatio="none">'
            f'<image href="{_img_data(path)}" x="0" y="0" width="{src[0]}" height="{src[1]}"/></svg></g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="#DDE0EC" stroke-width="2"/>'), h


def note(x, y, t):
    return text(x, y, t, 17, MUTED)


def side_cards(x, y, w, items, gap=112, h=96):
    out = ''
    for i, (t, s) in enumerate(items):
        yy = y + i * gap
        out += white_panel(x, yy, w, h, 20)
        out += num_badge(x + 40, yy + h / 2, i + 1, 20)
        out += text(x + 76, yy + h / 2 - 5, t, 21, INK, 700, font=F_HEAD, ls=-0.4)
        out += text(x + 76, yy + h / 2 + 22, s, 16, MUTED)
    return out


# 1. cover ------------------------------------------------------------------------
b = lockup(72, 60, 1.0)
b += headline(80, 310, ['A separate login', 'for *every teacher.*'], 66)
b += lines(84, 470, ['They upload classes and tests.', 'Plan, billing and payouts stay with you.'], 27, MUTED)
b += check_row(84, 620, 'Owner, Editor and Analyst roles', 25)
b += check_row(84, 680, 'Add by phone number, remove any time', 25)
b += check_row(84, 740, 'Team seats: 1, 3, 5 yearly · 5, 10, 20 monthly', 25)
c, ch = crop(790, 240, 760, TEAM, (448, 428, 1032, 320))
b += c
b += text(1170, 240 + ch + 40, 'Settings ▸ Team in the AllCoaching studio · sample data', 16, MUTED, anchor='middle')
b += feature_tile(990, 640, 'Owner', 'key')
b += feature_tile(1170, 640, 'Editor', 'edit')
b += feature_tile(1350, 640, 'Analyst', 'eye')
save('cover', svg(1600, 900, b, 'Separate teacher logins for a coaching institute: Owner, Editor and Analyst roles in the AllCoaching studio'))

# 2. shared password vs separate logins ----------------------------------------------
W, H = 1220, 900
b = headline(56, 110, ['One shared', 'password.'], 54)
for i, t in enumerate(['Everyone sees the payouts', 'Who deleted that test?', 'Teacher left, still logged in', 'OTP goes to your phone', 'Password on a WhatsApp group']):
    b += tape(36 + (i % 2) * 20, 230 + i * 100, 530, t, -1.4 if i % 2 else 1.0, 27)
b += hand(300, 790, ['One login,', 'no limits.'], 38, INK, -6)
b += lockup(1180, 50, 0.62, True, 'end')
b += headline(650, 230, ['A login for', '*each person.*'], 60)
for i, t in enumerate(['Each teacher signs in as themselves', 'A role decides what they can do', 'Plan, billing, payouts: Owner only', 'Only the Owner adds people', 'Remove one person, others stay']):
    b += check_row(656, 400 + i * 74, t, 24)
save('shared-password-vs-logins', svg(W, H, b, 'One shared password for all teachers compared with a separate login and role for each teacher in a coaching institute', ('split', 600)))

# 3. three roles (real screen) --------------------------------------------------------
W, H = 1220, 880
b = headline(60, 100, ['Three roles. *One owner.*'], 54)
b += lines(62, 150, ['Settings ▸ Team in the AllCoaching studio: what each login can and cannot do'], 22)
c, ch = crop(60, 200, 1100, TEAM, ROLE_CARDS)
b += c
y0 = 200 + ch + 40
cards = [('Owner', 'You. Only one.', 'key', NAVY_TILE), ('Editor', 'Your teachers', 'edit', BLUE), ('Analyst', 'Accountant or partner', 'eye', NAVY_TILE)]
for i, (t, s, ic, tile) in enumerate(cards):
    b += pill_card(60 + i * 372, y0, 356, t, s, ic, h=110, tile=tile, title_size=25)
b += note(60, y0 + 160, 'Studio preview · sample data. Roles cover the whole studio; there is no role for a single course.')
b += signature(W, H)
save('team-roles', svg(W, H, b, 'Teacher roles in the AllCoaching studio: Owner can do everything, Editor can create and edit courses, videos, PDFs and tests, Analyst can only view'))

# 4. what an Editor works on (real screens) -------------------------------------------
W = 1220
b = headline(60, 100, ['What a teacher *does with the login*'], 52)
b += lines(62, 150, ['An Editor creates and edits courses, videos, PDFs and tests'], 22)
c, ch = crop(60, 200, 1100, COURSE, (300, 384, 800, 366))
b += c
y1 = 200 + ch + 44
b += text(60, y1, 'A course: modules with videos, documents and tests', 21, INK, 700, font=F_HEAD, ls=-0.4)
c, ch2 = crop(60, y1 + 30, 1100, TEST, (320, 420, 960, 366))
b += c
y2 = y1 + 30 + ch2 + 44
b += text(60, y2, 'A test: questions by hand or from a Word / CSV file', 21, INK, 700, font=F_HEAD, ls=-0.4)
b += note(60, y2 + 44, 'Studio preview · sample data. Course content and the test editor in the AllCoaching studio.')
H = int(y2 + 110)
b += signature(W, H)
save('editor-work', svg(W, H, b, 'What a teacher with an Editor login works on in the AllCoaching studio: course content with modules, and the test editor with questions'))

# 5. what stays with the owner (real screen) ------------------------------------------
W = 1220
b = headline(60, 100, ['What *stays with you*'], 54)
b += lines(62, 150, ['Owner only: Editors and Analysts cannot open these'], 22)
c, ch = crop(60, 200, 1100, PAYOUT, (444, 184, 1040, 252))
b += c
y0 = 200 + ch + 40
keeps = [('Plan', 'Which plan, and changing it'), ('Billing', 'What you pay AllCoaching'), ('Payouts', 'Student money to your bank'), ('People', 'Adding and removing logins')]
for i, (t, s_) in enumerate(keeps):
    xx, yy = 60 + (i % 2) * 560, y0 + (i // 2) * 112
    b += white_panel(xx, yy, 540, 96, 20)
    b += num_badge(xx + 40, yy + 48, i + 1, 20)
    b += text(xx + 76, yy + 43, t, 21, INK, 700, font=F_HEAD, ls=-0.4)
    b += text(xx + 76, yy + 70, s_, 16, MUTED)
b += note(60, y0 + 260, 'Studio preview · sample data. Settings ▸ Payout; the amounts are sample figures, not a real academy.')
H = int(y0 + 330)
b += signature(W, H)
save('owner-keeps', svg(W, H, b, 'What the owner of a coaching institute keeps in the AllCoaching studio: plan, billing, payouts and adding or removing people'))

# 6. seats by team size ----------------------------------------------------------------
W, H = 1220, 900
b = headline(60, 100, ['Count the logins, *then pick the plan*'], 50)
b += lines(62, 150, ['AllCoaching team seats include you, the Owner'], 22)
b += white_panel(40, 196, 1140, 600, 28, big=True)
for t, x, a in [('Who needs a login', 90, 'start'), ('Seats', 560, 'middle'), ('Plan that fits', 800, 'middle'), ('Price', 1050, 'middle')]:
    b += text(x, 250, t, 20, MUTED, 700, a, F_HEAD)
rows = [('You alone', '1', 'Starter yearly', '₹6,999 / yr + 10%'),
        ('You + 2 teachers', '3', 'Growth yearly', '₹12,999 / yr + 7.5%'),
        ('You + 4 teachers', '5', 'Starter monthly', '₹3,999 / mo, 0%'),
        ('You + 4, low online sales', '5', 'Pro yearly', '₹24,999 / yr + 5%'),
        ('You + 5 to 9 people', '6 to 10', 'Growth monthly', '₹5,999 / mo, 0%'),
        ('You + 10 to 19 people', '11 to 20', 'Pro monthly', '₹7,999 / mo, 0%')]
for i, (who, s, p, pr) in enumerate(rows):
    y = 278 + i * 84
    hi = i in (2, 4)
    if hi:
        b += f'<rect x="60" y="{y}" width="1100" height="74" rx="14" fill="{BLUE_TINT}"/>'
    elif i % 2 == 0:
        b += f'<rect x="60" y="{y}" width="1100" height="74" rx="14" fill="#F5F6FC"/>'
    b += text(90, y + 46, who, 22, INK, 700, font=F_HEAD, ls=-0.4)
    b += text(560, y + 48, s, 26, BLUE, 800, 'middle', F_HEAD)
    b += text(800, y + 46, p, 22, INK, 700, 'middle', F_HEAD)
    b += text(1050, y + 46, pr, 20, INK, 500, 'middle')
b += note(60, 836, 'Blue rows = an institute with 4 to 8 teachers. Prices exclude 18% GST; the yearly fee per sale is plus GST.')
b += note(60, 862, 'Seats by plan: yearly 1, 3, 5 · monthly 5, 10, 20.')
b += signature(W, H)
save('seats-by-team-size', svg(W, H, b, 'AllCoaching plan by number of teacher logins: team seats 1, 3 and 5 on yearly plans and 5, 10 and 20 on monthly plans, with prices excluding GST'))

# 6b. seats in use (real screen) ------------------------------------------------------
W = 1220
b = headline(60, 100, ['See how many *seats are used*'], 52)
b += lines(62, 150, ['Settings ▸ Plan ▸ Usage in the AllCoaching studio'], 22)
c, ch = crop(60, 200, 1100, USAGE, (444, 476, 1040, 176))
b += c
b += note(60, 200 + ch + 50, 'Studio preview · sample data. A Growth yearly studio: 2 of its 3 team seats in use.')
H = int(200 + ch + 120)
b += signature(W, H)
save('seats-in-use', svg(W, H, b, 'Team seats in use shown in the Usage panel of the AllCoaching studio: 2 of 3 seats on a sample Growth yearly plan'))

# 7. add a teacher (real screen) -------------------------------------------------------
W = 1220
b = headline(60, 100, ['Add a teacher *by phone number*'], 52)
b += lines(62, 150, ['Settings ▸ Team ▸ Add a person in the AllCoaching studio'], 22)
c, ch = crop(60, 200, 640, ADD_PERSON, (540, 194, 520, 612), r=26)
b += c
b += side_cards(740, 200, 420, [('Who is it?', 'Phone number, or an email'), ('What can they do?', 'Create and edit, or only view'), ('They sign in', 'With that same number'), ('Billing stays with you', 'Neither role sees payouts')])
b += note(60, 200 + ch + 50, 'Studio preview · sample data.')
H = int(200 + ch + 120)
b += signature(W, H)
save('add-teacher', svg(W, H, b, 'Add a teacher to the AllCoaching studio by phone number and pick a role: can create and edit, or can only view'))

# 8. remove a teacher (real screen) ----------------------------------------------------
W = 1220
b = headline(60, 100, ['When a teacher leaves, *press Remove*'], 52)
b += lines(62, 150, ['Access to your studio ends straight away'], 22)
c, ch = crop(60, 200, 1100, TEAM, PEOPLE)
b += c
y0 = 200 + ch + 40
rm = [('Remove ends the login', 'Nothing else to reset'), ('Other logins stay', 'No shared password to change'), ('To change a role', 'Remove, then add again')]
for i, (t, s_) in enumerate(rm):
    xx = 60 + i * 372
    b += white_panel(xx, y0, 356, 96, 20)
    b += num_badge(xx + 40, y0 + 48, i + 1, 20)
    b += text(xx + 76, y0 + 43, t, 20, INK, 700, font=F_HEAD, ls=-0.4)
    b += text(xx + 76, y0 + 70, s_, 16, MUTED)
b += note(60, y0 + 146, 'Studio preview · sample data. The People list in Settings ▸ Team; "Teacher A" is a sample team member.')
H = int(y0 + 216)
b += signature(W, H)
save('remove-teacher', svg(W, H, b, 'Remove a teacher from the AllCoaching studio: the Remove button next to an Editor in the People list on the Team screen'))

# 9. who gets which role ----------------------------------------------------------------
W, H = 1220, 740
b = headline(60, 100, ['Who gets *which role*'], 54)
b += lines(62, 150, ['A sample institute: owner, six teachers, one accountant = 8 seats (illustrative)'], 22)
people = [('Institute owner', 'Owner: everything, only one', 'key', NAVY_TILE),
          ('Subject teachers', 'Editor: courses, videos, PDFs, tests', 'edit', BLUE),
          ('Academic head', 'Editor: checks and edits content', 'edit', BLUE),
          ('Content or typing staff', 'Editor: uploads for teachers', 'edit', BLUE),
          ('Accountant', 'Analyst: sees analytics and sales', 'eye', NAVY_TILE),
          ('Partner or investor', 'Analyst: views, changes nothing', 'eye', NAVY_TILE)]
for i, (t, s, ic, tile) in enumerate(people):
    col, row = i % 2, i // 2
    b += pill_card(60 + col * 560, 200 + row * 146, 540, t, s, ic, h=116, tile=tile, title_size=24)
b += note(60, 672, 'Every Editor and Analyst uses one team seat. Blue = can create and edit.')
b += signature(W, H)
save('who-gets-which-role', svg(W, H, b, 'Which role each person in a coaching institute gets: owner is Owner, teachers and content staff are Editors, accountant and partner are Analysts'))
