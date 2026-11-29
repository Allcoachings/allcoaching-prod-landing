<?php
/**
 * Zoom app webhook forwarder: https://allcoaching.in/acapi/zoom-webhook.php
 *
 * Why it exists: the Zoom App Marketplace makes us verify every domain that
 * receives Zoom callbacks. The Django endpoint lives behind
 * allcoaching-admin.b-cdn.net, and b-cdn.net is Bunny's domain, which we can
 * never verify. Zoom posts here instead (allcoaching.in is ours) and this file
 * passes the request on to Django unchanged.
 *
 * Rules:
 *  - POST only, body up to 64 KB, forwarded byte-for-byte, because Django
 *    checks x-zm-signature (HMAC of "v0:{timestamp}:{body}") itself.
 *  - Only the Zoom signature headers and Content-Type are passed on.
 *  - Django's answer (status and JSON, including the endpoint.url_validation
 *    reply) is returned as is.
 *  - Nothing is logged or stored.
 */

const UPSTREAM = 'https://allcoaching-admin.b-cdn.net/zoom-app-webhook/';
const MAX_BODY = 65536;

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, private');
header('X-Robots-Tag: noindex');
header('X-Content-Type-Options: nosniff');

function out(int $code, string $message): void {
    http_response_code($code);
    echo json_encode(['detail' => $message]);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'POST') out(405, 'Method not allowed.');

$body = file_get_contents('php://input', false, null, 0, MAX_BODY + 1);
if ($body === false || $body === '') out(400, 'Empty body.');
if (strlen($body) > MAX_BODY) out(413, 'Body too large.');

$headers = ['Content-Type: application/json', 'Accept: application/json'];
foreach (['HTTP_X_ZM_SIGNATURE' => 'x-zm-signature', 'HTTP_X_ZM_REQUEST_TIMESTAMP' => 'x-zm-request-timestamp'] as $key => $name) {
    $v = $_SERVER[$key] ?? '';
    if ($v !== '' && preg_match('/^[A-Za-z0-9=:._\-]{1,200}$/', $v)) $headers[] = $name . ': ' . $v;
}

$ch = curl_init(UPSTREAM);
curl_setopt_array($ch, [
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_HEADER         => false,
    CURLOPT_CONNECTTIMEOUT => 8,
    CURLOPT_TIMEOUT        => 20,
    CURLOPT_USERAGENT      => 'Zoom Marketplace/1.0a (via allcoaching.in)',
    CURLOPT_CUSTOMREQUEST  => 'POST',
    CURLOPT_POSTFIELDS     => $body,
    CURLOPT_HTTPHEADER     => $headers,
]);
$resp = curl_exec($ch);
$code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

if ($resp === false || $code === 0) out(502, 'Upstream unreachable.');

http_response_code($code);
$trim = ltrim($resp);
if ($trim === '' || ($trim[0] !== '{' && $trim[0] !== '[')) {
    echo json_encode(['detail' => $code < 400 ? 'ok' : 'error']);
    exit;
}
echo $resp;
