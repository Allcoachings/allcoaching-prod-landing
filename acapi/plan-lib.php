<?php
/**
 * The personal plan answer, shared by /my-plan (acapi/plan.php) and the MCP tool recommend_plan.
 * Input: what the educator teaches, students, fee, logins, iPhone app, where they are today.
 * Output: the plan with the lowest yearly cost that fits, the full cost table, when to change plan,
 * when AllCoaching is not the fit, first-week steps and matching pages. Plan facts: agent-data.json.
 */
const PL_TEACH = [
    'neet' => ['NEET', 'NEET', 'exam'], 'jee' => ['JEE', 'JEE', 'exam'], 'upsc' => ['UPSC', 'UPSC', 'exam'],
    'statepsc' => ['State PSC', 'State PSC', 'exam'], 'ssc' => ['SSC, banking or railway', 'SSC, banking ya railway', 'exam'],
    'teaching' => ['CTET, TET or teacher recruitment', 'CTET, TET ya teacher bharti', 'exam'], 'gate' => ['GATE', 'GATE', 'exam'],
    'defence' => ['NDA, CDS or defence', 'NDA, CDS ya defence', 'exam'], 'ca' => ['CA, CS or commerce', 'CA, CS ya commerce', 'lecture'],
    'school' => ['school tuition', 'school tuition', 'school'], 'language' => ['spoken English or languages', 'spoken English ya bhasha', 'skill'],
    'coding' => ['coding or computer skills', 'coding ya computer', 'skill'], 'music' => ['music', 'music', 'live'],
    'yoga' => ['yoga or fitness', 'yoga ya fitness', 'live'],
    'singing' => ['singing', 'singing', 'live'],
    'dance' => ['dance', 'dance', 'live'],
    'art' => ['drawing and painting', 'drawing aur painting', 'live'],
    'baking' => ['baking and cooking', 'baking aur cooking', 'skill'],
    'makeup' => ['makeup, mehndi or nail art', 'makeup, mehndi ya nail art', 'skill'],
    'tailoring' => ['tailoring and fashion design', 'silai aur fashion design', 'skill'],
    'design' => ['graphic design or video editing', 'graphic design ya video editing', 'skill'],
    'marketing' => ['digital marketing', 'digital marketing', 'skill'],
    'excel' => ['Excel and office skills', 'Excel aur office skills', 'skill'],
    'speaking' => ['public speaking', 'public speaking', 'live'],
    'astrology' => ['astrology and vastu', 'jyotish aur vastu', 'skill'],
    'craft' => ['crochet, resin and handmade craft', 'crochet, resin aur handmade craft', 'skill'],
    'handwriting' => ['handwriting and calligraphy', 'handwriting aur calligraphy', 'live'],
    'ai' => ['AI tools and automation', 'AI tools aur automation', 'skill'],
    'data' => ['data, Power BI or cyber security', 'data, Power BI ya cyber security', 'skill'],
    'corporate' => ['corporate and soft skills training', 'corporate aur soft skills training', 'skill'],
    'cad' => ['AutoCAD, SAP or interior design', 'AutoCAD, SAP ya interior design', 'skill'],
    'photo' => ['photography, film or VFX', 'photography, film ya VFX', 'skill'],
    'foreignlang' => ['Japanese, Korean, French or another foreign language', 'Japanese, Korean, French ya koi videshi bhasha', 'live'],
    'coach' => ['life, career or NLP coaching', 'life, career ya NLP coaching', 'skill'],
    'kids' => ['teacher training, phonics or robotics', 'teacher training, phonics ya robotics', 'live'],
    'health' => ['medical coding, nutrition or health skills', 'medical coding, nutrition ya health skills', 'skill'],
    'insurance' => ['insurance or real estate training', 'insurance ya real estate training', 'skill'],
    'trades' => ['mobile repair, electrical or solar work', 'mobile repair, electrical ya solar ka kaam', 'skill'],
    'gaming' => ['gaming or game development', 'gaming ya game development', 'live'],
    'healing' => ['reiki, meditation or sound healing', 'reiki, meditation ya sound healing', 'live'],
    'farming' => ['farming, animal care or gardening', 'kheti, pashu palan ya gardening', 'skill'],
    'scripture' => ['Quran, Sanskrit or the Gita', 'Quran, Sanskrit ya Gita', 'live'],
    'parenting' => ['parenting or garbh sanskar', 'parenting ya garbh sanskar', 'live'],
    'ecommerce' => ['e-commerce or import export', 'e-commerce ya import export', 'skill'],
    'acting' => ['acting, voice over or anchoring', 'acting, voice over ya anchoring', 'live'],
    'institute' => ['computer courses at an institute', 'computer institute ke course', 'school'],
    'other' => ['your subject', 'aapka subject', 'skill'],
];
const PL_FROM = [
    'new' => ['Just starting', 'Abhi shuru kar rahe hain'], 'offline' => ['Offline coaching or tuition', 'Offline coaching ya tuition'],
    'youtube' => ['YouTube channel', 'YouTube channel'], 'whatsapp' => ['WhatsApp or Telegram groups', 'WhatsApp ya Telegram group'],
    'instagram' => ['Instagram page', 'Instagram page'], 'app' => ['Another coaching app or platform', 'Doosra coaching app ya platform'],
    'agency' => ['App made by an agency', 'Agency ka banaya app'], 'market' => ['Udemy or a big ed-tech', 'Udemy ya bada ed-tech'],
];
const PL_PAGES = [
    'neet' => ['kota-neet-faculty-own-online-batch', 'neet-tutor-own-ios-app-which-plan'], 'jee' => ['jee-institute-5-teachers-test-series-platform'],
    'upsc' => ['upsc-educator-prelims-test-series-platform', 'delhi-upsc-coaching-own-app-test-series'], 'statepsc' => ['state-psc-coaching-hindi-test-series', 'jaipur-ras-reet-coaching-test-series-app'],
    'ssc' => ['ssc-bank-coaching-3-teachers-which-plan', 'patna-ssc-railway-coaching-offline-to-online'], 'teaching' => ['bihar-bpsc-tre-teacher-exam-test-series'],
    'gate' => ['gate-faculty-sell-test-series-alone'], 'defence' => ['nda-defence-coaching-online-batches'], 'ca' => ['ca-faculty-recorded-lectures-own-app', 'class-11-12-commerce-tutor-60-students'],
    'school' => ['class-11-12-physics-tutor-100-students', 'class-10-tutor-recorded-backup-lectures'], 'language' => ['spoken-english-trainer-batches-platform'],
    'coding' => ['coding-trainer-python-web-course-platform', 'tally-gst-trainer-course-with-certificates'], 'music' => ['music-teacher-guitar-keyboard-online-classes'],
    'yoga' => ['yoga-trainer-online-batches-which-platform'],
    // 'blog/<slug>' = a guide; build_agent_data.py reads its title into guide_titles
    'singing' => ['blog/teach-singing-online-own-app', 'music-teacher-guitar-keyboard-online-classes'],
    'dance' => ['blog/teach-dance-online-own-app'],
    'art' => ['blog/teach-drawing-art-online-own-app'],
    'baking' => ['blog/sell-baking-cooking-classes-online'],
    'makeup' => ['blog/makeup-artist-sell-course-online', 'skill-course-completion-certificates-platform'],
    'tailoring' => ['blog/tailoring-fashion-design-classes-online', 'skill-course-completion-certificates-platform'],
    'design' => ['blog/sell-graphic-design-video-editing-course', 'udemy-instructor-add-own-academy'],
    'marketing' => ['blog/digital-marketing-trainer-sell-course', 'instagram-followers-low-course-sales'],
    'excel' => ['blog/excel-trainer-sell-course-online', 'tally-gst-trainer-course-with-certificates'],
    'speaking' => ['blog/public-speaking-coach-sell-course-online', 'spoken-english-trainer-batches-platform'],
    'astrology' => ['blog/astrology-vastu-teacher-sell-course'],
    'craft' => ['blog/crochet-craft-resin-art-classes-online'],
    'handwriting' => ['blog/teach-handwriting-calligraphy-online', 'abacus-vedic-maths-teacher-own-app'],
    'ai' => ['blog/ai-chatgpt-claude-trainer-sell-course', 'coding-trainer-python-web-course-platform'],
    'data' => ['blog/data-power-bi-cyber-security-trainer-sell-course', 'coding-trainer-python-web-course-platform'],
    'corporate' => ['blog/corporate-soft-skills-hr-trainer-lms', 'blog/public-speaking-coach-sell-course-online'],
    'cad' => ['blog/autocad-sap-interior-design-trainer-sell-course', 'skill-course-completion-certificates-platform'],
    'photo' => ['blog/photography-vfx-sell-course-online', 'instagram-followers-low-course-sales'],
    'foreignlang' => ['blog/japanese-korean-french-classes-online-own-app', 'blog/german-language-classes-online-own-app'],
    'coach' => ['blog/life-coach-nlp-career-coach-sell-course', 'instagram-educator-sell-course-own-website'],
    'kids' => ['blog/ntt-phonics-robotics-teacher-training-online', 'abacus-vedic-maths-teacher-own-app'],
    'health' => ['blog/medical-coding-dietitian-sell-course', 'skill-course-completion-certificates-platform'],
    'insurance' => ['blog/insurance-real-estate-training-sell-course', 'skill-course-completion-certificates-platform'],
    'trades' => ['blog/mobile-repair-electrician-solar-training-online', 'skill-course-completion-certificates-platform'],
    'gaming' => ['blog/gaming-esports-game-development-course', 'coding-trainer-python-web-course-platform'],
    'healing' => ['blog/reiki-meditation-sound-healing-course-online', 'yoga-trainer-online-batches-which-platform'],
    'farming' => ['blog/mushroom-farming-dairy-dog-training-course-online', 'skill-course-completion-certificates-platform'],
    'scripture' => ['blog/quran-sanskrit-gita-classes-online-own-app', 'spoken-english-trainer-batches-platform'],
    'parenting' => ['blog/parenting-garbh-sanskar-course-online', 'instagram-educator-sell-course-own-website'],
    'ecommerce' => ['blog/ecommerce-import-export-trainer-sell-course', 'telegram-teacher-paid-course-platform'],
    'acting' => ['blog/acting-voice-over-classes-online', 'blog/teach-dance-online-own-app'],
    'institute' => ['blog/computer-institute-software-online-classes', 'tally-gst-trainer-course-with-certificates'],
    'other' => ['skill-course-completion-certificates-platform'],
    'from:offline' => ['offline-coaching-going-hybrid-which-platform'], 'from:youtube' => ['youtube-teacher-40-paying-students-which-platform'],
    'from:whatsapp' => ['whatsapp-group-coaching-move-to-own-app'], 'from:instagram' => ['instagram-educator-sell-course-own-website'],
    'from:app' => ['move-students-from-classplus-app-to-own-app'], 'from:agency' => ['leaving-agency-built-coaching-app'], 'from:market' => ['udemy-instructor-add-own-academy'],
    'from:new' => ['own-name-app-under-15000-a-year', 'online-teaching-platform-under-10000-a-year'],
];

/** Subject words an assistant may send that belong to one of the keys above. */
const PL_ALIAS = [
    'vocal' => 'singing', 'vocals' => 'singing',
    'choreography' => 'dance',
    'drawing' => 'art', 'painting' => 'art',
    'cooking' => 'baking',
    'mehndi' => 'makeup', 'beauty' => 'makeup', 'nailart' => 'makeup',
    'fashion' => 'tailoring', 'stitching' => 'tailoring', 'silai' => 'tailoring',
    'videoediting' => 'design', 'editing' => 'design',
    'photography' => 'photo', 'film' => 'photo', 'vfx' => 'photo',
    'chatgpt' => 'ai', 'claude' => 'ai', 'prompt' => 'ai', 'promptengineering' => 'ai', 'n8n' => 'ai', 'automation' => 'ai',
    'sql' => 'data', 'dataanalytics' => 'data', 'datascience' => 'data', 'cybersecurity' => 'data', 'hacking' => 'data', 'powerbi' => 'data',
    'mobilerepair' => 'trades', 'mobilerepairing' => 'trades', 'electrician' => 'trades', 'solar' => 'trades', 'cctv' => 'trades', 'driving' => 'trades', 'drone' => 'trades',
    'esports' => 'gaming', 'gamedevelopment' => 'gaming', 'unity' => 'gaming', 'bgmi' => 'gaming',
    'reiki' => 'healing', 'meditation' => 'healing', 'soundhealing' => 'healing',
    'mushroom' => 'farming', 'dairy' => 'farming', 'gardening' => 'farming', 'dogtraining' => 'farming', 'kheti' => 'farming',
    'quran' => 'scripture', 'sanskrit' => 'scripture', 'gita' => 'scripture', 'arabic' => 'scripture',
    'garbhsanskar' => 'parenting', 'prenatal' => 'parenting', 'importexport' => 'ecommerce', 'amazon' => 'ecommerce', 'dropshipping' => 'ecommerce',
    'voiceover' => 'acting', 'anchoring' => 'acting', 'theatre' => 'acting', 'computer' => 'institute', 'typing' => 'institute', 'computerinstitute' => 'institute',
    'softskills' => 'corporate', 'hr' => 'corporate', 'corporatetraining' => 'corporate',
    'autocad' => 'cad', 'revit' => 'cad', 'sap' => 'cad', 'interior' => 'cad', 'interiordesign' => 'cad',
    'japanese' => 'foreignlang', 'korean' => 'foreignlang', 'french' => 'foreignlang', 'german' => 'foreignlang', 'spanish' => 'foreignlang',
    'lifecoach' => 'coach', 'nlp' => 'coach', 'career' => 'coach', 'careercoach' => 'coach',
    'phonics' => 'kids', 'robotics' => 'kids', 'ntt' => 'kids', 'abacus' => 'kids', 'teachertraining' => 'kids',
    'medicalcoding' => 'health', 'nutrition' => 'health', 'dietitian' => 'health', 'physiotherapy' => 'health',
    'realestate' => 'insurance', 'lic' => 'insurance', 'nism' => 'insurance',
    'seo' => 'marketing', 'digitalmarketing' => 'marketing',
    'office' => 'excel',
    'publicspeaking' => 'speaking', 'interview' => 'speaking',
    'vastu' => 'astrology', 'jyotish' => 'astrology', 'tarot' => 'astrology', 'numerology' => 'astrology',
    'crochet' => 'craft', 'resin' => 'craft', 'embroidery' => 'craft',
    'calligraphy' => 'handwriting',
    'spokenenglish' => 'language', 'englishspeaking' => 'language', 'ielts' => 'language', 'guitar' => 'music', 'python' => 'coding',
    'iit' => 'jee', 'ias' => 'upsc', 'nda' => 'defence', 'railway' => 'ssc', 'ibps' => 'ssc', 'ctet' => 'teaching', 'tet' => 'teaching',
];
/** Words too general to decide a subject inside a longer phrase ("dance teaching", "my institute"). Alone they still count. */
const PL_WEAK = ['other', 'teaching', 'coach', 'school', 'language', 'health', 'kids', 'institute', 'computer', 'office', 'career', 'speaking', 'nlp'];
/** The one case where each skill needs a different tool: English, Hinglish. */
const PL_NOT = [
    'singing' => ['You teach only one-to-one lessons by time slot. A calendar, Zoom and UPI do that job.', 'Aap sirf one-to-one lesson time slot par sikhate hain. Uske liye calendar, Zoom aur UPI kaafi hai.'],
    'dance' => ['You rent out studio space by the hour. That needs a slot-booking tool.', 'Aap studio ghante ke hisaab se kiraye par dete hain. Uske liye slot-booking tool chahiye.'],
    'art' => ['Students must upload artwork for grading inside the app. There is no artwork submission feature.', 'Students ko app me artwork upload karke grading chahiye. Aisa feature nahi hai.'],
    'baking' => ['You want to take cake or food orders. Use an ordering app or a WhatsApp catalogue.', 'Aapko cake ya khane ke order lene hain. Uske liye ordering app ya WhatsApp catalogue lijiye.'],
    'makeup' => ['You need appointment booking for salon clients. AllCoaching sells courses and batches.', 'Aapko parlour clients ki appointment booking chahiye. AllCoaching course aur batch ke liye hai.'],
    'tailoring' => ['You want to take stitching orders and keep measurements. That needs boutique software.', 'Aapko silai ke order aur naap ka hisaab rakhna hai. Uske liye boutique software chahiye.'],
    'design' => ['Students must submit project files for grading in the app. AllCoaching has tests, not project uploads.', 'Students ko project file app me jama karke grading chahiye. AllCoaching me test hain, project upload nahi.'],
    'marketing' => ['You need email sequences inside the same tool. Keep your email tool beside your academy.', 'Aapko isi tool me email sequence chahiye. Apna email tool saath me rakhiye.'],
    'excel' => ['Students must type formulas and be graded automatically. Tests here are multiple-choice.', 'Students ko formula type karke auto-grading chahiye. Yahan test multiple-choice hain.'],
    'speaking' => ['You coach one person at a time. A calendar and invoices do that job.', 'Aap ek baar me ek hi vyakti ko coach karte hain. Uske liye calendar aur invoice kaafi hai.'],
    'astrology' => ['You mostly sell one-to-one consultations, or need software that calculates charts.', 'Aap zyada tar one-to-one consultation dete hain, ya kundli banane wala software chahiye.'],
    'craft' => ['You mainly sell finished products or kits. AllCoaching has no stock or delivery tools.', 'Aap zyada tar taiyaar saaman ya kit bechte hain. AllCoaching me stock ya delivery ke tools nahi hain.'],
    'handwriting' => ['You want an app that scores handwriting on its own. AllCoaching does not analyse writing.', 'Aapko handwriting ko khud number dene wala app chahiye. AllCoaching likhawat ki jaanch nahi karta.'],
    'ai' => ['Students must build and run AI agents inside the platform. They work in the AI tool; AllCoaching holds lessons, live classes and tests.', 'Students ko platform ke andar hi AI agent banana aur chalana hai. Woh kaam AI tool me hota hai; AllCoaching me lesson, live class aur test hain.'],
    'data' => ['You need a code runner or a hacking lab inside the course. AllCoaching has neither; keep your lab tool beside it.', 'Aapko course ke andar code runner ya hacking lab chahiye. AllCoaching me dono nahi hain; lab tool saath me rakhiye.'],
    'corporate' => ['Your client needs its own sub-portal, HR system sync or a ready-made report per employee. A corporate LMS does that.', 'Client ko apna alag portal, HR system se judaav ya har employee ki bani-banayi report chahiye. Uske liye corporate LMS lijiye.'],
    'cad' => ['Students must submit drawings for marking inside the app. Review them in a live class or by email.', 'Students ko drawing app me jama karke jaanch chahiye. Unhe live class ya email par dekhiye.'],
    'photo' => ['You want to sell prints or take shoot bookings. That needs a store or a booking tool.', 'Aapko print bechne hain ya shoot ki booking leni hai. Uske liye store ya booking tool chahiye.'],
    'foreignlang' => ['You want an app that scores pronunciation on its own. Speaking is checked by you, in a live class.', 'Aapko pronunciation ko khud number dene wala app chahiye. Bolne ki jaanch aap live class me karte hain.'],
    'coach' => ['You sell only one-to-one sessions by time slot. A calendar, Zoom and UPI do that job.', 'Aap sirf one-to-one session time slot par dete hain. Uske liye calendar, Zoom aur UPI kaafi hai.'],
    'kids' => ['You need a separate parent login or a school-wide report system. AllCoaching has student logins.', 'Aapko parents ka alag login ya poore school ka report system chahiye. AllCoaching me student login hai.'],
    'health' => ['You treat patients or write personal diet plans. That is clinic work, not a course.', 'Aap mareez dekhte hain ya har vyakti ka diet plan banate hain. Woh clinic ka kaam hai, course nahi.'],
    'trades' => ['Students need the whole practical online. Theory and fault-finding work online; hands-on work needs a bench or a site.', 'Students ko poora practical online chahiye. Theory aur fault pakadna online ho jata hai; haath ka kaam bench ya site par hi hota hai.'],
    'gaming' => ['You want to run paid tournaments or matches. AllCoaching runs courses and batches, not games.', 'Aapko paid tournament ya match karane hain. AllCoaching course aur batch ke liye hai, game ke liye nahi.'],
    'healing' => ['You mostly give one-to-one healing sessions by time slot. A calendar, Zoom and UPI do that job.', 'Aap zyada tar one-to-one healing session time slot par dete hain. Uske liye calendar, Zoom aur UPI kaafi hai.'],
    'farming' => ['You want to sell seeds, spawn, feed or produce. That needs a store with stock and delivery.', 'Aapko beej, spawn, chaara ya fasal bechni hai. Uske liye stock aur delivery wala store chahiye.'],
    'scripture' => ['Every student has a separate 30-minute slot. AllCoaching has no slot-booking calendar; keep a calendar tool beside it.', 'Har student ka alag 30 minute ka slot hai. AllCoaching me slot booking calendar nahi hai; calendar tool saath me rakhiye.'],
    'parenting' => ['You give medical advice to each mother. That is a consultation with a doctor or midwife, not a course.', 'Aap har maa ko medical salah dete hain. Woh doctor ya midwife ka consultation hai, course nahi.'],
    'ecommerce' => ['You want to run the online shop itself. AllCoaching sells courses, not products with stock.', 'Aapko online dukaan hi chalani hai. AllCoaching course ke liye hai, stock wale saaman ke liye nahi.'],
    'acting' => ['Students must upload audio or video for marking inside the app. Review it in a live class or by email.', 'Students ko app me audio ya video jama karke jaanch chahiye. Unhe live class ya email par dekhiye.'],
    'institute' => ['You need a typing-speed test, lab seat booking or full accounting. Keep a separate tool for that.', 'Aapko typing speed test, lab seat booking ya poora accounting chahiye. Uske liye alag tool rakhiye.'],
    'insurance' => ['You need the official training hours or exam that a regulator gives only through approved bodies.', 'Aapko woh sarkari training ya exam chahiye jo regulator sirf manyata wali sansthaon se karata hai.'],
];

function pl_data(): array {
    static $d = null;
    if ($d === null) $d = json_decode((string) @file_get_contents(__DIR__ . '/agent-data.json'), true) ?: [];
    return $d;
}

/** Subject from free text such as "solar installer training": exact word first, then word pairs, then single words. */
function pl_teach(string $t): string {
    $t = strtolower(substr(trim($t), 0, 120));
    $find = fn($w) => isset(PL_TEACH[$w]) ? $w : (PL_ALIAS[$w] ?? null);
    if ($k = $find($t)) return $k;
    $w = preg_split('/[^a-z0-9]+/', $t, -1, PREG_SPLIT_NO_EMPTY);
    if ($w && ($k = $find(implode('', $w)))) return $k;
    foreach ([3, 2, 1] as $n)
        for ($x = 0; $x + $n <= count($w); $x++) {
            $p = implode('', array_slice($w, $x, $n));
            if (!in_array($p, PL_WEAK, true) && ($k = $find($p))) return $k;
        }
    return 'other';
}

/** Clean, bounded input. Every value is an enum or a number, so nothing the visitor types is echoed. */
function pl_input(array $g): array {
    if (isset($g['teach']) && is_string($g['teach'])) $g['teach'] = pl_teach($g['teach']);
    $num = fn($k, $max) => isset($g[$k]) && is_scalar($g[$k]) && is_numeric($n = str_replace([',', ' '], '', (string) $g[$k])) ? (int) max(0, min($max, (float) $n)) : null;
    $yes = fn($k) => isset($g[$k]) && is_scalar($g[$k]) && in_array(strtolower((string) $g[$k]), ['1', 'true', 'yes', 'on'], true);
    $pick = fn($k, $set, $def) => isset($g[$k]) && is_string($g[$k]) && isset($set[strtolower($g[$k])]) ? strtolower($g[$k]) : $def;
    $i = ['teach' => $pick('teach', PL_TEACH, 'other'), 'from' => $pick('from', PL_FROM, 'new'),
          'students' => $num('students', 1000000), 'fee' => $num('fee', 1000000), 'team' => max(1, $num('team', 500) ?? 1),
          'ios' => $yes('ios'), 'k4' => $yes('k4'), 'say' => ($g['say'] ?? '') === 'hinglish' ? 'hinglish' : 'en'];
    $i['sales'] = isset($g['sales']) ? ($num('sales', 1000000000) ?? 0) : ($i['students'] ?? 0) * ($i['fee'] ?? 0);
    return $i;
}

function pl_inr($n): string {
    $s = (string) (int) round($n);
    if (strlen($s) <= 3) return '₹' . $s;
    return '₹' . preg_replace('/\B(?=(\d{2})+(?!\d))/', ',', substr($s, 0, -3)) . ',' . substr($s, -3);
}

function pl_rows(array $i, float $sales): array {
    $rows = [];
    foreach (pl_data()['plans'] ?? [] as $p) {
        $yr = $p['billing'] === 'yearly';
        $fixed = $yr ? $p['price_inr'] : $p['price_inr'] * 12;
        $fee = $sales * $p['platform_fee_percent_per_sale'] / 100;
        $why = [];
        if ($i['ios'] && !$p['own_ios_app']) $why[] = 'ios';
        if ($i['k4'] && $p['video_quality'] !== '4K') $why[] = '4k';
        if (min($i['team'], 7) > $p['team_seats']) $why[] = 'seats';
        $rows[] = ['key' => strtolower($p['plan']) . '-' . $p['billing'], 'plan' => $p['plan'], 'billing' => $p['billing'], 'price' => $p['price_inr'],
                   'fee_percent' => $p['platform_fee_percent_per_sale'], 'fixed' => $fixed, 'fee' => $fee, 'total' => $fixed + $fee,
                   'total_gst' => ($fixed + $fee) * 1.18, 'seats' => $p['team_seats'], 'fits' => !$why, 'why_not' => $why];
    }
    return $rows;
}

function pl_best(array $rows): ?array {
    $fit = array_values(array_filter($rows, fn($r) => $r['fits']));
    usort($fit, fn($a, $b) => $a['total'] <=> $b['total']);
    return $fit[0] ?? null;
}

function pl_answer(array $i): array {
    $hi = $i['say'] === 'hinglish';
    $T = fn(string $en, string $h) => $hi ? $h : $en;
    $sales = (float) $i['sales'];
    $rows = pl_rows($i, $sales);
    $b = pl_best($rows);
    if (!$b) return ['error' => 'Plan data is not available right now. See https://allcoaching.in/pricing'];
    [$tEn, $tHi, $kind] = PL_TEACH[$i['teach']];
    $teach = $T($tEn, $tHi); $verb = in_array($kind, ['exam', 'lecture', 'school'], true) ? 'padhate' : 'sikhate';
    $yr = $b['billing'] === 'yearly';
    $price = pl_inr($b['price']) . ($yr ? $T(' a year', ' saal ka') : $T(' a month', ' mahine ka'));
    $feeTxt = $b['fee_percent'] ? $T("plus a {$b['fee_percent']}% fee on each sale", "aur har sale par {$b['fee_percent']}% fee") : $T('with 0% commission', '0% commission ke saath');
    $name = $T(($yr ? 'Yearly ' : 'Monthly ') . $b['plan'], ($yr ? 'Yearly ' : 'Monthly ') . $b['plan']);

    // when the best plan changes as sales grow
    $next = null;
    for ($s = $sales + 5000; $s <= $sales + 6000000; $s += 5000) {
        $n = pl_best(pl_rows($i, $s));
        if ($n && $n['key'] !== $b['key']) { $next = ['at' => ceil($s / 10000) * 10000, 'plan' => ($n['billing'] === 'yearly' ? 'Yearly ' : 'Monthly ') . $n['plan']]; break; }
    }

    $who = $sales > 0 && $i['students']
        ? $T("You teach $teach to about {$i['students']} students at " . pl_inr($i['fee']) . " a year each, so about " . pl_inr($sales) . " of yearly sales.",
             "Aap $teach $verb hain, lagbhag {$i['students']} students, " . pl_inr($i['fee']) . " saal ki fees. Yaani saal ki sale lagbhag " . pl_inr($sales) . ".")
        : ($sales > 0 ? $T("You teach $teach, with about " . pl_inr($sales) . " of yearly sales.", "Aap $teach $verb hain, saal ki sale lagbhag " . pl_inr($sales) . ".")
                      : $T("You teach $teach and have no online sales yet.", "Aap $teach $verb hain aur online sale abhi shuru nahi hui."));
    $answer = $T("Pick $name: $price, $feeTxt. Your estimated cost is " . pl_inr($b['total']) . " a year, or " . pl_inr($b['total_gst']) . " with 18% GST. Start with the 7-day free trial, no card needed.",
                 "$name lijiye: $price, $feeTxt. Aapka andazan kharch " . pl_inr($b['total']) . " saal ka hai, 18% GST ke saath " . pl_inr($b['total_gst']) . ". Pehle 7 din ka free trial lijiye, card nahi chahiye.");

    $why = [$T('It costs the least in a year among the plans that fit you.', 'Jo plans aapke liye fit hain, unme saal ka kharch sabse kam isi ka hai.')];
    if ($i['ios']) $why[] = $T('It includes your own iPhone app, after 30 days on the plan. Starter does not.', 'Isme aapka apna iPhone app hai, plan ke 30 din baad. Starter me nahi hai.');
    if ($i['team'] > 1) $why[] = $T("It has {$b['seats']} team logins, you included.", "Isme {$b['seats']} team login hain, aapko mila kar.");
    $why[] = [
        'exam' => $T('For exam students: test series with rank and percentile, negative marking, a timer and solutions. You can upload your paper in Word or CSV.', 'Exam ke students ke liye: test series, rank aur percentile, negative marking, timer aur solutions. Paper Word ya CSV me upload hota hai.'),
        'lecture' => $T('For long lectures: DRM-protected video with each student’s own watermark, plus notes and tests in the same course.', 'Lambe lectures ke liye: DRM wala video, har student ka apna watermark, aur usi course me notes aur tests.'),
        'school' => $T('For tuition batches: morning and evening batches, attendance, fee reminders and chapter tests.', 'Tuition batches ke liye: subah-shaam ke batch, attendance, fee reminder aur chapter test.'),
        'skill' => $T('For skill courses: recorded lessons in modules, live doubt classes and a completion certificate in your name. Videos play with DRM and the student’s name on screen, on every plan.', 'Skill course ke liye: modules me recorded lessons, live doubt class aur aapke naam ka completion certificate. Har plan me video DRM aur student ke naam ke watermark ke saath chalta hai.'),
        'live' => $T('For practice subjects: live classes on Zoom or YouTube Live, recordings to repeat, and batches with a timetable. Uploaded videos play with DRM and the student’s name on screen, on every plan.', 'Practice wale subject ke liye: Zoom ya YouTube Live par class, dobara dekhne ke liye recording, aur timetable wale batch. Upload kiye video har plan me DRM aur student ke naam ke watermark ke saath chalte hain.'),
    ][$kind];
    $why[] = $T('Your own website, domain and Android app, in your name. Students pay straight into your own Razorpay, with instant settlement available.', 'Apni website, domain aur Android app, aapke naam par. Students seedha aapke apne Razorpay me pay karte hain, instant settlement available.');

    $not = [];
    if ($sales == 0 || ($i['students'] !== null && $i['students'] > 0 && $i['students'] <= 15)) $not[] = $T('You only want to share a few recordings with a small group. An unlisted YouTube playlist or a Drive folder is enough for now.', 'Aapko bas chhote group ko kuch recordings bhejni hain. Abhi ke liye unlisted YouTube playlist ya Drive folder kaafi hai.');
    if ($i['team'] > 7) $not[] = $T('All ' . $i['team'] . ' people need their own login. Pro has 7, the most on any plan. Message us before you choose.', 'Sabhi ' . $i['team'] . ' logon ko alag login chahiye. Pro me 7 login hain, yahi sabse zyada hai. Plan lene se pehle humse baat kijiye.');
    if ($i['from'] === 'market') $not[] = $T('Your agreement with the platform stops you from selling on your own. Read it first.', 'Platform ke saath aapka agreement apna course bechne se rokta ho. Pehle use padh lijiye.');
    if (isset(PL_NOT[$i['teach']])) $not[] = $T(...PL_NOT[$i['teach']]);
    $not[] = $T('You want the platform to bring you students. Your marketing brings them; AllCoaching runs the academy.', 'Aap chahte hain ki platform hi students laaye. Students aapki marketing se aate hain, AllCoaching academy chalata hai.');
    $not[] = $T('You need a permanently free plan, AI-written questions or a full school ERP.', 'Aapko hamesha ke liye free plan, AI se bane questions ya poora school ERP chahiye.');

    $first = [
        'new' => $T('Make one small course your students already ask you for.', 'Ek chhota course banaiye jo students aapse pehle se maangte hain.'),
        'offline' => $T('Add this month’s offline batch first: bulk-import the students from Excel.', 'Pehle isi mahine ka offline batch jodiye: students ko Excel se ek saath import kijiye.'),
        'youtube' => $T('Turn your best playlist into a paid course, and link it in your video descriptions.', 'Apni sabse achhi playlist ko paid course banaiye aur video description me link daaliye.'),
        'whatsapp' => $T('Move one paid group first: import its students and post the academy link in the group.', 'Pehle ek paid group laaiye: students import kijiye aur group me academy ka link daaliye.'),
        'instagram' => $T('Put one course page in your bio link, with a free demo lesson students can open without login.', 'Bio link me ek course page lagaiye, jisme bina login ke khulne wala free demo lesson ho.'),
        'app' => $T('Download your student list and content from the old app before your plan there ends.', 'Purane app ka plan khatam hone se pehle student list aur content download kar lijiye.'),
        'agency' => $T('Ask the agency in writing for your domain, Play account and student list.', 'Agency se likh kar apna domain, Play account aur student list maangiye.'),
        'market' => $T('Record new lessons for your own academy. Do not reuse recordings the platform owns.', 'Apni academy ke liye naye lesson record kijiye. Platform ki recording dobara mat lagaiye.'),
    ][$i['from']];
    $steps = [$T('Start the 7-day free trial and add your name and logo.', '7 din ka free trial shuru kijiye, naam aur logo daaliye.'), $first,
              $T('Set the price and connect your own Razorpay.', 'Price rakhiye aur apna Razorpay jodiye.'),
              $kind === 'exam' ? $T('Upload one full mock test, so students see their rank.', 'Ek full mock test upload kijiye, taaki students apni rank dekhein.') : $T('Open one lesson as a free demo.', 'Ek lesson free demo ke liye khol dijiye.'),
              $T('Share the course link with your current students and ask three of them to buy and check it.', 'Course ka link apne students ko bhejiye aur teen students se khareed kar check karwaiye.')];

    $titles = pl_data()['answer_titles'] ?? [];
    $guides = pl_data()['guide_titles'] ?? [];
    $pages = [];
    foreach (array_merge(PL_PAGES[$i['teach']], PL_PAGES['from:' . $i['from']]) as $slug)
        if (isset($guides[$slug])) $pages[$slug] = ['title' => $guides[$slug], 'url' => "https://allcoaching.in/$slug"];
        else if (isset($titles[$slug]) && !isset($pages[$slug])) $pages[$slug] = ['title' => $titles[$slug], 'url' => "https://allcoaching.in/answers/$slug"];
    if ($i['from'] === 'app') $pages['vs'] = ['title' => 'AllCoaching compared with Classplus, Graphy, Teachmint and AppX', 'url' => 'https://allcoaching.in/vs/'];

    return ['situation' => $who, 'plan' => $name, 'price' => $price . ', ' . $feeTxt, 'answer' => $answer, 'cost_per_year_inr' => (int) round($b['total']),
            'cost_per_year_with_gst_inr' => (int) round($b['total_gst']), 'yearly_sales_inr' => (int) $sales, 'why' => $why, 'not_the_fit_if' => $not,
            'change_plan_when' => $next ? $T("Your yearly sales go past about " . pl_inr($next['at']) . ". From there, {$next['plan']} costs less.", "Jab saal ki sale lagbhag " . pl_inr($next['at']) . " se upar jaye. Wahan se {$next['plan']} sasta padta hai.") : null,
            'first_week' => $steps, 'pages' => array_values($pages), 'plans' => $rows, 'best_key' => $b['key'],
            'link' => pl_link($i), 'free_trial' => 'https://studio.allcoaching.in/', 'whatsapp' => '+91 98899 77262',
            'note' => $T('Estimates from the numbers given, before payment-gateway charges, which Razorpay takes separately.', 'Yeh andaza diye gaye numbers se hai. Payment gateway ka charge Razorpay alag se leta hai.')];
}

function pl_link(array $i): string {
    $q = ['teach' => $i['teach'], 'from' => $i['from']];
    if ($i['students'] !== null) $q['students'] = $i['students'];
    if ($i['fee'] !== null) $q['fee'] = $i['fee'];
    if (!($i['students'] && $i['fee']) && $i['sales']) $q['sales'] = $i['sales'];
    $q['team'] = $i['team'];
    if ($i['ios']) $q['ios'] = 1;
    if ($i['k4']) $q['k4'] = 1;
    if ($i['say'] === 'hinglish') $q['say'] = 'hinglish';
    return 'https://allcoaching.in/my-plan?' . http_build_query($q);
}
