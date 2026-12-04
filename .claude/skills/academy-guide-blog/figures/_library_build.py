"""Shared premium figures from real studio and student screens (owner, 2026-12-04).
Used by assign_library_figures.py for posts that have no figure set of their own.
Run: python3 _library_build.py && python3 ../scripts/premium_figures.py _library.json"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
W = lambda src, crop, x=24, y=26, w=562, **k: dict(type='window', src='studio/' + src, crop=crop, x=x, y=y, w=w, **k)
P = lambda src, crop, x, y, w=170, **k: dict(type='phone', src='student/' + src, crop=crop, x=x, y=y, w=w, **k)
pill = lambda t, x, y, tone='white', icon='check', **k: dict(type='pill', text=t, x=x, y=y, tone=tone, icon=icon, z=4, **k)
F = []
def fig(name, h, layers, alt, caption, tags, glow=(60, 45, 0.18, 480)):
    F.append(dict(name=name, h=h, glows=[list(glow)], layers=layers, alt=alt, caption=caption, tags=tags))

fig('dashboard', 380, [W('dashboard-home', [470, 70, 860, 520]), pill('What students paid, day by day', 40, 330, 'blue')],
    'AllCoaching studio home with the revenue-over-time chart open: what students paid each day, before AllCoaching\'s fee, GST and gateway charges',
    'Revenue over time in the studio: what students paid each day, before fees, GST and gateway charges. Sample data.', 'dashboard analytics revenue growth business income earn metrics')
fig('courses', 360, [W('courses-list', [250, 40, 1330, 560]), pill('Every course with its students and revenue', 40, 312, 'blue')],
    'AllCoaching studio courses page: course cards with status, students, revenue and price, and a New course button',
    'Courses in the studio: each card shows its status, students, revenue and price. Sample data.', 'course courses sell catalogue create launch product')
fig('new-course', 420, [W('courses-new-course', [250, 40, 1100, 700]), pill('Course page and checkout made for you', 300, 372, 'blue')],
    'AllCoaching studio New course form with title, description, banner, category, language, access period and price',
    'Creating a course: title, description, banner, language, access period and price. The course page, web address and checkout are made automatically.', 'create course first course pricing price launch landing page description sell')
fig('curriculum', 420, [W('course-curriculum', [250, 30, 1100, 760]), pill('Videos, PDFs, tests and live classes in one course', 40, 372, 'blue')],
    'AllCoaching studio course content tab: modules holding video, PDF, test and live-class lessons, with drag to reorder',
    'Course content: modules hold videos, PDFs, tests and live classes, in the order you drag them.', 'curriculum modules recorded lectures content structure syllabus course design chapters')
fig('course-insights', 380, [W('course-overview-insights', [250, 30, 1330, 700]), pill('Sales, enrolments and refunds per course', 40, 330, 'blue')],
    'AllCoaching studio course overview: price, lessons, content, students, revenue and completion, with a sales chart of revenue, enrolments, average per paying student and refunds',
    'One course at a glance: price, students, revenue and completion, with sales by week. Sample data.', 'analytics completion dropout retention funnel progress insights data predictive results')
fig('students', 380, [W('course-students-list', [250, 30, 1330, 620]), pill('Progress, live attendance and last active', 40, 330, 'blue')],
    'AllCoaching studio course students tab: each student with progress, live classes attended, last active, amount paid and status',
    'Students on a course: progress, live classes attended, last active and amount paid for each one. Sample data.', 'students student management tracking progress retention dropout onboarding tuition home tutor')
fig('doubts', 380, [W('course-doubts', [250, 30, 1100, 620]), pill('Each doubt tied to the lesson and minute', 40, 330, 'blue')],
    'AllCoaching studio doubts tab: student questions tagged to a lesson and video timestamp, each with an Answer button',
    'Doubts: every student question is tied to the lesson and the minute in the video, with an Answer button.', 'doubts engagement support retention community questions')
fig('reviews', 380, [W('course-reviews', [250, 30, 1100, 700]), pill('Verified-student reviews you can reply to', 40, 330, 'blue')],
    'AllCoaching studio course reviews: average rating, star distribution and verified-student reviews with the educator reply',
    'Reviews come from verified students, and you can reply to each one. Sample data.', 'reviews trust brand marketing social proof personal brand testimonials')
fig('attendance', 390, [W('batches-attendance', [250, 40, 1330, 700]), pill('Marked from time in the live class', 40, 340, 'blue')],
    'AllCoaching studio batch attendance: classes by date and students marked present, late or absent',
    'Batches with attendance: present, late or absent, marked from time in the live class or by hand.', 'batches attendance offline hybrid centre institute schedule timetable classroom')
fig('timetable', 340, [W('batches-create-timetable', [250, 40, 1340, 500]), pill('A fixed timetable for every batch', 40, 290, 'blue')],
    'AllCoaching studio create batch timetable: subject, days, time, length and teacher, with live classes on the batch',
    'A batch timetable: subject, days, time and teacher, with its live classes.', 'timetable schedule batches routine planning institute')
fig('live', 400, [W('live-classes', [250, 30, 1100, 700]), pill('Built-in classroom, YouTube Live or Zoom', 40, 352, 'blue')],
    'AllCoaching studio live classes: upcoming and past classes with their course and how students joined',
    'Live classes in the studio: the built-in classroom, YouTube Live or Zoom, each tied to a course.', 'live class classes zoom youtube live webinar digital board mobile teaching stream')
fig('new-live', 430, [W('live-new-class', [280, 40, 1300, 780]), pill('Pick where it streams', 330, 382, 'blue')],
    'AllCoaching studio new live class form: title, when it streams, and the choice of YouTube, the AllCoaching classroom or Zoom',
    'Scheduling a live class: choose YouTube, the built-in classroom or Zoom, and who can watch.', 'live class zoom youtube schedule stream digital board studio setup record')
fig('test-rules', 420, [W('tests-editor-rules', [240, 40, 1200, 720]), pill('Timer, minus marks and attempt limits', 330, 372, 'blue')],
    'AllCoaching studio test editor rules: time limit, marks per question, negative marking, attempts, explanations and public leaderboard',
    'Test rules: time limit, marks, negative marking, attempts, explanations and a public leaderboard.', 'test tests mock test series exam negative marking cbt quiz practice')
fig('test-preview', 360, [W('tests-preview', [240, 30, 1360, 600]), pill('What the student sees: timer and question palette', 40, 312, 'blue')],
    'AllCoaching test preview: countdown timer, question palette, a question with four options and marks chips',
    'The test as a student sees it: countdown timer, question palette and marks for each question.', 'test mock exam interactive quiz cbt practice ssc bank upsc neet jee')
fig('student-tests', 470, [P('test-runner-m', [0, 760], 40, 30), P('test-result-m', [0, 760], 220, 50), P('test-leaderboard-m', [0, 760], 400, 30),
                          pill('Rank and percentile after every test', 150, 420, 'blue')],
    'Student app screens of a test: the test runner with timer, the result with rank and percentile, and the leaderboard',
    'In the student app: the timed test, the result with rank and percentile, and the leaderboard.', 'test mock exam rank percentile leaderboard students app neet jee ssc bank upsc cat clat gate')
fig('transactions', 380, [W('transactions-list', [250, 40, 1340, 640]), pill('Every payment, with the fee and net to you', 40, 330, 'blue')],
    'AllCoaching studio transactions: orders with student, course, method, status, amount and net to the educator',
    'Transactions: every order with its payment method, status and what reaches you. Sample data.', 'payments fees fee management transactions upi gateway money accounts income')
fig('order', 430, [W('transactions-detail', [250, 40, 1100, 780]), pill('Platform fee, GST and gateway charge, line by line', 40, 382, 'blue')],
    'AllCoaching studio order detail: subtotal, platform fee, GST on the fee, gateway charge, net to the educator and the timeline',
    'One order, line by line: what the student paid, each deduction and what reaches your bank. Sample data.', 'gst tax invoice fee commission upi gateway accounts income tax legal')
fig('payouts', 420, [W('payouts', [380, 40, 1000, 760], x=60, w=490), pill('Payouts go to your bank automatically', 300, 372, 'blue')],
    'AllCoaching studio payouts: balance, amount on the way to the bank and where the money went',
    'Payouts: what is on the way to your bank and where every rupee went. Razorpay settlement, usually T+2 days. Sample data.', 'payouts settlement bank money earn income upi gateway')
fig('discount', 420, [W('discounts-create', [240, 40, 1360, 860]), pill('Coupons for a course, a batch or everything', 40, 372, 'blue')],
    'AllCoaching studio new discount code form: code, discount, who it applies to, uses per student and dates',
    'Discount codes: a percentage or amount, which courses it applies to, and how often it can be used.', 'discount coupon offer pricing price launch marketing sale referral')
fig('domain', 430, [W('domain-dns-records', [240, 40, 1360, 900]), pill('Your own domain, connected in the studio', 40, 382, 'blue')],
    'AllCoaching studio domain page: www.demoacademy.example with the DNS records to add at the registrar',
    'Your own domain: add the DNS records shown at your registrar and the academy goes live on it.', 'domain website custom domain seo brand wordpress landing page')
fig('integrations', 400, [W('integrations', [240, 20, 1360, 760]), pill('YouTube, Zoom, WhatsApp, Analytics, Meta Pixel', 40, 352, 'blue')],
    'AllCoaching studio integrations page: connected tools such as YouTube, Zoom and a custom domain, and others to connect',
    'Integrations: YouTube, Zoom, WhatsApp, Google Analytics, Meta Pixel, Tag Manager and more.', 'integrations zoom youtube whatsapp analytics pixel marketing ads seo tools ai instagram telegram')
fig('pdf-watermark', 430, [W('pdfs-upload-watermark', [240, 40, 1360, 940]), pill('Name watermark and download control', 40, 382, 'blue')],
    'AllCoaching studio PDF upload: preview of a notes sheet with protection switches for logo, name watermark and download',
    'PDF notes: add your logo and each student\'s name as a watermark, and choose whether it can be downloaded.', 'pdf notes piracy watermark protect security sell notes study material')
fig('videos', 380, [W('videos-library', [240, 30, 1360, 660]), pill('Every lecture, with views and course', 40, 330, 'blue')],
    'AllCoaching studio videos library: lectures with status, course, length, views and comments, and Upload video',
    'The video library: every lecture with its course, length and views. Sample data.', 'video videos recorded lectures hosting upload record secure drm piracy')
fig('app-build', 430, [W('app-build-steps', [240, 30, 1360, 900]), pill('Built for you; published on your own Play Console', 40, 382, 'blue')],
    'AllCoaching studio app page: your app in four steps, the app build ready to download and the Google Play account step',
    'Your own Android app: the studio builds it, and you publish it on your own Google Play Console account.', 'android play console playstore apk white label branded app build publish')
fig('pricing', 430, [W('course-settings-pricing', [250, 30, 1340, 980]), pill('Your price, MRP and GST in one place', 40, 382, 'blue')],
    'AllCoaching studio course settings: title, description, price with MRP and an Add GST 18% switch, status and banner',
    'Course settings: price, MRP and GST, status and banner for one course.', 'price pricing course price fees mrp gst settings')
fig('export', 400, [W('analytics-sales-register-export', [250, 30, 1340, 700]), pill('Export for your CA', 40, 352, 'blue')],
    'AllCoaching studio sales register: orders with invoice, student, course and amount, with an export button',
    'The sales register: every order with invoice number and amount, ready to export for your accountant. Sample data.', 'gst tax accounts export ca income tax legal compliance records data')
fig('student-learn', 470, [P('home-m', [0, 760], 40, 30), P('video-player-m', [0, 760], 220, 50), P('my-library-m', [0, 760], 400, 30),
                          pill('Your academy\'s name on every screen', 150, 420, 'blue')],
    'Student app screens of an academy on AllCoaching: the academy home, a lesson playing and the student library',
    'What students see in your app: your academy home, the lesson player and their library. Shown with a demo academy.', 'student experience learner lesson watch library home screen')
fig('student-buy', 470, [P('course-buy-m', [0, 760], 40, 30), P('live-class-m', [0, 760], 220, 50), P('pdf-viewer-m', [0, 760], 400, 30),
                        pill('Buy, join live and read notes in one app', 140, 420, 'blue')],
    'Student app screens: a course page with the buy button, a live class and a PDF in the viewer',
    'One app for the student: buy the course, join the live class and read the notes. Shown with a demo academy.', 'buy checkout purchase enrol enroll conversion upi')

spec = {'slug': '_library', 'figures': [{k: v for k, v in f.items() if k not in ('alt', 'caption', 'tags')} for f in F]}
json.dump(spec, open(os.path.join(D, '_library.json'), 'w'), indent=1)
json.dump([{k: f[k] for k in ('name', 'alt', 'caption', 'tags')} for f in F], open(os.path.join(D, '_library_meta.json'), 'w'), indent=1, ensure_ascii=False)
print(len(F), 'library figures')
