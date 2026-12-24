"""Builds _site.json: the colourful images on /features/* (assets/x/g/<name>.webp, 1600x900 or 1600x1000).

Run:  python figures/_site_build.py && python scripts/premium_figures.py figures/_site.json [name ...]
Plain, unframed screens for browser frames (home page, /start, /journey) stay in assets/x/f and assets/x/s-*.
'f/<x>' sources are the plain captures in assets/x/f; the others are the sample-data shots in assets/x/shots.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
F = []


def fig(name, hue, src, crop, H=500, w=700, extra=(), url='studio.allcoaching.in', y=None):
    y = (34 if H == 500 else 30) if y is None else y
    ch = min(crop[3], round((H - y - 26 + 6) * crop[2] / w))   # runs off the bottom edge
    x = (800 - w) // 2 if not extra else 34
    win = dict(type='window', src=src, crop=crop[:3] + [ch], basis=1600, x=x, y=y, w=w, url=url)
    F.append(dict(name=name, out='assets/x/g/' + name, w=800, h=H, hue=hue, layers=[win] + list(extra)))


def ph(shot, x, y, w=170, z=3, crop=(0, 760)):
    return dict(type='phone', src='student/' + shot, crop=list(crop), x=x, y=y, w=w, z=z)


def pan(src, crop, x, y, w):
    return dict(type='panel', src='studio/' + src, crop=crop, x=x, y=y, w=w, z=3)


site = dict(url='youracademy.in')
fig('academy-website-1', 'blue', 'f/academy-website-1', [0, 40, 1600, 960])
fig('academy-website-2', 'free', 'site/courses-d', [230, 90, 1130, 700], 450, 610, [ph('home-m', 596, 74)], **site)
fig('academy-website-3', 'video', 'f/academy-website-3', [0, 0, 1600, 900], 450)
fig('analytics-1', 'data', 'studio/analytics-overview', [282, 530, 1300, 470], 450)
fig('analytics-2', 'batch', 'studio/course-overview-insights', [286, 380, 1270, 620], 450)
fig('analytics-3', 'data', 'f/analytics-3', [0, 0, 1600, 900], 450)
fig('batches-1', 'batch', 'f/batches-1', [284, 30, 1030, 970], w=640)
fig('batches-2', 'batch', 'studio/batches-attendance', [284, 322, 1280, 650], 450)
fig('batches-3', 'team', 'f/batches-3', [330, 270, 940, 420], w=640, y=70)
fig('community-1', 'live', 'f/community-1', [120, 30, 1360, 960])
fig('community-2', 'blue', 'f/community-2', [120, 60, 1360, 930])
fig('community-3', 'course', 'f/community-3', [120, 20, 1360, 980])
fig('courses-1', 'course', 'f/courses-1', [30, 0, 1500, 900], 450)
fig('courses-2', 'video', 'f/courses-2', [170, 20, 1260, 860])
fig('courses-3', 'course', 'studio/course-curriculum', [282, 296, 1290, 700], 450)
fig('discount-codes-1', 'coupon', 'f/discount-codes-1', [0, 0, 1600, 1000])
fig('discount-codes-2', 'tests', 'f/discount-codes-2', [0, 0, 1600, 1000])
fig('discount-codes-3', 'coupon', 'studio/discounts-list', [284, 80, 1290, 510], 450)
fig('free-content-1', 'free', 'f/free-content-1', [0, 20, 1600, 640], 450)
fig('free-content-2', 'free', 'f/free-content-2', [330, 20, 950, 960], w=640)
fig('free-content-3', 'pay', 'f/free-content-3', [180, 0, 1240, 1000], **site)
fig('integrations-1', 'link', 'f/integrations-1', [0, 60, 1600, 940])
fig('integrations-2', 'video', 'f/integrations-2', [0, 0, 1600, 1000])
fig('integrations-3', 'coupon', 'f/integrations-3', [0, 0, 1600, 960])
fig('live-classes-1', 'live', 'f/live-classes-1', [0, 0, 1600, 420], 450, y=80)
fig('live-classes-2', 'live', 'f/live-classes-2', [0, 0, 1600, 620], 450, y=50)
fig('live-classes-3', 'video', 'f/live-classes-3', [0, 0, 1600, 620], 450, y=50)
fig('mobile-app-1', 'blue', 'studio/app-build-steps', [428, 90, 700, 560], w=560, extra=[pan('app-build-steps', [1110, 92, 345, 494], 520, 78, 240)])
fig('mobile-app-2', 'free', 'studio/app-build-steps', [376, 372, 724, 440], 450, 640)
F.append(dict(name='mobile-app-3', out='assets/x/g/mobile-app-3', w=800, h=500, hue='course',
              layers=[ph('courses-m', 74, 60, 200), ph('course-buy-m', 300, 36, 200), ph('test-list-m', 526, 60, 200)]))
fig('notes-pdfs-1', 'pdf', 'f/notes-pdfs-1', [0, 0, 1600, 900], 450)
fig('notes-pdfs-2', 'pdf', 'f/notes-pdfs-2', [0, 40, 1600, 960])
fig('notes-pdfs-3', 'free', 'f/notes-pdfs-3', [0, 0, 1560, 1000])
fig('payments-1b', 'pay', 'f/payments-1b', [0, 250, 1600, 480], y=96)
fig('payments-2', 'pay', 'studio/transactions-detail', [290, 66, 830, 524])
fig('payments-3', 'free', 'studio/transactions-list', [282, 62, 1296, 800])
fig('team-1', 'team', 'studio/team-roles', [450, 392, 1036, 398], 450, y=50)
fig('team-2', 'team', 'f/team-2', [345, 0, 910, 1000], w=620)
fig('team-3', 'batch', 'f/team-3', [330, 290, 940, 420], w=640, y=70)
fig('test-series-1', 'tests', 'f/test-series-1', [60, 20, 1480, 980])
fig('test-series-2', 'tests', 'f/test-series-2', [60, 0, 1480, 980])
fig('test-series-3', 'course', 'studio/tests-results-rank', [330, 130, 992, 760])
fig('test-series-4', 'blue', 'site/runner-d', [0, 0, 1600, 1000], w=560, extra=[ph('test-runner-m', 580, 60, 186)], **site)
fig('test-series-5', 'data', 'site/analysis-d', [240, 470, 1120, 530], **site)
# home page, /start and the site-wide header
F.append(dict(name='s-getpaid-2', out='assets/x/s-getpaid-2', w=800, h=450, hue='pay', layers=[dict(type='window', src='studio/razorpay-how-it-works', crop=[0, 0, 960, 470], basis=960, x=40, y=32, w=720, url='studio.allcoaching.in')]))
F.append(dict(name='s-tests', out='assets/x/s-tests', w=800, h=450, hue='tests', layers=[dict(type='window', src='studio/tests-results-rank', crop=[330, 150, 660, 500], basis=1600, x=36, y=34, w=560, url='studio.allcoaching.in'), ph('test-result-m', 584, 62, 180)]))
F.append(dict(name='tour-poster', out='assets/x/tour-poster', w=800, h=450, hue='blue', bg='dark', layers=[
    dict(type='text', html='Your academy, <span class=bl>one click away.</span>', x=48, y=225, size=46, weight=700, lh=1.06, ls='-0.035em', w=300, style='transform:translateY(-50%);'),
    dict(type='window', src='studio/home-cards', crop=[0, 0, 800, 620], basis=1200, x=372, y=54, w=450, url='studio.allcoaching.in'), ph('home-m', 596, 130, 170)]))
json.dump({'slug': '_covers', 'figures': F}, open(os.path.join(HERE, '_site.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(F), 'site images')
