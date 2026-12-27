"""Everything on /features/ beyond the 14 tutorial pages. Source: the educator brochure
(brochure.pdf, v3 Complete edition, 11 Dec 2026): pages 8, 10, 11, 12 and 13.
EVERYTHING = live today: the brochure's list plus what the studio shipped by 23 Dec 2026 (each
item was checked in allcoaching-educator-preact origin/main: Leads page, live chat, reports, posts...). ON_DEMAND = built for one academy on request: never
move an item from ON_DEMAND to EVERYTHING until the studio ships it (CLAUDE.md claims rules)."""
EVERYTHING = [
 ('Website', '/features/academy-website', ['Your own domain, connected free', 'HTTPS switched on for you', 'Themes and a theme editor', 'Drag-and-drop page builder', 'Blog and landing pages', 'Editable titles and descriptions', 'Sitemap, robots.txt, Open Graph', 'Search Console verification', 'Header and footer menu editor', 'Password lock for your website', 'Cookie banner', 'Country catalogue pages']),
 ('App', '/features/mobile-app', ['Your own Android app on every plan', 'Your own iOS app on Growth and Pro, after 30 days', 'Published on your own store accounts', 'Install from a link meanwhile', 'Push notifications', 'Educator App with Go Live', 'In-app UPI payments']),
 ('Teach', '/features/courses', ['Unlimited courses and students', 'Video, PDF, test and live in one course', 'Unlimited YouTube video', 'Live on YouTube Live or Zoom', 'Built-in live classroom hours', 'Live recordings and captions', 'Live chat with pin, mute and slow mode', 'Word, Excel, PowerPoint or photos turned into PDF', 'Free demo lesson without login', 'Course completion certificates']),
 ('Tests', '/features/test-series', ['Upload your paper in Word or CSV', 'Rank, percentile and leaderboard', 'Negative marking', 'Timer with auto-submit', 'Attempt limits: 1, 3 or unlimited', 'Random question order', 'Solutions after the test', 'Section and topic analysis', 'Anti-cheat screen lock in the app']),
 ('Protect', '#protect', ['Encrypted streaming with DRM', 'Signed links that expire', 'Moving watermark with student ID', 'Screen capture blocked in the Android app', 'One device at a time', 'OTP sign-in', 'PDF watermark and download control', 'Access periods and expiry']),
 ('Sell', '/features/payments', ['Course pages built for you', 'SEO and schema on course pages', 'UPI, cards and netbanking', 'Payments straight into your own Razorpay', 'Instant settlement available', 'Enrolment on payment, instantly', 'Receipt email with PDF', 'Coupons and discount codes', 'No sales limit, no setup fee', 'A share link for every course']),
 ('Leads', '#leads', ['Website, landing page and app leads in one list', 'Call or WhatsApp in one tap', 'Call results and notes', 'Next-call dates, with due and overdue', 'Hot, warm and cold leads', 'Assign a lead to a teammate', 'Full history of every lead', 'Marked Joined when they buy', 'Add a lead by hand', 'Download leads as CSV']),
 ('Grow', '/features/integrations', ['Google Tag Manager', 'Meta Pixel and Conversions API', 'Google Analytics 4', 'WhatsApp chat button', 'Community posts, shorts, polls and quizzes', 'Notifications to the students you choose', 'Free content to build trust', 'Scheduled content and notes']),
 ('Run', '/features/batches', ['Batches with timetables', 'Attendance per class', 'Batch reports and notices', 'Block, unblock or remove a student', '29 ready reports on sales, students and learning', 'Live view of who is learning now', 'Course reviews in one place', 'Bulk import or add by hand', 'One file in many courses', 'Owner, Editor and Analyst roles', 'CSV: sales, ranks, attendance', 'Storage extendable on any plan', '30 days to export if you stop']),
]
LEADS = [
 ('Every enquiry in one list', 'People who fill a form on your website or landing page, or sign in to your app without buying, all land here.'),
 ('Call or WhatsApp in one tap', 'Open a lead, call or message, and save how it went: interested, call later, coming for a demo.'),
 ('Never miss a follow-up', 'Set the next call. Due and overdue calls are in one view.'),
 ('Know whom to call first', 'Hot, warm and cold, by when they last used your app or website or filled a form.'),
 ('Your team works together', 'Assign each lead to a teammate. Everyone sees the same notes and history.'),
 ('Joined on its own', 'When a lead buys a course, it is marked Joined for you. Download the list as CSV any time.'),
]
PROTECT = [
 ('Encrypted video, DRM on every plan', 'Videos stream as encrypted chunks, so no single file ever sits on the student’s device.'),
 ('Links that expire', 'Every video and PDF link is signed, and opens only for signed-in students of that course.'),
 ('A watermark that moves', 'The student’s own mobile number or name moves around the video, and is stamped on PDFs.'),
 ('Screen capture blocked in the app', 'Screenshots and recording are blocked in the Android app. On iPhone the lesson is covered while the screen is recorded.'),
 ('One device at a time', 'A new sign-in ends the previous session at once, so a shared login stops working.'),
 ('Access that ends on time', 'Students open only what they bought. Access expires on its own, with fee reminders first.'),
]
INSTITUTE = [
 ('Teams and seats', 'Owner, Editor and Analyst roles, each with their own login. 3, 5 or 7 seats on Starter, Growth or Pro.'),
 ('Batches and attendance', 'Morning, evening and weekend batches, each with its own timetable, live classes and attendance.'),
 ('Bring your students', 'Bulk-import from Excel or Google Sheet, or add a student by hand.'),
 ('Reminders that run themselves', 'Fee reminders, access expiry and push notifications to the app.'),
 ('Reports for every decision', '29 ready reports on sales, students, learning and accounts, and CSV exports.'),
 ('Live at scale', 'YouTube Live or Zoom for any size of class, or go live from your phone with the Educator App.'),
]
WORLD = [
 ('Opens anywhere', 'Your website on your own domain, delivered through a content delivery network.'),
 ('Any language', 'Teach in Hindi, English or your own language. Live captions in Hindi, Punjabi and English.'),
 ('Any device', 'Students learn on your website in any browser, or in your own app.'),
]
ON_DEMAND = [
 ('StillWatch', 'Every 2 or 5 minutes the player asks the student to confirm they are watching. Only active minutes count.'),
 ('Watch-time limits', 'Cap how long, or how many times, a student can watch a lesson.'),
 ('Hardware-level DRM', 'For content owners who need it, on top of the encrypted streaming every plan has.'),
 ('SCORM 1.2 and 2004', 'Upload SCORM packages, with launch, completion and score reporting in your academy.'),
 ('HTML simulators', 'Interactive simulators served only to signed-in, enrolled students.'),
 ('WhatsApp automation', 'Payment confirmations, reminders and course messages through your own WhatsApp Business provider.'),
 ('Lead forms with brochure', 'Email and WhatsApp number both required, and your brochure delivered at once.'),
 ('Institutional and B2B sales', 'Multi-seat purchase, bulk enrolment, GST invoices for institutions and sub-organisations.'),
]
TOTAL = sum(len(i) for _, _, i in EVERYTHING)
