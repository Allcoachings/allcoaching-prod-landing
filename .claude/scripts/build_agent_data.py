#!/usr/bin/env python3
"""Write acapi/agent-data.json: the plan facts the MCP server (acapi/mcp.php) and WebMCP tools
(assets/webmcp.js) answer from. Plans come from x_plans.PLANS (copied from the studio's plan picker),
so there is one source. Run after any plan change:  python3 .claude/scripts/build_agent_data.py"""
import re, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import glob  # noqa
import x_everything  # noqa
import x_plans  # noqa: E402  (chdirs to the repo root)

def plan(bill, c):
    return {
        'plan': c['name'], 'billing': bill, 'price_inr': c['price'],
        'price_period': 'year' if bill == 'yearly' else 'month', 'gst': '18% extra',
        'platform_fee_percent_per_sale': c['fee'],
        'platform_fee_note': 'plus GST, charged only when a student pays' if c['fee'] else '0% commission: the educator keeps 100% of every sale',
        'video_storage': c['storage'], 'streaming_per_month': c['stream'], 'video_quality': c['video'],
        'builtin_live_room_hours_per_month': c['live'], 'team_seats': c['seats'],
        'ready_made_landing_pages': c['pages'],
        'own_android_app': True, 'own_ios_app': 'after 30 days on the plan' if c['ios'] else False,
        'best_for': c['blurb'],
    }

data = {
    'updated': time.strftime('%Y-%m-%d'),
    'product': 'AllCoaching',
    'what_it_is': 'The academy platform for educators in India. An educator builds their own online academy (LMS) themselves: a website on their own domain, their own Android app (iOS on Growth and Pro, after 30 days), courses, live classes, test series, notes and payments, under their own brand. Self-serve, like Shopify for coaching: no developer, no agency, no sales call.',
    'website': 'https://allcoaching.in', 'studio_signup': 'https://studio.allcoaching.in/',
    'free_trial': '7 days, full studio, no card needed. No free plan after the trial.',
    'plans': [plan(b, c) for b in ('yearly', 'monthly') for c in x_plans.PLANS[b]],
    'on_every_plan': [
        'Website on the educator\'s own domain (domain bought from any registrar; connecting is free)',
        'Own white-label Android app, published on the educator\'s own Google Play Console account',
        'Courses, recorded video with DRM protection, PDF notes, live classes',
        'Unlimited videos through YouTube and unlimited live classes on YouTube Live or Zoom',
        'Test series with all-India rank and percentile, anti-cheat screen lock in the app, random question order',
        'Leads management: website, landing page and app leads in one list, with calls, follow-ups, teammates and CSV',
        'Certificates, bulk student import, coupons',
        'Own Meta Pixel and Google Tag Manager; SEO settings; auto-built course pages with schema and checkout',
        'UPI, card and netbanking payments: students pay straight into the educator\'s own Razorpay, with instant settlement available',
        'No setup fee, no sales limit; storage can be extended on any plan',
    ],
    'not_to_confuse_with': 'AllCoaching (allcoaching.in, Prayagraj, India) is software for educators. It is not a coaching institute, and it is not related to the WordPress plugin AllCoach.',
    'feature_count': x_everything.TOTAL,
    'features': [{'group': n, 'url': 'https://allcoaching.in/features/' + (u if u.startswith('#') else '#everything'), 'items': i} for n, u, i in x_everything.EVERYTHING],
    'on_demand': {'note': 'Built for one academy on request, with scope and date agreed first. Not part of the standard plans.', 'items': [t for t, _ in x_everything.ON_DEMAND]},
    'academies_on_allcoaching': [{'name': 'NextGen IAS Delhi', 'teaches': 'UPSC and state PSC', 'website': 'app.nextgeniasdelhi.com'}, {'name': 'CHEMPSI', 'teaches': 'Chemistry, by Anupam Kumar', 'website': 'chempsi.com'}, {'name': 'Biology Lessons', 'teaches': 'Biology, by Dr. Subhash Nair', 'website': 'biolessons.in'}],
    'answer_titles': {j['slug']: j['title'] for j in sorted((json.load(open(p, encoding='utf-8')) for p in glob.glob('.claude/skills/academy-guide-blog/answers/*.json')), key=lambda j: j['order'])},
    # guides that acapi/plan-lib.php links as 'blog/<slug>'
    'guide_titles': {s: json.load(open('.claude/skills/academy-guide-blog/content/' + s[5:] + '.json', encoding='utf-8'))['title'] for s in re.findall(r"'(blog/[a-z0-9-]+)'", open('acapi/plan-lib.php', encoding='utf-8').read())},
    'good_fit': [
        'A teacher, tutor or coaching institute that wants its own branded website and app instead of teaching on someone else\'s platform',
        'An educator leaving an agency-built or white-label app because of commission, hidden charges or dependency on the builder',
        'Exam prep (JEE, NEET, UPSC, State PSC, SSC, banking, CA), school tuition, and skill and professional educators (languages, coding, Excel, digital marketing, design and video editing, music, singing, dance, drawing, baking, makeup and mehndi, tailoring, craft, astrology and vastu, public speaking, handwriting, yoga, trading)',
        'Someone who wants to set it up themselves the same day, without a developer or a sales call',
    ],
    'not_a_fit': [
        'Someone who needs a permanently free plan (there is a 7-day free trial, then paid plans)',
        'Someone who wants the platform to bring students: AllCoaching is software for the educator\'s own academy and does not promise students or income',
        'Someone who needs AI-generated questions or tests (not offered)',
        'A school that needs ERP features such as timetable, transport or payroll',
    ],
    'if_educator_stops': 'The academy goes offline at the end of the paid period; the educator has 30 days to export or come back; after that uploaded videos are deleted.',
    'refunds': 'No refunds on paid plans (the 7-day free trial is for evaluation); duplicate or failed payments are refunded.',
    'contact': {'email': 'contact@allcoaching.in', 'whatsapp': '+91 98899 77262', 'page': 'https://allcoaching.in/contact'},
    'pages': {'pricing': 'https://allcoaching.in/pricing', 'features': 'https://allcoaching.in/features/', 'faq': 'https://allcoaching.in/faq',
              'get_started': 'https://allcoaching.in/start', 'my_plan': 'https://allcoaching.in/my-plan', 'answers': 'https://allcoaching.in/answers/', 'all_pages': 'https://allcoaching.in/llms.txt'},
}
json.dump(data, open('acapi/agent-data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('acapi/agent-data.json written:', len(data['plans']), 'plans')
