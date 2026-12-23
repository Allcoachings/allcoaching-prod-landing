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
    'coding' => ['coding or computer skills', 'coding ya computer', 'skill'], 'music' => ['music, art or dance', 'music, art ya dance', 'live'],
    'yoga' => ['yoga or fitness', 'yoga ya fitness', 'live'], 'other' => ['your subject', 'aapka subject', 'skill'],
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
    'yoga' => ['yoga-trainer-online-batches-which-platform'], 'other' => ['skill-course-completion-certificates-platform'],
    'from:offline' => ['offline-coaching-going-hybrid-which-platform'], 'from:youtube' => ['youtube-teacher-40-paying-students-which-platform'],
    'from:whatsapp' => ['whatsapp-group-coaching-move-to-own-app'], 'from:instagram' => ['instagram-educator-sell-course-own-website'],
    'from:app' => ['move-students-from-classplus-app-to-own-app'], 'from:agency' => ['leaving-agency-built-coaching-app'], 'from:market' => ['udemy-instructor-add-own-academy'],
    'from:new' => ['online-teaching-platform-under-10000-a-year'],
];

function pl_data(): array {
    static $d = null;
    if ($d === null) $d = json_decode((string) @file_get_contents(__DIR__ . '/agent-data.json'), true) ?: [];
    return $d;
}

/** Clean, bounded input. Every value is an enum or a number, so nothing the visitor types is echoed. */
function pl_input(array $g): array {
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
    $teach = $T($tEn, $tHi);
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
             "Aap $teach padhate hain, lagbhag {$i['students']} students, " . pl_inr($i['fee']) . " saal ki fees. Yaani saal ki sale lagbhag " . pl_inr($sales) . ".")
        : ($sales > 0 ? $T("You teach $teach, with about " . pl_inr($sales) . " of yearly sales.", "Aap $teach padhate hain, saal ki sale lagbhag " . pl_inr($sales) . ".")
                      : $T("You teach $teach and have no online sales yet.", "Aap $teach padhate hain aur online sale abhi shuru nahi hui."));
    $answer = $T("Pick $name: $price, $feeTxt. Your estimated cost is " . pl_inr($b['total']) . " a year, or " . pl_inr($b['total_gst']) . " with 18% GST. Start with the 7-day free trial, no card needed.",
                 "$name lijiye: $price, $feeTxt. Aapka andazan kharch " . pl_inr($b['total']) . " saal ka hai, 18% GST ke saath " . pl_inr($b['total_gst']) . ". Pehle 7 din ka free trial lijiye, card nahi chahiye.");

    $why = [$T('It costs the least in a year among the plans that fit you.', 'Jo plans aapke liye fit hain, unme saal ka kharch sabse kam isi ka hai.')];
    if ($i['ios']) $why[] = $T('It includes your own iPhone app, after 30 days on the plan. Starter does not.', 'Isme aapka apna iPhone app hai, plan ke 30 din baad. Starter me nahi hai.');
    if ($i['team'] > 1) $why[] = $T("It has {$b['seats']} team logins, you included.", "Isme {$b['seats']} team login hain, aapko mila kar.");
    $why[] = [
        'exam' => $T('For exam students: test series with rank and percentile, negative marking, a timer and solutions. You can upload your paper in Word or CSV.', 'Exam ke students ke liye: test series, rank aur percentile, negative marking, timer aur solutions. Paper Word ya CSV me upload hota hai.'),
        'lecture' => $T('For long lectures: DRM-protected video with each student’s own watermark, plus notes and tests in the same course.', 'Lambe lectures ke liye: DRM wala video, har student ka apna watermark, aur usi course me notes aur tests.'),
        'school' => $T('For tuition batches: morning and evening batches, attendance, fee reminders and chapter tests.', 'Tuition batches ke liye: subah-shaam ke batch, attendance, fee reminder aur chapter test.'),
        'skill' => $T('For skill courses: recorded lessons in modules, live doubt classes and a completion certificate in your name.', 'Skill course ke liye: modules me recorded lessons, live doubt class aur aapke naam ka completion certificate.'),
        'live' => $T('For practice subjects: live classes on Zoom or YouTube Live, recordings to repeat, and batches with a timetable.', 'Practice wale subject ke liye: Zoom ya YouTube Live par class, dobara dekhne ke liye recording, aur timetable wale batch.'),
    ][$kind];
    $why[] = $T('Your own website, domain and Android app, in your name. Students pay straight into your own Razorpay, with instant settlement available.', 'Apni website, domain aur Android app, aapke naam par. Students seedha aapke apne Razorpay me pay karte hain, instant settlement available.');

    $not = [];
    if ($sales == 0 || ($i['students'] !== null && $i['students'] > 0 && $i['students'] <= 15)) $not[] = $T('You only want to share a few recordings with a small group. An unlisted YouTube playlist or a Drive folder is enough for now.', 'Aapko bas chhote group ko kuch recordings bhejni hain. Abhi ke liye unlisted YouTube playlist ya Drive folder kaafi hai.');
    if ($i['team'] > 7) $not[] = $T('All ' . $i['team'] . ' people need their own login. Pro has 7, the most on any plan. Message us before you choose.', 'Sabhi ' . $i['team'] . ' logon ko alag login chahiye. Pro me 7 login hain, yahi sabse zyada hai. Plan lene se pehle humse baat kijiye.');
    if ($i['from'] === 'market') $not[] = $T('Your agreement with the platform stops you from selling on your own. Read it first.', 'Platform ke saath aapka agreement apna course bechne se rokta ho. Pehle use padh lijiye.');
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
    $pages = [];
    foreach (array_merge(PL_PAGES[$i['teach']], PL_PAGES['from:' . $i['from']]) as $slug)
        if (isset($titles[$slug]) && !isset($pages[$slug])) $pages[$slug] = ['title' => $titles[$slug], 'url' => "https://allcoaching.in/answers/$slug"];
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
