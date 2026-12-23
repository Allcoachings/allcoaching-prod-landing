# 08 · Tracking and measurement

Full developer brief: `templates/lp/TRACKING-FIX-FOR-DEVELOPER.md` (checked 2026-10-28). Also `templates/lp/META-ADS-READINESS.md`, `templates/lp/GTM-CHANGES.md`, `templates/lp/README.md`.

**Golden rule: never send test events to production Meta or Google.** Verify with GTM Preview, Meta Test Events (test code) and Google Tag Assistant only.

## IDs
| What | ID | Where |
|---|---|---|
| GTM (marketing + studio) | **GTM-T3KFKD3G** (published v48) | allcoaching.in, studio.allcoaching.in |
| GTM (student/learn + educator sites) | GTM-K3C28Z7T (v4) | learn.allcoaching.in, educators' domains |
| GA4 | G-8V1GJFC7WS (marketing + studio) · G-0KCYQJSSJ3 (learn) | via GTM |
| Meta dataset (educator funnel) | **391186199904157** "AllCoaching Pixel" | via GTM-T3KFKD3G only |
| Meta pixel (students/learn) | 776849551172060 | learn app |
| Google Ads | **AW-11343265505** · Lead `0sOMCPfuvMkcEOH98aAq` · Purchase `VHMxCJzRlskcEOH98aAq` | via GTM |
| Also in container | Microsoft Clarity, X pixel `rgpox` | |
GTM loads on first interaction or after 3.5 s (`delay_gtm.py`). Each educator can add their own GTM and Meta Pixel in studio ▸ Own branding ▸ Marketing tools.

## Event contract (educator funnel)
| # | dataLayer event | When | event_id | Key params | Fires |
|---|---|---|---|---|---|
| 1 | `begin_checkout` | Plan/checkout screen opens | `ic_<uuid>` | value ex-GST, currency INR, `content_ids:[plan]`, `content_name` | Meta InitiateCheckout, GA4 begin_checkout |
| 2 | `lead_complete` | New mobile number OTP-verified | user id (= `lead_id`) | `user_email`, `user_phone` | Meta Lead, GA4 generate_lead, Ads Lead |
| 3 | `sign_up` | Name + academy saved | `reg_<educator id>` | `method:'phone_otp'`, `content_name:'Studio created'`, value 0 | Meta CompleteRegistration, GA4 sign_up |
| 4 | `add_payment_info` | Razorpay window opens | `api_<razorpay order id>` | value, currency, plan, `tax` | Meta AddPaymentInfo, GA4 |
| 5 | `start_trial` | Trial starts | `trial_<educator id>` | `plan` (real), value 0, `predicted_ltv` (3999/5999/7999 monthly; 6999/12999/24999 yearly) | Meta StartTrial, GA4 |
| 6 | `purchase_complete` | Server-verified payment | Razorpay payment id (= `transaction_id`) | value ex-GST, `tax`, plan, `external_id`, `user_email`, `user_phone` | Gate → Meta Purchase, GA4 purchase, Ads Purchase |
| 7 | `user_identified` | After login | — | `external_id`, `em`, `ph` (91XXXXXXXXXX), `fn`, `ln`, `country:'in'` | Meta advanced matching |
Other events: `lp_checkout` (step = open, otp_sent, otp_verified, details_saved, coupon_applied, payment_open, payment_dismissed, done, error) from `assets/checkout.js`; `studio_signup_complete`; `cta_signup_click`, `contact_click`, `view_pricing` (`assets/track.js`); `ac_attribution` (`assets/attribution.js`); `whatsapp_click`; landing `ob_view`, `ob_cta_click`, `ob_scroll`, `ob_teach`. Cookies: `ac_attribution`, `ac_first_touch` (90 d, `.allcoaching.in`), `ac_attr`, `ac_ck_v1`, `ac_ref`, `ac_consent`.

Values: send ex-GST `value` and a separate `tax`. Dedup Meta browser/CAPI on `event_id`.

## Open fixes (owner/developer; status 2026-12-10)
- **P1 (critical, cause found 10 Dec 2026):** student-web (`allcoaching/allcoaching-student-web`, the learn app and every academy site) has `META_PIXEL_ID = "391186199904157"` in `apps/learn/src/shared/analytics-ids.ts`; `setMetaIdentity()` calls `fbq('init', META_PIXEL_ID, …)` on student login, so from then on every student PageView, begin_checkout and Purchase also lands in the educator dataset. The learn GTM container GTM-K3C28Z7T is clean (only 776849551172060, the "Allcoaching App" dataset). Fix ready on local branch `fix/student-meta-pixel-id` in that repo (one line, uncommitted): the constant becomes 776849551172060. Needs the owner's OK to commit and Sumit's Vercel deploy. A traffic allow-list does not help: the marketing site is served on bare allcoaching.in, and "allcoaching.in and subdomains" also admits every academy subdomain.
- P2–P4 (studio ids, real plan, begin_checkout/add_payment_info) and the "14 days" copy appear fixed in the 29 Oct studio build — **verify live**.
- **P5:** consent mode on studio defaults to denied (loses Ads conversions); allcoaching.in has none. Owner decision: Option A grant by default in India, deny in EEA/UK (recommended), or Option B deny until accept on both domains + Meta consent.
- **P6:** Google Ads enhanced conversions off; Lead needs an order id; add secondary actions "Studio created", "Start trial".
- **P7:** ex-GST value + `tax` everywhere.
- **P8:** GA4 scroll at 50/90 only; limit the click tag.
- **Re-checked 5 Dec 2026 (read-only, ads plan):** P1 still open — the educator dataset still receives events from learn.allcoaching.in, educator academy subdomains/own domains and 680 from localhost; all 10 site-attributed Purchases in 28 days came from student sites, so Purchase cannot be used to optimise or exclude until P1 + the allow-list are done. Lead (182) and StartTrial (79) come only from studio.allcoaching.in and are clean. The "Website visitors" custom audience matches every URL on every host (rebuild it limited to `https://allcoaching.in/`); the "Purchasers" audiences hold students. No Meta campaign is running (last 10 archived); account 1207377554478712 is disabled.
- **track.js is not loaded on any page** (5 Dec 2026), so `view_pricing`, `cta_signup_click` and `contact_click` never fire; `/` and `/pricing` carry `data-track="join"` with no sender (only `/start` sends). Developer decision.
- **attribution.js on every page (5 Dec 2026, owner):** the v3 blog builder and the answers builder now add `/assets/attribution.js?v=5` to every page they build; the 163 blog and /answers/ pages that lacked it were swept.
- **10 Dec 2026 (owner: "Karo tum step by step fix"):**
  - Dataset read, Dec 2–9 (pixel + CAPI with 100% dedup, so halve the raw counts): about 20 unique Lead and 7 StartTrial a week, all from studio.allcoaching.in; 0 educator Purchases. Every Purchase since 13 Nov came from student sites (skeducationpoint.allcoaching.in, learn.allcoaching.in). PageViews also came from academy hosts and localhost (24 on 9 Dec, from local previews of this repo, whose GTM loader has no localhost guard).
  - GTM-T3KFKD3G **version 51** (published 10 Dec 2026): new trigger "Block - not AllCoaching host (localhost, academies)" (Custom Event `.*`, Page Hostname does not match RegEx, ignore case, `^(www\.|studio\.)?allcoaching\.in$`) added as an exception on all 9 Meta tags, the 4 Google Ads conversion tags and the 5 X tags (Page View, Purchase, Sign Up, Checkout start, base setup). Capture X twclid left alone: it only writes a cookie on .allcoaching.in. Checked live: gtm.js serves v51 with the regex, and the Meta pixel still initialises on allcoaching.in/pricing. Any new ad tag must get the same exception.
  - Meta traffic permissions for 391186199904157: a **block list** already exists (learn.allcoaching.in, localhost, www.prajvix.com, app.nextgeniasdelhi.com, www.digitekm.com, www.syraaa.com, hotpink-dugong-200346.hostingersite.com). Left unchanged; academy subdomains such as skeducationpoint.allcoaching.in are not on it, and listing them one by one does not scale. The code fix above is the real fix.
  - Optimise Meta on **Lead** until there are ~50 clean educator Purchases a week. Build site-visitor audiences with URL rules (contains `allcoaching.in/` or `studio.allcoaching.in`, never "all website visitors"), and rebuild the old "Website visitors" and "Purchasers" audiences the same way.
- **Funnel, 10–22 Dec 2026 (first clean window after GTM v51; browser events):** PageView 4,371 (site + studio) · Lead 59 · CompleteRegistration 38 · InitiateCheckout 44 · StartTrial 26 · AddPaymentInfo 9 · Purchase 0. Match the 9 against Razorpay before calling it zero sales. In the studio code (1 Dec snapshot) closing the payment window only shows a toast: no reason is recorded and no WhatsApp help is offered.
- Backend: Django CAPI not reaching Meta (`META_CAPI_TOKEN`); a future CAPI must not send student sales as Purchase to the educator dataset.

## 28-day snapshot (to 2026-10-28, for context only)
PageView 17,164 · InitiateCheckout 532 · ViewContent 121 · CTAClick 35 · CompleteRegistration 24 · Lead 24 · StartTrial 20 · Purchase 16 (half were student sales, P1) · AddPaymentInfo 6. EMQ: Lead 8.3, CompleteRegistration 8.3, Purchase 7.8.

## Checklist for any new page, landing page or funnel step
1. GTM-T3KFKD3G present (via the delayed loader) and no hard-coded pixels.
2. CTAs carry `data-checkout` / tracked attributes; events match the contract names exactly.
3. UTMs preserved into checkout (`ac_attribution`); `/assets/attribution.js?v=5` loaded in the head.
4. Test in GTM Preview + Meta Test Events with a test code; nothing to production.
5. Document new events in the developer brief.
