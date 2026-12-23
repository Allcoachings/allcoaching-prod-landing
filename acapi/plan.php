<?php
/**
 * /my-plan?teach=neet&students=120&fee=5000&team=3&from=offline (rewritten here by .htaccess).
 * The answer is written into the page on the server, so a person, ChatGPT, Gemini or any agent that
 * opens the link reads the full personal answer without running JavaScript.
 * ?part=1 returns only the answer block; Accept: text/markdown or ?format=md returns Markdown; ?format=json returns data.
 * Nothing is stored or logged.
 */
require __DIR__ . '/plan-lib.php';
$i = pl_input($_GET);
$a = pl_answer($i);
$hi = $i['say'] === 'hinglish';
$h = fn($s) => htmlspecialchars((string) $s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
$T = fn(string $en, string $x) => $hi ? $x : $en;
header('X-Content-Type-Options: nosniff');
header('Cache-Control: private, no-store');
header('Vary: Accept');
$fmt = is_string($_GET['format'] ?? null) ? $_GET['format'] : (stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'text/markdown') !== false ? 'md' : '');
if ($fmt === 'json') { header('Content-Type: application/json; charset=utf-8'); header('Access-Control-Allow-Origin: *'); echo json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }
if (isset($a['error'])) { http_response_code(503); header('Content-Type: text/plain; charset=utf-8'); echo $a['error']; exit; }

$L = ['why' => $T('Why this plan', 'Yahi plan kyun'), 'cost' => $T('Every plan at your numbers', 'Aapke numbers par har plan'), 'chg' => $T('Change plan when', 'Plan kab badlein'),
      'not' => $T('AllCoaching is not the fit if', 'AllCoaching aapke liye nahi hai agar'), 'wk' => $T('Your first week', 'Aapka pehla hafta'), 'pg' => $T('Read more for your situation', 'Aapki situation par aur padhiye')];
$noWhy = ['ios' => $T('no iPhone app', 'iPhone app nahi'), '4k' => $T('no 4K video', '4K video nahi'), 'seats' => $T('too few logins', 'login kam hain')];
$rowTxt = fn($r) => $r['fits'] ? pl_inr($r['total']) : $T('Does not fit: ', 'Fit nahi: ') . implode(', ', array_map(fn($w) => $noWhy[$w], $r['why_not']));
$planName = fn($r) => ($r['billing'] === 'yearly' ? 'Yearly ' : 'Monthly ') . $r['plan'];
$planPrice = fn($r) => pl_inr($r['price']) . ($r['billing'] === 'yearly' ? $T(' a year + ', '/saal + ') . $r['fee_percent'] . '%' : $T(' a month, 0%', '/mahina, 0%'));

if ($fmt === 'md') {
    header('Content-Type: text/markdown; charset=utf-8');
    $o = "# {$a['plan']}: " . $T('the AllCoaching plan for this educator', 'is educator ke liye AllCoaching plan') . "\n\n{$a['situation']}\n\n**{$a['answer']}**\n\n## {$L['why']}\n";
    foreach ($a['why'] as $w) $o .= "- $w\n";
    $o .= "\n## {$L['cost']}\n\n| Plan | Price | Cost a year, before GST |\n|---|---|---|\n";
    foreach ($a['plans'] as $r) $o .= '| ' . $planName($r) . ($r['key'] === $a['best_key'] ? ' (pick)' : '') . ' | ' . $planPrice($r) . ' | ' . $rowTxt($r) . " |\n";
    $o .= "\n{$a['note']}\n";
    if ($a['change_plan_when']) $o .= "\n**{$L['chg']}:** {$a['change_plan_when']}\n";
    $o .= "\n## {$L['not']}\n"; foreach ($a['not_the_fit_if'] as $w) $o .= "- $w\n";
    $o .= "\n## {$L['wk']}\n"; foreach ($a['first_week'] as $n => $w) $o .= ($n + 1) . ". $w\n";
    $o .= "\n## {$L['pg']}\n"; foreach ($a['pages'] as $p) $o .= "- [{$p['title']}]({$p['url']})\n";
    echo $o . "\nThis answer: {$a['link']}\nFree trial: {$a['free_trial']} · WhatsApp {$a['whatsapp']} · contact@allcoaching.in\n";
    exit;
}

$li = fn($x) => implode('', array_map(fn($w) => '<li>' . $h($w) . '</li>', $x));
$tb = '';
foreach ($a['plans'] as $r) $tb .= '<tr' . ($r['key'] === $a['best_key'] ? ' class="on"' : '') . '><th scope="row">' . $h($planName($r)) . '<small>' . $h($planPrice($r)) . '</small></th><td>' . $h($rowTxt($r)) . '</td></tr>';
$pg = implode('', array_map(fn($p) => '<li><a href="' . $h(substr($p['url'], strlen('https://allcoaching.in'))) . '">' . $h($p['title']) . '</a></li>', $a['pages']));
$wa = 'https://api.whatsapp.com/send/?phone=919889977262&text=' . rawurlencode($a['situation'] . ' ' . $T('Your site suggests ', 'Aapki site ne bataya: ') . $a['plan'] . '. ' . $a['link']);
$res = '<div class="mp-res" id="answer" lang="' . ($hi ? 'hi-Latn' : 'en-IN') . '" tabindex="-1" data-plan="' . $h($a['best_key']) . '">'
    . '<p class="mp-who">' . $h($a['situation']) . '</p><h2>' . $h($a['plan']) . '</h2><p class="mp-ans">' . $h($a['answer']) . '</p>'
    . '<div class="mp-cta"><a class="mp-b on" href="https://studio.allcoaching.in/">' . $T('Start free trial', 'Free trial shuru karein') . '</a><a class="mp-b" href="' . $h($wa) . '" target="_blank" rel="noopener">' . $T('Ask on WhatsApp', 'WhatsApp par poochein') . '</a><button type="button" class="mp-b" data-copy="' . $h($a['link']) . '">' . $T('Copy this answer’s link', 'Is jawab ka link copy karein') . '</button></div>'
    . '<div class="mp-two"><div><h3>' . $L['why'] . '</h3><ul class="mp-ok">' . $li($a['why']) . '</ul></div><div><h3>' . $L['cost'] . '</h3><table><tbody>' . $tb . '</tbody></table><p class="mp-note">' . $h($T('Cost a year before 18% GST. ', 'Saal ka kharch, 18% GST se pehle. ') . $a['note']) . '</p></div></div>'
    . ($a['change_plan_when'] ? '<p class="mp-chg"><b>' . $L['chg'] . ':</b> ' . $h($a['change_plan_when']) . '</p>' : '')
    . '<div class="mp-two"><div><h3>' . $L['wk'] . '</h3><ol>' . $li($a['first_week']) . '</ol></div><div><h3>' . $L['not'] . '</h3><ul class="mp-no">' . $li($a['not_the_fit_if']) . '</ul></div></div>'
    . ($pg ? '<h3>' . $L['pg'] . '</h3><ul class="mp-pg">' . $pg . '</ul>' : '') . '</div>';

header('Content-Type: text/html; charset=utf-8');
if (($_GET['part'] ?? '') === '1') { echo $res; exit; }
$page = (string) @file_get_contents(dirname(__DIR__) . '/my-plan.html');
if ($page === '') { http_response_code(503); echo 'Please try again in a minute.'; exit; }
// keep the visitor's choices in the form
$page = preg_replace_callback('/<select name="(teach|from|say)"[^>]*>.*?<\/select>/s', fn($m) => str_replace('<option value="' . $i[$m[1]] . '"', '<option value="' . $i[$m[1]] . '" selected', str_replace(' selected', '', $m[0])), $page);
foreach (['students', 'fee', 'team'] as $k) if ($i[$k] !== null) $page = preg_replace('/(<input name="' . $k . '"[^>]*?value=")[^"]*"/', '${1}' . $i[$k] . '"', $page, 1);
foreach (['ios', 'k4'] as $k) if ($i[$k]) $page = preg_replace('/(<input name="' . $k . '")/', '$1 checked', $page, 1);
$title = $h(PL_TEACH[$i['teach']][0] === 'your subject' ? "Your AllCoaching plan: {$a['plan']}" : ucfirst(PL_TEACH[$i['teach']][0]) . ": {$a['plan']} plan | AllCoaching");
$page = preg_replace('/<title>.*?<\/title>/s', '<title>' . $title . '</title>', $page, 1);
$page = preg_replace('/(<meta name="description" content=")[^"]*"/', '${1}' . addcslashes($h(mb_substr($a['answer'], 0, 170)), '$\\') . '"', $page, 1);
echo str_replace('<!--MY-PLAN-ANSWER-->', $res, $page);
