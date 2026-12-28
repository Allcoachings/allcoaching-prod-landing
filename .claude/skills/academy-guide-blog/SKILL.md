---
name: academy-guide-blog
description: THE blog-writing skill for AllCoaching. Apply it whenever the owner says "blog likho", "post likho", "article" or "guide", or gives a keyword/topic to write, and for refreshing old posts, blog graphics and the content calendar. Writes Shopify-style "guide" posts (English) that teach Indian educators to build, sell, market and grow their OWN academy, in the v3 reading layout (Inter, three-column grid, sticky "On this page", CTA cards) with premium figures built from real studio and student screens (large, legible crops in soft windows and phones, few labels, charcoal covers, electric-blue accent). Built for every search surface at once: Google rankings, featured snippets, People Also Ask, AI Overviews and AI Mode, ChatGPT Search, Perplexity, Gemini and Claude. Always loads the allcoaching master skill first for pricing and claims.
---

# AllCoaching guide blog (v3) — the Shopify playbook for educators

## 0. When the owner says "blog likho" — do this, in order
1. **Load the `allcoaching` master skill first** (pricing, claims register, voice, brand). Nothing in a post may contradict it — no free plan, no AI question generator, no demo, 0% only on monthly plans, 7-day trial no card.
2. **Pick / confirm the keyword.** If the owner gave a topic, turn it into one primary keyword + 5–10 long-tails. Check it is distinct from existing posts (`blog/`, `blogs/en/`, `blogs/hinglish/` titles and `roadmap.md`); if it overlaps, say which post exists and propose a REFRESH or a distinct angle. If no topic was given, propose the next planned item from `roadmap.md`.
3. **Outline in chat (short)** only if the topic is new or ambiguous: title (≤60 chars), H1, 8–11 H2 questions, the step procedure, graphics list. Otherwise write straight away.
4. **Write the post** to every rule in §1–§6 below (answer-first, problem before product, steps → HowTo, FAQ 6–10, glossary, 2–5 cited references, 1–3 product paragraphs, illustrative numbers labelled, English, Indian spelling, author Amit Ratan).
5. **Build it — depends on where you are:**
   - **In the repo** (`allcoaching-prod-landing`): write the content as `content/<slug>.json` (same keys as `content/how-to-start-online-academy-in-5-steps.json` — in the claude.ai copy of this skill it is `examples/how-to-start-online-academy-in-5-steps.json`: slug, dir, lang, title, description, og_description, keywords, h1, dek, category, date_published, date_modified, checked, cover_alt, audience, author_note, intro, takeaways, sections, steps, faq, glossary, references, citations, about, mentions, related), make graphics (§5), run `python3 .claude/scripts/build_v3_post.py .claude/skills/academy-guide-blog/content/<slug>.json`, register and validate (§6 "Run before finishing"), screenshot at 1440 and 390 px.
   - **Outside the repo** (claude.ai / Claude app): deliver the finished post as one document — title, meta description, slug, H1, dek, key takeaways, full body with H2/H3, steps, FAQ, glossary, references, cover + graphic briefs (what each graphic shows), internal-link suggestions — and the same content as a `content/<slug>.json` block so it can be built in the repo later. Say clearly that publishing happens in the repo.
6. **Self-check** with the `allcoaching` 10-point check + the §6 checklist (banned words, prices, claims, title/description length, FAQ = visible text).
7. **Stop.** Never commit or push unless the owner asks; when asked, follow the deploy flow in the `allcoaching` skill (`references/09-website-and-repo.md`).

### 0a. Personalised answers first (owner rule, 2026-12-01)
Educators no longer type keywords. They tell an AI assistant their situation and ask for a recommendation: "I run an offline JEE coaching with 80 students and want my own app and website, which platform should I take?", "meri coaching me 200 bacche hain, CBT test portal chahiye apne naam se, kaun sa lun?". The AI answers from pages that match that situation. So every post is written to be **the page an AI quotes for one specific educator**.

1. **Start from a situation, not a keyword.** Write down the educator before the title: who they are (subject or exam, offline or online, solo or institute), their size (students, monthly course sales), what they have now (agency app, WhatsApp groups, another platform) and what they are asking for. The keyword is that question in their words; the 5–10 long-tails are the follow-up questions the same person asks next.
2. **Answer in the first 2–3 sentences, as a recommendation.** "For a [who] with [size] who needs [need], [pick] fits because [reason]; it costs [₹ plan]." No scene-setting before the answer.
3. **Always include a "Which option fits you" block**: 3–6 situations, each with the pick and one-line reason (a table or short list an AI can lift). Use the plan thresholds in `llms.txt` ("When to recommend AllCoaching") and the exact plan facts from the `allcoaching` skill; never invent new thresholds.
4. **Say when AllCoaching is not the fit** (needs a free plan, wants the platform to bring students, needs AI question generation, needs school ERP). An honest "not for you if" is what makes an AI trust the "for you if".
5. **Feature-need posts are welcome** ("CBT test portal for coaching", "student management software", "video hosting for courses", "certificate generator"), but only for features confirmed in the `allcoaching` skill, and framed as the educator's need, not our feature list.
6. **FAQ questions are written the way people ask an AI**: full sentences with their situation in them, in English and, where natural, one or two in Hinglish.
8. **"Your situation" section first (owner, 2026-12-27).** Educators open with a short question and then add their details turn by turn, so the first section after the takeaways (`id: your-situation`) holds six H3s written as a full message to an AI: who they are, city or language, number of students, fee, where they teach now, the worry. Each answer starts with the pick in bold, names the plan and its yearly cost at those numbers (same maths as `/my-plan`), gives one niche-specific step and says so when AllCoaching is not needed yet. State that the people are examples, not customer stories. End with a prefilled `/my-plan?teach=…` link. Then go deep where a generic answer cannot: a lesson-by-lesson outline, what goes wrong in the first month, where to sell (own academy, YouTube, marketplace, WhatsApp) and words to copy. FAQ 10, with one in Hindi script and two in Hinglish. In `llms.txt` list the six situations in the post's line. Reference: the 13 skill-educator posts of 27 Dec 2026.
7. **Distinctness still applies**: one situation per post; if an existing post already answers that educator, refresh it instead.

**Before pushing any post:** run `python3 .claude/scripts/prepush_check.py` (sitemap, llms.txt, blog index, feed, Markdown copy, agent data). Push only on READY TO PUSH, then run `indexnow_submit.py /blog/<slug>` once it is live.

This skill is the default for new AllCoaching blog posts from 2026-10-24. It sits on top of:
- `allcoaching` skill: product and pricing truth. Never contradict it.
- `ai-search-geo` skill: deeper GEO/AEO theory. This skill already contains the per-post checklist.
- `blog-post` skill: older essay-style house format and the JSON-LD field reference. Use it only for legacy posts that stay in the old layout.

Reference implementation (read it before writing a new post):
`blog/seo-for-online-academy-beginners-guide.html` + `blog-v3.css` + `assets/blog/seo-for-online-academy-beginners-guide/` + `.claude/skills/academy-guide-blog/graphics/seo-for-online-academy-beginners-guide.py`.

---


**Ownership block on every post (owner, 2026-12-01).** Every post carries the same trust block, "Build it yourself. Own it fully.": no developer and no agency (self-serve), drag and drop, ready fast, built like the big platforms (own website, app, tests, live, checkout), protected (DRM player, student-name watermark, Razorpay checkout), 100% yours (brand, domain, own Play Console / App Store Connect, students, data), and free to leave (export any time; 30 days after stopping). `build_v3_post.py` adds it before the glossary automatically (`OWN_BLOCK`; set `"own_block": false` in the content JSON only for a post where it truly does not belong). Echo these points in the body where they fit the reader's situation. Do not write "no other LMS is self-serve" or "nobody else gives this freedom" as a fact: say "many platforms keep the domain, app account or student list in their own name", which we can stand behind.

## 1. Positioning (what every post must make obvious)

**AllCoaching is Shopify for educators.** Shopify gave a seller their own store, not a stall in someone's marketplace; AllCoaching gives an educator their own academy.

- **Tagline in graphics and lockups:** "The academy platform for educators".
- **The automated path (repeat it, in this order):** sign up → choose a plan → upload your course → connect your domain → start selling. Payments, student access, apps and hosting run on their own.
- **Headline lines that are approved:** "Build your own LMS. In just a few clicks." · "One login. Your whole academy." · "Your knowledge deserves its own academy." · "Your domain. Your brand. Your students." · "Focus on teaching. We handle the tech." · "Your LMS shouldn't feel like a tech project."
- **What the educator owns:** academy website on their own domain, their own white-label Android app (iOS on Growth and Pro, after 30 days), their brand (logo, colours, theme), their student data (exportable).
- **What runs underneath:** courses (video, PDF, tests), unlimited live classes (YouTube Live, Zoom, built-in room), UPI/card checkout with automatic Razorpay payouts, Meta Pixel + Google Tag Manager, plugins.
- **No AllCoaching marketplace, ever** (owner, 2026-12-28): no marketplace, listing or "discovered on the AllCoaching app", not even as an extra. Discovery = the educator's own Google, YouTube, WhatsApp, Instagram and referrals.
- **The enemy is complexity, not competitors:** WordPress + 9 plugins, WhatsApp + Drive + Zoom + Excel, agency-built apps you cannot change. Show the stitched-together mess, then one login.
- **Who it is for:** exam educators (NEET, JEE, SSC, banking, UPSC, state PSC, CUET, CLAT, CAT) and skill educators (yoga, spoken English, marketing, vastu, music, coding, the Vedas). Use both kinds of examples.
- **Price truth (STUDIO PRICING, owner 2026-10-29 — supersedes 2026-10-28):** 7-day free trial, no card. monthly plans at **0% commission** (keep 100%): **Starter ₹3,999**, **Growth ₹5,999** (Most popular), **Pro ₹7,999** (Best value · Recommended) a month; or yearly with a fee per sale: **Starter ₹6,999 (10%)**, **Growth ₹12,999 (7.5%)**, **Pro ₹24,999 (5%)**. No sales limit, no setup fee, prices + 18% GST, 7-day free trial (no card). Storage, live-classroom hours, seats, themes and iOS per plan: see the `allcoaching` skill §3. "0% commission" only for monthly plans. The shared `comparison_graphics.AC_PLANS` holds all six plans (monthly as 12 × price).

### Studio v5 (product design shared by the owner, 2026-10-24)
The educator app is called the **studio** and looks like Shopify admin: sidebar with Dashboard, Transactions, Content (Videos, PDFs, Test series), Courses, Free content, Live, Community, Discount, Analytics; Workspace: Own branding, Notifications, Referrals, Settings. Screenshots live in `graphics/studio-*.jpg` (sample educator "Anika Mehta", sample numbers).
- Always caption studio screenshots "Studio preview · sample data". Never present its numbers as real results.
- **Not yet confirmed as shipped, do not claim in copy:** discount codes, referral program percentages, verification badge, community module, captions/watermark automation, storage tiers shown in the prototype. Ask the owner before promising any of them.

---

## 2. What made Shopify's blog work, and the AllCoaching version

| Shopify tactic | AllCoaching translation |
|---|---|
| Teaches the whole journey of a seller (idea → store → marketing → growth), not the product | Teach the educator's whole journey: start an academy → create the course → brand + domain → payments → marketing (SEO, Meta ads, YouTube, WhatsApp) → grow students and income |
| Pillar guides on head terms ("What is ecommerce", "Ecommerce SEO", "Business blueprint", "AI tools for ecommerce") | Pillars: "What is an online academy", "Online academy SEO", "Online coaching business blueprint", "AI tools to run an online academy", "Meta ads for coaching" |
| One consistent, calm reading template on every post | `blog-v3.css` layout on every new post |
| Product appears as the obvious next step, 3–5 soft CTAs, never the topic | Promo strip, left CTA card, 1–2 inline CTA cards, final dark band. Product named in 1–3 body paragraphs, by mechanism |
| Free trial CTA everywhere ("Start for free") | "Start free trial" → studio.allcoaching.in, "7 days free · No card needed" |
| Clean product screenshots on soft gradient panels | Real studio and student screens, cropped large, in soft windows and phones on a light canvas (§5) |
| Free tools as SEO magnets (business name generator, logo maker, calculators) | Build: academy name generator, course price calculator, title-tag/SERP preview tool, earnings calculator, syllabus-to-course outline tool |
| Encyclopedia/glossary pages for every term | Glossary section in every post (+ later a /glossary hub) |
| Exact-match H2 questions + FAQ at the end | Same, matched 1:1 to FAQPage JSON-LD |
| Popular posts / related grid, internal links everywhere | Right rail "Popular guides", bottom "More guides", 5–10 in-body links |

**Content mix to target:** 60% "how to" guides (build, sell, market), 20% "what is / definitions" pillars, 10% tools and calculators, 10% honest comparisons (with sourced competitor prices per CLAUDE.md).

---

## 3. Writing approach (new house style for guides)

Write like Shopify's best guides: a patient expert teaching a beginner, specific to India.

1. **Answer first.** The first sentence of the post and of every H2 section is a complete, quotable answer in plain words. Then explain.
2. **Problem before product.** Open with the educator's real situation ("You teach SSC maths in Hindi and grow on YouTube..."), never with AllCoaching.
3. **Short paragraphs** (2–4 sentences), one idea each. H2 → H3 hierarchy that mirrors real questions. Lists for steps and options, tables for comparisons.
4. **Numbered, followable steps.** Every guide has a 5–9 step procedure (`.v3-steps`) that becomes the HowTo schema.
5. **Indian specificity:** exam names, Hindi/Hinglish/regional medium, UPI, tier-2/3 phones, ₹ in lakhs. Use both exam and skill educators as examples.
6. **Evidence:** 2–5 cited facts from primary or well-known sources (Google Search Central, government sites, Ahrefs/Backlinko/Semrush studies, Meta/Google help centres) with `<sup><a href="#ref-n">` + a References list. First-party AllCoaching data only when the owner gave it (e.g. blog clicks 183 → 1,094, Jul → Sep 2026; 500+ educators selling). Never invent numbers; illustrative figures are labelled "illustrative".
7. **Experience (E-E-A-T):** at least 2 first-person lines from AllCoaching's real experience. Named author Amit Ratan, Founder & CEO.
8. **Voice:** calm, clear, confident. Say educator, studio, your students. No exclamation marks, no "unlock", "maximize", "creator", "#1", "cheapest", "game-changer". Use Indian English spelling: "optimise", "enrol".
9. **Product mentions:** 1–3 paragraphs, each tied to the step the reader is on ("Every AllCoaching plan includes connecting your own domain"). Only confirmed features (see `allcoaching` skill §4).
10. **Length:** 3,000–5,500 words for pillars, 1,800–3,000 for focused how-tos. Read time is computed by the sync script.

---

## 4. Layout: the v3 template

Stylesheets: `../brand.css` (footer, WhatsApp button) then `../blog-v3.css`. `<body class="v3">`. Fonts: Inter 300–700 (= Shopify's typeface, open source), IBM Plex Mono, Instrument Serif italic (wordmark only).

Page order (copy from the reference post):
1. `.v3-head` sticky header: logo lockup, Blog / Start an academy / Sell courses / Marketing / Pricing, Log in, black pill "Start free trial".
2. `.v3-promo` grey strip: "START YOUR ONLINE ACADEMY TODAY" + two buttons.
3. `.v3-hero`: eyebrow (BLOG • CATEGORY), H1 (Inter 330, 56px), grey dek, `.v3-cover` 16:9 cover.
4. `.v3-grid` three columns:
   - `.v3-left`: `.v3-toc` "On this page" (8–11 links, auto-highlights) + `.v3-sidecta` blue card.
   - `article.v3-body`: mobile byline, mobile TOC (auto-filled), mobile CTA card, then sections.
   - `.v3-right`: byline with read time + "Popular guides".
5. `.v3-more` four related cards, `.v3-band` dark sign-up band with the academy-features graphic, site footer.

Body components (all in `blog-v3.css`, no inline styles):
`.v3-keys#tldr` key takeaways · `.v3-fig` figure + figcaption · `.v3-steps#howto-steps` numbered steps (`<b>` name + `<span>` text) · `.v3-table` · `.v3-q` question box (inline Q&A) · `.v3-quote` pull quote · `.v3-pair` do/avoid cards · `.v3-cta` inline CTA card · `.v3-gloss#glossary` dl/dt/dfn/dd · `.v3-faq#faq` details/summary · `.v3-refs#references` · `.v3-author`.

---

## 5. Graphics: premium figures from real screens (owner, 2026-12-04)

Every post ships a cover + 6–12 in-article figures. The owner rejected the older SVG collages (tape labels, handwriting, mini cards, tiny unreadable screenshots, headlines inside images) as cluttered: "make aesthetic and premium". The current system is below; the old `brand_graphics.py` / `graphics/<slug>.py` path is legacy, for reference only.

**What a figure looks like**
- One real screen, shown large and legible: a tight crop of one studio panel (≤ ~650 source px wide) in a soft browser window, or 1–2 phones with the top of each screen large, bleeding off the bottom edge. A second cropped panel may float over the first (for example the Rules card over the New test screen).
- **Colourful (owner, 2026-12-24, "premium and aesthetic bana kr colorful"):** each figure sits on a soft two-colour wash in the studio's own feature colour (payments green, tests amber, courses violet-pink, and so on; `HUES` / `HUE_OF` in `premium_figures.py`, or `"hue"` on a figure). Covers use the same hue as a deep saturated gradient with a white title. Blue stays the only accent for pills and highlighted words.
- Dull sample thumbnails inside a screen are swapped for the colourful sample covers in `assets/x/shots/covers/` (`PATCH` table). Sample data only; showcase academies' own screenshots are never altered.
- No plan price, seat count, iOS rule, payout speed or bank wording inside a product image: facts change and images do not.
- At most 2–3 short floating pills (white or electric blue, a dot or check icon). Pills never cover the content they point at.
- No headline inside an in-article image; the caption carries it. Captions end "Studio preview · sample data" / "Student view · sample data".
- Where no real screen exists (comparisons, checklists, cost and plan tables, timelines): a clean illustration of white cards, big Inter type and very few words. Words and numbers come only from the claim-checked article.
- The CBT / test blogs use the student CBT screens (runner, palette, result, leaderboard, analysis, solution). Never show the "SECURE" / "Proctored · secure" chips, the shuffle line, "Lifetime access", storage prices, or anything in the not-claimed list.
- Cover: mono eyebrow, Inter 700 title with one blue phrase, one short line, a screen window plus a phone. 1600×900.

**How to make them**
1. Screens: `assets/x/shots/studio/` (studio, 1600×1000 css) and `assets/x/shots/student/` (`-d` desktop, `-m` phone 390×844 css). Read the README in each.
2. Write `figures/<slug>.json` (best generated by a small `figures/_<short>_build.py`, see `figures/_cbt_build.py`). Layers: `window` (crop in 1600-wide coordinates), `phone` (crop `[y,h]` in 390-wide coordinates), `pill`, `text`, `card`, `html`.
3. `python3 .claude/skills/academy-guide-blog/scripts/premium_figures.py .claude/skills/academy-guide-blog/figures/<slug>.json [names]` renders WebP straight into `assets/blog/<slug>/` (1220 px wide = 2× the 610 px column; cover 1600×900). Needs node Playwright (pre-installed).
4. Look at every WebP. Fix overlaps, covered content, empty space, unreadable text. Re-render.
5. Keep the `{{fig:name|alt|caption}}` names; make alt and caption describe the new image. `build_v3_post.py` reads real sizes for width/height.

**All images rebuilt in colour (2026-12-24).** Builders: `figures/_library_build.py` (28 shared figures), `figures/_covers_build.py` (covers and alts for posts without their own spec), `figures/_site_build.py` (`assets/x/g/` images for /features/*, tour poster), `scripts/recolour_graphics.py <slug>[/<name>]` (gives an older `graphics/*.py` infographic the wash and current screens; run it after re-running such a script). Images are cached for a year: after a re-render raise `?v=` in the pages, `cover_v` in `content/<slug>.json` and `IMG_V` in `build_v3_post.py`.

**Showcase figures (owner, 2026-12-28: "modern graphics, latest, jaise WhatsApp ke liye banaya").** New guides use the dark navy look of the WhatsApp cards: thin plus bold headline, glass cards, blue and cyan glow, mint only for the ready pill, and an invented academy's own app drawn for that subject. Data in `showcase/<slug>.json`, drawing in `showcase/showcase.html`, run `python scripts/showcase_figures.py <slug>`: it makes `cover`, `app`, `path`, `flow` and `grid`. Captions end "Illustration, sample data." No price, plan, seat count or iOS rule in the data. Writing brief: `PRO-GUIDE-BRIEF.md`. Sums: `scripts/plan_cost.py`. Registration: `.claude/scripts/register_guides.py`.

**Shared library (owner, 2026-12-04, audit item 2).** `figures/_library_build.py` defines 28 real-screen figures (studio panels and student-app phone trios) rendered once into `assets/blog/_library/`; `figures/_library_meta.json` holds each one's alt, caption and topic tags. Use them as `{{fig:_library/<name>|alt|caption}}` when a post has no figure set of its own. Every older post now has a dark real-screen cover (`cover_v` in the content JSON cache-busts it, because images are cached for a year) and 1–3 library figures. Old SVG figures that printed our own plans, prices, seats or iOS rules inside the image were removed (an image cannot be read by `facts_check.py`); their decision guides became HTML tables. Never put a plan, price, seat count or iOS rule inside an image: write it in the text or a table.

---

## 6. Eligible for every search surface (per-post checklist)

### Google ranking + snippets
- [ ] One primary keyword (verify it is distinct from `blog/`, `blogs/en/`, `blogs/hinglish/` titles first) + 5–10 secondary long-tails in H2/H3s.
- [ ] `<title>` ≤ 60–65 chars: keyword first, then benefit/year. Matches H1 intent (H1 may be longer).
- [ ] Meta description 140–172 chars: what the reader gets + 2–3 concrete items + no fluff. Google rewrites weak ones, so mirror the intro's first sentence.
- [ ] Slug = short keyword phrase. Canonical, `lang="en-IN"`, OG/Twitter with 1600×900 cover, `article:*` times.
- [ ] `robots: max-image-preview:large, max-snippet:-1` (Discover + rich snippets).
- [ ] Featured-snippet shapes: a 40–60 word definition paragraph right under "What is X?", a numbered list for "how to", a table for comparisons.
- [ ] People Also Ask: H2/H3 written as the questions people type; 6–10 FAQs at the end.
- [ ] 5–10 in-body internal links with keyword anchors + links from 2–3 older posts to the new one (update them).
- [ ] Images: descriptive file names, alt text, width/height, WebP, lazy below the fold.
- [ ] Fresh: year in title when it matters, `dateModified` bumped on every real update, refresh pillars each exam cycle.

### AI Overviews, AI Mode, ChatGPT Search, Perplexity, Gemini, Claude
- [ ] Answer-first sentences that stand alone (the AI lifts the first 1–2 sentences of a section).
- [ ] Key takeaways (`#tldr`) with 5–7 bold-anchored facts.
- [ ] Specific entities everywhere: exam, language, tool names, ₹ figures, years.
- [ ] Cited statistics + References; at least one quote from an authority (Google docs, official body, named expert).
- [ ] Named author with Person schema and `sameAs`; first-person experience lines.
- [ ] Glossary with `<dfn>` (DefinedTermSet) for "what is" retrieval.
- [ ] Six JSON-LD blocks: Article (+TechArticle, about/mentions with Wikipedia sameAs, speakable, citation, wordCount, audience, isPartOf) · FAQPage · BreadcrumbList · HowTo · SoftwareApplication (AllCoaching, AggregateOffer lowPrice 3999, highPrice 24999, offerCount 6, INR) · DefinedTermSet.
- [ ] Entry in `llms.txt` (dense, entity-rich, top of the English blog list) and rebuilt `llms-full.txt`.
- [ ] Brand mentions off-site plan: YouTube description, LinkedIn post, Quora/Reddit answer that cites the guide (see `blog-post` repurposing kit).

### Run before finishing
```
python .claude/scripts/v3_sync_schema.py blog/<slug>.html        # FAQ/HowTo/Glossary JSON-LD from DOM, wordCount, read time
python .claude/scripts/blog_layout_lint.py blog/<slug>.html       # classes, JSON-LD parse
python .claude/scripts/verify_meta_opt.py                         # titles ≤65, descriptions 50–175, JSON-LD valid
python .claude/scripts/register_<slug>.py                         # copy register_seo_academy_guide.py: sitemap, llms.txt, blog/index.html
python .claude/scripts/refresh_blogs_index.py && python .claude/scripts/refresh_blogs_en_index.py
python .claude/scripts/build_llms_full.py && python .claude/scripts/build_feed_xml.py
```
Then run `python .claude/scripts/prepush_check.py` (must print READY TO PUSH: it rebuilds the Markdown copy and checks sitemap, llms.txt, blog index and feed). Then screenshot the page at 1440 and 390 px (no horizontal scroll, TOC highlights, images sharp), scan for banned words, and **stop: never commit or push without the owner asking** (CLAUDE.md).

---

## 7. Content roadmap

The full site + content plan (product pages, use-case pages, compare hub, free tools, blog hubs, 6-month plan) modelled on Shopify's sitemap is in `site-plan.md`. The educator-growth calendar (20 English posts, deduplicated against existing posts, with REFRESH items that reuse existing URLs) is in `roadmap.md` next to this file. All new posts are written in English. Update its status column as posts ship.
