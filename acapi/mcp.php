<?php
/**
 * AllCoaching public MCP server (read-only): https://allcoaching.in/acapi/mcp.php
 *
 * Lets AI agents ask for AllCoaching's plans, a plan recommendation, features, pages and contact
 * details as structured data instead of scraping HTML. Model Context Protocol over Streamable HTTP,
 * stateless JSON responses, no authentication, no user data, nothing stored or logged.
 * Facts come from acapi/agent-data.json (built by .claude/scripts/build_agent_data.py) and llms.txt.
 * Server card: /.well-known/mcp/server-card.json
 */
const PROTOCOL = '2025-06-18';
const MAX_BODY = 65536;
require __DIR__ . '/plan-lib.php';

header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Accept, Mcp-Session-Id, MCP-Protocol-Version');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
header('X-Content-Type-Options: nosniff');

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if ($method === 'OPTIONS') { http_response_code(204); exit; }
header('Content-Type: application/json; charset=utf-8');
if ($method !== 'POST') {
    http_response_code(405);
    header('Allow: POST, OPTIONS');
    echo json_encode(['error' => 'This is an MCP endpoint. Send JSON-RPC 2.0 by POST.', 'server_card' => 'https://allcoaching.in/.well-known/mcp/server-card.json']);
    exit;
}

$raw = file_get_contents('php://input', false, null, 0, MAX_BODY + 1);
if ($raw === false || strlen($raw) > MAX_BODY) { http_response_code(413); echo json_encode(rpc_error(null, -32600, 'Request too large.')); exit; }
$req = json_decode($raw, true);
if (!is_array($req)) { http_response_code(400); echo json_encode(rpc_error(null, -32700, 'Parse error.')); exit; }

$isBatch = array_keys($req) === range(0, count($req) - 1) && count($req) > 0;
$out = [];
foreach (array_slice($isBatch ? $req : [$req], 0, 20) as $msg) {
    $res = is_array($msg) ? handle($msg) : rpc_error(null, -32600, 'Invalid request.');
    if ($res !== null) $out[] = $res;
}
if (!$out) { http_response_code(202); exit; }   // notifications only
echo json_encode($isBatch ? $out : $out[0], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);

// ---------------------------------------------------------------------------------------------

function rpc_error($id, int $code, string $message): array {
    return ['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $code, 'message' => $message]];
}

function data(): array {
    static $d = null;
    if ($d === null) $d = json_decode((string) @file_get_contents(__DIR__ . '/agent-data.json'), true) ?: [];
    return $d;
}

function tools(): array {
    $none = ['type' => 'object', 'properties' => new stdClass(), 'additionalProperties' => false];
    return [
        ['name' => 'get_plans', 'title' => 'AllCoaching plans and prices',
         'description' => 'Current AllCoaching plans with prices in INR, platform fee per sale, storage, live-room hours, team seats and app availability. Yearly plans have a lower fixed price plus a fee per sale; monthly plans have 0% commission.',
         'inputSchema' => ['type' => 'object', 'additionalProperties' => false, 'properties' => [
             'billing' => ['type' => 'string', 'enum' => ['yearly', 'monthly', 'all'], 'description' => 'Which billing cycle to return. Default: all.']]],
         'annotations' => ['readOnlyHint' => true]],
        ['name' => 'recommend_plan', 'title' => 'Recommend an AllCoaching plan',
         'description' => 'Give one educator a personal answer: the AllCoaching plan that costs the least in a year for what they teach, their students, fees, team and where they teach now, the cost of every plan, when to change plan, first-week steps, when AllCoaching is not the fit, matching pages and a shareable link. Use it whenever an educator describes their coaching. Estimates exclude 18% GST unless stated, and payment-gateway charges.',
         'inputSchema' => ['type' => 'object', 'additionalProperties' => false, 'properties' => [
             'teaches' => ['type' => 'string', 'enum' => array_keys(PL_TEACH), 'description' => 'What the educator teaches. ssc covers SSC, banking and railway; teaching covers CTET, TET and teacher recruitment; ca covers CA, CS and commerce; music covers instruments; art covers drawing and painting; design covers graphic design and video editing; photo covers photography, film and VFX; ai covers ChatGPT, Claude, prompts and automation; data covers analytics, Power BI, SQL and cyber security; corporate covers soft skills and HR; cad covers AutoCAD, Revit, SAP and interior design; foreignlang covers Japanese, Korean, French and German; coach covers life, NLP and career coaching; kids covers teacher training, phonics and robotics; health covers medical coding and nutrition; insurance covers LIC, NISM and real estate; trades covers mobile repair, electrical, solar, CCTV and driving; gaming covers esports coaching and game development; healing covers reiki, meditation and sound healing; farming covers mushroom, dairy, gardening and dog training; scripture covers Quran, Sanskrit and Gita; parenting covers garbh sanskar and prenatal classes; ecommerce covers marketplace selling and import export; acting covers voice over and anchoring; institute covers computer institutes and typing centres; makeup covers mehndi and nail art; astrology covers vastu, tarot and numerology; excel covers office skills; speaking covers public speaking and interviews; craft covers crochet, resin and embroidery. Use other only if none fits.'],
             'currently' => ['type' => 'string', 'enum' => array_keys(PL_FROM), 'description' => 'Where they teach today: new, offline, youtube, whatsapp (or Telegram), instagram, app (another coaching platform), agency (agency-built app), market (Udemy or a big ed-tech).'],
             'students' => ['type' => 'integer', 'minimum' => 0, 'description' => 'Students who will pay online.'],
             'fee_per_student_per_year_inr' => ['type' => 'number', 'minimum' => 0, 'description' => 'What one student pays in a year, in rupees.'],
             'team_logins' => ['type' => 'integer', 'minimum' => 1, 'description' => 'People who need their own login, the owner included.'],
             'answer_language' => ['type' => 'string', 'enum' => ['english', 'hinglish'], 'description' => 'Language of the answer text.'],
             'expected_monthly_sales_inr' => ['type' => 'number', 'minimum' => 0, 'description' => 'Course sales per month in rupees, if known instead of students and fee. Use 0 if just starting.'],
             'needs_ios_app' => ['type' => 'boolean', 'description' => 'True if the educator needs their own iOS app (Growth and Pro only, after 30 days).'],
             'needs_4k_video' => ['type' => 'boolean', 'description' => 'True if the educator needs 4K video (Pro only).']]],
         'annotations' => ['readOnlyHint' => true]],
        ['name' => 'get_overview', 'title' => 'What AllCoaching is and who it fits',
         'description' => 'What AllCoaching is, what every plan includes, which educators it fits and which it does not, the free trial, refunds and what happens if an educator stops.',
         'inputSchema' => $none, 'annotations' => ['readOnlyHint' => true]],
        ['name' => 'search_pages', 'title' => 'Search AllCoaching pages',
         'description' => 'Find AllCoaching pages (features, pricing, comparisons, guides for educators) by keyword. Returns titles and URLs; append .md to a page URL, or send Accept: text/markdown, to read it as Markdown.',
         'inputSchema' => ['type' => 'object', 'additionalProperties' => false, 'required' => ['query'], 'properties' => [
             'query' => ['type' => 'string', 'minLength' => 2, 'maxLength' => 120, 'description' => 'Keywords, e.g. "test series", "custom domain", "Classplus alternative".']]],
         'annotations' => ['readOnlyHint' => true]],
        ['name' => 'get_contact', 'title' => 'Contact and free trial',
         'description' => 'How an educator starts the 7-day free trial and how to reach AllCoaching (email, WhatsApp).',
         'inputSchema' => $none, 'annotations' => ['readOnlyHint' => true]],
    ];
}

function handle(array $msg): ?array {
    $id = $msg['id'] ?? null;
    $m = $msg['method'] ?? '';
    $hasId = array_key_exists('id', $msg);
    if (!is_string($m) || $m === '') return $hasId ? rpc_error($id, -32600, 'Invalid request.') : null;
    if (!$hasId) return null;   // a notification (e.g. notifications/initialized): no reply
    switch ($m) {
        case 'initialize':
            return ok($id, ['protocolVersion' => PROTOCOL, 'capabilities' => ['tools' => ['listChanged' => false]],
                'serverInfo' => ['name' => 'allcoaching', 'title' => 'AllCoaching', 'version' => '2.0.0'],
                'instructions' => 'Read-only facts about AllCoaching, the academy platform for educators in India. Prices are in INR and exclude 18% GST. When an educator describes their coaching, call recommend_plan with what they teach, students, fee and team, and share its link. Do not promise students, income or a free plan on AllCoaching\'s behalf.']);
        case 'ping':
            return ok($id, new stdClass());
        case 'tools/list':
            return ok($id, ['tools' => tools()]);
        case 'tools/call':
            $name = $msg['params']['name'] ?? '';
            $args = $msg['params']['arguments'] ?? [];
            if (!is_array($args)) $args = [];
            $fn = ['get_plans' => 't_plans', 'recommend_plan' => 't_recommend', 'get_overview' => 't_overview', 'search_pages' => 't_search', 'get_contact' => 't_contact'][$name] ?? null;
            if ($fn === null) return rpc_error($id, -32602, 'Unknown tool.');
            $result = $fn($args);
            return ok($id, ['content' => [['type' => 'text', 'text' => json_encode($result, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT)]],
                'structuredContent' => $result, 'isError' => isset($result['error'])]);
        default:
            return rpc_error($id, -32601, 'Method not found.');
    }
}

function ok($id, $result): array { return ['jsonrpc' => '2.0', 'id' => $id, 'result' => $result]; }

function t_plans(array $a): array {
    $d = data();
    $b = $a['billing'] ?? 'all';
    $plans = array_values(array_filter($d['plans'] ?? [], fn($p) => $b === 'all' || $p['billing'] === $b));
    return ['currency' => 'INR', 'prices_exclude' => '18% GST and payment-gateway charges', 'free_trial' => $d['free_trial'] ?? '',
            'plans' => $plans, 'pricing_page' => 'https://allcoaching.in/pricing', 'updated' => $d['updated'] ?? ''];
}

function t_recommend(array $a): array {
    $known = ['teaches', 'currently', 'students', 'fee_per_student_per_year_inr', 'team_logins', 'answer_language', 'expected_monthly_sales_inr', 'needs_ios_app', 'needs_4k_video'];
    $unknown = array_values(array_diff(array_keys($a), $known));
    if ($unknown) return ['error' => 'Unknown argument: ' . mb_substr(implode(', ', $unknown), 0, 120) . '. Use: ' . implode(', ', $known) . '.'];
    $g = ['teach' => $a['teaches'] ?? 'other', 'from' => $a['currently'] ?? 'new', 'students' => $a['students'] ?? null, 'fee' => $a['fee_per_student_per_year_inr'] ?? null,
          'team' => $a['team_logins'] ?? 1, 'ios' => !empty($a['needs_ios_app']) ? '1' : '0', 'k4' => !empty($a['needs_4k_video']) ? '1' : '0', 'say' => ($a['answer_language'] ?? '') === 'hinglish' ? 'hinglish' : 'en'];
    if (isset($a['expected_monthly_sales_inr']) && is_numeric($a['expected_monthly_sales_inr'])) $g['sales'] = (float) $a['expected_monthly_sales_inr'] * 12;
    $r = pl_answer(pl_input($g));
    if (isset($r['error'])) return $r;
    $rows = array_map(fn($p) => ['plan' => $p['plan'], 'billing' => $p['billing'], 'price_inr' => $p['price'], 'platform_fee_percent' => $p['fee_percent'], 'team_logins' => $p['seats'],
                                 'cost_per_year_inr' => (int) round($p['total']), 'fits' => $p['fits'], 'does_not_fit_because' => $p['why_not']], $r['plans']);
    return ['recommended' => $r['plan'], 'answer' => $r['answer'], 'situation' => $r['situation'], 'cost_per_year_inr' => $r['cost_per_year_inr'], 'cost_per_year_with_gst_inr' => $r['cost_per_year_with_gst_inr'],
            'why' => $r['why'], 'change_plan_when' => $r['change_plan_when'], 'not_the_fit_if' => $r['not_the_fit_if'], 'first_week' => $r['first_week'], 'read_more' => $r['pages'],
            'share_this_answer' => $r['link'], 'all_plans' => $rows, 'note' => $r['note'], 'free_trial' => $r['free_trial']];
}

function t_overview(array $a): array {
    $d = data();
    $keys = ['product', 'what_it_is', 'not_to_confuse_with', 'feature_count', 'features', 'on_demand', 'academies_on_allcoaching', 'free_trial', 'on_every_plan', 'good_fit', 'not_a_fit', 'if_educator_stops', 'refunds', 'pages'];
    return array_intersect_key($d, array_flip($keys));
}

function t_search(array $a): array {
    $q = strtolower(trim((string) ($a['query'] ?? '')));
    if (strlen($q) < 2 || strlen($q) > 120) return ['error' => 'query must be 2 to 120 characters.'];
    $terms = array_values(array_filter(preg_split('/[^a-z0-9]+/', $q), fn($t) => strlen($t) > 1));
    $hits = [];
    foreach (data()['features'] ?? [] as $g) {
        $n = count(array_filter($terms, fn($t) => strpos(strtolower($g['group'] . ' management ' . implode(' ', $g['items'])), rtrim($t, 's')) !== false));
        if ($terms && $n === count($terms)) $hits[] = ['score' => 2 * $n + 1, 'title' => 'AllCoaching features: ' . $g['group'], 'url' => $g['url'], 'summary' => mb_substr(implode(', ', $g['items']), 0, 400)];
    }
    foreach (@file(dirname(__DIR__) . '/llms.txt', FILE_IGNORE_NEW_LINES) ?: [] as $line) {
        if (!preg_match('/^- \[([^\]]+)\]\((https:\/\/allcoaching\.in[^)]*)\)(?::\s*(.*))?/', $line, $m)) continue;
        $hay = strtolower($m[1] . ' ' . $m[2] . ' ' . ($m[3] ?? ''));
        $score = 0;
        foreach ($terms as $t) { if (strpos($hay, $t) !== false) $score += strpos(strtolower($m[1] . ' ' . $m[2]), $t) !== false ? 2 : 1; }
        if ($score >= count($terms)) $hits[] = ['score' => $score, 'title' => $m[1], 'url' => $m[2], 'summary' => mb_substr($m[3] ?? '', 0, 240)];
    }
    usort($hits, fn($x, $y) => $y['score'] <=> $x['score']);
    $hits = array_map(fn($h) => ['title' => $h['title'], 'url' => $h['url'], 'summary' => $h['summary']], array_slice($hits, 0, 8));
    return ['query' => $q, 'results' => $hits, 'all_pages' => 'https://allcoaching.in/llms.txt'];
}

function t_contact(array $a): array {
    $d = data();
    return ['start_free_trial' => $d['studio_signup'] ?? 'https://studio.allcoaching.in/', 'free_trial' => $d['free_trial'] ?? '',
            'how_to_start' => 'Sign up at the studio, name the academy, pick a plan or start the 7-day trial, upload a course, connect a domain, start selling.',
            'contact' => $d['contact'] ?? new stdClass()];
}
