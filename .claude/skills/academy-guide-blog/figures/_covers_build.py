"""Builds _covers.json: one colourful cover per post that has no figure spec of its own.

Run:  python figures/_covers_build.py
      python scripts/premium_figures.py figures/_covers.json [slug ...]
The short title is the part of the page's cover alt before ': cover with'. The scene
(studio screen, phone screen, hue) comes from the topic words in the slug: first match wins.
Posts with their own figures/<slug>.json keep their cover there.
"""
import glob, html, json, os, re, zlib
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..'))
HERE = os.path.dirname(os.path.abspath(__file__))

# scene: (studio screen, crop, basis, [phone screens], [hues], words for the alt text)
SC = {
    'cards': ('home-cards', [0, 0, 800, 720], 1200, ['home-m', 'my-library-m', 'course-buy-m'], ['blue', 'course', 'link', 'team'], 'studio Home cards'),
    'app': ('app-build-steps', [1092, 82, 600, 470], 1600, ['home-m', 'my-library-m'], ['blue', 'course', 'link'], 'studio app page with an install QR code'),
    'domain': ('domain-dns-records', [424, 78, 680, 520], 1600, ['home-m', 'courses-m'], ['blue', 'free', 'batch'], 'studio domain page'),
    'live': ('live-classes', [292, 200, 630, 520], 1600, ['live-class-m'], ['live', 'team'], 'studio live classes'),
    'golive': ('live-new-class', [432, 350, 640, 420], 1600, ['live-class-m'], ['live', 'coupon'], 'studio new live class form'),
    'video': ('course-curriculum', [284, 374, 620, 420], 1600, ['video-player-m'], ['video', 'course'], 'studio course lessons'),
    'pdf': ('pdfs-upload-watermark', [324, 262, 620, 480], 1600, ['pdf-viewer-m'], ['pdf', 'free'], 'studio PDF watermark preview'),
    'course': ('courses-list', [292, 256, 640, 520], 1600, ['course-buy-m', 'my-library-m'], ['course', 'coupon', 'free'], 'studio courses page'),
    'rank': ('tests-results-rank', [352, 230, 760, 560], 1600, ['test-result-m', 'test-leaderboard-m', 'test-runner-m'], ['tests', 'course', 'pay', 'batch', 'live'], 'studio test ranks'),
    'test': ('tests-preview', [495, 118, 560, 420], 1600, ['test-runner-m', 'test-solution-review-m'], ['tests', 'link', 'free'], 'studio test preview'),
    'students': ('course-students-list', [284, 414, 620, 480], 1600, ['dashboard-m', 'course-modules-m'], ['batch', 'free', 'team'], 'studio student list'),
    'attend': ('batches-attendance', [508, 300, 1020, 760], 1600, ['course-modules-m'], ['batch', 'pay'], 'studio batch attendance'),
    'money': ('dashboard-home', [530, 104, 775, 420], 1600, ['course-buy-m', 'my-library-m'], ['pay', 'free', 'course'], 'studio revenue chart'),
    'orders': ('transactions-detail', [400, 150, 700, 500], 1600, ['course-buy-m'], ['pay', 'batch'], 'studio order breakdown'),
    'sales': ('analytics-sales-register-export', [290, 190, 720, 560], 1600, ['my-library-m'], ['pay', 'link', 'free'], 'studio sales register'),
    'price': ('discounts-create', [950, 160, 405, 330], 1600, ['course-buy-m'], ['coupon', 'pay'], 'studio coupon preview', 310),
    'tools': ('integrations', [1196, 112, 420, 290], 1600, ['home-m', 'live-class-m'], ['link', 'coupon', 'data'], 'studio integrations'),
    'reviews': ('course-reviews', [280, 305, 620, 480], 1600, ['profile-m', 'course-buy-m'], ['tests', 'team'], 'studio course reviews'),
    'data': ('course-overview-insights', [288, 385, 830, 620], 1600, ['test-analysis-m', 'dashboard-m'], ['data', 'batch'], 'studio course insights'),
    'doubts': ('course-doubts', [280, 408, 640, 440], 1600, ['video-player-m'], ['live', 'course'], 'studio student doubts'),
}
RULES = [
    ('drm|secure-video|record|lecture-hosting', 'video'), ('piracy|telegram|pdf-notes|blockchain', 'pdf'),
    ('upi-payment|payment-gateway|zero-commission', 'orders'), ('gst|rules-india|laws', 'sales'), ('fee-management|monthly-subscription|(^|-)earn(-|$)|side-income|entrepreneurship|zero-investment|paying-for', 'money'),
    ('safety|attendance|google-business', 'attend'), ('price|monetiz', 'price'), ('zoom|youtube-live|whatsapp-app|mobile-apps', 'golive'),
    ('digital-board|home-studio|yoga|live|5g|spoken-english', 'live'), ('analytics', 'data'), ('certificate|personal-brand|without-showing', 'reviews'),
    ('mock-test|quiz|test-series', 'test'), ('ai-|instagram|marketing|meta-ads|seo-strat|whatsapp|reels|youtube', 'tools'),
    ('domain|website', 'domain'), ('ssc|bank|state-psc|upsc|cat-mba|clat|nda|neet|jee|cuet|gate|ca-cs|ctet|ugc|railway|testbook|unacademy|physics-wallah-alt|adda247', 'rank'),
    ('without-coding|coaching-app-banane|coaching-app-kaise|jaise-coaching|white-label|branded-mobile|lms-with-mobile|app-no-downloads|app-development|build-own-app|housewives', 'app'),
    ('student|dropout|onboarding|excel|demo-class|tutors-to-manage|tuition-class', 'students'), ('course|launch|sell', 'course'), ('hindi|doubt', 'doubts'),
]
TITLE = {  # shorter or safer than the alt text: no 'free' or 'cheapest' printed on an image
    'cheapest-lms-for-early-stage-educators': 'LMS for Early-Stage Educators', 'apna-coaching-app-kaise-banaye-free': 'Apna Coaching App Kaise Banaye',
    'apni-coaching-ki-website-kaise-banaye-free': 'Apni Coaching Ki Website Kaise Banaye', 'free-coaching-app-for-tutors-with-student-traffic': 'Coaching App for Tutors With Student Traffic',
    'branded-mobile-app-for-tutors-under-10000-free': 'Branded Mobile App for Tutors', 'best-free-tools-for-teachers-to-record-lectures': 'Record Video Lectures on a Laptop',
    'seo-for-online-academy-beginners-guide': 'Get Your Academy Found on Google', 'gst-for-coaching-institutes-india': 'SAC Code 999293 GST for Coaching',
    'migrate-offline-coaching-to-online-zero-cost': 'Migrate Offline Coaching to Online', 'spoken-english-online-class-kaise-shuru-kare': 'Spoken English Online Class Kaise Shuru Kare',
    'new-coaching-center-rules-india-2026': 'New Coaching Rules in India', 'best-platform-to-sell-online-courses-in-india': 'Best Platform to Sell Online Courses in India',
    'online-home-tuition-kaise-shuru-kare': 'Online Home Tuition Kaise Shuru Kare',
}
SMALL = {'in', 'for', 'to', 'the', 'a', 'an', 'of', 'with', 'and', '&', 'on', 'your', 'ki', 'ka', 'ke', 'se', 'par', 'me', 'at', 'from', 'by', 'vs', 'or', 'is', 'without', 'but'}


def scene(slug):
    for pat, k in RULES:
        if re.search(pat, slug):
            return k
    return 'cards'


def split(t):
    """Second half of the title gets the light tint; break after a full word, not a joiner."""
    w = t.split()
    k = max(1, round(len(w) * .5))
    while k < len(w) - 1 and w[k - 1].lower() in SMALL:
        k += 1
    return ' '.join(w[:k]), ' '.join(w[k:])


figs, alts = [], {}
own = {os.path.basename(f)[:-5] for f in glob.glob(HERE + '/*.json')}
for d in sorted(glob.glob(ROOT + '/assets/blog/*/cover.webp')):
    slug = d.replace('\\', '/').split('/')[-2]
    if slug in own:
        continue
    title = TITLE.get(slug)
    kicker = ''
    cj = f'{HERE}/../content/{slug}.json'
    if os.path.exists(cj):
        kicker = json.load(open(cj, encoding='utf-8')).get('category', '')
    if not title:
        for f in glob.glob(f'{ROOT}/blog/{slug}.html') + glob.glob(f'{ROOT}/blogs/*/{slug}.html'):
            m = re.search(r'<img src="/assets/blog/' + re.escape(slug) + r'/cover\.webp[^>]*alt="([^"]+)"', open(f, encoding='utf-8').read())
            title = html.unescape(m.group(1)).split(': cover')[0] if m else None
    if not title:
        print('no title', slug)
        continue
    k = scene(slug)
    src, crop, basis, phones, hues, words = SC[k][:6]
    n = zlib.crc32(slug.encode())
    a, b = split(title.strip())
    L = len(title)
    size = 46 if L < 24 else 41 if L < 36 else 37 if L < 48 else 33
    maxh = 330
    w = SC[k][6] if len(SC[k]) > 6 else 430
    ch = min(crop[3], round(maxh * crop[2] / w))
    lay = []
    if kicker:
        lay.append(dict(type='text', font='mono', html=html.escape(html.unescape(kicker)), x=48, y=52, size=11, ls='0.16em', color='rgba(255,255,255,.85)', w=300, style='text-transform:uppercase;'))
    lay.append(dict(type='text', html=f'{html.escape(a)} <span class=bl>{html.escape(b)}</span>', x=48, y=225, size=size, weight=700, lh=1.07, ls='-0.035em', w=318, style='transform:translateY(-50%);'))
    flip = n % 2
    lay.append(dict(type='window', src='studio/' + src, crop=crop[:3] + [ch], basis=basis, x=392, y=44 if not flip else 62, w=w, url='studio.allcoaching.in'))
    ph = phones[n // 7 % len(phones)]
    lay.append(dict(type='phone', src='student/' + ph, crop=[0, 760], x=600 if not flip else 586, y=(196 if ph in ('live-class-m', 'test-runner-m') else 120) - (16 if flip else 0), w=172, z=3))
    figs.append(dict(name='cover', slug=slug, bg='dark', hue=hues[n // 3 % len(hues)], layers=lay))
    alts[slug] = f'{title}: cover with the AllCoaching {words} and a student app screen'
json.dump({'slug': '_covers', 'figures': figs}, open(HERE + '/_covers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(alts, open(HERE + '/_covers_alt.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(figs), 'covers')
