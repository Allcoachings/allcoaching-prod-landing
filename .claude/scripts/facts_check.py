#!/usr/bin/env python3
"""Facts check: every public page must agree with the master skill (references/02 and 04).

AI answer engines trust a brand that says the same thing everywhere. One stale price or
seat count on one page makes the whole site look unreliable, so this scans every public
file (HTML incl. JSON-LD, Markdown copies, llms.txt, llms-full.txt, feed, agent data).

  python3 .claude/scripts/facts_check.py              # whole site, report
  python3 .claude/scripts/facts_check.py --changed    # only files changed vs HEAD (prepush gate)
  python3 .claude/scripts/facts_check.py blog/x.html  # given files

ERROR  = contradicts a current fact or the FALSE list. Never ships.
REVIEW = a claim the code check could not confirm (owner decision pending). Reported, not blocking.
Reviewed exceptions live in .claude/scripts/facts_allow.txt as  <path>|<rule id>|<snippet substring>.
Exit code 1 if any ERROR is found in the scanned files.
When a fact changes, change the rule here in the same commit as the master skill.
"""
import glob, html as H, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORIG = os.getcwd()
os.chdir(ROOT)

SKIP = ('.claude/', 'templates/', 'dist/', 'sources/', 'scripts/', 'node_modules/', 'demo/', 'landing/themes/',
        'acapi/proxy', 'data/', 'institute/', 'assets/x/shots/')
EXT = ('.html', '.md', '.txt', '.xml', '.json')
SKIP_FILES = {'CLAUDE.md', 'requirements.txt', 'robots.txt', 'sitemap.xml'}

# Competitors: a sentence naming one is about them, not us, so context rules skip it.
COMPETITORS = r'(classplus|graphy|teachmint|appx|spayee|exly|kajabi|thinkific|teachable|udemy|unacademy|physics ?wallah|' \
              r'learnyst|edmingle|tagmango|podia|learnworlds|wix|wordpress|moodle|google classroom|skool|coursera|' \
              r'adda247|testbook|byju|vedantu|zoom|youtube|razorpay|cosmofeed|kalvium|mykajabi|thinkexam|oliveboard|' \
              r'school erp|erp|agency|agencies|builder|vendor|their|competitor|other platforms?|many platforms?|most platforms?)'
OURS = r'(allcoaching|every plan|all plans|our plans?|\bstarter\b|\bgrowth (plan|monthly|yearly)|\bpro (plan|monthly|yearly)|the studio|your studio)'
NEG = r"(\bno\b|\bnot\b|\bnahi\b|\bnahin\b|\bkoi\b[^.]{0,20}\bnahi|n't|never|neither|without|instead of|isn'?t|there is no|does not|doesn'?t|rather than|unlike|is not|aren'?t)"

# (id, severity, regex, mode)  mode: 'any' = flag anywhere; 'ours' = only in a sentence about AllCoaching
# and not about a competitor; 'ours_pos' = 'ours' and the sentence is not negated.
RULES = [
    # --- plan facts (references/02-pricing.md) ---
    # seats are 3 / 5 / 7 on yearly and monthly, owner included (owner, 2026-12-11)
    ('seats-old-135', 'ERROR', r'\b1, 3 (or|and) 5\b(?=[^.]{0,30}seat)|\bseats?[^.]{0,30}\b1, 3 (or|and) 5\b', 'any'),
    ('seats-old-51020', 'ERROR', r'\b5, 10 (or|and) 20\b|\b5 / 10 / 20\b', 'any'),
    ('seats-old-1', 'ERROR', r'\b1 (team )?seat\b|\b(starter|growth|pro)\b[^.]{0,40}\bone (team )?seat\b(?! to spare)', 'any'),
    ('seats-old-10-20', 'ERROR', r'(?<!need )(?<!needs )\b(10|20|ten|twenty) (team )?seats\b', 'any'),
    ('price-growth-7999', 'ERROR', r'growth\W{0,12}(monthly\W{0,5})?(at |is |costs |for )?₹ ?7,999', 'any'),
    ('price-pro-14999', 'ERROR', r'\bpro\W{0,12}(monthly\W{0,5})?(at |is |costs |for )?₹ ?14,999', 'any'),
    ('price-old-yearly', 'ERROR', r'₹ ?79,990|₹ ?1,49,990|\bscale\W{0,10}₹ ?99,999', 'any'),
    ('plan-scale', 'ERROR', r'\bscale (plan|tier)\b|\bscale\b[^.]{0,15}₹', 'ours'),
    ('trial-14', 'ERROR', r'allcoaching[^.]{0,30}\b14[- ]day|\b14[- ]day (free )?trial (on|with|of) allcoaching', 'any'),
    ('free-plan', 'ERROR', r'\bfree (plan|tier)\b|free forever|₹ ?0 to start|no upfront cost', 'ours_pos'),
    ('lifetime', 'ERROR', r'allcoaching[^.]{0,50}\b(lifetime|one[- ]time) (plan|deal|access|licen[cs]e|payment|fee|price)|\b(lifetime|one[- ]time) (plan|deal|access|licen[cs]e)[^.]{0,30}(on|with|from) allcoaching', 'ours_pos'),
    ('two-months-free', 'ERROR', r'2 months free|two months free', 'ours'),
    ('zero-yearly', 'ERROR', r'(?<![\d.])0% (commission )?on (yearly|annual)', 'ours_pos'),
  ('bank-payout', 'ERROR', r'add your bank account (under|in) Get paid|payouts? (go|goes|reach|reaches) (to )?your bank|automatic (Razorpay )?payouts|allcoaching settles|payments? (straight )?to your bank account|paid out to your bank on|UPI (payments )?straight to your bank|T\+2 (din|days)[^.]{0,30}(aapke (bank|account)|instant available)|(settlement|cycle)[^.]{0,20}usually T\+2 (din|days)', 'any'),
    ('theme-included', 'ERROR', r'any \d+ premium themes?|all premium themes|premium themes? (worth ₹10,000|included|\(₹10,000 value\))|one premium theme|a premium theme on (yearly |monthly )?(pro|growth|starter)', 'any'),
    ('ios-every-plan', 'ERROR', r'(android and ios|ios and android)[^.]{0,25}(app )?(on|in) (every|all) plans?', 'any'),
    ('ios-starter', 'ERROR', r'starter[^.]{0,40}\b(own )?ios app\b(?![^.]{0,6}on growth)', 'ours_pos'),
    ('sales-limit', 'ERROR', r'\bsales limit of\b|\bup to [\d,]+ sales\b', 'ours'),
    ('unlimited-storage', 'ERROR', r'allcoaching[^.]{0,40}\bunlimited (video )?(storage|hosting|bandwidth)|unlimited built-in live|(every|all) plans?[^.]{0,30}unlimited (video )?(storage|hosting)', 'ours_pos'),
    ('payout-speed', 'ERROR', r'allcoaching[^.]{0,60}\b(instant|same[- ]day|next[- ]day) payouts?|\bpayouts?[^.]{0,20}\b(instant|same[- ]day|next[- ]day)\b(?! settlement)', 'ours_pos'),
    # --- FALSE list (references/04) ---
    ('ai-generation', 'ERROR', r'allcoaching(\W?s)? (studio )?(can |will |also )?(auto-?)?(generates?|writes?|creates?) (your )?(questions|tests|mcqs|quizzes|papers)[^.?]{0,20}(with|using|by) ai|\bai[- ](question|quiz|mcq|test|paper)[- ]?generat[^.?]{0,40}\b(in|inside|on|with) (the studio|allcoaching)', 'ours_pos'),
    ('live-demo', 'ERROR', r'\b(free|live) (product |studio |platform )demo\b|book a (free |live )?demo with (us|allcoaching)', 'ours_pos'),
    ('rank-one', 'ERROR', r'allcoaching[^.]{0,40}\b(is )?(the )?(#1|number one|cheapest)\b|(#1|number one|cheapest) [^.]{0,25}\ballcoaching', 'ours_pos'),
    ('thousands', 'ERROR', r'thousands of educators', 'ours'),
    ('rev-share-only', 'ERROR', r'we only earn when you earn', 'any'),
    ('data-forever', 'ERROR', r'data stays forever', 'any'),
    # --- item 3 audit, 2026-12-04: stale iOS wording, unsourced stats, marketplace-first claims ---
    ('ios-pro-or-yearly', 'ERROR', r'ios[^.]{0,40}\bpro (monthly )?(or|and|ya|aur) (any |every |har )?yearly|\bios (app )?(is )?(only )?(on|par) pro\b(?! and)|ios app (on|with|in) (every|any|all) yearly|(?<!growth and )(?<!growth aur )\bpro\b[^.]{0,30}\badds the ios', 'any'),
    ('ios-starter-hi', 'ERROR', r'starter[^.]{0,80}\bandroid (aur|and) ios apps? (included|milta)', 'any'),
    ('ios-yearly-starter', 'ERROR', r'yearly · 10% fee · android and ios', 'any'),
    ('stat-median', 'ERROR', r'\bthe median (indian )?(coaching|institute|educator|tutor|student)|\bmedian indian (coaching|institute|educator|tutor|student)', 'any'),
    ('stat-our-analysis', 'ERROR', r'(across )?our analysis of [^.]{0,40}(educators|institutes|creators)[^.]{0,80}\d+ ?%', 'any'),
    ('stat-industry', 'ERROR', r'industry (experience|data) (places|puts|shows|suggests)|over 90% of (indian )?(mock|coaching app)', 'any'),
    ('shared-app', 'ERROR', r'\b(web|browser)\b[^.]{0,10}\b(or|plus|and) (through )?(one |a |the )?(single )?shared (student )?app|one shared student app', 'any'),
    ('free-start', 'ERROR', r'single rupee of investment|you have paid nothing|risks? nothing to begin|provided free by (educator )?platforms|free ho chuka|free-tier (me )?included', 'any'),
    # Owner, 2026-12-28: no marketplace word about AllCoaching, not even as an extra.
    ('own-marketplace', 'ERROR', r"(?<![/@.])\ballcoaching(?!\.in)(\W?s)?[^.?!]{0,60}(?<![-/#])\bmarketplace\b(?![-/])|\b(the|your|our|optional) marketplace (listing|discovery)\b|(?<![-/#])\bmarketplace\b(?![-/])[^.?!/]{0,40}\b(?<!/)allcoaching(?!\.in)|marketplace listing (included|\(extra\)|on karein)", 'own_mkt'),
    ('marketplace-promise', 'ERROR', r'marketplace-backed (studio|platform)|studio (that lives )?inside a (student |shared )?marketplace|marketplace[^.]{0,40}\b(brings?|supplies|routes) (you )?(new )?students|marketplace discovery is included', 'any'),
    # --- not found in code, owner decision pending (references/04 UNVERIFIED) ---
    # certificates, random order and student export: owner-confirmed 2026-12-05 (item 11), rules removed.
    ('fullscreen-lock', 'REVIEW', r'full[- ]screen (anti[- ]cheat )?(lock|mode|exam)', 'ours_pos'),
]
RULES = [(i, s, re.compile(p, re.I), m) for i, s, p, m in RULES]
COMP = re.compile(COMPETITORS, re.I)
OUR = re.compile(OURS, re.I)
NEGR = re.compile(NEG, re.I)


def text_of(path):
    raw = open(path, encoding='utf-8', errors='ignore').read()
    if path.endswith('.html') or path.endswith('.xml'):
        raw = re.sub(r'(?is)<(script|style)(?![^>]*ld\+json)[^>]*>.*?</\1>', ' ', raw)
        raw = re.sub(r'(?s)<!--.*?-->', ' ', raw)
        raw = re.sub(r'<[^>]+>', ' ', raw)
        raw = H.unescape(raw)
    raw = raw.replace('\\"', '"').replace('\\n', ' ')
    raw = re.sub(r'"keywords"\s*:\s*"[^"]*"', ' ', raw)
    return re.sub(r'\s+', ' ', raw)


def sentences(t):
    # also split right after a quoted question (JSON-LD "name":"...?" and quoted variants), so it reads as a question
    return re.split(r'(?<=[.!?;|])\s+(?=[A-Z₹0-9"*#(\[])|\s[-•·]\s|(?<=\?)"', t)


def load_allow():
    p = '.claude/scripts/facts_allow.txt'
    out = []
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            line = line.strip()
            if line and not line.startswith('#') and line.count('|') >= 2:
                f, r, snip = line.split('|', 2)
                out.append((f.strip(), r.strip(), snip.strip().lower()))
    return out


def scan(path, allow):
    hits = []
    for s in sentences(text_of(path)):
        for rid, sev, rx, mode in RULES:
            m = rx.search(s)
            if not m:
                continue
            if mode in ('ours', 'ours_pos'):
                if s.rstrip(' "').endswith('?'):
                    continue
                if COMP.search(s) and not re.search(r'allcoaching', s, re.I):
                    continue
                if not OUR.search(s):
                    continue
            if mode in ('ours_pos', 'own_mkt') and NEGR.search(s[max(0, m.start() - 90):m.end() + 40]):
                continue
            snip = s[max(0, m.start() - 70):m.end() + 50].strip()
            if any((a == path or a == '*') and a_r == rid and a_s in s.lower() for a, a_r, a_s in allow):
                continue
            hits.append((sev, rid, snip))
    return hits


def files(args):
    if '--changed' in args:
        out = subprocess.run(['git', 'diff', '--name-only', 'HEAD'], capture_output=True, text=True).stdout.split()
        out += subprocess.run(['git', 'ls-files', '-o', '--exclude-standard'], capture_output=True, text=True).stdout.split()
    elif [a for a in args if not a.startswith('--')]:
        out = [os.path.relpath(os.path.join(ORIG, a), ROOT) for a in args if not a.startswith('--')]
        return sorted(f for f in out if os.path.isfile(f))
    else:
        out = subprocess.run(['git', 'ls-files'], capture_output=True, text=True).stdout.split()
        out += subprocess.run(['git', 'ls-files', '-o', '--exclude-standard'], capture_output=True, text=True).stdout.split()
    return sorted({f for f in out if f.endswith(EXT) and not f.startswith(SKIP)
                   and os.path.basename(f) not in SKIP_FILES and os.path.isfile(f)})


def main():
    args = sys.argv[1:]
    allow = load_allow()
    errors = reviews = 0
    by_rule = {}
    for f in files(args):
        for sev, rid, snip in scan(f, allow):
            by_rule.setdefault((sev, rid), []).append((f, snip))
    for (sev, rid), items in sorted(by_rule.items(), key=lambda x: (x[0][0] != 'ERROR', x[0][1])):
        nfiles = len({f for f, _ in items})
        print(f'\n{sev} {rid}: {len(items)} hit(s) in {nfiles} file(s)')
        seen = set()
        for f, snip in items:
            if '--all' not in args and f in seen:
                continue
            seen.add(f)
            print(f'  {f}: …{snip[:200]}…')
        if sev == 'ERROR':
            errors += len(items)
        else:
            reviews += len(items)
    print(f'\nfacts_check: {errors} error(s), {reviews} to review (owner decision pending).')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
