# Free UPI Payment Gateway in India? Real Charges in 2026

> Is there a free UPI payment gateway in India? Not fully: most gateways charge 1.5–2% plus GST on each course sale, and all need KYC. What educators really pay in 2026.

Source: https://allcoaching.in/blog/best-upi-payment-gateway-for-online-courses · AllCoaching (https://allcoaching.in) · All pages: https://allcoaching.in/llms.txt

**"Which is the best UPI payment gateway for online courses in India?"** The question, as commonly asked, is the wrong question. UPI itself is not a gateway — it is a real-time bank-to-bank rail operated by the [National Payments Corporation of India](https://en.wikipedia.org/wiki/National_Payments_Corporation_of_India) (NPCI). The "gateway" is the merchant-facing aggregator (Razorpay, Cashfree, PhonePe Business, Paytm, Instamojo, Stripe India, and a few others) that sits between your students' UPI app and your bank account. Comparing gateways purely on "UPI cost" misses the actual money — which is the stack of charges layered on top of the rail.

The technical reality is that UPI person-to-merchant (P2M) bank-to-bank transactions in India have been **zero-MDR since January 2020** — the charge was removed for BHIM-UPI and RuPay debit transactions through amendments to Section 10A of the Payments and Settlement Systems Act, 2007 and Section 269SU of the Income-tax Act, 1961[2]. The Indian government reimburses banks for UPI infrastructure costs through annual budgetary allocations. Yet a course seller on a standalone Razorpay account in 2026 will still see a 2% gateway charge on every UPI transaction. The 2% is not the NPCI MDR — it is Razorpay's platform fee, which is what they charge regardless of the rail. Same for Cashfree, PhonePe Business, Paytm Business, and most other aggregators.

So the right question is not "which UPI gateway is best?" It is: what does my actual all-in payment stack cost on this platform, and what could it cost on an alternative architecture? Once you reframe like that, the answer reorganises around stack economics — gateway plus GST invoicing plus refund handling plus reconciliation plus settlement timing plus accountant overhead — rather than a single "MDR percentage" number that hides the real cost. This guide walks through the 2026 honest landscape and where an [integrated academy platform like AllCoaching](https://allcoaching.in/pricing) fits — and where it does not.

**Key Takeaways** — the entire post in 6 facts:

- **UPI is zero-MDR by NPCI mandate** since January 2020 for P2M bank-to-bank transactions — but gateways still charge 0–2% platform fees on their standard plans.
- **Razorpay, Cashfree, PhonePe Business, Paytm Business, Instamojo, and Stripe India** are the six realistic UPI gateway choices for Indian course sellers in 2026 — each with different fee structures and settlement defaults.
- **The "free UPI" myth costs a ₹10 lakh educator ₹73,000–₹1,88,000 per year** all-in when GST invoicing, refund management, reconciliation, and accountant overhead are honestly accounted — 7.3–18.8% of revenue.
- **T+1 settlement is standard on premium plans**, T+2 on standard plans; on AllCoaching, payouts reach the educator's bank automatically.
- **UPI Autopay supports recurring payments** for up to ₹15,000 per transaction without OTP since 2023 — most gateways charge ₹3–₹5 per mandate creation.
- **AllCoaching puts checkout inside your academy** — UPI and card through a gateway, access on payment, automatic payouts — at 0% commission on every monthly plan or a fee per sale on yearly plans; gateway charges and GST filing stay separate.

Where we are · 2026

**AllCoaching is an LMS you build yourself** — drag and drop your courses, tests, notes and live classes, then make it your brand with your own domain, logo and Android app (iOS app on Growth and Pro, after 30 days). 500+ educators across India already sell through it. Every plan starts with a 7-day free trial, and the price is on the page before you sign up.

[Start your 7-day free trial](https://studio.allcoaching.in/) No card needed · 0% commission on every monthly plan, from ₹3,999 · Yearly from ₹6,999

"UPI is free. The gateway is not. The stack on top of the gateway — the GST invoicing, the refund tooling, the reconciliation, the accountant's monthly hours — is what's quietly billing you while you focus on teaching."

— The 2026 honest framing

· · ·

## Why UPI dominates Indian course payments.

Before evaluating gateways, it helps to understand why UPI specifically — and not cards, net banking, or wallets — has become the default rail for online course payments in India. The numbers explain it. UPI now processes **over 22 billion transactions a month** — March 2026 alone clocked 22.64 billion transactions worth ₹29.53 lakh crore[1] — which is the dominant share of all digital retail payment volume in the country, far ahead of debit cards, credit cards, and wallets combined.

For course sellers specifically, UPI carries three structural advantages over alternatives: **(1) zero friction at checkout** — the student already has their UPI app authenticated; no card number entry, no expiry, no CVV; **(2) zero failure on declined-card edge cases** — UPI transactions either succeed or fail based on bank balance, with no fraud-flag false positives common on debit cards; **(3) near-zero abandonment** at the ₹500–₹10,000 price range where most Indian online courses transact. Card abandonment at ₹2,000 ticket size is 18–25% nationally; UPI abandonment at the same ticket size is under 8%.

The cost story is equally important. UPI's zero-MDR mandate means the merchant pays nothing to the rail itself — the same ₹2,000 transaction that costs the merchant ₹40 on a 2% card MDR costs them ₹0 on UPI's regulated rail. That's the headline. The reality is that gateways still charge their platform fee on top, which is where the next section starts to matter.

**The structural shift.** India is the first major economy where the rail (UPI) is regulated to zero-MDR while the merchant aggregator layer (gateways) operates as a competitive market. The merchant's pricing leverage now sits at the gateway level, not the rail level — which is why standalone gateway pricing varies so much across providers.

· · ·

## The "free UPI" myth — what gateways actually charge.

"UPI is free" is technically accurate at the NPCI rail level. It is misleading at the merchant aggregator level. Here is what every major UPI gateway actually charges Indian course sellers on standard plans in 2026, drawn from public pricing pages and the contracts that follow:

**Razorpay** — 2% per UPI transaction on the standard merchant plan, plus 18% GST. UPI Autopay carries an additional ₹3 mandate creation fee. Volume-discounted plans for high-volume merchants can reduce this to 0–1% but typically require ₹50 lakh+ annual processing volume to negotiate. Settlement is T+2 standard, T+1 premium. Instant Settlement available as paid add-on at approximately 0.15% of settlement amount.

**Cashfree Payments** — Historically the cheapest standalone gateway for high-volume merchants. UPI fees range 0–1.99% depending on plan and negotiated volume. Default settlement is T+1 (one of the few gateways where T+1 is standard, not premium). UPI Autopay mandate creation typically ₹3–₹5 per mandate. Strong API maturity and good documentation for developer-led integrations.

**PhonePe Business** — Approximately 1.99% on UPI for the standard plan, slightly lower for high-volume merchants. Strong brand recall with end-customers because PhonePe is one of the two consumer UPI apps that dominate the merchant scan-and-pay flow. Settlement typically T+1. Good fit for merchants whose audience is heavily PhonePe-native.

**Paytm Business** — 1.5–2% on UPI on the standard plan, with deeper integration into the Paytm consumer ecosystem (wallet + UPI + Paytm Postpaid). Settlement T+1 for high-volume merchants. Strong if your students are wallet-heavy users; less differentiated for pure UPI flow.

**Instamojo** — 2% on UPI plus ₹3 per transaction on the basic plan, slightly higher than Razorpay's 2% flat. Simplest onboarding for small-volume merchants — quick KYC, payment links work in 5 minutes. Settlement typically T+2 on basic plan. Less differentiated for high-volume merchants where margins start to matter.

**Stripe India** — 1.95% on UPI plus ₹2 per transaction, with strong support for international card payments at 3% plus ₹3. Best fit if your educator audience includes some NRI parents paying in foreign cards. Less optimal for pure-domestic UPI flow where Razorpay or Cashfree handle settlement timing better.

Two things become clear when you compare these honestly. **First, the platform fees are within a tight band** — 1.5% to 2% on standard plans for UPI, with razor-thin differentiation. The marketing pages emphasise different features, but the unit economics for a ₹10 lakh revenue educator are remarkably similar across providers. **Second, none of these gateways solve the supporting stack** — they all process payments but leave GST invoicing, refund handling, and reconciliation as the educator's problem. That's where the stacked-cost story begins.

Question Often Asked

### Are these UPI fees really what I'll pay, or will negotiated rates be lower?

The standard plan rates above are what you'll actually pay if your processing volume is under ₹25 lakh per year. Above ₹50 lakh per year, most gateways will offer custom volume-discounted plans dropping UPI fees to 0.5–1.5%. The negotiation lever depends on volume commitment plus payment mix (UPI-heavy merchants get better UPI rates; card-heavy merchants get worse UPI rates but better card rates). For Indian course sellers below ₹50 lakh revenue, the standard rate is what you pay — and that's the relevant comparison for 90%+ of independent educators in 2026.

· · ·

## The 6 UPI gateways — head-to-head for course sellers.

The comparison table below is what you actually need to make a decision. Standard plan pricing as of May 2026, drawn from public pricing pages where disclosed. Negotiated plans for high-volume merchants will differ.

| Gateway | UPI fee | Settlement | UPI Autopay | Best fit |
| --- | --- | --- | --- | --- |
| **Razorpay** | 2% + GST | T+2 std, T+1 premium | ₹3/mandate | Developer-led, API-heavy course platforms |
| **Cashfree** | 0–1.99% | T+1 default | ₹3–₹5/mandate | High-volume merchants, fastest settlement |
| **PhonePe Business** | 1.99% | T+1 | Yes | PhonePe-native audiences, brand recall |
| **Paytm Business** | 1.5–2% | T+1 high-vol | Yes | Paytm ecosystem (wallet + UPI + Postpaid) |
| **Instamojo** | 2% + ₹3 | T+2 basic | Limited | Small-volume, quick start, simple flow |
| **Stripe India** | 1.95% + ₹2 | T+7 default | Yes | International card mix, NRI parents |

**What this comparison hides.** Every row above is just the gateway fee — not the GST invoicing software cost, not the reconciliation tool cost, not the refund management labour cost. Those add up to more than the gateway fee for most educators. Section 8 has the honest math.

· · ·

## 10 evaluation criteria you must use.

If you're choosing a standalone UPI gateway, the headline price is not the right comparison. These ten criteria capture the all-in cost and operational fit:

1

Criterion 01 — Headline UPI fee

### What is the per-transaction percentage on UPI standard plan?

1.5–2% is the normal range. Below 1.5%, ask why — usually negotiated volume plan or PPI rebate hidden in fine print. Above 2%, decline.

2

Criterion 02 — Settlement timing

### T+1 or T+2? Instant Settlement available, and at what cost?

T+1 default is meaningfully better for cash-flow-sensitive educators. T+2 is fine if you're not living transaction-to-transaction. Instant Settlement at 0.15% is a separate decision based on your cash conversion cycle.

3

Criterion 03 — UPI Autopay support

### Does the gateway support recurring mandates? What's the per-mandate creation fee?

If you sell monthly tuition or recurring batch subscriptions, this is critical. Per-mandate fees of ₹3–₹5 compound on large student bases. AllCoaching charges no mandate-creation fee, so this cost never reaches your expense sheet.

4

Criterion 04 — GST-compliant invoicing

### Does the gateway issue GST-compliant tax invoices to students with your GSTIN and SAC 999293?

Most standalone gateways don't. Educators end up using Tally, Zoho Books, or QuickBooks at ₹1,500–₹5,000/month additionally. This is the largest hidden stack cost on top of the gateway.

5

Criterion 05 — Refund workflow

### Does the gateway automate refund processing under Consumer Protection (E-Commerce) Rules 2020?

Refund SLA, credit note generation for GST reversal, audit trail for disputes. Most gateways only process the bank-rail reversal — they don't track the workflow. Educators above 100 students need a dedicated refund management process or tool.

6

Criterion 06 — Reconciliation against bank statements

### How easy is it to match gateway transactions to bank deposits to invoices?

For a 200-student institute on a standalone gateway, manual reconciliation takes 6–12 hours per month. Auto-reconciliation requires integrated invoicing + payout systems — which standalone gateways don't provide.

7

Criterion 07 — Multi-bank settlement

### Can settlements be split across multiple bank accounts or partners?

Relevant for institutes with multiple faculty profit-sharing or partnership arrangements. Cashfree and Razorpay both support multi-vendor split-settlements; most others require manual splits.

8

Criterion 08 — Dispute resolution and chargeback handling

### How does the gateway handle a student disputing a UPI payment?

UPI disputes are rare (0.05% of transactions typically) but operationally messy. Strong gateways provide a structured dispute portal with timeline tracking; weak ones leave it to email back-and-forth.

9

Criterion 09 — Integration effort with course platform

### How much engineering work to integrate the gateway with your course delivery platform?

If you're on a separate course platform, every gateway needs API integration. Razorpay and Cashfree have the most mature APIs. Self-built platforms typically require 5–15 engineering days for first integration. AllCoaching avoids this entirely because the gateway is the platform.

10

Criterion 10 — Customer support quality

### When payments break, how fast does the gateway respond?

Standard plans usually get email-only support with 24–48 hour SLA. Premium plans get chat/phone with 2–6 hour SLA. For high-volume merchants, this becomes a real cost. Negotiate this explicitly during onboarding.

Notice that **only criterion 1 is about UPI fees**. The other nine are about everything else — and those nine compound to more cost than the gateway fee itself for most educators.

· · ·

## Real ₹ math — ₹10 lakh educator stack.

Concrete example. An exam-prep educator with ₹10 lakh annual revenue (200 students at ₹5,000 each, paid through the year). Honest all-in cost on a standalone Razorpay setup with the typical supporting stack:

Direct Gateway Cost

### Razorpay UPI at 2%

**₹20,000 per year**. The headline number. This is the only line item most educators see when comparing gateways.

GST Invoicing Tool

### Tally / Zoho Books / QuickBooks

**₹18,000–₹60,000 per year**. Required because Razorpay doesn't issue GST-compliant tax invoices with your GSTIN to students. Mid-tier Zoho Books is typically ₹2,400–₹5,000 per month.

Reconciliation Tool / Accountant Hours

### Monthly bank-to-gateway-to-invoice matching

**₹15,000–₹50,000 per year**. 6–12 hours per month at ₹250–₹400 per hour CA opportunity cost, or a tool like Synder/Hubdoc at ₹1,200–₹4,000 per month.

Refund Management

### Workflow + audit trail labour

**₹18,000–₹48,000 per year**. 6–10 hours per month managing refund decisions, communicating with students, generating credit notes, updating tax records. Compounds quickly above 100 students.

Bank Charges + Overage Fees

### Current account fees, settlement fees, low-balance penalties

**₹2,000–₹10,000 per year**. Smaller line item but real. Premium settlement plans, instant settlement add-ons, low-balance penalties, NEFT/RTGS fees on payouts above thresholds.

Realistic All-In Total

### Standalone gateway stack — Year 1

**₹73,000–₹1,88,000 per year**, or **7.3–18.8% of revenue**. The 2% gateway fee is only one component. The supporting stack costs more than the gateway itself for most educators below ₹25 lakh revenue.

Now the same educator on [AllCoaching](https://allcoaching.in/pricing) (illustrative, before GST):

Standalone stack — itemised

Razorpay UPI 2%: **₹20,000**. GST invoicing tool: **₹30,000**. Reconciliation accountant: **₹25,000**. Refund management labour: **₹30,000**. Bank charges: **₹5,000**. **All-in Year 1: ₹1,10,000**. Plus annual escalation 15–25% per tool the next year.

AllCoaching — integrated

Monthly Starter at 0% commission: **₹47,988** a year (or yearly Starter: ₹6,999 + 10% of ₹10L = ₹1,06,999). Gateway charges on student payments still apply (about ₹20,000 at 2%), and GST invoicing stays with your CA. What you no longer assemble separately: website, course delivery, access on payment and payouts.

The comparison is illustrative, and the two columns do not buy exactly the same things. The bigger difference is structural: fewer vendors, fewer renewal cycles and fewer reconciliations — while tax work stays with your accountant either way.

· · ·

## The 7 hidden costs that stack on UPI.

Beyond the gateway fee itself, here are the seven cost layers that the "best UPI gateway" question almost always ignores. Each one is real money, accounted in the math above:

01

GST-compliant invoice tooling — ₹18K–60K/year

02

Bank reconciliation labour — ₹15K–50K/year

03

Refund workflow management — ₹18K–48K/year

04

Annual gateway escalation — 15–25%/year

05

UPI Autopay mandate creation — ₹3–5 each

06

Instant Settlement add-on — 0.15% per

07

Bank charges + payout overage — ₹2K–10K/year

Educators new to the math often underestimate items 02 and 03 specifically. Reconciliation and refund workflow are operational tasks that scale linearly with student count — and for any institute above 200 students, they become a real labour line item that the gateway fee never captures, which is exactly why dedicated [automated fee management software for teachers](https://allcoaching.in/blog/automated-fee-management-software-for-teachers) exists as a separate category in the first place.

Question Often Asked

### Can I avoid most of these by being a small operator using just UPI without GST registration?

If your annual revenue is under ₹20 lakh and you're not GST-registered, items 01 (GST invoicing) and parts of 02 (reconciliation simplifies without GST tracking) are partially avoidable. You're still left with refund management (item 03) and the gateway fee itself. For sub-₹20-lakh operators, a simple Razorpay setup plus paper receipts plus monthly Excel reconciliation can work — but the operational drag still hits at scale, and the moment you cross ₹20 lakh and need GST registration, the full stack engages. Once you register for GST, keep invoicing and filing with a chartered accountant — no checkout tool does that for you automatically.

· · ·

## The integrated alternative — AllCoaching's UPI position.

[AllCoaching](https://allcoaching.in) is not a payment gateway. It is an academy platform with UPI and card checkout built in through Razorpay, so you do not integrate a gateway yourself. Here is what that does and does not cover — honestly:

Included · Checkout

### UPI and card checkout, built in

Students pay by UPI or card on your own academy website or app. The payment-gateway's own charges on student payments still apply; on top of them, AllCoaching takes 0% commission on every monthly plan, or a 10%, 7.5% or 5% fee per sale on the yearly plans.

Included · Access

### Course access opens on payment

When a payment clears, the student gets access to what they bought — no manual verification, no shared links.

Included · Payouts and records

### Automatic payouts and a transactions list

Payouts reach your bank automatically, and every payment is listed in the studio and can be exported for your CA, which makes reconciliation simpler.

Not included · Tax

### GST invoices and filing stay with your CA

AllCoaching does not issue GST tax invoices on your behalf or file returns. If you are GST-registered, keep your invoicing and filing set-up with your chartered accountant, using the exported records.

Extra · Marketplace listing

### An extra place to be found

Every plan also lists your courses in the AllCoaching student app. It is a supporting channel, not a replacement for your own marketing.

The right comparison is not 2% Razorpay vs AllCoaching — AllCoaching uses a gateway too. It is a gateway plus a website, course delivery, app and tools you assemble yourself versus one academy platform with checkout included. Illustratively, for ₹10 lakh of yearly sales the plan costs ₹47,988 on monthly Starter at 0% commission, or ₹1,06,999 on yearly Starter at 10% — before GST and gateway charges. For the wider argument, see [our analysis of "zero commission" claims in Indian EdTech](https://allcoaching.in/blog/best-zero-commission-teaching-platform-india) and [the white-label coaching app cost breakdown](https://allcoaching.in/blog/white-label-coaching-app-development-cost-india).

Question Often Asked

### If I already have Razorpay, why would I pay for a platform at all?

You may not need to, if a payment link is all you sell through. A platform earns its price when you also need the course delivery around the payment — access that opens on payment, a website and app under your name, recordings, tests and live classes. On AllCoaching that costs from ₹3,999 a month at 0% commission (keep 100% of each sale) or ₹6,999 a year plus 10% per sale; the gateway's own charges still apply either way.

Question Often Asked

### Which payment gateway has the lowest UPI MDR in India for course sales?

Chasing the lowest MDR is the wrong comparison, because headline UPI MDR is near-zero almost everywhere — **the real cost hides in platform fees, convenience charges, GST on those fees, and settlement delays**, which is where gateways differ for education merchants. A "0% MDR" gateway that charges a platform fee plus GST on every course sale is not cheaper than its ads suggest. The honest comparison is the all-in cost per ₹1,000 collected, including settlement speed. On AllCoaching, checkout runs through Razorpay, payouts reach your bank automatically, and the platform's own fee is 0% commission on every monthly plan or 10%, 7.5% or 5% per sale on yearly plans, on top of the gateway's charges.

Question Often Asked

### Why are my UPI payments failing during peak sales hours, and what actually fixes it?

Peak-hour UPI failures usually come from three places: **bank-side PSP timeouts under load, a gateway routing every transaction through a single bank with no failover, and collect-request flows expiring before the student approves**. What helps is intent-flow checkout (the student's UPI app opens directly), multi-bank routing with failover, and retry handling that doesn't double-charge — features of the gateway, so ask your gateway (or platform) which of them it supports before results day, admission deadlines and batch-launch evenings.

Question Often Asked

### Is there a UPI payment gateway without KYC or GST registration for selling courses?

No legitimate gateway will pay out to a merchant with zero KYC — identity verification is a regulatory requirement, and the "personal UPI QR" workaround breaks at scale: no automatic course access on payment, no receipts, no refunds workflow, and a checkout that looks informal to a paying parent. On a platform like AllCoaching you do not build a gateway integration yourself, but **payouts still require your PAN and bank details to be verified**. Whether GST applies to your coaching income depends on your turnover and category under GST law — that part is general information, not tax advice.

· · ·

## 7-day switch playbook — standalone stack to integrated.

If you are on a standalone gateway plus separate tools and want to move to [AllCoaching](https://allcoaching.in/pricing), the move is operationally straightforward:

1

Day 1 — Export transaction history

### Pull 6–12 months of data from your current gateway

Export as CSV. This becomes the source of truth for the parallel run.

2

Day 2 — Set up your academy

### Start the 7-day free trial and complete payout details

Sign up at studio.allcoaching.in, add your branding, and complete the PAN and bank details needed for payouts.

3

Day 3 — Set up courses and prices

### Match current pricing across batches and courses

Create your courses, batches and test series and set prices. Agree your GST treatment with your CA.

4

Day 4 — Tell current students

### Share the new academy link

Send current students the new academy link on WhatsApp so their next payment comes through the new checkout.

5

Day 5 — Run parallel for one week

### Both old and new collection accept payments

Reconcile both at week-end. Confirm no dropped students and no missed transactions.

6

Day 6 — Validate edge cases

### Test a payment and a refund

Run one small test payment and one refund, and confirm both appear correctly in your studio's transactions and your bank.

7

Day 7 — Cut over

### Retire the tools you no longer need

Stop sending old payment links, and keep your accounting tool for GST invoicing if you are registered. Fewer vendors, fewer reconciliations.

· · ·

## The strategic conclusion — buy the stack, not the gateway.

The "best UPI payment gateway for online courses" question is too narrow for most Indian course sellers. The better question is: what does my all-in payment and delivery stack cost, and what would an integrated alternative cost?

On the standalone path: Razorpay, Cashfree, PhonePe Business, Paytm, Instamojo and Stripe India all process UPI at roughly 1.5–2% on standard plans, with differences in settlement timing, API maturity and brand recall. None of them deliver your course or run your academy.

On the integrated path: AllCoaching gives you checkout through a gateway, course access on payment, automatic payouts, your own website and app and a marketplace listing, for a published plan — 0% commission on every monthly plan from ₹3,999, or a yearly plan from ₹6,999 plus a fee per sale. GST invoicing and filing stay with your CA either way.

Use a standalone gateway if you only sell through payment links and run course delivery elsewhere. If you want the whole academy in one place under your own brand, an integrated platform is usually simpler.

"UPI is free. The stack is not. Run payments and course delivery in one place you control."

— Amit Ratan, Founder & CEO, AllCoaching

About the Author

Amit Ratan

Founder & CEO, AllCoaching

"Most educators evaluating UPI gateways are answering the wrong question. The 2% fee is the easiest thing to see. The real cost is the stack you assemble around it — and an academy with checkout built in shortens that stack."

Amit Ratan is the founder and CEO of [AllCoaching](https://allcoaching.in/author/amit-ratan), the LMS Indian educators build themselves. After a decade of watching individual coaching teachers assemble payment stacks five vendors deep just to collect a ₹2,000 batch fee, he built AllCoaching so checkout, course access and payouts live in one academy under the educator's own name.

The Payment Stack Verdict · 2026

0%

— commission on every monthly plan —

### Stop assembling a payment stack. Run checkout inside your own academy.

[Start free trial — keep up to 100%](https://studio.allcoaching.in/) [See full pricing](https://allcoaching.in/pricing)

UPI included · Course access on payment · Automatic payouts · No setup fee

## Glossary — Key Terms

Term · UPI

### UPI (Unified Payments Interface)

India's instant real-time payment system, built by [NPCI](https://en.wikipedia.org/wiki/National_Payments_Corporation_of_India) and operating since 2016. Enables bank-to-bank fund transfers via mobile through a single virtual payment address (VPA). UPI processes **over 12 billion transactions per month** in 2026 and dominates Indian retail payments including online course collection.

Term · MDR

### MDR (Merchant Discount Rate)

The percentage fee a merchant pays to its bank, payment processor, or aggregator for processing a card or digital transaction. For **UPI P2M bank-to-bank transactions in India, NPCI mandates 0% MDR** since January 2020. Card MDR typically ranges 1.5–2.5%. Gateway platform fees layer separately on top of regulatory MDR.

Term · NPCI

### NPCI (National Payments Corporation of India)

The umbrella organisation operating retail payment and settlement systems in India, established 2008 by the Reserve Bank of India and the Indian Banks' Association. Owns and operates **UPI, BHIM, RuPay, IMPS, NACH**, and several other rails. NPCI mandates apply to all UPI participants.

Term · UPI Autopay

### UPI Autopay (e-mandate)

NPCI's recurring payment authorisation framework launched 2021. A student authorises a one-time mandate that allows scheduled debits **up to ₹15,000 per transaction without OTP** (above ₹15,000 requires per-transaction OTP since 2023). Used for monthly tuition, recurring batch fees, and subscription test series.

Term · T+1 Settlement

### T+1 Settlement

Industry term for funds settling to the merchant's bank account **one working day after the transaction**. The default for most major UPI gateways in 2026 on premium plans. Standard plans typically default to T+2. AllCoaching settles automatically to all educators with no add-on subscription, no minimum threshold.

Term · Instant Settlement

### Instant Settlement

Settlement of merchant funds **within minutes** of transaction (rather than T+1 or T+2). Available as a paid add-on on most gateways at approximately **0.15% of settlement amount**. Useful for cash-flow-tight merchants. Carries the risk-management cost of pre-funding by the gateway.

Term · SAC 999293

### SAC 999293

Services Accounting Code under Indian GST law for **"commercial training and coaching services"**. Carries 18% GST. Applies to competitive exam coaching (NEET, JEE, UPSC, SSC, banking), skill development, and continuing education. School-recognised education and degree institution coursework are exempt.

Term · Stack Cost

### Stack Cost

The cumulative cost of running a standalone payment setup — **gateway fees, GST invoicing tool, reconciliation tool, refund management labour, bank charges, accountant fees**. For Indian course sellers, the realistic all-in stack cost on a "free UPI" standalone gateway is 7.3–18.8% of revenue. Integrated academy platforms like AllCoaching fold checkout, access and payouts into the plan price; gateway charges and tax work remain.

Term · VPA

### VPA (Virtual Payment Address)

The user-readable identifier used by UPI in the form **name@bank** (e.g., amit@okhdfcbank). Acts as an alias to the underlying bank account number + IFSC, so users do not share sensitive bank details. Each merchant gateway issues its own VPA pattern for collection.

Term · Reconciliation

### Payment Reconciliation

The accounting process of matching **incoming payments (gateway statements) against invoices issued (billing software) against bank deposits (bank statements)**. For a 200-student institute on a standalone gateway, manual reconciliation takes 6–12 hours per month. Integrated platforms auto-reconcile because gateway + invoicing + payout all run within the same system.

References & Sources

## References & sources.

1. NPCI / Department of Financial Services — UPI recorded 22.64 billion transactions worth ₹29.53 lakh crore in March 2026. [npci.org.in](https://www.npci.org.in/product/upi/product-statistics)
2. Press Information Bureau, Government of India — Zero MDR mandated for BHIM-UPI and RuPay debit transactions since January 2020 via Section 10A, Payments and Settlement Systems Act, 2007 and Section 269SU, Income-tax Act, 1961. [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2112874)
3. Reserve Bank of India e-mandate framework (via Business Standard) — recurring UPI AutoPay debits processed up to ₹15,000 per transaction without an additional OTP after one-time mandate authorisation. [business-standard.com](https://www.business-standard.com/finance/news/automatic-payment-limit-through-upi-raised-to-rs-1-lakh-says-rbi-123121201097_1.html)

## Frequently asked questions.

**What is the best UPI payment gateway for online courses in India in 2026?**

There is no single best UPI payment gateway — the right choice depends on volume, settlement frequency, and what else you need stacked on top. **For pure-UPI standalone gateway use, Razorpay and Cashfree lead** on API maturity, PhonePe Business on consumer brand recall, Paytm on merchant ecosystem depth, Instamojo on small-volume simplicity, and Stripe India on international card mix. UPI itself is zero-MDR under the NPCI mandate, but every standalone gateway still charges 1.5–2% on its standard plans for UPI transactions, plus separate GST invoicing, refund processing, reconciliation, and settlement costs.

**Is UPI really free for course sellers in India?**

UPI itself is **zero-MDR for person-to-merchant (P2M) bank-to-bank transactions** per the NPCI mandate active since January 2020. However, the payment gateway platforms that aggregate UPI for online merchants typically still charge their own fees ranging from 0% to 2% on UPI transactions. Plus there are unavoidable stack costs: GST-compliant invoicing software, refund processing tools, reconciliation against bank statements, and settlement charges. For most Indian course sellers, the all-in cost is **2.5–4% of revenue** when honestly accounted.

**What is the actual MDR for UPI in 2026?**

For person-to-merchant UPI transactions through bank-to-bank rails, the **regulatory MDR is 0%** per NPCI mandate. For prepaid payment instrument (PPI) backed UPI transactions above ₹2,000, an interchange fee of up to 1.1% applies. Card MDR typically ranges 1.5–2.5%. The "zero MDR" applies only to vanilla UPI P2M — every other payment instrument has its own rate, and gateway platforms layer their own service charges on top of all of them.

**What does Razorpay charge for UPI payments on online courses?**

Razorpay's standard merchant plan charges **2% per transaction for domestic UPI plus GST**, with no monthly subscription. Volume-based negotiated plans for high-volume merchants can reduce UPI fees to 0–1% but typically require ₹50 lakh+ annual volume. International cards are charged 3% plus ₹3 per transaction plus 18% GST. UPI Autopay carries an additional ₹3 mandate creation fee. Settlement is **T+2 on standard plan, T+1 on premium**.

**Which UPI gateway has the fastest settlement for course sellers?**

Most major UPI gateways offer T+2 settlement on standard plans and **T+1 on premium plans**. Cashfree was historically the fastest with T+1 default for many merchants. Razorpay offers Instant Settlement (within minutes) as a paid add-on at approximately 0.15% of settlement amount. On AllCoaching, payouts reach the educator's bank automatically with **no add-on fee**; timing follows the gateway's settlement cycle.

**Do I need a separate GST invoicing tool with my UPI gateway?**

**Yes if you use a standalone UPI gateway.** Razorpay, Cashfree, PhonePe Business, Paytm Business, and Instamojo all process payments but do not issue GST-compliant tax invoices to students with the educator's GSTIN, SAC code 999293, correct tax breakdown, and ITC-eligible format. Most educators end up using Tally, Zoho Books, or QuickBooks separately at **₹1,500–₹5,000 per month** for invoicing. AllCoaching lists every payment in the studio and lets you export the records, but it does not issue GST tax invoices or file returns — keep that with your accounting tool and CA.

**How do refunds work on UPI payments for online courses?**

UPI refunds reverse the original transaction back to the student's bank account, typically within **3–5 working days**. The refund itself is also zero-MDR for the merchant. However, refund management — tracking requests, ensuring partial refunds match the original split, generating credit notes for GST adjustment, maintaining the audit trail for Consumer Protection (E-Commerce) Rules 2020 compliance — is not automated by most standalone gateways. On AllCoaching, publish your refund policy on your academy and keep refund records with your accounts; GST credit notes stay with your CA.

**Can I use UPI Autopay for recurring course subscriptions?**

**Yes.** UPI Autopay was launched by NPCI in 2021 and is supported by Razorpay, Cashfree, PhonePe Business, and Paytm Business. The student authorises a recurring mandate (up to ₹15,000 per transaction without OTP since 2023; higher amounts require per-transaction OTP). Most gateways charge **₹3–₹5 per mandate creation** plus the standard UPI transaction fee. Check with your platform or gateway whether recurring UPI mandates are supported for your use case before you plan batch fees around them.

**How much does running a UPI payment stack actually cost a ₹10 lakh revenue educator?**

For a ₹10 lakh annual revenue educator on a standalone UPI gateway stack: gateway fees at 2% on UPI = **₹20,000**; GST invoicing software **₹18,000–₹60,000 per year**; reconciliation tool or accountant fees **₹15,000–₹50,000**; refund management time at 6–10 hours per month = **₹18,000–₹48,000**; bank charges **₹2,000–₹10,000**. Realistic all-in stack cost: **₹73,000–₹1,88,000 per year, or 7.3–18.8% of revenue**. On AllCoaching the platform fee is 0% commission on monthly plans (from ₹3,999 a month) or a fee per sale on yearly plans; gateway charges and GST work stay separate.

**How does AllCoaching's integrated UPI compare with a standalone gateway?**

They solve different jobs. A standalone gateway collects payments; you still need course delivery, access control and a website or app around it. **AllCoaching runs checkout through a gateway inside your own academy** — access on payment, automatic payouts, your own website and app — for 0% commission on every monthly plan (from ₹3,999 a month) or a 10%, 7.5% or 5% fee per sale on yearly plans. The gateway's own charges still apply, and GST invoicing stays with your CA. If a payment link is all you need, a standalone gateway is cheaper; if you want the whole academy under your brand, the integrated route is usually simpler.

**Which UPI payment tools are best suited for collecting fees from students online in India?**

For collecting student fees online in India, UPI is the most frictionless option, and the best setup is one where payment is built into the platform students already use to access your content, not a separate link you chase. Standalone UPI links and gateways work but add reconciliation and follow-up effort. AllCoaching has **UPI and card checkout built in with payment-to-access** to your bank, so fees are collected automatically when a student buys, the educator keeps 90–100%, and there is nothing to reconcile by hand.

Continue the argument

Companion pieces across the AllCoaching system — strategy, economics, infrastructure, and discovery.

[online tutor GST income tax india](https://allcoaching.in/blog/online-tutor-gst-income-tax-india) [white label coaching app development cost india](https://allcoaching.in/blog/white-label-coaching-app-development-cost-india) [affordable LMS for independent educators](https://allcoaching.in/blog/affordable-lms-for-independent-educators) [automated fee management software for teachers](https://allcoaching.in/blog/automated-fee-management-software-for-teachers) [spayee learnyst alternative india](https://allcoaching.in/blog/spayee-learnyst-alternative-india) [teachable thinkific alternative india](https://allcoaching.in/blog/teachable-thinkific-alternative-india) [paying for coaching app but not earning](https://allcoaching.in/blog/paying-for-coaching-app-but-not-earning)

Also see [Pricing](https://allcoaching.in/pricing) · [FAQ Hub](https://allcoaching.in/faq) · [Founder profile](https://allcoaching.in/author/amit-ratan)
