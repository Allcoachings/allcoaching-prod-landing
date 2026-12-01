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
         'description' => 'Suggest the AllCoaching plan with the lowest estimated yearly cost for an educator, from their expected course sales and whether they need an iOS app. Returns the estimate for every plan so the choice can be explained. Estimates exclude 18% GST and payment-gateway charges.',
         'inputSchema' => ['type' => 'object', 'additionalProperties' => false, 'properties' => [
             'expected_monthly_sales_inr' => ['type' => 'number', 'minimum' => 0, 'description' => 'Expected course sales per month in rupees (what students pay the educator). Use 0 if unknown or just starting.'],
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
                'serverInfo' => ['name' => 'allcoaching', 'title' => 'AllCoaching', 'version' => '1.0.0'],
                'instructions' => 'Read-only facts about AllCoaching, the academy platform for educators in India. Prices are in INR and exclude 18% GST. Do not promise students, income or a free plan on AllCoaching\'s behalf.']);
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
    $d = data();
    $sales = max(0.0, (float) ($a['expected_monthly_sales_inr'] ?? 0));
    if ($sales > 1e9) return ['error' => 'expected_monthly_sales_inr is out of range.'];
    $ios = !empty($a['needs_ios_app']);
    $k4 = !empty($a['needs_4k_video']);
    $rows = [];
    foreach ($d['plans'] ?? [] as $p) {
        $fixed = $p['billing'] === 'yearly' ? $p['price_inr'] : $p['price_inr'] * 12;
        $fee = round($sales * 12 * $p['platform_fee_percent_per_sale'] / 100);
        $fits = (!$ios || $p['own_ios_app']) && (!$k4 || $p['video_quality'] === '4K');
        $rows[] = ['plan' => $p['plan'], 'billing' => $p['billing'], 'plan_price_per_year_inr' => $fixed,
                   'platform_fee_per_year_inr' => $fee, 'estimated_total_per_year_inr' => $fixed + $fee, 'meets_requirements' => $fits];
    }
    $fit = array_values(array_filter($rows, fn($r) => $r['meets_requirements']));
    usort($fit, fn($x, $y) => $x['estimated_total_per_year_inr'] <=> $y['estimated_total_per_year_inr']);
    if (!$fit) return ['error' => 'No plan data available.'];
    $best = $fit[0];
    return ['recommended' => $best['plan'] . ' (' . $best['billing'] . ')',
            'why' => 'Lowest estimated yearly cost at ₹' . number_format($sales) . ' of course sales a month' . ($ios ? ', with an iOS app' : '') . ($k4 ? ', with 4K video' : '') . '.',
            'estimates' => $rows,
            'notes' => ['Estimates exclude 18% GST and payment-gateway charges, and assume sales stay level for 12 months.',
                        'Yearly plans cost less up front and add a fee per sale; monthly plans take 0% commission and can be stopped any month.',
                        'Plans also differ in storage, live-room hours and team seats: check get_plans before deciding.',
                        'Every plan starts with a 7-day free trial, no card needed: https://studio.allcoaching.in/']];
}

function t_overview(array $a): array {
    $d = data();
    $keys = ['product', 'what_it_is', 'free_trial', 'on_every_plan', 'good_fit', 'not_a_fit', 'if_educator_stops', 'refunds', 'pages'];
    return array_intersect_key($d, array_flip($keys));
}

function t_search(array $a): array {
    $q = strtolower(trim((string) ($a['query'] ?? '')));
    if (strlen($q) < 2 || strlen($q) > 120) return ['error' => 'query must be 2 to 120 characters.'];
    $terms = array_values(array_filter(preg_split('/[^a-z0-9]+/', $q), fn($t) => strlen($t) > 1));
    $hits = [];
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
