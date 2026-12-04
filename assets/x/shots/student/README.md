# Student website screenshots (real app, sample data)

Captured 2026-12-01 from the actual student web app (`allcoaching-student-web`, `apps/learn`, Next.js dev server) rendered in Chromium through Playwright. Nothing is redrawn. The backend was a local mock API shaped from `packages/api/src/types.ts`; no production API was called, no real credentials were used, and Google Tag Manager was blocked in the browser.

- Tenant site: "Demo Academy" (host `demo.localhost`, brand `#2B44FF`, light mode, stock app shell). Signed-in student: "Student A".
- Paper: "SSC CGL Tier-I Full Mock Test 01", 100 questions written for this capture, 4 sections of 25, +2 / −0.5, 60 minutes, 200 marks.
- Sizes: `-d` = desktop 1600×1000 at 2x (3200×2000 px). `-m` = phone 390×844 at 2x (780×1688 px).
- All numbers (scores, ranks, attempts, followers, ratings, prices) are sample data, not real results. Mark them illustrative if quoted.

## What is sample or substituted (so captions stay truthful)

- Course and video thumbnails, the lesson clip (a 24-second still slide) and the PDF are local placeholders made for this capture. The player therefore shows 00:23 total while the page text says "45 min".
- The avatar initials ("D", "S", "Y") and their tan colour are the app's own fallback when no logo or photo is uploaded.
- The login side panel is gold in the app itself; it does not take the academy's brand colour.
- `test-card-states-*` come from the AllCoaching marketplace host (learn.allcoaching.in view), cropped to the content area, because on an academy's own site the test list builds its cards from free content only (see below).
- The course page sidebar prints "Lifetime access" and "DRM protected · non-shareable" in the real UI. These are app strings, not claims approved for marketing copy (the claims register bans "lifetime").

## CBT / online test screens

| File | Size (px) | What it shows |
|---|---|---|
| `test-list-d.webp` | 3200×2000 | Demo Academy "Test series" page: Level (All/Easy/Medium/Hard) and Price (All/Free/Paid) filters, four free test cards with type tag, Free tag, questions, duration and attempts; app sidebar and search bar. |
| `test-list-m.webp` | 780×1688 | Same test series page on a phone with the filter card, test cards and the bottom tab bar (Home, Courses, Tests, Library, You). |
| `test-card-states-d.webp` | 2700×1578 | Six test cards showing every card state: Free, Paid (lock), Enrolled, Attempted, difficulty tags, and for attempted tests the score, rank out of total, date, a "View results" link and a percentile bar. Marketplace view, content area only. |
| `test-card-states-m.webp` | 780×1688 | Phone view of the same card states (Free + Attempted, Enrolled + Attempted, Paid). |
| `test-instructions-d.webp` | 3200×2000 | Test start screen: tags (Competitive · Full mock, Medium, English, "Proctored · secure"), stat tiles 100 questions / 60 min / 200 marks / +2 / −0.5 / Avg / Top, the Instructions list (timer, marking, mark for review, palette, shuffle, retake, secure session) and the "Ready?" panel with Start test and Attempt later. |
| `test-instructions-m.webp` | 780×1688 | Phone start screen: tags, test title, academy byline with attempts and followers, description and stat tiles. |
| `test-instructions-rules-m.webp` | 780×1688 | Phone start screen scrolled to the Instructions list: duration, +2 / −0.5 marking, mark for review, palette, shuffle and retake rules. |
| `test-attempted-d.webp` | 3200×2000 | Same start screen after an attempt: the side panel reads "Attempted" with score 134.5 / 200, rank and percentile, "View results" and "Reattempt". |
| `test-runner-d.webp` | 3200×2000 | Test runner mid-attempt: header with test name, SECURE chip, countdown timer (39:37), Submit test and pause; question 39 of 100 with per-question time, +2 / −0.5 chips, four options (one selected), topic line; right-hand question palette with answered (green), marked (violet), skipped (pink) and not-visited states plus legend; footer with Mark for review, Clear response, Previous, Save & next. |
| `test-runner-m.webp` | 780×1688 | Phone runner: timer, pause and palette buttons in the header, the question with options, footer with Mark, Clear, Save & next. |
| `test-runner-palette-m.webp` | 780×1688 | Phone runner with the question palette drawer open: "35 of 100 answered", numbered palette with all four states, legend and Submit test. |
| `test-leave-guard-d.webp` | 3200×2000 | "Leave the test?" dialog over the runner: answered count, note that answers are saved and the clock keeps running, Keep going / Leave, "Or submit the test now". |
| `test-leave-guard-m.webp` | 780×1688 | Same leave dialog on a phone. |
| `test-submit-confirm-d.webp` | 3200×2000 | Submit confirmation dialog: Time Left, Attempted, Unattempted, Unseen, "Are you sure you want to submit the test?", Yes / No. |
| `test-submit-confirm-m.webp` | 780×1688 | Same submit confirmation on a phone. |
| `test-result-d.webp` | 3200×2000 | Result screen: score ring 134.50 of 200, "You scored better than 97.12% of 1,284 students", correct / wrong / skipped / accuracy / time, tabs (Result, Solutions, Leaderboard, Analysis), league banner with rank #37 of 1,284 and 97.12 percentile, marks to reach rank #9, gap to topper, ahead of average, and the start of "Where your marks went" and "How you compare". |
| `test-result-m.webp` | 780×1688 | Phone result screen: academy byline, score ring, percentile line and the correct / wrong / skipped / accuracy / time row. |
| `test-result-breakdown-d.webp` | 3200×2000 | Result tab lower part: marks ledger (earned from correct, lost to negative marking, final score, missed, skipped), comparison bars (your score, average, topper), View solutions / Reattempt, Achievements badges and the start of the Answer map. |
| `test-result-breakdown-m.webp` | 780×1688 | Phone view of the league banner (rank, percentile, gaps) and the marks ledger. |
| `test-analysis-d.webp` | 3200×2000 | Analysis tab: section-wise performance for the four sections (score, attempted, correct, wrong, time), Attempt quality quadrants, Time management summary, and the question-by-question time chart. |
| `test-analysis-m.webp` | 780×1688 | Phone Analysis tab: section-wise performance cards with accuracy rings. |
| `test-analysis-time-d.webp` | 3200×2000 | Analysis tab lower part: question-by-question time chart, topic-wise accuracy bars and "Your next moves" suggestions. |
| `test-analysis-time-m.webp` | 780×1688 | Phone Analysis tab: last section cards and the Attempt quality quadrants. |
| `test-solutions-d.webp` | 3200×2000 | Solutions tab: section filter (All 100 and the four sections with counts) and the question list with a correct / wrong / skipped coloured number, time spent and a "View" link per question. |
| `test-solutions-m.webp` | 780×1688 | Phone Solutions tab list. The "View" label sits tight against the question text; this is how the app renders it. |
| `test-solution-review-d.webp` | 3200×2000 | Solution review screen for question 9: verdict chip (Correct), +2 / −0.5, the options with the correct one highlighted and marked "you", the Hide solution toggle, the written solution, and a question list palette coloured correct / wrong / skipped. |
| `test-solution-review-m.webp` | 780×1688 | Phone solution review with the solution text open and Previous / Next. |
| `test-leaderboard-d.webp` | 3200×2000 | Leaderboard tab: "Your standing" strip (rank #37, 97.12 percentile, marks needed for #9), top-three podium and the ranked list with scores. |
| `test-leaderboard-m.webp` | 780×1688 | Phone leaderboard: your standing, podium and first ranked rows. |
| `test-leaderboard-rows-m.webp` | 780×1688 | Phone leaderboard scrolled: ranks 4 to 10, "Show more (10 of 1284)" and the highlighted "You" row at rank 37. |

## Other student screens

| File | Size (px) | What it shows |
|---|---|---|
| `home-d.webp` / `home-m.webp` | 3200×2000 / 780×1688 | Demo Academy home: academy hero (verified educator, Browse courses, Talk to us), Courses row with prices and ratings, and the start of the free lessons row. |
| `course-buy-d.webp` / `course-buy-m.webp` | 3200×2000 / 780×1688 | Course page for a course the student has not bought: title, rating, tabs (Overview, Modules, Schedule, Live classes, Reviews), stat tiles, price with struck-through MRP, Enroll now, coupon link and "This course includes". |
| `course-enrolled-d.webp` / `course-enrolled-m.webp` | 3200×2000 / 780×1688 | Course page for an enrolled student: "Your progress" bar (38% complete, next lesson), stat tiles, About this course, "Enrolled — continue". |
| `course-modules-d.webp` / `course-modules-m.webp` | 3200×2000 / 780×1688 | Course Modules tab: numbered modules with video lessons (thumbnail and duration), PDF notes and tests listed in order. |
| `course-tests-d.webp` / `course-tests-m.webp` | 3200×2000 / 780×1688 | Modules tab of a mock test series course: "Full-Length Mock Tests" and "Sectional Tests" modules listing each test. |
| `video-player-d.webp` / `video-player-m.webp` | 3200×2000 / 780×1688 | Lesson player page: video player with play, seek, speed (1×), settings and full-screen controls and a 720p badge; lesson title, academy byline with Follow, like count, Save, share, "Secure session" tag, description, "From the course" link and the Up next lesson list (desktop). |
| `pdf-viewer-d.webp` / `pdf-viewer-m.webp` | 3200×2000 / 780×1688 | PDF notes reader: dark toolbar with document title, "View only" label, page number, zoom and full-screen, page thumbnails (desktop) and the notes page. |
| `notes-list-d.webp` / `notes-list-m.webp` | 3200×2000 / 780×1688 | "Notes & PDFs" page: price filter and PDF cards with page counts and Free tags. |
| `live-classes-d.webp` / `live-classes-m.webp` | 3200×2000 / 780×1688 | Live classes page: "Happening now" class with LIVE badge and viewer count, and "Coming up" scheduled classes with dates. |
| `live-class-d.webp` / `live-class-m.webp` | 3200×2000 / 780×1688 | Live class page: player with LIVE and 720p badges, "● LIVE · 318 watching", class title, Follow, Like, Save, share, "Secure session", link to the course and an Up next list of past classes (desktop). |
| `my-library-d.webp` / `my-library-m.webp` | 3200×2000 / 780×1688 | "My library": the student's enrolled courses as cards with an Enrolled tag. |
| `dashboard-d.webp` / `dashboard-m.webp` | 3200×2000 / 780×1688 | Student dashboard: greeting, streak, continue-learning card, hours watched, points this week, weekly activity, subject standing bars, achievements and "Your courses". |
| `profile-d.webp` / `profile-m.webp` | 3200×2000 / 780×1688 | Student profile: name, exam goal, streak / points / rank / hours stats, tabs (Progress, My courses, Achievements, Following, Payments), weekly chart and subject mastery bars. |
| `login-d.webp` / `login-m.webp` | 3200×2000 / 780×1688 | Sign-in screen: "Your mobile number" step with +91 field, Encrypted / Instant / Private tiles, Terms and Privacy links, Send OTP; desktop adds a side panel "One account, every class." |

## Wanted screens that do not exist in the code

- **Full-screen lock / tab-switch warning in the test runner:** not in the code. `TestRunner.tsx` has no `requestFullscreen`, no visibility or blur handling and no violation counter. What the runner really has is the SECURE chip, the leave guard dialog and the site-wide ContentGuard listed below. Do not caption any image as a full-screen lock.
- **Section tabs inside the runner:** not in the code. The runner is one continuous 1 to N palette; sections appear only after submission (Solutions filter, Analysis section cards).
- **Paid / attempted tags on an academy's own `/tests` page:** not shown there. `testCardFromResp` in `Cards.tsx` hard-codes `is_free: true`, `attempted: ""` and drops the attempt, so that page lists free tests with "0 attempts". The states exist on the marketplace feed cards (`test-card-states-*`).

## Test-engine features seen in the code

Paths are relative to `allcoaching-student-web/`.

| Feature | Proof |
|---|---|
| Countdown timer for the whole paper, warning style under one minute | `apps/learn/src/views/test/TestRunner.tsx` (`left` state, `.timer` chip, lines ~236–248 and ~504) |
| Auto-submit when the timer reaches zero | `TestRunner.tsx` line ~243 (`if (next === 0) submitRef.current()`) |
| Per-question time tracking, sent with the answers | `TestRunner.tsx` (`spent` state, `buildAnswersJson`) |
| Question palette with answered, marked, answered + marked, skipped, not visited | `TestRunner.tsx` `paletteState()` line ~72 and the legend block |
| Mark for review, Clear response, Previous, Save & next | `TestRunner.tsx` `.xfoot` block |
| Positive and negative marking, per question or test default | `TestRunner.tsx` `marksFor()`; `TestView.tsx` marking tile and instruction line |
| Autosave of answers every 45 seconds and again before scoring | `TestRunner.tsx` line ~363 and `submit()`; `packages/api/src/controller.ts` `attemptAnswer` |
| Server-side scoring (the browser never decides right or wrong) | `TestRunner.tsx` header comment; `controller.ts` `submitTest` |
| Submit confirmation with time left, attempted, unattempted, unseen | `TestRunner.tsx` confirm dialog, line ~777 |
| Leave / back-button guard and browser "leave site?" prompt | `TestRunner.tsx` popstate + `beforeunload` effect (line ~276) and "Leave the test?" dialog |
| Shuffle questions and shuffle options (per-test flags, stated on the start screen; the shuffle itself is not done in this client) | `packages/api/src/types.ts` `ShuffleQuestions`, `ShuffleOptions`; `apps/learn/src/views/TestView.tsx` line ~282 |
| Single-attempt or unlimited retakes | `TestView.tsx` `singleAttempt` (`AttemptsAllowed`) |
| Sign-in required before starting | `TestView.tsx` `requireAuth` on Start test |
| Rank and percentile | `types.ts` `TestResult.Rank`, `Percentile`; `TestResults.tsx` hero and `ResultInsights.tsx` `TierBanner` |
| Accuracy, correct / wrong / skipped, total time | `TestResults.tsx` `stats` and `timeSec` |
| Section-wise breakdown | `TestResults.tsx` `sections` memo; `ResultInsights.tsx` `SectionBoard` |
| Topic-wise accuracy | `TestResults.tsx` `topics` memo and `Analysis` |
| Marks ledger, comparison with average and topper | `ResultInsights.tsx` `MarksLedger`; `TestResults.tsx` ("How you compare", `best_score`, `average_score`) |
| Attempt quality, time split, question timeline, next steps, achievements, answer map | `ResultInsights.tsx` `AttemptMatrix`, `TimeSplit`, `QuestionTimeline`, `FixNext`, `Achievements`, `AnswerMap` |
| Solutions with explanation, section filter and per-question review | `TestResults.tsx` `Solutions` (line ~830) and `SolutionDetail` (line ~976); shown only when the paper publishes them (`ShowExplanations`) |
| Leaderboard with podium, paging and "your standing" | `TestResults.tsx` `Leaderboard` (line ~1200); `controller.ts` `getLeaderboard`; per-test `PublicLeaderboard` and academy setting `show_leaderboard` |
| Site-wide content guard: right-click, save / print / view-source shortcuts blocked, dev-tools detection, blur on focus loss (production builds only; not a full-screen lock) | `apps/learn/src/components/common/ContentGuard.tsx`; runner root has class `exam protected` |
| Paid tests gated on the server | `apps/learn/src/components/common/ContentGate.tsx`; `controller.ts` `resolveContent` |
