"""Shared premium figures from real studio and student screens (owner, 2026-12-04).
Used by assign_library_figures.py for posts that have no figure set of their own.
Run: python3 _library_build.py && python3 ../scripts/premium_figures.py _library.json"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
W = lambda src, crop, x=24, y=26, w=562, **k: dict(type='window', src='studio/' + src, crop=crop, x=x, y=y, w=w, **k)
P = lambda src, crop, x, y, w=170, **k: dict(type='phone', src='student/' + src, crop=crop, x=x, y=y, w=w, **k)
pill = lambda t, x, y, tone='white', icon='check', **k: dict(type='pill', text=t, x=x, y=y, tone=tone, icon=icon, z=4, **k)
F = []


def win(H, src, x0, y0, cw, w=562, x=None, y=22, pillrow=True, **k):
    """Window whose crop height fills the canvas above the pill row, so a pill never covers the screen."""
    ch = (H - y - 26 - (62 if pillrow else 24)) * cw / w
    return W(src, [x0, y0, cw, round(ch)], x=(610 - w) // 2 if x is None else x, y=y, w=w, **k)


def pan(src, crop, x, y, w, **k):
    return dict(type='panel', src='studio/' + src, crop=crop, x=x, y=y, w=w, z=3, **k)


def fig(name, h, layers, alt, caption, tags, glow=(60, 45, 0.18, 480)):
    F.append(dict(name=name, h=h, glows=[list(glow)], layers=layers, alt=alt, caption=caption, tags=tags))

fig('dashboard', 380, [win(380, 'dashboard-home', 530, 104, 775, w=500, x=34), pan('analytics-overview', [601, 350, 306, 118], 392, 226, 184), pill('What students paid, day by day', 187, 333, 'blue')],
    'AllCoaching studio home with the revenue-over-time chart open: what students paid each day, before AllCoaching\'s fee, GST and gateway charges',
    'Revenue over time in the studio: what students paid each day, before fees, GST and gateway charges. Sample data.', 'dashboard analytics revenue growth business income earn metrics')
fig('courses', 360, [win(360, 'courses-list', 292, 256, 946), pill('Every course with its students and revenue', 149, 313, 'blue')],
    'AllCoaching studio courses page: course cards with status, students, revenue and price, and a New course button',
    'Courses in the studio: each card shows its status, students, revenue and price. Sample data.', 'course courses sell catalogue create launch product')
fig('new-course', 420, [win(420, 'courses-new-course', 318, 160, 964), pill('Course page and checkout made for you', 165, 373, 'blue')],
    'AllCoaching studio New course form with title, description, banner, category, language, access period and price',
    'Creating a course: title, description, banner, language, access period and price. The course page, web address and checkout are made automatically.', 'create course first course pricing price launch landing page description sell')
fig('curriculum', 420, [win(420, 'course-curriculum', 284, 304, 800), pill('Videos, PDFs, tests and live classes in one course', 123, 373, 'blue')],
    'AllCoaching studio course content tab: modules holding video, PDF, test and live-class lessons, with drag to reorder',
    'Course content: modules hold videos, PDFs, tests and live classes, in the order you drag them.', 'curriculum modules recorded lectures content structure syllabus course design chapters')
fig('course-insights', 380, [win(380, 'course-overview-insights', 288, 385, 830, w=520, x=24), pan('course-overview-insights', [290, 748, 412, 248], 366, 196, 214), pill('Sales, enrolments and refunds per course', 155, 333, 'blue')],
    'AllCoaching studio course overview: price, lessons, content, students, revenue and completion, with a sales chart of revenue, enrolments, average per paying student and refunds',
    'One course at a glance: price, students, revenue and completion, with sales by week. Sample data.', 'analytics completion dropout retention funnel progress insights data predictive results')
fig('students', 380, [win(380, 'course-students-list', 284, 414, 840), pill('Progress, live attendance and last active', 152, 333, 'blue')],
    'AllCoaching studio course students tab: each student with progress, live classes attended, last active, amount paid and status',
    'Students on a course: progress, live classes attended, last active and amount paid for each one. Sample data.', 'students student management tracking progress retention dropout onboarding tuition home tutor')
fig('doubts', 380, [win(380, 'course-doubts', 280, 408, 800), pill('Each doubt tied to the lesson and minute', 155, 333, 'blue')],
    'AllCoaching studio doubts tab: student questions tagged to a lesson and video timestamp, each with an Answer button',
    'Doubts: every student question is tied to the lesson and the minute in the video, with an Answer button.', 'doubts engagement support retention community questions')
fig('reviews', 380, [win(380, 'course-reviews', 280, 305, 800), pill('Verified-student reviews you can reply to', 152, 333, 'blue')],
    'AllCoaching studio course reviews: average rating, star distribution and verified-student reviews with the educator reply',
    'Reviews come from verified students, and you can reply to each one. Sample data.', 'reviews trust brand marketing social proof personal brand testimonials')
fig('attendance', 390, [win(390, 'batches-attendance', 508, 305, 1040), pill('Marked from time in the live class', 174, 343, 'blue')],
    'AllCoaching studio batch attendance: classes by date and students marked present, late or absent',
    'Batches with attendance: present, late or absent, marked from time in the built-in live room, or by hand.', 'batches attendance offline hybrid centre institute schedule timetable classroom')
fig('timetable', 340, [win(340, 'batches-create-timetable', 282, 142, 960), pill('A fixed timetable for every batch', 177, 293, 'blue')],
    'AllCoaching studio create batch timetable: subject, days, time, length and teacher, with live classes on the batch',
    'A batch timetable: subject, days, time and teacher, with its live classes.', 'timetable schedule batches routine planning institute')
fig('live', 400, [win(400, 'live-classes', 290, 200, 940), pill('Built-in classroom, YouTube Live or Zoom', 155, 353, 'blue')],
    'AllCoaching studio live classes: upcoming and past classes with their course and how students joined',
    'Live classes in the studio: the built-in classroom, YouTube Live or Zoom, each tied to a course.', 'live class classes zoom youtube live webinar digital board mobile teaching stream')
fig('new-live', 430, [win(430, 'live-new-class', 432, 350, 655), pill('Pick where it streams', 215, 383, 'blue')],
    'AllCoaching studio new live class form: title, when it streams, and the choice of YouTube, the AllCoaching classroom or Zoom',
    'Scheduling a live class: choose YouTube, the built-in classroom or Zoom, and who can watch.', 'live class zoom youtube schedule stream digital board studio setup record')
fig('test-rules', 420, [win(420, 'tests-editor-rules', 324, 100, 640, w=420, x=24), pan('tests-editor-rules', [975, 104, 302, 272], 362, 60, 214), pan('tests-editor-rules', [975, 388, 302, 172], 362, 270, 214), pill('Timer, minus marks and attempt limits', 165, 373, 'blue')],
    'AllCoaching studio test editor rules: time limit, marks per question, negative marking, attempts, explanations and public leaderboard',
    'Test rules: time limit, marks, negative marking, attempts, explanations and a public leaderboard.', 'test tests mock test series exam negative marking cbt quiz practice')
fig('test-preview', 370, [win(370, 'tests-preview', 495, 118, 860, w=440, x=24), pan('tests-preview', [1206, 52, 150, 36], 400, 52, 184), pan('tests-preview', [216, 118, 240, 170], 400, 124, 184), pill('What the student sees: timer and question palette', 126, 323, 'blue')],
    'AllCoaching test preview: countdown timer, question palette, a question with four options and marks chips',
    'The test as a student sees it: countdown timer, question palette and marks for each question.', 'test mock exam interactive quiz cbt practice ssc bank upsc neet jee')
fig('student-tests', 470, [P('test-runner-m', [0, 760], 40, 30), P('test-result-m', [0, 760], 220, 50), P('test-leaderboard-m', [0, 760], 400, 30), pill('Rank and percentile after every test', 168, 423, 'blue')],
    'Student app screens of a test: the test runner with timer, the result with rank and percentile, and the leaderboard',
    'In the student app: the timed test, the result with rank and percentile, and the leaderboard.', 'test mock exam rank percentile leaderboard students app neet jee ssc bank upsc cat clat gate')
fig('transactions', 400, [win(400, 'transactions-list', 600, 64, 970), pill('Every payment, with the fee and net to you', 149, 353, 'blue')],
    'AllCoaching studio transactions: orders with student, course, method, status, amount and net to the educator',
    'Transactions: every order with its payment method, status and what reaches you. Sample data.', 'payments fees fee management transactions upi gateway money accounts income')
fig('order', 430, [win(430, 'transactions-detail', 400, 145, 712, w=474), pill('Platform fee, GST and gateway charge, line by line', 123, 383, 'blue')],
    'AllCoaching studio order detail: subtotal, platform fee, GST on the fee, gateway charge, net to the educator and the timeline',
    'One order, line by line: what the student paid, each deduction and what is left for you. Sample data.', 'gst tax invoice fee commission upi gateway accounts income tax legal')
fig('payouts', 385, [win(385, 'razorpay-how-it-works', 0, 0, 960, basis=960), pill('Straight into your own Razorpay', 184, 338, 'blue')],
    'AllCoaching studio Razorpay page: connect your account, check it is activated, turn on course payments and get paid by Razorpay',
    'Getting paid: connect your own Razorpay once and course payments go straight into it. Instant settlement is available in Razorpay.', 'payouts settlement bank money earn income upi gateway')
fig('discount', 420, [win(420, 'discounts-create', 318, 165, 630, w=430, x=24), pan('discounts-create', [955, 166, 322, 128], 336, 78, 246), pan('discounts-create', [955, 316, 322, 172], 336, 206, 246), pill('Coupons for a course, a batch or everything', 145, 373, 'blue')],
    'AllCoaching studio new discount code form: code, discount, who it applies to, uses per student and dates',
    'Discount codes: a percentage or amount, which courses it applies to, and how often it can be used.', 'discount coupon offer pricing price launch marketing sale referral')
fig('domain', 430, [win(430, 'domain-dns-records', 424, 78, 988), pill('Your own domain, connected in the studio', 155, 383, 'blue')],
    'AllCoaching studio domain page: www.demoacademy.example with the DNS records to add at the registrar',
    'Your own domain: add the DNS records shown at your registrar and the academy goes live on it.', 'domain website custom domain seo brand wordpress landing page')
fig('integrations', 400, [win(400, 'integrations', 370, 78, 1092), pill('YouTube, Zoom, WhatsApp, Analytics, Meta Pixel', 136, 353, 'blue')],
    'AllCoaching studio integrations page: connected tools such as YouTube, Zoom and a custom domain, and others to connect',
    'Integrations: YouTube, Zoom, WhatsApp, Google Analytics, Meta Pixel, Tag Manager and more.', 'integrations zoom youtube whatsapp analytics pixel marketing ads seo tools ai instagram telegram')
fig('pdf-watermark', 430, [win(430, 'pdfs-upload-watermark', 324, 262, 640, w=420, x=24), pan('pdfs-upload-watermark', [975, 498, 302, 378], 370, 62, 214), pill('Name watermark and download control', 171, 383, 'blue')],
    'AllCoaching studio PDF upload: preview of a notes sheet with protection switches for logo, name watermark and download',
    'PDF notes: add your logo and each student\'s name as a watermark, and choose whether it can be downloaded.', 'pdf notes piracy watermark protect security sell notes study material')
fig('videos', 380, [win(380, 'videos-library', 282, 204, 900), pill('Every lecture, with views and course', 168, 333, 'blue')],
    'AllCoaching studio videos library: lectures with status, course, length, views and comments, and Upload video',
    'The video library: every lecture with its course, length and views. Sample data.', 'video videos recorded lectures hosting upload record secure drm piracy')
fig('app-build', 430, [win(430, 'app-build-steps', 428, 92, 668, w=420, x=24), pan('app-build-steps', [1110, 92, 345, 494], 388, 54, 196), pill('Built for you; published on your own Play Console', 126, 383, 'blue')],
    'AllCoaching studio app page: your app in four steps, the app build ready to download and the Google Play account step',
    'Your own Android app: the studio builds it, and you publish it on your own Google Play Console account.', 'android play console playstore apk white label branded app build publish')
fig('pricing', 400, [W('course-settings-pricing', [278, 46, 940, 300], x=45, y=22, w=520), pan('course-settings-pricing', [282, 800, 930, 186], 24, 222, 556), pill('Your price, MRP and GST in one place', 168, 353, 'blue')],
    'AllCoaching studio course settings: title, description, price with MRP and an Add GST 18% switch, status and banner',
    'Course settings: price, MRP and GST, status and banner for one course.', 'price pricing course price fees mrp gst settings')
fig('export', 400, [win(400, 'analytics-sales-register-export', 280, 186, 960), pill('Export for your CA', 225, 353, 'blue')],
    'AllCoaching studio sales register: orders with invoice, student, course and amount, with an export button',
    'The sales register: every order with invoice number and amount, ready to export for your accountant. Sample data.', 'gst tax accounts export ca income tax legal compliance records data')
fig('student-learn', 470, [P('home-m', [0, 760], 40, 30), P('video-player-m', [0, 760], 220, 50), P('my-library-m', [0, 760], 400, 30), pill('Your academy\'s name on every screen', 168, 423, 'blue')],
    'Student app screens of an academy on AllCoaching: the academy home, a lesson playing and the student library',
    'What students see in your app: your academy home, the lesson player and their library. Shown with a demo academy.', 'student experience learner lesson watch library home screen')
fig('student-buy', 470, [P('course-buy-m', [0, 760], 40, 30), P('live-class-m', [0, 760], 220, 50), P('pdf-viewer-m', [0, 760], 400, 30, sb='#141414'), pill('Buy, join live and read notes in one app', 155, 423, 'blue')],
    'Student app screens: a course page with the buy button, a live class and a PDF in the viewer',
    'One app for the student: buy the course, join the live class and read the notes. Shown with a demo academy.', 'buy checkout purchase enrol enroll conversion upi')

spec = {'slug': '_library', 'figures': [{k: v for k, v in f.items() if k not in ('alt', 'caption', 'tags')} for f in F]}
json.dump(spec, open(os.path.join(D, '_library.json'), 'w', encoding='utf-8'), indent=1)
json.dump([{k: f[k] for k in ('name', 'alt', 'caption', 'tags')} for f in F], open(os.path.join(D, '_library_meta.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(F), 'library figures')
