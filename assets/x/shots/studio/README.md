# Studio screenshots (real app, sample data)

Captured 2026-12-01 from the studio's own code (`allcoaching-educator-preact`, Vite dev build) rendered in headless Chromium by Playwright. Nothing is redrawn. The backend was replaced by a local mock API on `127.0.0.1`, login was a fake local session, and every request to a non-local host (production API, CDN, Google, Meta, Clarity, `ac-tracking.js`) was stripped or blocked, so no production data was read and no analytics event was sent.

- Every file is **3200 × 2000 px** (1600 × 1000 viewport at deviceScaleFactor 2), WebP quality 88, light mode.
- All data is sample data: academy "Demo Academy", owner "Demo Educator", students "Student A…X", `student.x@example.com`, phones `98xxxxxxNN`, domain `www.demoacademy.example`. Thumbnails are local placeholders. Numbers are deliberately modest; never caption them as a real academy's results.
- "Today" in the app was frozen at 1 Dec 2026.
- Layout, labels, buttons and copy are the real UI. Values inside tables, cards and charts come from the mock, so caption the **feature**, not the figure.

## Files

### Dashboard
| File | What it shows |
|---|---|
| `dashboard-home.webp` | Home with the period set to "Last 30 days": KPI strip (Revenue, Enrollments, Courses, Avg rating, Live visitors), the opened "Revenue over time" line chart, greeting with quick actions (Add a course, Upload a video, Go live, View my site) and the "Set up and grow your academy" guide cards. |

### Test series
| File | What it shows |
|---|---|
| `tests-list.webp` | Test series list: KPI strip (Tests, Questions, Attempts, Average score), All/Published/Draft tabs, level filter (Easy/Medium/Hard), table with Status, Level, Courses, Attempts, Average score, Top score, plus "Sample file" and "Build test" buttons. |
| `tests-new-test.webp` | "New test" modal: Title, Description, question-paper drop zone (Word .docx or CSV, "Sample file", "Choose a file"), "Add question", and the right column with Status (Published/Draft), Type, Level, Language and Tags. |
| `tests-editor-questions.webp` | Test editor for a published 12-question chapter test: Questions and Results tabs, "Sample file", "Import Word / CSV", "Add question", question rows with marks, negative marks, option count and correct answer, and Status, "In courses", Type, Level, Tags on the right. |
| `tests-editor-rules.webp` | Same editor scrolled to **Rules**: Time (min), Marks each, Wrong answer (negative marking presets), Attempts, and the switches "Show explanations" and "Public leaderboard". |
| `tests-preview.webp` | Student-style preview of a test: countdown timer, question palette (1–12), a question with four options, +marks/−marks chips, Previous / Skip / Save and next / Submit test. |
| `tests-results-summary.webp` | Results tab top: attempts, top score, average score and average time tiles, 24h / 7d / all-time range, search and the **Export ranks** button. |
| `tests-results-rank.webp` | Results tab ranked table: rank (#1…), student, city, score out of total, accuracy, time taken, percentile (%ile) and attempt date. |

### Courses and students
| File | What it shows |
|---|---|
| `courses-list.webp` | Courses grid: KPI strip (Published courses, Course revenue, Students enrolled, Average rating), All/Published/Draft tabs, five course cards with status, discount badge, duration, students, revenue and price, and "New course". |
| `courses-new-course.webp` | "New course" form: Title, Short description, rich-text Description, Banner (upload or pick a colour), Category, Teaching language, Access period, Price (Paid/Free, Your price, MRP, "Add GST 18%"), and the note that the course page, web address and checkout are made automatically. |
| `course-overview-insights.webp` | Course Overview tab: header stats (Price, Lessons, Content, Students, Revenue, Completion, Rating), Sales panel with 30 days / 90 days / 12 months / All time and a weekly bar chart, Engagement ring, Learning funnel (Enrolled, Started, Halfway, Completed) and Ratings breakdown. |
| `course-curriculum.webp` | Course Content tab: "Course content · 4 modules · drag to reorder", filter chips (All, Videos, Documents, Tests), modules holding video, PDF document, test and live-class lessons, "Add to this module" (Video, Document, Test, Live class), "Upload video" and "Add module". |
| `course-settings-pricing.webp` | Course Settings tab: Title, Short description, rich-text Description, Price (Paid/Free, Your price, MRP, "Add GST 18%"), Status with Unpublish, Banner, Category and Tags. |
| `course-students-list.webp` | Course Students tab: tiles (Enrolled, Active this week, Average progress, Finished, Live attendance), Active/All/Refunded/Left tabs, search, sort menu, table with Progress, Live classes attended, Last active, Paid and Status. |
| `course-student-detail.webp` | Same tab with one student row expanded: per-student progress, lessons done, live classes attended, amount paid and the "payments" shortcut. |
| `course-reviews.webp` | Course Reviews tab: average rating with star distribution, "Replied to" share, All / Needs a reply / Replied tabs, verified-student reviews with Reply and the educator's reply. |
| `course-doubts.webp` | Course Doubts tab: Waiting for you / Answered / Answer rate / All doubts tiles and student questions tagged to a lesson and video timestamp, each with an Answer button. |

### Videos and documents
| File | What it shows |
|---|---|
| `videos-library.webp` | Videos library: KPI strip (Videos, Ready to watch, Processing, Total views, **Storage used**), All/Ready/Processing/Not ready tabs, table with thumbnail, "Protected upload", Status, Courses, Length, Views, Likes, Comments. |
| `videos-upload.webp` | "Upload video" modal as it opens from the Videos page (source choice and drop zone). |
| `settings-video-watermark.webp` | Settings ▸ Educator Profile ▸ **Video watermark**: "Put your logo on every video" switch, drag-to-position preview frame, Size (Small/Medium/Large), and the notes that it applies to new uploads and cannot be removed later. |
| `pdfs-library.webp` | Documents library: KPI strip (Documents, Downloads · 30 days, Average pages), status tabs, category filter, file-type chips (PDF, Word, Excel, PowerPoint, Photos), table with Category, Courses, Pages, Size, Downloads. |
| `pdfs-upload.webp` | "Upload a document" drop zone: PDF, Word, Excel, PowerPoint or photos up to 100 MB, "Students get it as a PDF". |
| `pdfs-upload-watermark.webp` | Add-document form with a sample PDF loaded: live preview with the **name watermark** tiled across the page ("Sample Buyer" is the app's own placeholder), Protection switches (Logo on every page, **Name watermark**, **Block copy and print**), and "Students can" (Download again, Get it by email). |
| `storage-extend.webp` | Settings ▸ Plan ▸ "Extend your storage" dialog: current use, pack size choices, quantity, before/after storage and streaming, total and Pay button. **The pack size, price and months shown (512 GB, ₹2,000, 6 months) are the app's built-in fallback values, not a server-confirmed price: do not quote them.** |

### Batches and attendance
| File | What it shows |
|---|---|
| `batches-list.webp` | Batches list: tiles (Running batches, Students in batches, Classes in the next 7 days, Average attendance), All/Running/Starts soon/Completed/Archived tabs, table with Timetable, Students / capacity, Attendance, Dates, Status, and "Create batch". |
| `batches-create-course.webp` | Create batch, step 1 of 3 (Course): pick the course, Batch name, Starts on, Ends on, and Where (Online / In a classroom / Both). |
| `batches-create-timetable.webp` | Create batch, step 2 (Timetable): one row per subject with weekday toggles, Time, Length and Teacher, "Add a subject", and Live classes choice (AllCoaching Live / No live classes) with the note that timetable classes become live classes and the register marks itself from time in class. |
| `batches-overview.webp` | One batch's Overview: header with course, mode, live platform and timetable chips, tiles (Students, Classes held, Attendance, Average course progress), Next class, "Students to check on" and private Notes. |
| `batches-students.webp` | Batch Students tab: per-student Joined date, Attendance %, Present / Late / Absent counts, Course progress and Last active, with "Add students". |
| `batches-attendance.webp` | Batch **Attendance** tab: the register grid (students × class dates) with Present / Late / Absent marks, the automatic-marking rule line and the download (CSV) button; "Take attendance" in the header. |

### Team and roles
| File | What it shows |
|---|---|
| `team-roles.webp` | Settings ▸ Team: seats used, member list with role, "Add a person", and the three role cards (Owner, Editor, Analyst) with what each can and cannot do. |
| `team-invite.webp` | "Add a person" sheet: email or phone, role picker (Editor / Analyst) with its permissions, send invite. |

### Money
| File | What it shows |
|---|---|
| `transactions-list.webp` | Transactions: period picker, tiles (Orders, Paid orders, Gross sales, Platform fee, Net to you, Refunds), All/Paid/Pending/Failed/Refunded tabs, search, method filter, table with Method, Total, Payment status, Access and Net to you, plus **Export** and "View payouts". |
| `transactions-detail.webp` | One order: course line, Paid breakdown (Subtotal, Platform fee, GST on fee, Payment gateway, Net to you), Timeline (order placed → payment → access → share sent → in bank), Student contact, Payment details and "Your payout". The 7.5% fee shown is the sample academy's yearly Growth plan. |
| `payouts.webp` | Settings ▸ Payout: "Balance with AllCoaching right now", "Paid automatically", Students paid → On the way to your bank → Reached your bank, refund note, and "Where your money went" (sales, refunds, AllCoaching fee, GST on fee, payment gateway, paid to you). |
| `payouts-statement.webp` | Same page lower down: "Payouts sent to you" table (Requested, Amount, Mode, Status, Reference, In your bank, Statement) and Tax details (PAN, GSTIN). |
| `payments-get-paid.webp` | Settings ▸ Get paid: three steps (Add your bank details, Razorpay verifies it with a ₹1 test deposit, Payouts start) and the Razorpay notes. Shown in the not-yet-set-up state on purpose. |
| `plan-usage.webp` | Settings ▸ Plan: current plan card (Growth, Yearly, ₹12,999 /year + GST, "you keep 92.5%"), Usage tiles (Storage with Extend, Team seats, Live hours, Bandwidth) and "Compare every plan". |
| `plan-picker-yearly.webp` | "Change your plan", Yearly: Starter ₹6,999, Growth ₹12,999 (Most popular), Pro ₹24,999 (Best value) per year + GST with you-keep 90% / 92.5% / 95% and each plan's feature list and footnote. |
| `plan-picker-monthly.webp` | "Change your plan", Monthly: Starter ₹3,999, Growth ₹5,999, Pro ₹7,999 per month + GST, "You keep 100% · 0% platform fee", feature lists and footnote. |
| `billing-invoices.webp` | Settings ▸ Billing: payment method, Plan, Tax ID (GSTIN), billing address, currency and the Invoices table with **Export CSV** and PDF download. |
| `discounts-list.webp` | Discounts: tiles (Live codes, Times used, Revenue from codes, Students saved), All/Active/Scheduled/Expired tabs and the codes table (Discount, Applies to, Used, Revenue, Ends, Status). |
| `discounts-create.webp` | "New discount code": Code with Generate, Percent off / Flat ₹ off with a worked example, Applies to, Total uses, Uses per student, the "Students see" coupon preview, Start right away, End date and Apply automatically. |

### Analytics
| File | What it shows |
|---|---|
| `analytics-overview.webp` | Analytics: period and comparison pickers, summary tiles, "Total sales over time" chart and "Total sales breakdown" (Gross sales, Refunds, Net sales, Platform fee, GST on fees, Payment gateway, Your earnings), with Live view and Reports buttons. |
| `analytics-reports.webp` | Reports list: 29 ready-made reports with category chips (Sales, Tax and accounts, Students, Learning, Courses and content, Behaviour). |
| `analytics-sales-register-export.webp` | "Sales register" report: every order with invoice number, order ID, student, email, course and payment method, financial-year presets, column picker and the **Export** button. |

### Own branding, live, integrations
| File | What it shows |
|---|---|
| `domain-list.webp` | Own branding ▸ Domain: the academy's own domain (Primary, Connected) and its free `.allcoaching.in` address, with "Connect existing domain". |
| `domain-connect.webp` | "Connect existing domain" dialog with a domain typed in. |
| `domain-dns-records.webp` | A domain in "Needs setup": "Add the DNS records at your registrar" with the TXT and CNAME rows and copy buttons. Record values are placeholders ("…shown-in-your-studio"), not real targets. |
| `app-build-steps.webp` | Own branding ▸ App, "Your app in four steps": 1 Your icon and name (name, fixed package name), 2 We build your app (version ready, "Download the app (.apk)", "For Google Play (.aab)", Build again), start of 3, and the install card with QR code, Download and Copy link. |
| `app-google-play-steps.webp` | Same page lower: 3 **Your Google Play account** (US$25 once, "Connect with Google", package name to use in Play Console, or invite the publishing account, Check connection), 4 Live on Google Play (builds go up as drafts, you release), and the iPhone row ("Later"). The publishing-account address shown is a placeholder. |
| `live-classes.webp` | Live classes: tiles (Classes taught, Hours taught, Hours watched by students, Most watching at once) and class cards showing Scheduled / Recorded / Ended, where each ran (Your studio, Zoom, YouTube), viewers, date, course and recording size. |
| `live-new-class.webp` | "New live class": Title, Description, Where it streams (YouTube, AllCoaching with plan hours left, Zoom), How you'll stream (This computer, My phone, OBS / RTMP), auto thumbnail, When (Start now / Later), Who can watch (Everyone / One course) and Recording. (The auto-thumbnail title sits partly under the "Upload your own" button; crop it if it distracts.) |
| `integrations.webp` | Integrations: "Connect the tools you already use", category tabs, and cards for YouTube, Zoom and Custom domain shown as connected. |

## Wanted screens that do not exist (or could not be rendered truthfully)

- **Bulk student import: does not exist.** No CSV/Excel student import or manual "add student" to a course anywhere in the studio code. Students arrive by enrolling/paying; a batch's "Add students" only picks from students already enrolled in that course (`src/pages/Batches/BatchPage.tsx:313`).
- **Student list export from a course: does not exist.** `src/pages/Courses/edit/CourseStudentsTable.tsx` has no export. Student data leaves via the exports listed below.
- **Certificates: no studio screen.** `grep -i certificate src/` finds only SSL-certificate text and an onboarding hint ("as it should appear on certificates", `src/pages/Onboarding/steps/Step2Identity.tsx:41`). There is no certificate settings or template page in this repo.
- **Anti-cheat lock / tab-switch lock: no studio setting.** Nothing in `src/pages/TestSeries/`. If it exists it is in the student app, not here.
- **Random order / shuffle: removed.** See the feature list.
- **Scheduled start/end for a test: does not exist.** See the feature list.
- **Standalone "Enrolled" page: retired.** `/enrolled` redirects to `/transactions` (`src/App.tsx`). Students live in each course's Students tab.
- **Theme gallery and Website (drag-and-drop) editor: not captured.** They exist (`src/pages/Website/WebsitePage.tsx`, `CustomiseModal.tsx`, `BlockTree.tsx`, `src/pages/Branding/TemplateGallery.tsx`), but theme names, previews and the whole section schema come from the server (`themes/`, `themes/config/`), and the live-site preview is an iframe of the real site. Rendering them would have meant inventing theme names and sections, so they were skipped.
- **Pages list, Enquiries, Notifications, Referrals, Community, Free content, Marketing tools, Preferences:** exist, not captured (empty states or server-defined content).
- **App Store Connect steps: not in the UI.** The App page covers Android / Google Play only; iPhone is a single row marked "Later" ("Comes after Android").
- **Video upload/storage:** storage is the "Storage used" tile on Videos and the Usage tiles on Plan; there is no separate storage page.
- **Dashboard "Export" button:** rendered in `src/pages/Dashboard/DashboardHeader.tsx:75` but has no handler; do not present it as a feature.

## Features seen in the code (with proof)

Paths are relative to `allcoaching-educator-preact/`.

**Test rules**
- Time limit in minutes, marks per question, negative marking with presets: none, −0.25, −0.33, −0.5, −0.66 or a custom value. `src/pages/TestSeries/edit/NegativeField.tsx:9-13`, `src/pages/TestSeries/create/TestNewModal.tsx:355`.
- Attempts allowed: One attempt, Three attempts, or Unlimited (for practice). `src/pages/TestSeries/create/TestNewModal.tsx:359-360`.
- Per-question marks and negative marks can differ from the default (`QuestionOption.PositiveMarks/NegativeMarks`, `src/networking/types.ts`).
- Test type (Full-length mock, Chapter test, Sprint quiz, Diagnostic, Olympiad), Level (Easy/Medium/Hard), Language (English/Hindi/Hinglish). `src/networking/types.ts` (`TestSeriesTestType`, `TestSeriesDifficulty`, `TestSeriesLanguage`).
- **Scheduled start/end: no.** A test only has a status, Draft or Published. `src/pages/TestSeries/create/TestNewModal.tsx:106-110` ("Schedule (Publish now / later) UI removed… strictly binary… no scheduled / time-bound state").
- **Shuffle: neither questions nor options are shuffled.** Both flags are forced to `false` on create and on every save. `src/pages/TestSeries/create/TestNewModal.tsx:179-182`, `src/pages/TestSeries/edit/TestEditDrawer.tsx:190-194` ("Shuffle removed — client-side reorder desynced submitted answers from the solution key"). Do not claim random order.
- **"Show explanations" can be changed after publishing.** It is a switch in the edit drawer of an existing (including published) test and is saved with it, alongside "Public leaderboard" ("Top 100 visible to everyone who took it"). `src/pages/TestSeries/edit/TestEditDrawer.tsx:344-345, 195-196`; also on create, `TestNewModal.tsx:368-369`.
- Anti-cheat lock: not present in the studio (see above).

**Questions: bulk import**
- Import questions from a Word `.docx` or a `.csv` file, into a new or an existing test; options, answers and explanations are parsed. `src/pages/TestSeries/edit/QuestionsEditor.tsx:456` (`accept=".docx,.csv…"`), `:14-15` (docx-preview, papaparse).
- A sample question-paper template can be downloaded. `src/pages/TestSeries/TestSeriesPage.tsx:167`, asset `src/assets/AllCoaching - Question Paper Sample.docx`.
- Questions can also be added and edited by hand in a rich-text editor (CKEditor) with maths rendering (KaTeX). `src/pages/TestSeries/edit/QuestionsEditor.tsx:12-13`, `src/pages/TestSeries/edit/renderMath.ts`.
- The empty-state text mentions "let AI draft from your videos" (`TestNewModal`), but there is no such control in the code: do not claim AI question generation.

**Results and ranks**
- Per-test leaderboard with rank, score, accuracy, time taken and percentile, filterable by 24h / 7d / all time and searchable. `src/pages/TestSeries/edit/LeaderboardContent.tsx:152-192`, `src/networking/controller.ts` (`getInstituteTestSeriesLeaderboard`).
- The rank is within that test's attempts on the academy. The studio UI does not label it "all-India".
- Per-attempt answer sheet: each question, chosen and correct option, time spent, marks, solution. `src/pages/TestSeries/edit/AttemptSheetModal.tsx`, `AttemptSheetResp` in `src/networking/types.ts`.

**What the educator can export**
- **Test ranks:** "Export ranks" → CSV of the full ranking with columns Rank, Student, City, Score, Total, Accuracy%, Time(s), Percentile, Streak, Attempted. `src/pages/TestSeries/edit/LeaderboardContent.tsx:76-98, 291`.
- **Transactions:** "Export" → CSV (all rows shown, or the ticked rows) with Order ID, Invoice, Student, Email, Course, Amount, Net to you, Method, Status, Date. `src/pages/Transactions/TransactionsPage.tsx:35-46, 107`.
- **Batch attendance:** CSV with Student, Email, one column per marked class, Present, Late, Absent, Attendance %. `src/pages/Batches/batchStore.ts:369-378`, `src/pages/Batches/BatchPage.tsx:460-462`.
- **Enquiries (website and landing-page leads):** CSV with Name, Phone, Email, Message, Answer, Form type, Form, Received. `src/pages/Enquiries/EnquiriesPage.tsx:98-102`; per-page leads CSV, `src/networking/controller.ts:969`.
- **Analytics reports:** each of the 29 reports exports "exactly the table shown" (e.g. Sales register, Monthly sales statement, Refunds, Students by course/city). `src/pages/Analytics/v2/ReportDetailPage.tsx:4, 87`, `src/pages/Analytics/v2/reports.ts`.
- **Plan invoices:** "Export CSV" and per-invoice PDF. `src/pages/Settings/sections/BillingSection.tsx:123, 347`. Payout statements and receipts as PDF: `src/pages/Settings/sections/statementPdf.tsx`, `receiptPdf.tsx`.
- **Students:** there is no dedicated student-list export; student names and emails come out through the transactions export, the Sales register / student reports and the attendance CSV.

**Team roles** (`src/pages/Settings/sections/UsersSection.tsx:31-46`; enforced server-side, mirrored by `src/Hooks/useModal.ts` `useCanWrite` / `useIsOwner` and `OwnerOnly` routes in `src/App.tsx`)
- **Owner** ("Can do everything"): courses, videos, PDFs and tests; community, analytics and sales; plan, billing and payouts; add and remove people. One owner per academy.
- **Editor** ("Can create and edit"): create and edit courses, videos, PDFs and tests; post in the community; see analytics. Cannot: plan, billing and payouts; add or remove people.
- **Analyst** ("Can only view"): see analytics and sales; see all content. Cannot: change any content; plan, billing and payouts; add or remove people.
- Owner-only pages by route: Transactions, Own branding (themes, pages, domain, app, marketing, preferences), Integrations, Referrals (`src/App.tsx`, `OwnerOnly`).
- People are invited by email or phone and seats are limited by plan (`InstituteUsageResp.team`, `src/networking/types.ts`). One person can belong to several academies and switch between them (`OrganizationResp`, `src/Hooks/useModal.ts`).

**Students**
- Per-course student list with progress %, lessons done, live classes attended, last active, amount paid, status (active / refunded / left), sort and search. `src/pages/Courses/edit/CourseStudentsTable.tsx`.
- Course reviews with educator replies and hide; student doubts tied to a lesson and video timestamp with answers. `src/pages/Courses/edit/CourseReviewsTable.tsx`, `CourseDoubtsTable.tsx`.

**Batches and attendance**
- A batch groups a course's enrolled students with a weekly timetable (subject, days, time, length, teacher), mode Online / In a classroom / Both, optional capacity and end date. `src/pages/Batches/batchStore.ts:17-110`, `src/pages/Batches/BatchWizard.tsx`.
- Attendance marks: Present, Absent, Late (`Mark = "P" | "A" | "L"`), by the teacher or automatically from minutes spent in the live class (`markedBy: "auto" | "teacher"`, `attendanceRule { presentPct, latePct, lateAfterMin }`). `src/pages/Batches/batchStore.ts:17, 40-46`, `src/pages/Batches/BatchPage.tsx:493`.
- Extra classes, cancelled classes, private batch notes, live platform per batch (AllCoaching Live, Zoom, YouTube Live, none). `src/pages/Batches/batchStore.ts:66-67, 316-322`.

**Courses**
- Curriculum of modules with video, PDF, test and live-class lessons, drag to reorder, per-module drip days and lock. `src/networking/controller.ts:1254-1315` (`CurriculumModuleRead.drip_days`, `default_locked`), `src/pages/Courses/edit/CourseDetails.tsx`.
- Paid or free, price and struck-through MRP, optional GST on top, access period, free preview video, archive. `src/pages/Courses/edit/CourseSettings.tsx`, `src/pages/Courses/create/AddCourse.tsx`.

**Videos, watermark, storage**
- Logo watermark burned into new video uploads, with position and size (small/medium/large); cannot be removed from a video later. `src/networking/types.ts:194-197`, `src/pages/Settings/sections/ProfileSection.tsx`.
- Per-video flags for logo watermark, per-buyer watermark, comments and downloads (`VideoResp`, `src/networking/types.ts`). Videos can also be added from YouTube (`src/pages/Videos/create/youtubeUpload.ts`).
- Storage and monthly streaming allowance per plan, shown under Settings ▸ Plan, extendable with add-on packs. `InstituteUsageResp.storage / bandwidth / addon` in `src/networking/types.ts`, `src/pages/Settings/sections/ExtendStorageModal.tsx`.

**Documents (PDFs)**
- Upload PDF, Word, Excel, PowerPoint or photos (up to 100 MB); students receive a PDF. `src/pages/Pdfs/create/PdfUploadModal.tsx`, `src/pages/Pdfs/imagesToPdf.ts`.
- Protection: logo on every page, student-name watermark on every page, block copy and print; "download again" and "get it by email" options. `src/pages/Pdfs/create/PdfUploadModal.tsx:270-272`, `src/pages/Pdfs/WatermarkOverlay.tsx`, `src/pages/Pdfs/pdfWatermark.ts`.

**Money**
- Order detail shows platform fee, GST on the fee, gateway charge and net to the educator; payouts page shows balance, in transit and settled. `src/pages/Transactions/TransactionDetailPage.tsx`, `src/pages/Settings/sections/PaymentSection.tsx`, `PayoutBalanceResp` in `src/networking/types.ts`.
- Discount codes: percent or flat, for all courses / first-time buyers / tests / PDFs / one course, total and per-student limits, start and end dates, auto-apply. `DiscountRow` in `src/networking/types.ts`, `src/pages/Discount/DiscountSheet.tsx`.
- Plan picker copy (prices, you-keep %, feature lists, footnote) is rendered by `src/pages/Settings/sections/PlanPicker.tsx` and `planFeatures.ts` from server-supplied plan rows; the mock used the figures in the master skill's `02-pricing.md`.

**Own branding and live**
- Own domain with TXT + CNAME verification, free `.allcoaching.in` address. `src/pages/Branding/DomainPage.tsx`, `ConnectDomainDrawer.tsx`, `DomainDns` in `src/networking/types.ts`.
- Own Android app: name and icon, built and signed for the educator, `.apk` and `.aab` downloads, published through the educator's own Google Play account (US$25 once, paid to Google). `src/pages/Branding/AppPage.tsx`, `MobileAppResp` in `src/networking/types.ts`.
- Live classes on YouTube, the built-in AllCoaching room or Zoom; stream from the browser, a phone or OBS/RTMP; automatic recording; attendance with minutes watched. `src/pages/Live/NewClassPage.tsx`, `LiveSessionResp` / `LiveAttendanceRow` in `src/networking/types.ts`.
- Integrations listed: YouTube, Zoom, Razorpay, custom domain, Google Play, Google Tag Manager, Meta, Google Analytics, WhatsApp. `src/pages/Integrations/catalog.ts`.
