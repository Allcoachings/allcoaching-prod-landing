/*!
 * AllCoaching on-page checkout — sign up and buy a studio plan without leaving allcoaching.in.
 *
 * Drop-in: any page that loads this file turns every element with [data-checkout] into a
 * button that opens the checkout sheet. Optional attributes on the button:
 *   data-plan="starter|growth|pro"   preselect a plan
 *   data-where="hero"                where the click came from (tracking)
 * Optional page config, set BEFORE this script:
 *   window.AC_CHECKOUT = {
 *     page: 'lp_competitive',   // tracking page name
 *     variant: 'v1',            // tracking variant
 *     vertical: 'competitive',  // studio vertical id (competitive|entrance|school|skills)
 *     plan: 'starter',          // default plan
 *     coupon: '',               // activation code applied automatically (campaign offers)
 *     trial: true,              // offer the 7-day free trial next to buying
 *     trialFirst: true,         // free-trial pages: number, code, trial starts, studio
 *     plans: ['growth'],        // optional: only these plans can be bought (offer pages)
 *     bonus: ''                 // optional: extra line under the plan, e.g. a free theme
 *   };
 * URL overrides: ?plan=pro  ?code=OFFER50  ?ref=REFERRALCODE
 *
 * Flow: mobile + OTP → name + academy → plan → Razorpay → studio.
 * Every API call mirrors studio.allcoaching.in's own onboarding (same endpoints, same order,
 * same payloads), and every conversion event mirrors studio's dataLayer contract exactly:
 *   purchase_complete  (event_id = Razorpay payment id — the id the server CAPI Purchase uses)
 *   studio_signup_complete, sign_up, lead_complete (event_id = lead_id = educator id)
 *   start_trial, user_identified
 * so the GTM tags (Meta Pixel, Google Ads, GA4) keyed on them fire here unchanged.
 * Funnel steps go out as `lp_checkout` (step = open | otp_sent | otp_verified | details_saved |
 * payment_open | payment_dismissed | payment_retry | done | error).
 *
 * The page keeps working without this file: every [data-checkout] element is also a plain
 * link to studio.allcoaching.in.
 */
(function () {
  'use strict';
  if (window.__acCheckout) return;
  window.__acCheckout = 1;

  // ── config ──────────────────────────────────────────────────────────────
  // Set API_DIRECT to 'https://allcoaching-admin.b-cdn.net/v1/educator/' once the API allows
  // https://allcoaching.in in CORS; until then calls go through the same-origin PHP proxy.
  var API_DIRECT = '';
  var PROXY = '/acapi/proxy.php?p=';
  var STUDIO = 'https://studio.allcoaching.in/';
  // Loaded as a <script> from studio; it sets window.AC_HANDOFF_READY when studio can accept
  // a signed-in handoff. Until then the educator signs in to studio once more with an OTP.
  var HANDOFF_PROBE = 'https://studio.allcoaching.in/handoff-ready.js';
  var RZP_SRC = 'https://checkout.razorpay.com/v1/checkout.js';
  var SKEY = 'ac_ck_v1';

  var CFG = window.AC_CHECKOUT || {};
  var Q = new URLSearchParams(location.search);
  var PLANS = {
    starter: { key: 'starter', label: 'Starter', fee: 699900, keep: '90%', fee_pct: '10%', storage: '512 GB', video: '1080p', premium: false, meta: '512 GB · 1080p · own Android app' },
    growth:  { key: 'growth',  label: 'Growth',  fee: 1299900, keep: '92.5%', fee_pct: '7.5%', storage: '1 TB', video: '1080p', premium: false, meta: '1 TB · 1080p · own Android & iOS app (iOS after 30 days)' },
    pro:     { key: 'pro',     label: 'Pro',     fee: 2499900, keep: '95%', fee_pct: '5%', storage: '3 TB', video: '4K', premium: true, meta: '3 TB · 4K · Android & iOS app (iOS after 30 days) · premium theme' }
  };
  // Studio pricing (owner, 2026-10-29). This sheet sells the three yearly plans the studio backend sells.
  // Monthly plans (Starter ₹3,999, Growth ₹5,999, Pro ₹7,999 at 0% commission) are bought on studio by
  // autopay, so buttons with a monthly data-plan (starter_m, growth_m, pro_m) stay plain links to studio.
  var ORDER = ['starter', 'growth', 'pro'];
  var VERTICALS = ['competitive', 'entrance', 'school', 'skills'];
  // Offer pages can sell a subset of plans (AC_CHECKOUT.plans); ORDER stays the full ladder.
  var SHOWN = ORDER.filter(function (k) { return !(CFG.plans && CFG.plans.length) || CFG.plans.indexOf(k) >= 0; });
  if (!SHOWN.length) SHOWN = ORDER.slice();
  function validPlan(p) { return PLANS[p] && SHOWN.indexOf(p) >= 0 ? p : null; }
  // Pay-first pages (AC_CHECKOUT.payFirst): number, code, payment. The academy's name and
  // category are asked inside the studio afterwards (studio /welcome), not before paying.
  // Trial-first pages (AC_CHECKOUT.trialFirst): the same short sheet, but the code starts the
  // 7-day free trial and nothing is paid.
  var TRIAL_FIRST = !!CFG.trialFirst;
  var PAY_FIRST = !!CFG.payFirst || TRIAL_FIRST;
  var PAY_STEP = PAY_FIRST ? 2 : 3;
  var BONUS = String(CFG.bonus || '').slice(0, 120);

  var PAGE = CFG.page || ('lp' + location.pathname.replace(/[^a-z0-9]+/gi, '_'));
  var VARIANT = CFG.variant || 'v1';
  var VERTICAL = VERTICALS.indexOf(CFG.vertical) >= 0 ? CFG.vertical : '';
  var TRIAL_OK = CFG.trial !== false;
  var COUPON = (Q.get('code') || CFG.coupon || '').trim().toUpperCase().slice(0, 40);
  var REF = (Q.get('ref') || '').trim().slice(0, 60);
  try { if (REF) localStorage.setItem('ac_ref', REF); else REF = localStorage.getItem('ac_ref') || ''; } catch (e) {}

  // ── state ───────────────────────────────────────────────────────────────
  var S = load() || {};
  S.plan = validPlan(Q.get('plan')) || validPlan(S.plan) || validPlan(CFG.plan) || SHOWN[0];
  var quote = null;          // server coupon quote for the selected plan
  var busy = false;
  var countdownTimer = null;

  function save() {
    try {
      sessionStorage.setItem(SKEY, JSON.stringify({
        step: S.step, phone: S.phone, token: S.token, auth: S.auth, isNew: S.isNew,
        name: S.name, academy: S.academy, plan: S.plan, saved: S.saved, tried: S.tried, trialOk: S.trialOk
      }));
    } catch (e) {}
  }
  function load() { try { return JSON.parse(sessionStorage.getItem(SKEY) || 'null'); } catch (e) { return null; } }
  function clearSaved() { try { sessionStorage.removeItem(SKEY); } catch (e) {} }

  // ── helpers ─────────────────────────────────────────────────────────────
  function gb(bytes) { var g = bytes / 1073741824; return g >= 1024 ? (Math.round(g / 102.4) / 10) + ' TB' : Math.round(g) + ' GB'; }
  function rs(paise) { return '₹' + Math.round(paise / 100).toLocaleString('en-IN'); }
  function rsx(paise) { return '₹' + (paise / 100).toLocaleString('en-IN', paise % 100 ? { minimumFractionDigits: 2, maximumFractionDigits: 2 } : {}); }
  function gstOf(paise) { return Math.round(paise * 0.18); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function uuid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return 'id-' + Date.now() + '-' + Math.random().toString(16).slice(2);
  }
  function b64url(str) {
    var b = btoa(unescape(encodeURIComponent(str)));
    return b.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }

  function msgOf(j, fallback) {
    if (!j || typeof j !== 'object') return fallback;
    if (typeof j.message === 'string' && j.message) return j.message;
    if (j.errors && typeof j.errors === 'object') {
      for (var k in j.errors) {
        var v = j.errors[k];
        if (Array.isArray(v) && v.length) return String(v[0]);
        if (typeof v === 'string' && v) return v;
      }
    }
    if (typeof j.detail === 'string' && j.detail) return j.detail;
    if (typeof j.error === 'string' && j.error) return j.error;
    return fallback;
  }

  // One request helper for every endpoint. Resolves with the parsed JSON, or throws an
  // Error carrying the server's own message and HTTP status.
  function api(path, body, fallbackMsg) {
    var direct = !!API_DIRECT;
    var url = direct ? API_DIRECT + path : PROXY + encodeURIComponent(path);
    var isGet = body === undefined;
    var method = isGet ? 'GET' : (direct && path === 'login/update' ? 'PATCH' : 'POST');
    var headers = { 'Accept': 'application/json' };
    var payload;
    if (!isGet) {
      if (direct && path === 'login/update') {
        payload = new FormData();
        Object.keys(body).forEach(function (k) {
          var v = body[k];
          if (v == null || v === '') return;
          payload.append(k, typeof v === 'object' ? JSON.stringify(v) : String(v));
        });
      } else {
        headers['Content-Type'] = 'application/json';
        payload = JSON.stringify(body || {});
      }
    }
    if (S.token) {
      if (direct) headers['Authorization'] = 'Token ' + S.token;
      else headers['X-AC-Token'] = S.token;
    }
    return fetch(url, { method: method, headers: headers, body: payload, credentials: 'same-origin', cache: 'no-store' })
      .then(function (r) {
        return r.text().then(function (t) {
          var j = null;
          try { j = t ? JSON.parse(t) : null; } catch (e) {}
          if (!r.ok || (j && j.status === 'false')) {
            var err = new Error(msgOf(j, fallbackMsg || 'Something went wrong. Please try again.'));
            err.status = r.status;
            err.code = j && j.code;
            throw err;
          }
          return j || {};
        });
      }, function () {
        throw new Error('Please check your internet connection and try again.');
      });
  }

  // studio's studioLock.ts, line for line
  function hasLockInfo(i) { return i != null && ('onboarding_unlocked' in i || 'onboarding_free' in i || 'onboarding_paid' in i); }
  function isUnlocked(i) {
    if (i == null) return false;
    if (typeof i.onboarding_unlocked === 'boolean') return i.onboarding_unlocked;
    return !!(i.onboarding_free || i.onboarding_paid);
  }
  function isOnboarded(i) {
    if (i == null) return true;
    if (!i.plan) return false;
    return !hasLockInfo(i) || isUnlocked(i);
  }

  // ── tracking ────────────────────────────────────────────────────────────
  var dl = window.dataLayer = window.dataLayer || [];
  function firedGet() { try { return JSON.parse(localStorage.getItem('ac_ck_fired') || '{}'); } catch (e) { return {}; } }
  function once(key) {
    var f = firedGet();
    if (f[key]) return false;
    f[key] = Date.now();
    try { localStorage.setItem('ac_ck_fired', JSON.stringify(f)); } catch (e) {}
    return true;
  }
  // Last-touch ad attribution saved by /assets/attribution.js (+ this URL), as studio sends it.
  function attribution() {
    var out = {};
    try {
      var m = document.cookie.match(/(?:^|; )ac_attr=([^;]*)/);
      var st = m ? JSON.parse(decodeURIComponent(m[1])) : {};
      var src = st.last || st.first || {};
      Object.keys(src).forEach(function (k) { if (/^(utm_[a-z_]+|gclid|gbraid|wbraid|fbclid|twclid|msclkid)$/.test(k)) out[k] = src[k]; });
      if (st.first && st.first.lp) out.landing_page = st.first.lp;
    } catch (e) {}
    Q.forEach(function (v, k) { if (/^(utm_[a-z_]+|gclid|gbraid|wbraid|fbclid|twclid|msclkid)$/.test(k) && v) out[k] = v.slice(0, 200); });
    if (!out.landing_page) out.landing_page = location.pathname;
    return out;
  }
  // Where this educator first came from, for the CRM, in the shape studio sends it: the first
  // visit if it says anything, else the latest tagged one. It goes with the OTP check, where the
  // server reads it and keeps it once (login/update is multipart: a source sent there is dropped).
  function firstTouch() {
    var out = {};
    try {
      var m = document.cookie.match(/(?:^|; )ac_attr=([^;]*)/);
      var st = m ? JSON.parse(decodeURIComponent(m[1])) || {} : {};
      var says = function (t) { return !!t && Object.keys(t).some(function (k) { return k === 'ref' || /^utm_|clid$|braid$/.test(k); }); };
      var src = says(st.first) ? st.first : says(st.last) ? st.last : st.first || {};
      // The studio may have flattened the cookie: its own first touch, at the top level.
      if (!st.first && (st.utm_source || st.referrer || st.landing_page)) src = st;
      Object.keys(src).forEach(function (k) { if (/^(utm_(source|medium|campaign|content|term)|gclid|gbraid|wbraid|fbclid|referrer|landing_page|first_seen)$/.test(k)) out[k] = src[k]; });
      if (src.ref) out.referrer = src.ref;
      if (src.lp) out.landing_page = src.lp;
      if (src.ts) out.first_seen = new Date(src.ts).toISOString();
      if (st.vid) out.vid = st.vid;
    } catch (e) {}
    if (!Object.keys(out).length) out = attribution();   // cookies blocked: this page's own tags
    return out;
  }
  // Razorpay order amounts include 18% GST. Ad platforms get the ex-GST value plus a separate tax.
  function exGst(paise) {
    var gross = (paise || 0) / 100;
    var net = Math.round(gross / 1.18 * 100) / 100;
    return { value: net, tax: Math.round((gross - net) * 100) / 100 };
  }
  function push(ev, params) {
    var o = { event: ev };
    for (var k in params) if (params[k] !== undefined) o[k] = params[k];
    dl.push(o);
    return o;
  }
  function step(name, extra) {
    var p = { step: name, page: PAGE, page_variant: VARIANT, vertical: VERTICAL || undefined, plan: S.plan };
    for (var k in extra) p[k] = extra[k];
    push('lp_checkout', p);
  }
  function eduId() { var u = S.auth && S.auth.user; return u && u.id != null ? String(u.id) : (S.phone || undefined); }
  function eduEmail() { var u = S.auth && S.auth.user; return (u && u.email) || undefined; }
  function normPhone(raw) {
    var d = String(raw || '').replace(/\D/g, '');
    if (d.length === 10) d = '91' + d; else if (d.length === 11 && d.charAt(0) === '0') d = '91' + d.slice(1);
    return d;
  }
  // studio's acIdentify(): Meta Advanced Matching / Enhanced Conversions, pushed before conversions.
  var lastIdentity = '';
  function identify() {
    var u = (S.auth && S.auth.user) || {};
    var name = String(u.name || S.name || '').trim().split(/\s+/).filter(Boolean);
    var o = {
      external_id: u.id != null ? String(u.id) : '',
      em: u.email ? String(u.email).trim().toLowerCase() : '',
      ph: normPhone(u.phone || S.phone),
      fn: name.length ? name[0].toLowerCase() : '',
      ln: name.length > 1 ? name.slice(1).join(' ').toLowerCase() : '',
      country: 'in'
    };
    var out = {};
    Object.keys(o).forEach(function (k) { if (o[k]) out[k] = o[k]; });
    var key = JSON.stringify(out);
    if (key === lastIdentity) return;
    lastIdentity = key;
    out.event = 'user_identified';
    dl.push(out);
  }
  // Push the last conversion with a GTM callback so the redirect waits for the tags
  // (Meta Pixel, Ads, GA4) to send. Falls back to a timer if GTM is blocked or slow.
  function pushThen(ev, params, cb) {
    var done = false;
    function go() { if (!done) { done = true; cb(); } }
    var o = { event: ev, eventCallback: go, eventTimeout: 2500 };
    for (var k in params) if (params[k] !== undefined) o[k] = params[k];
    dl.push(o);
    setTimeout(go, window.google_tag_manager ? 3000 : 600);
  }

  // ── UI ──────────────────────────────────────────────────────────────────
  // Two panes: the plan the educator is buying on the left (price, what it includes and a
  // studio that sets itself up), the checkout on the right. On a phone the plan sits on top.
  var CSS = [
    '.ck-ov{position:fixed;inset:0;z-index:1000;background:rgba(6,9,36,.62);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);display:flex;align-items:center;justify-content:center;padding:24px;opacity:0;transition:opacity .25s}',
    '.ck-ov.on{opacity:1}',
    '.ck [hidden]{display:none!important}',
    '.ck{position:relative;width:100%;max-width:1020px;height:min(700px,calc(100dvh - 48px));display:grid;grid-template-columns:minmax(0,470px) minmax(0,1fr);background:#fff;border-radius:26px;overflow:hidden;box-shadow:0 50px 120px -40px rgba(6,9,36,.75),0 0 0 1px rgba(255,255,255,.06);font-family:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#14161F;transform:translateY(16px) scale(.985);transition:transform .3s cubic-bezier(.2,.8,.2,1)}',
    '.ck-ov.on .ck{transform:none}',
    '.ck-x{position:absolute;top:14px;right:14px;z-index:5;width:38px;height:38px;border:0;border-radius:12px;background:#F4F6FB;color:#4A5063;font-size:22px;line-height:1;cursor:pointer;transition:background .15s,color .15s}',
    '.ck-x:hover{background:#E8EDFF;color:#2B44FF}',

    // left: the plan
    '.ck-as{position:relative;isolation:isolate;overflow-x:hidden;overflow-y:auto;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.2) transparent;padding:26px 28px 22px;display:flex;flex-direction:column;gap:16px;color:#fff;background:radial-gradient(120% 70% at 0% 0%,#2236C9 0%,#0E1554 48%,#070A2A 100%)}',
    '.ck-as:before{content:"";position:absolute;inset:0;z-index:-1;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:28px 28px;-webkit-mask-image:radial-gradient(90% 60% at 20% 0%,#000 0%,transparent 75%);mask-image:radial-gradient(90% 60% at 20% 0%,#000 0%,transparent 75%)}',
    '.ck-as:after{content:"";position:absolute;z-index:-1;width:340px;height:340px;right:-140px;bottom:-120px;border-radius:50%;background:radial-gradient(closest-side,rgba(34,211,238,.28),transparent);pointer-events:none}',
    '.ck-brand{display:flex;align-items:center;gap:10px}',
    '.ck-brand img{width:30px;height:30px;border-radius:50%;background:#fff}',
    '.ck-brand b{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;font-size:23px;letter-spacing:-.3px}',
    '.ck-brand span{margin-left:auto;font:700 10.5px/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.6);border:1px solid rgba(255,255,255,.18);border-radius:99px;padding:6px 10px}',
    '.ck-pills{display:flex;gap:4px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:4px;margin-top:6px}',
    '.ck-pill{position:relative;flex:1;border:0;background:transparent;color:rgba(255,255,255,.72);font:600 14px/1 "Inter",system-ui,sans-serif;padding:11px 6px;border-radius:10px;cursor:pointer;transition:background .2s,color .2s}',
    '.ck-pill:hover{color:#fff}',
    '.ck-pills.one .ck-pill{text-align:center;cursor:default}',
    '.ck-pill.on{background:#fff;color:#0A0F3D;box-shadow:0 8px 20px -8px rgba(0,0,0,.5)}',
    '.ck-pill i{position:absolute;top:-10px;left:50%;transform:translateX(-50%);font:700 9px/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;white-space:nowrap;color:#fff;background:linear-gradient(90deg,#06B6D4,#2B44FF);padding:4px 7px;border-radius:99px}',
    '.ck-price{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}',
    '.ck-price .amt{font-size:46px;font-weight:700;letter-spacing:-.035em;line-height:1}',
    '.ck-price .per{font-size:14px;color:rgba(255,255,255,.62)}',
    '.ck-keep{display:inline-flex;align-items:center;gap:8px;align-self:flex-start;margin-top:-6px;font-size:13.5px;color:#A5F3FC;background:rgba(34,211,238,.1);border:1px solid rgba(34,211,238,.32);border-radius:99px;padding:6px 12px}',
    '.ck-keep b{color:#fff}',
    '.ck-hl{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}',
    '.ck-hl div{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);border-radius:12px;padding:10px 11px}',
    '.ck-hl b{display:block;font-size:16px;letter-spacing:-.01em}',
    '.ck-hl small{display:block;font-size:11.5px;color:rgba(255,255,255,.58);margin-top:2px;line-height:1.3}',
    '.ck-prem{display:flex;align-items:center;gap:8px;font-size:13px;color:#FDE68A;margin-top:-6px}',
    '.ck-sa{flex:none}',
    '.ck-sa-l{display:flex;align-items:center;gap:8px;font:700 10.5px/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.6);margin:0 0 -6px}',
    '.ck-sa-l i{width:7px;height:7px;border-radius:50%;background:#22C55E;box-shadow:0 0 0 3px rgba(34,197,94,.25)}',
    '.ck-inc{border-top:1px solid rgba(255,255,255,.1);padding-top:16px}',
    '.ck-inc summary{list-style:none;cursor:pointer;font:700 11px/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.6);display:flex;justify-content:space-between;align-items:center}',
    '.ck-inc summary::-webkit-details-marker{display:none}',
    '.ck-inc summary em{font-style:normal;color:#A5B4FF}',
    '.ck-inc ul{list-style:none;margin:14px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}',
    '.ck-inc li{display:flex;gap:10px;align-items:flex-start;min-width:0;animation:ckin .5s both}',
    '.ck-inc .ic{flex:none;width:28px;height:28px;border-radius:8px;display:grid;place-items:center;background:rgba(43,68,255,.32);border:1px solid rgba(165,180,255,.25);color:#C7D2FE}',
    '.ck-inc .ic svg{width:16px;height:16px}',
    '.ck-inc b{display:block;font-size:13.5px;font-weight:600;line-height:1.25}',
    '.ck-inc small{display:block;font-size:12px;color:rgba(255,255,255,.6);line-height:1.35;margin-top:1px}',
    '@keyframes ckin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}',

    // right: the checkout
    '.ck-main{display:flex;flex-direction:column;min-height:0;min-width:0}',
    '.ck-hd{display:flex;align-items:center;gap:12px;padding:20px 64px 16px 34px;border-bottom:1px solid #EEF0F6}',
    '.ck-steps{display:flex;align-items:center;gap:8px;font-size:12.5px;font-weight:600;color:#A0A6B8;flex-wrap:wrap}',
    '.ck-steps span{display:flex;align-items:center;gap:7px}',
    '.ck-steps i{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:11.5px;background:#EEF0F6;color:#7A8094;transition:all .25s}',
    '.ck-steps span.on{color:#14161F}.ck-steps span.on i{background:#2B44FF;color:#fff;box-shadow:0 0 0 4px rgba(43,68,255,.14)}',
    '.ck-steps span.done{color:#4A5063}.ck-steps span.done i{background:#16A34A;color:#fff}',
    '.ck-steps b{width:22px;height:1.5px;background:#E1E4EE;border-radius:2px}',
    '.ck-bd{flex:1;overflow:auto;padding:32px 34px 24px}',
    '.ck-bd>*{animation:ckin .35s both}',
    '.ck-ft{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;padding:13px 34px 16px;border-top:1px solid #EEF0F6;font-size:12px;color:#7A8094}',
    '.ck-ft span{display:flex;align-items:center;gap:6px}',
    '.ck-ft svg{width:14px;height:14px;color:#16A34A}',
    '.ck h3{font-size:27px;line-height:1.15;letter-spacing:-.03em;margin:0 0 8px;font-weight:700}',
    '.ck .sub{font-size:15px;color:#4A5063;margin:0 0 22px;line-height:1.55}',
    '.ck label.l{display:block;font-size:13.5px;font-weight:600;margin:0 0 8px}',
    '.ck-in{display:flex;align-items:center;border:1.5px solid #DADDE8;border-radius:14px;background:#fff;transition:border-color .15s,box-shadow .15s;margin-bottom:16px}',
    '.ck-in:focus-within{border-color:#2B44FF;box-shadow:0 0 0 4px rgba(43,68,255,.13)}',
    '.ck-in span{padding:0 4px 0 16px;font-weight:600;color:#4A5063}',
    '.ck-in input{flex:1;min-width:0;border:0;outline:0;background:transparent;padding:16px;font:500 17px/1.2 "Inter",system-ui,sans-serif;color:#14161F}',
    '.ck-in input.otp{letter-spacing:.55em;font-size:24px;text-align:center;font-family:"JetBrains Mono",ui-monospace,monospace}',
    '.ck-btn{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:56px;border:0;border-radius:14px;background:linear-gradient(180deg,#3B54FF,#2B44FF);color:#fff;font:600 16.5px/1.2 "Inter",system-ui,sans-serif;cursor:pointer;box-shadow:0 16px 34px -14px rgba(43,68,255,.75),inset 0 1px 0 rgba(255,255,255,.2);transition:transform .15s,box-shadow .2s,background .2s}',
    '.ck-btn:hover{transform:translateY(-1px);box-shadow:0 20px 40px -14px rgba(43,68,255,.8),inset 0 1px 0 rgba(255,255,255,.2)}',
    '.ck-btn[disabled]{background:#A9B4FF;box-shadow:none;cursor:not-allowed;transform:none}',
    '.ck-btn.sec{background:#fff;color:#2B44FF;border:1.5px solid #D5DBFF;box-shadow:none;min-height:50px;font-size:15px;margin-top:10px}',
    '.ck-btn.sec:hover{background:#F5F7FF;border-color:#2B44FF}',
    '.ck-link{display:inline-block;border:0;background:none;color:#2B44FF;font:600 14px/1.4 "Inter",system-ui,sans-serif;cursor:pointer;padding:6px 0}',
    '.ck-link[disabled]{color:#A9AEBD;cursor:default}',
    '.ck-row{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:12px;font-size:13.5px;color:#7A8094}',
    '.ck-err{display:none;background:#FFF6F6;border:1px solid #F3CFCF;color:#9B2C2C;border-radius:12px;padding:11px 13px;font-size:14px;margin:0 0 16px;line-height:1.45}',
    '.ck-err.on{display:block}',
    '.ck-ok{background:#F2FBF5;border-color:#CDEFD9;color:#0F7A3A}',
    '.ck-plans{display:grid;gap:10px;margin:0 0 16px}',
    '.ck-pl{position:relative;display:grid;grid-template-columns:auto 1fr auto;gap:14px;align-items:center;border:1.5px solid #E6E8F0;border-radius:16px;padding:15px 16px;cursor:pointer;transition:border-color .15s,background .15s,box-shadow .15s}',
    '.ck-pl:hover{border-color:#C9D1FF}',
    '.ck-pl input{width:18px;height:18px;margin:0;accent-color:#2B44FF}',
    '.ck-pl.on{border-color:#2B44FF;background:#F7F8FF;box-shadow:0 10px 26px -18px rgba(43,68,255,.7)}',
    '.ck-pl b{display:block;font-size:16px}.ck-pl small{display:block;font-size:12.5px;color:#7A8094;line-height:1.4;margin-top:2px}',
    '.ck-pl .p{text-align:right;font-weight:700;font-size:17px;white-space:nowrap}.ck-pl .p small{font-weight:500}',
    '.ck-pl .tg{position:absolute;top:-10px;right:14px;background:#2B44FF;color:#fff;font-size:11px;font-weight:600;padding:3px 10px;border-radius:99px}',
    '.ck-pl .tg.bv{background:linear-gradient(90deg,#06B6D4,#2B44FF)}',
    '.ck-cp{margin:0 0 14px}.ck-cp .ck-in{margin:8px 0 0}.ck-cp .ck-in button{border:0;background:none;color:#2B44FF;font:600 14.5px/1 "Inter",system-ui,sans-serif;padding:0 16px;cursor:pointer}',
    '.ck-tot{display:flex;justify-content:space-between;align-items:baseline;gap:10px;border-top:1px dashed #D9DCE7;padding:16px 0 6px;font-size:15px;color:#4A5063}',
    '.ck-tot b{font-size:24px;letter-spacing:-.02em;color:#14161F}.ck-tot s{color:#A9AEBD;font-size:15px;margin-right:6px}',
    '.ck-fine{font-size:12.5px;color:#7A8094;margin:2px 0 18px;line-height:1.5}',
    '.ck-fine a{color:#2B44FF}',
    '.ck-or{display:flex;align-items:center;gap:10px;margin:16px 0 0;color:#A9AEBD;font-size:12.5px}.ck-or:before,.ck-or:after{content:"";flex:1;height:1px;background:#E6E8F0}',
    '.ck-trust{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:16px;font-size:12.5px;color:#7A8094}',
    '.ck-trust span:before{content:"\\2713";color:#16A34A;font-weight:700;margin-right:5px}',
    '.ck-wait{text-align:center;padding:56px 0 12px}',
    '.ck-orb{position:relative;width:84px;height:84px;margin:0 auto 22px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 0 0 1px #E6E8F0,0 18px 40px -18px rgba(43,68,255,.5)}',
    '.ck-orb img{width:44px;height:44px;border-radius:50%}',
    '.ck-orb:before,.ck-orb:after{content:"";position:absolute;inset:-1px;border-radius:50%;border:2px solid rgba(43,68,255,.45);animation:ckring 1.8s ease-out infinite}',
    '.ck-orb:after{animation-delay:.9s}',
    '@keyframes ckring{from{transform:scale(1);opacity:1}to{transform:scale(1.7);opacity:0}}',
    '.ck-tick path{stroke-dasharray:24;stroke-dashoffset:24;animation:ckdraw .5s .15s ease forwards}',
    '@keyframes ckdraw{to{stroke-dashoffset:0}}',
    '.ck-rcpt{margin:4px auto 18px;max-width:380px;border:1px solid #E6E8F0;border-radius:16px;overflow:hidden;text-align:left}',
    '.ck-rcpt div{display:flex;justify-content:space-between;gap:12px;padding:11px 16px;font-size:14px;color:#7A8094}',
    '.ck-rcpt div+div{border-top:1px solid #F0F2F7}',
    '.ck-rcpt b{color:#14161F;font-weight:600;text-align:right;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}',
    '.ck-rcpt code{font:500 12px/1.4 "JetBrains Mono",ui-monospace,monospace;color:#4A5063}',
    '.ck-bar2{height:4px;max-width:380px;margin:0 auto 10px;border-radius:99px;background:#EEF0F6;overflow:hidden}',
    '.ck-bar2 i{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,#2B44FF,#06B6D4);animation:ckfill 2.2s linear forwards}',
    '@keyframes ckfill{to{width:100%}}',
    '.ck-spin{width:46px;height:46px;margin:0 auto 18px;border-radius:50%;border:4px solid #E8EDFF;border-top-color:#2B44FF;animation:ckspin .8s linear infinite}',
    '@keyframes ckspin{to{transform:rotate(360deg)}}',
    '.ck-done{text-align:center;padding:36px 0 4px}',
    '.ck-tick{width:72px;height:72px;margin:0 auto 18px;border-radius:50%;background:#E7F7EE;color:#16A34A;display:grid;place-items:center;box-shadow:0 0 0 10px rgba(22,163,74,.07)}',
    '.ck-tick svg{width:34px;height:34px}',

    // tablet and phone: one column, plan on top as a compact summary
    '@media (max-width:860px){.ck-ov{align-items:flex-end;padding:0}.ck{grid-template-columns:1fr;max-width:none;height:auto;max-height:96dvh;overflow:auto;border-radius:22px 22px 0 0;padding-bottom:env(safe-area-inset-bottom)}.ck-ov .ck{transform:translateY(40px)}.ck-as{overflow:visible;padding:20px 18px 18px;gap:14px}.ck-sa,.ck-sa-l{display:none}.ck-inc ul{grid-template-columns:1fr}.ck-price .amt{font-size:36px}.ck-hd{padding:16px 18px 12px}.ck-bd{overflow:visible;padding:24px 18px 18px}.ck-ft{padding:12px 18px 16px}.ck-x{background:rgba(255,255,255,.14);color:#fff}.ck-x:hover{background:rgba(255,255,255,.24);color:#fff}.ck-brand span{margin-right:46px}.ck h3{font-size:23px}}',
    // pay-first pages: a light plan side in the page's own look, and a bill instead of a plan list
    '.ck.pf,.ck.pf button,.ck.pf input,.ck.pf .ck-in input{font-family:"Inter Tight","Inter",system-ui,sans-serif}',
    '.ck.pf .ck-in input.otp{font-family:"JetBrains Mono",ui-monospace,monospace}',
    '.ck.pf .ck-as{color:#14161F;gap:0;padding:28px 30px 0;overflow:hidden;background:radial-gradient(60% 50% at 100% 0%,#9FB4FF,transparent),radial-gradient(80% 60% at 0% 100%,#5C74FF,transparent),#DCE5FF}',
    '.ck.pf .ck-as:before,.ck.pf .ck-as:after{display:none}',
    '.pf-h{margin:26px 0 0;font-size:38px;line-height:1.06;letter-spacing:-.035em;font-weight:200}.pf-h b{display:block;font-weight:700}',
    '.pf-l{list-style:none;margin:20px 0 26px;padding:0;display:grid;gap:9px}',
    '.pf-l li{display:flex;gap:10px;align-items:flex-start;font-size:15.5px;line-height:1.35;color:#14161F}',
    '.pf-l svg{flex:none;width:20px;height:20px;padding:4px;border-radius:50%;background:#fff;color:#2B44FF}',
    '.pf-art{position:relative;flex:1;min-height:190px;margin-right:-30px}',
    '.pf-art img{position:absolute;display:block;max-width:none}',
    '.pf-art .d{left:0;top:0;width:520px;border-radius:16px 0 0 0;box-shadow:0 30px 60px -20px rgba(20,22,31,.4)}',
    '.pf-art .m{right:34px;top:56px;width:138px;border:5px solid #14161F;border-radius:26px;box-shadow:0 30px 50px -18px rgba(20,22,31,.6)}',
    '.pf-bill{margin:0 0 20px;border:1px solid #E6E8F0;border-radius:16px;padding:6px 18px}',
    '.pf-bill div{display:flex;justify-content:space-between;align-items:baseline;gap:14px;padding:13px 0;font-size:15.5px;color:#4A5063}',
    '.pf-bill div+div{border-top:1px solid #EEF0F6}.pf-bill span:last-child{color:#14161F;font-variant-numeric:tabular-nums}',
    '.pf-bill .t,.pf-bill .t span{color:#14161F;font-weight:700}.pf-bill .t span:last-child{font-size:24px;letter-spacing:-.02em}',
    '.pf-tot{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin:0 0 18px;padding:13px 16px;border:1px solid #E6E8F0;border-radius:14px;font-size:14px;color:#4A5063}.pf-tot b{color:#14161F;font-size:18px;letter-spacing:-.01em;font-variant-numeric:tabular-nums;white-space:nowrap}',
    '.pf-why{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:8px}.pf-why li{display:flex;gap:9px;align-items:center;font-size:14px;line-height:1.4;color:#4A5063}.pf-why svg{flex:none;width:16px;height:16px;color:#16A34A}.pf-ask{margin:12px 0 0;font-size:14px;color:#4A5063}.pf-ask a{display:inline-block;padding:6px 0;color:#2B44FF;font-weight:600}',
    '.ck-rec{margin:18px 0 0}.ck-rec p{margin:0 0 8px;font-size:14px;font-weight:600;color:#14161F}',
    '.ck-rec button,.ck-rec a{display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;box-sizing:border-box;min-height:56px;padding:9px 16px;border:1px solid #E6E8F0;border-bottom-width:0;background:#fff;color:#14161F;font:600 15px/1.3 "Inter",system-ui,sans-serif;text-align:left;text-decoration:none;cursor:pointer}',
    '.ck-rec .g+.g{margin-top:18px}.ck-rec p+*{border-radius:14px 14px 0 0}.ck-rec .g>:last-child{border-radius:0 0 14px 14px;border-bottom-width:1px}.ck-rec .g>p+:last-child{border-radius:14px}.ck-rec [data-via=trial]{background:#F5F7FF;border-color:#C7D2FF}',
    '.ck.pf .ck-rec a{font-family:"Inter Tight","Inter",system-ui,sans-serif}',
    '.ck-rec small{display:block;margin-top:2px;font-weight:400;font-size:13px;color:#4A5063}.ck-rec i{font-style:normal;color:#2B44FF}.ck-rec button:hover,.ck-rec a:hover{background:#F5F7FF}',
    '@media (max-width:860px){.rec .sub,.rec .pf-bill div:not(.t){display:none}.rec .pf-bill .t{border-top:0}.rec .ck-err{margin-top:14px}}',
    '@media (max-width:860px){.ck.pf .ck-as{padding:18px 18px 16px}.pf-h{margin-top:12px;font-size:clamp(21px,6.4vw,25px)}.pf-h b{display:inline}.pf-l,.pf-art{display:none}.ck.pf .ck-x{background:rgba(255,255,255,.7);color:#14161F}}',
    '@media (min-width:861px){.ck-inc summary{pointer-events:none}.ck-inc summary em{display:none}}',
    '@media (prefers-reduced-motion:reduce){.ck-ov,.ck,.ck-bd>*,.ck-inc li{transition:none;animation:none}.ck-spin{animation-duration:2s}}'
  ].join('');

  var SVG = {
    check: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>',
    play: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9 5 3-5 3z"/></svg>',
    live: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 10l5-3v10l-5-3"/><rect x="3" y="6" width="12" height="12" rx="2"/></svg>',
    phone: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>',
    globe: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
    brush: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11"/></svg>',
    plug: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0zM12 18v4"/></svg>',
    chart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    test: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 4h6l1 2h3v14H5V6h3z"/><path d="m9 13 2 2 4-4"/></svg>',
    lock: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
    star: '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/></svg>'
  };
  // Included on every plan. Plan-specific numbers (share kept, storage, video, live hours) come
  // from the live pricing API and are shown above this list.
  var INCLUDED = [
    ['play', 'Unlimited videos', 'Through YouTube, in your academy'],
    ['live', 'Unlimited live classes', 'YouTube Live, Zoom or built-in'],
    ['phone', 'Your own apps', 'Android on every plan, iOS on Growth and Pro'],
    ['globe', 'Your own domain', 'Website on yourname.in'],
    ['brush', 'Templates & themes', 'Free and customizable'],
    ['plug', 'Integrations', 'Zoom, Razorpay, YouTube'],
    ['chart', 'Marketing tools', 'Meta Pixel and GTM built in'],
    ['test', 'Courses & tests', 'Ranks, PDF notes, UPI checkout']
  ];

  var ov, box, body, aside, lastFocus;
  function mount() {
    if (ov) return;
    var st = document.createElement('style');
    st.textContent = CSS;
    document.head.appendChild(st);
    ov = document.createElement('div');
    ov.className = 'ck-ov';
    var inc = INCLUDED.map(function (r, i) {
      return '<li style="animation-delay:' + (0.05 * i).toFixed(2) + 's"><span class="ic">' + SVG[r[0]] + '</span><span><b>' + r[1] + '</b><small>' + r[2] + '</small></span></li>';
    }).join('');
    var wide = !window.matchMedia || window.matchMedia('(min-width:861px)').matches;
    var art = CFG.art || [], lines = CFG.lines || [];
    var side = PAY_FIRST
      ? '<div class="ck-brand"><img src="/assets/logo/allcoaching-logo.webp?v=20260707" alt="" width="30" height="30"/><b>AllCoaching</b></div>' +
        '<div id="ck-pa" style="display:contents"></div>' +
        '<ul class="pf-l">' + lines.map(function (t) { return '<li>' + SVG.check + '<span>' + esc(t) + '</span></li>'; }).join('') + '</ul>' +
        (art.length && wide ? '<div class="pf-art" aria-hidden="true"><img class="d" src="' + esc(art[0]) + '" alt=""/>' + (art[1] ? '<img class="m" src="' + esc(art[1]) + '" alt=""/>' : '') + '</div>' : '')
      : null;
    ov.innerHTML = '<div class="ck' + (PAY_FIRST ? ' pf' : '') + '" role="dialog" aria-modal="true" aria-labelledby="ck-t">' +
      '<button type="button" class="ck-x" aria-label="Close">×</button>' +
      '<aside class="ck-as" aria-label="Your plan">' +
        (side !== null ? side :
        '<div class="ck-brand"><img src="/assets/logo/allcoaching-logo.webp?v=20260707" alt="" width="30" height="30"/><b>AllCoaching</b><span>Studio plan</span></div>' +
        (SHOWN.length > 1 ? '<div class="ck-pills" role="group" aria-label="Choose a plan">' + SHOWN.map(function (k) {
          return '<button type="button" class="ck-pill" data-pick="' + k + '">' + PLANS[k].label + (k === 'pro' ? '<i>Best value</i>' : '') + '</button>';
        }).join('') + '</div>' : '<div class="ck-pills one"><span class="ck-pill on" data-pick="' + SHOWN[0] + '">' + PLANS[SHOWN[0]].label + ' plan</span></div>') +
        '<div id="ck-pa" style="display:contents"></div>' +
        '<div class="ck-sa-l"><i></i>What you set up in your studio</div><div class="ck-sa"></div>' +
        '<details class="ck-inc"' + (wide ? ' open' : '') + '><summary>Everything included <em>Show</em></summary><ul>' + inc + '</ul></details>') +
      '</aside>' +
      '<div class="ck-main">' +
        '<div class="ck-hd"><div class="ck-steps" aria-hidden="true"><span><i>1</i>Verify</span><b></b><span><i>2</i>' + (TRIAL_FIRST ? 'Free trial' : PAY_FIRST ? 'Pay' : 'Academy') + '</span><b></b><span><i>3</i>' + (PAY_FIRST ? 'Studio' : 'Plan &amp; pay') + '</span></div></div>' +
        '<div class="ck-bd" aria-live="polite"></div>' +
        '<div class="ck-ft">' + (TRIAL_FIRST
          ? '<span>' + SVG.check + 'No card needed</span><span>' + SVG.check + 'Nothing is charged</span>'
          : '<span>' + SVG.lock + 'Secure checkout by Razorpay</span><span>' + SVG.check + 'UPI · cards · netbanking</span><span>' + SVG.check + 'GST invoice</span>') + '</div>' +
      '</div></div>';
    document.body.appendChild(ov);
    box = ov.querySelector('.ck');
    body = ov.querySelector('.ck-bd');
    aside = ov.querySelector('.ck-as');
    ov.querySelector('.ck-x').addEventListener('click', close);
    var incEl = ov.querySelector('.ck-inc');
    if (incEl) incEl.addEventListener('toggle', function () { incEl.querySelector('summary em').textContent = incEl.open ? 'Hide' : 'Show'; });
    var pills = ov.querySelectorAll('.ck-pill');
    for (var i = 0; i < pills.length; i++) pills[i].addEventListener('click', function () { pickPlan(this.getAttribute('data-pick')); });
    ov.addEventListener('mousedown', function (e) { if (e.target === ov && !busy) close(); });
    document.addEventListener('keydown', function (e) {
      if (!ov.classList.contains('on')) return;
      if (e.key === 'Escape' && !busy) close();
      if (e.key === 'Tab') trapFocus(e);
    });
  }
  function trapFocus(e) {
    var f = box.querySelectorAll('button:not([disabled]),input:not([disabled]),a[href],summary');
    if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
  function progress(n) {
    var st = ov.querySelectorAll('.ck-steps span');
    for (var i = 0; i < st.length; i++) {
      st[i].classList.toggle('on', i === n - 1);
      st[i].classList.toggle('done', i < n - 1);
      st[i].querySelector('i').innerHTML = i < n - 1 ? '&#10003;' : String(i + 1);
    }
    paintAside();
  }

  // The plan side: price, share kept and the plan's own numbers, for whatever plan is picked.
  function paintAside() {
    if (!aside) return;
    var p = PLANS[S.plan];
    if (PAY_FIRST) {
      aside.querySelector('#ck-pa').innerHTML = TRIAL_FIRST && !trialOver
        ? '<p class="pf-h">Your own academy. <b style="white-space:nowrap">Free for 7 days.</b></p>'
        : '<p class="pf-h">Your own LMS. <b>' + rs(p.fee) + ' a year.</b></p>';
      return;
    }
    var pills = aside.querySelectorAll('.ck-pill');
    var offered = S.step === 'existing' ? body.querySelectorAll('input[name="ck-plan"]') : null;
    for (var i = 0; i < pills.length; i++) {
      var k = pills[i].getAttribute('data-pick');
      pills[i].classList.toggle('on', k === S.plan);
      pills[i].setAttribute('aria-pressed', k === S.plan ? 'true' : 'false');
      var can = !offered || !!body.querySelector('input[name="ck-plan"][value="' + k + '"]');
      pills[i].disabled = !can;
      pills[i].style.opacity = can ? '' : '.35';
    }
    aside.querySelector('#ck-pa').innerHTML =
      '<div class="ck-price"><span class="amt">' + rs(p.fee) + '</span><span class="per">/ year · + GST</span></div>' +
      '<div class="ck-keep">You keep <b>' + p.keep + '</b> of every sale</div>' +
      '<div class="ck-hl"><div><b>' + esc(p.storage) + '</b><small>storage</small></div>' +
      '<div><b>' + esc(p.video) + '</b><small>video quality</small></div>' +
      '<div><b>Unlimited</b><small>live classes</small></div></div>' +
      (p.premium ? '<div class="ck-prem">' + SVG.star + 'Premium theme included · ₹10,000 value</div>' : '') +
      (BONUS ? '<div class="ck-prem">' + SVG.star + esc(BONUS) + '</div>' : '');
  }
  function pickPlan(k) {
    if (!validPlan(k) || busy) return;
    if (S.step === 'existing') {
      var r = body.querySelector('input[name="ck-plan"][value="' + k + '"]');
      if (!r) return;
      r.checked = true;
      r.dispatchEvent(new Event('change'));
      return;
    }
    if (S.step === 'plan') {
      var rp = body.querySelector('input[name="ck-plan"][value="' + k + '"]');
      if (rp) { rp.checked = true; rp.dispatchEvent(new Event('change')); return; }
    }
    S.plan = k; save();
    paintAside();
  }

  // The studio's own Own branding setup (templates, theme, domain, app, Pixel), playing on a
  // loop on the plan side, from /assets/studio-anim.js. Loaded on first open, desktop only.
  var anim = null, animLoading = false;
  function academyDomain() {
    var a = String(S.academy || '').toLowerCase().replace(/[^a-z0-9]+/g, '');
    return (a.length >= 3 ? a.slice(0, 20) : 'youracademy') + '.in';
  }
  function startBuild() {
    var host = ov.querySelector('.ck-sa');   // not on pay-first pages
    if (!host || (window.matchMedia && !window.matchMedia('(min-width:861px)').matches)) return;
    if (anim) { anim.start(); return; }
    function go() {
      if (!window.ACStudioAnim || anim) return;
      anim = window.ACStudioAnim.mount(host, { compact: true, name: S.academy || 'Your academy', domain: academyDomain() });
    }
    if (window.ACStudioAnim) { go(); return; }
    if (animLoading) return;
    animLoading = true;
    var sc = document.createElement('script');
    sc.src = '/assets/studio-anim.js?v=1';
    sc.async = true;
    sc.onload = go;
    document.head.appendChild(sc);
  }
  function stopBuild() { if (anim) anim.stop(); }
  var opened = Q.get('again') === '1';   // same visit, moved to Chrome: already counted
  function open(plan, where) {
    mount();
    if (validPlan(plan)) S.plan = plan;
    lastFocus = document.activeElement;
    document.documentElement.style.overflow = 'hidden';
    ov.style.display = 'flex';
    requestAnimationFrame(function () { ov.classList.add('on'); });
    startBuild();
    step('open', { where: where || '' });
    // Meta InitiateCheckout / GA4 begin_checkout: once per page view, valued at the plan on screen.
    // Not on free-trial pages: nothing is being bought there.
    if (!TRIAL_FIRST && !opened && !(S.token && paidGet())) {
      opened = true;
      var p0 = PLANS[S.plan];
      push('begin_checkout', {
        event_id: 'ic_' + uuid(), value: p0.fee / 100, currency: 'INR',
        content_ids: [p0.key], content_name: p0.label + ' plan', content_type: 'product', num_items: 1,
        where: where || '', page: PAGE, vertical: VERTICAL || undefined
      });
    }
    loadPricing();
    var paidBefore = S.token && paidGet();
    if (paidBefore) { if (!busy) resumePaid(paidBefore); }
    else if (S.token && S.step === 'plan') renderPlan();
    else if (S.token && S.step === 'details') afterVerify(false);
    else renderPhone();
  }
  function close() {
    if (!ov) return;
    // Never close while a payment is being confirmed or the studio is opening.
    if (busy && body.querySelector('.ck-wait')) return;
    ov.classList.remove('on');
    document.documentElement.style.overflow = '';
    clearInterval(countdownTimer);
    stopBuild();
    setTimeout(function () { ov.style.display = 'none'; }, 250);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function setErr(text, ok) {
    var e = body.querySelector('.ck-err');
    if (!e) return;
    e.textContent = text || '';
    e.classList.toggle('on', !!text);
    e.classList.toggle('ck-ok', !!ok);
  }
  function setBusy(btn, on, label) {
    busy = on;
    if (!btn) return;
    if (on) { if (!btn.disabled) btn.setAttribute('data-l', btn.textContent); btn.textContent = label || 'Please wait…'; btn.disabled = true; }
    else { btn.textContent = btn.getAttribute('data-l') || btn.textContent; btn.disabled = false; }
  }
  // The plan being bought is always on the left pane, so the steps carry no summary line.
  function summary() { return ''; }
  function bindPlansLink() {
    var b = body.querySelector('[data-act="plans"]');
    if (b) b.addEventListener('click', function () {
      if (S.token && S.saved) renderPlan();
      else setErr('You can change the plan in the last step.', true);
    });
  }

  // ── step 1: mobile number ─────────────────────────────────────────────
  function renderPhone() {
    body.classList.remove('rec');
    trialOver = false; ov.querySelector('.ck-ft').style.display = '';
    S.step = 'phone'; progress(1);
    body.innerHTML = (PAY_FIRST
      ? '<h3 id="ck-t">Your mobile number</h3><p class="sub">' + (TRIAL_FIRST ? 'We send a code to confirm it. Your studio opens on this number.' : 'We send a 6-digit code to confirm it. Nothing is charged until you approve the payment.') + '</p>'
      : '<h3 id="ck-t">Let’s open your studio</h3><p class="sub">Verify your mobile number with a 6-digit code. Your studio is created on this number.</p>') +
      summary() +
      (PAY_FIRST && !TRIAL_FIRST ? '<div class="pf-tot" id="ck-tot1"></div>' : '') +
      '<div class="ck-err" role="alert"></div>' +
      '<label class="l" for="ck-ph">Mobile number</label>' +
      '<div class="ck-in"><span>+91</span><input id="ck-ph" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="10" placeholder="10-digit mobile number" value="' + esc(S.phone || '') + '"/></div>' +
      '<p class="ck-fine" style="margin:0 0 14px">By continuing you agree to the <a href="/terms" target="_blank" rel="noopener" style="color:#2B44FF">Terms &amp; Conditions</a> and <a href="/privacy" target="_blank" rel="noopener" style="color:#2B44FF">Privacy Policy</a>' + (PAY_FIRST && !TRIAL_FIRST ? ', and our team may call or WhatsApp you to help you finish' : '') + '.</p>' +
      '<button type="button" class="ck-btn" id="ck-go">Send OTP</button>' +
      (PAY_FIRST ? '<ul class="pf-why"><li>' + SVG.check + '<span>500+ educators teach on AllCoaching</span></li>' +
        '<li>' + SVG.check + '<span>' + (TRIAL_FIRST ? 'Your studio opens as soon as the code is confirmed' : 'Your studio opens as soon as you pay') + '</span></li></ul>' +
        '<p class="pf-ask">Have a question first? <a target="_blank" rel="noopener" href="' + esc('https://api.whatsapp.com/send/?phone=919889977262&text=' + encodeURIComponent(TRIAL_FIRST ? 'Hi, I have a question before I start the AllCoaching free trial.' : 'Hi, I have a question before I buy the AllCoaching ' + PLANS[S.plan].label + ' plan.')) + '">Ask us on WhatsApp</a></p>'
        : '<div class="ck-trust"><span>Takes about a minute</span><span>Secure payment by Razorpay</span></div>');
    bindPlansLink();
    paint();
    var ph = body.querySelector('#ck-ph'), go = body.querySelector('#ck-go');
    ph.addEventListener('input', function () { ph.value = ph.value.replace(/\D/g, '').slice(0, 10); setErr(''); });
    ph.addEventListener('keydown', function (e) { if (e.key === 'Enter') go.click(); });
    go.addEventListener('click', function () {
      if (busy) return;
      var v = ph.value.replace(/\D/g, '');
      if (!/^[6-9]\d{9}$/.test(v)) { setErr('Enter a valid 10-digit mobile number.'); ph.focus(); return; }
      setErr('');
      sendOtp(v, go);
    });
    setTimeout(function () { ph.focus(); }, 60);
  }
  // Sale pages (payFirst, not trialFirst) name themselves with the number: the CRM puts it in
  // Interested, tagged "Sale page", even when the code is never entered (server crm/sale_page.py).
  function lead(o) {
    if (PAY_FIRST && !TRIAL_FIRST) { o.lead_page = PAGE; o.attribution = firstTouch(); }
    return o;
  }
  function sendOtp(phone, btn) {
    setBusy(btn, true, 'Sending code…');
    api('login/', lead({ phone: phone }), 'Could not send the code. Please try again.').then(function () {
      setBusy(btn, false);
      S.phone = phone; save();
      step('otp_sent');
      renderOtp();
    }, function (e) {
      setBusy(btn, false);
      step('error', { at: 'otp_send', error: String(e.message).slice(0, 100), status: e.status });
      // The SMS service itself failed (5xx): say so plainly and give a way to reach us,
      // so the educator is not left with a dead button.
      if (!e.status || e.status >= 500) {
        setErr('We couldn’t send the code right now. Please try again in a minute.');
        var box = body.querySelector('.ck-err');
        if (box) {
          var wa = document.createElement('a');
          wa.href = 'https://api.whatsapp.com/send/?phone=919889977262&text=' + encodeURIComponent('Hi, I want to start my AllCoaching studio. The OTP did not arrive on +91 ' + phone + '.');
          wa.target = '_blank'; wa.rel = 'noopener';
          wa.textContent = 'Or start on WhatsApp →';
          wa.style.cssText = 'display:block;margin-top:6px;font-weight:600;color:#9B2C2C';
          box.appendChild(wa);
        }
        return;
      }
      setErr(e.message);
    });
  }

  // ── step 1b: OTP ──────────────────────────────────────────────────────
  function renderOtp() {
    S.step = 'otp'; progress(1);
    body.innerHTML = '<h3 id="ck-t">Enter the 6-digit code</h3>' +
      '<p class="sub">Sent by SMS to +91 ' + esc(S.phone.slice(0, 5) + ' ' + S.phone.slice(5)) + '. <button type="button" class="ck-link" data-act="chg">Change number</button></p>' +
      '<div class="ck-err" role="alert"></div>' +
      '<label class="l" for="ck-otp">Verification code</label>' +
      '<div class="ck-in"><input id="ck-otp" class="otp" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="••••••"/></div>' +
      '<button type="button" class="ck-btn" id="ck-go">' + (TRIAL_FIRST ? 'Start my free trial' : PAY_FIRST ? 'Verify and continue' : 'Verify &amp; continue') + '</button>' +
      (PAY_FIRST && !TRIAL_FIRST ? '<p class="ck-fine" style="margin:12px 0 0;text-align:center">Next: pay ' + (COUPON ? '' : rsx(grossOf()) + ' ') + 'by UPI, card or netbanking.</p>' : '') +
      '<div class="ck-row"><span>Didn’t get it?</span><button type="button" class="ck-link" id="ck-rs" disabled>Resend in 30s</button></div>';
    var otp = body.querySelector('#ck-otp'), go = body.querySelector('#ck-go'), rsb = body.querySelector('#ck-rs');
    body.querySelector('[data-act="chg"]').addEventListener('click', renderPhone);
    otp.addEventListener('input', function () {
      otp.value = otp.value.replace(/\D/g, '').slice(0, 6); setErr('');
      if (otp.value.length === 6) go.click();
    });
    otp.addEventListener('keydown', function (e) { if (e.key === 'Enter') go.click(); });
    go.addEventListener('click', function () {
      if (busy) return;
      if (otp.value.length !== 6) { setErr('Enter the 6-digit code from the SMS.'); otp.focus(); return; }
      verifyOtp(otp.value, go);
    });
    var left = 30;
    clearInterval(countdownTimer);
    countdownTimer = setInterval(function () {
      left--;
      if (left <= 0) { clearInterval(countdownTimer); rsb.disabled = false; rsb.textContent = 'Resend code'; }
      else rsb.textContent = 'Resend in ' + left + 's';
    }, 1000);
    rsb.addEventListener('click', function () {
      if (rsb.disabled || busy) return;
      rsb.disabled = true;
      api('login/', lead({ phone: S.phone }), 'Could not resend the code.').then(function () {
        setErr('A new code has been sent.', true);
        step('otp_sent', { resend: true });
        left = 30; rsb.textContent = 'Resend in 30s';
        clearInterval(countdownTimer);
        countdownTimer = setInterval(function () {
          left--;
          if (left <= 0) { clearInterval(countdownTimer); rsb.disabled = false; rsb.textContent = 'Resend code'; }
          else rsb.textContent = 'Resend in ' + left + 's';
        }, 1000);
      }, function (e) { rsb.disabled = false; setErr(e.message); });
    });
    setTimeout(function () { otp.focus(); }, 60);
  }
  function verifyOtp(code, btn) {
    setBusy(btn, true, 'Verifying…');
    api('login/verify', lead({ phone: S.phone, otp: code, attribution: firstTouch() }), 'That code didn’t work. Please try again.').then(function (j) {
      setBusy(btn, false);
      clearInterval(countdownTimer);
      var d = j.data || {};
      if (!d.key) throw new Error('Could not sign you in. Please try again.');
      S.token = d.key;
      S.auth = { key: d.key, created: d.created, user: d.user, organizations: d.organizations };
      var u = d.user || {};
      // studio's rule: the server says whether this verify created the studio.
      S.isNew = d.new_studio === undefined ? !((u.name || '').trim() || (u.email || '').trim()) : !!d.new_studio;
      var inst = d.institute;
      S.name = S.name || (inst && inst.director_name) || u.name || '';
      save();
      identify();
      step('otp_verified', { new_studio: S.isNew });
      // Meta Lead: a new educator verified their number. event_id = user id, the same id the
      // server-side CAPI Lead (LoginVerifyView) and studio's own lead_complete send, so all
      // three collapse into one Lead in Meta.
      var lid = u.id != null ? String(u.id) : '';
      if (S.isNew && lid && once('lead|' + lid)) {
        push('lead_complete', {
          lead_id: lid, event_id: lid, content_category: 'General', content_name: 'Educator signup',
          vertical: VERTICAL || undefined, user_email: u.email || undefined, user_phone: S.phone,
          ac_attribution: attribution(), page: PAGE
        });
      }
      var paidBefore = paidGet();
      if (paidBefore) { resumePaid(paidBefore); return; }
      if (inst && isOnboarded(inst)) { loadExisting(false); return; }
      if (inst == null && d.organizations && d.organizations.length) { loadExisting(true); return; }
      afterVerify(true);
    }).catch(function (e) {
      setBusy(btn, false);
      setErr(e.message);
      step('error', { at: 'otp_verify', error: String(e.message).slice(0, 100) });
      var o = body.querySelector('#ck-otp'); if (o) { o.value = ''; o.focus(); }
    });
  }

  // ── already has a studio ──────────────────────────────────────────────
  // A studio on its free trial can buy a plan here; a paid one can move up a plan.
  // Reads the same /institute/usage/ studio's Settings ▸ Plan reads.
  var EXISTING = null, trialOver = false;
  function loadExisting(teammate) {
    if (teammate) { renderExisting(null); return; }
    showWait('Checking your studio…', '');
    api('institute/usage/').then(function (j) {
      var u = (j && (j.data || j)) || {};
      EXISTING = {
        plan: PLANS[u.plan] ? u.plan : null,
        onTrial: !!(u.trial && u.trial.active),
        trialEnds: (u.trial && u.trial.ends_at) || u.plan_expires_at || null,
        daysLeft: typeof u.plan_days_left === 'number' ? u.plan_days_left : null
      };
      renderExisting(EXISTING);
    }, function (e) {
      if (e.status === 401) { expired(); return; }
      renderExisting(null);
    });
  }
  function niceDate(s) {
    try { return new Date(s).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }); } catch (e) { return ''; }
  }
  function renderExisting(ex) {
    S.step = 'existing'; progress(3);
    var cur = ex && ex.plan ? ORDER.indexOf(ex.plan) : -1;
    // On trial: every plan (the trial plan itself is a first purchase, sent as renew).
    // Paid: only plans above the current one; renewal is offered in the last 60 days.
    var offer = (!ex ? [] : ex.onTrial ? ORDER.slice()
      : ORDER.filter(function (k, i) { return i > cur || (i === cur && ex.daysLeft != null && ex.daysLeft <= 60); }))
      .filter(function (k) { return SHOWN.indexOf(k) >= 0; });
    var tick = '<div class="ck-tick"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg></div>';
    var team = !ex && S.auth && S.auth.organizations && S.auth.organizations.length && S.auth.organizations[0].role !== 'owner'
      ? S.auth.organizations[0] : null;
    // A trial that has run out still reads as a trial; say that it ended.
    var over = !!(ex && ex.onTrial && ex.trialEnds && new Date(ex.trialEnds) < new Date());
    // On a free-trial page a running trial needs its studio, not a bill.
    if (TRIAL_FIRST && ex && ex.onTrial && !over) offer = [];
    if (!offer.length) {
      body.innerHTML = '<div class="ck-done">' + tick +
        '<h3 id="ck-t">' + (team ? 'This number is a team login' : 'You already have a studio') + '</h3>' +
        '<p class="sub">' + (team
          ? 'It is a teacher login on ' + esc(team.name || 'another academy') + '. Plans are bought by the academy owner. To start your own academy, use a different mobile number.'
          : 'This number is already linked to an AllCoaching studio' + (ex && ex.plan ? ' on the ' + PLANS[ex.plan].label + ' plan' : '') + '. Open it to keep building.') + '</p>' +
        (team ? '<button type="button" class="ck-btn sec" id="ck-new" style="margin:0 0 10px">Use a different number</button>' : '') +
        '<button type="button" class="ck-btn" id="ck-go">Open my studio</button></div>';
      body.querySelector('#ck-go').addEventListener('click', function () { goStudio(true); });
      var nb = body.querySelector('#ck-new');
      if (nb) nb.addEventListener('click', function () { S.token = null; S.auth = null; S.phone = ''; EXISTING = null; save(); renderPhone(); });
      return;
    }
    if (offer.indexOf(S.plan) < 0) S.plan = offer[0];
    // A free-trial page that now has to sell: drop the lines that say nothing is charged.
    if (TRIAL_FIRST) { trialOver = true; ov.querySelector('.ck-ft').style.display = 'none'; }
    var rows = offer.map(function (k) {
      var p = PLANS[k], same = ex.plan === k;
      var tag = ex.onTrial && same ? 'Your trial plan' : (!ex.onTrial && same ? 'Renew' : (k === 'growth' ? 'Most popular' : ''));
      return '<label class="ck-pl' + (S.plan === k ? ' on' : '') + '">' + (tag ? '<span class="tg">' + tag + '</span>' : '') +
        '<input type="radio" name="ck-plan" value="' + k + '"' + (S.plan === k ? ' checked' : '') + '/>' +
        '<span><b>' + p.label + '</b><small>Keep ' + p.keep + ' of every sale · ' + p.meta + '</small></span>' +
        '<span class="p">' + rs(p.fee) + '<small>/yr</small></span></label>';
    }).join('');
    var title = over ? 'Your free trial has ended' : ex.onTrial ? 'Your free trial is running' : ex.plan ? 'Move up a plan' : 'Choose your plan';
    var sub = over ? 'Pick a plan to bring your academy back online. Your year starts today.' : ex.onTrial
      ? 'Pick a plan to keep your academy live' + (ex.trialEnds ? ' after ' + esc(niceDate(ex.trialEnds)) : '') + '. Your year starts today.'
      : ex.plan ? 'You’re on ' + PLANS[ex.plan].label + '. Upgrade now and what you already paid this year is credited.'
      : 'Pick a plan for your studio. Your year starts today.';
    body.innerHTML = '<h3 id="ck-t">' + title + '</h3><p class="sub">' + sub + '</p>' +
      '<div class="ck-err" role="alert"></div>' +
      '<div class="ck-plans" role="radiogroup" aria-label="Plan">' + rows + '</div>' +
      '<p class="ck-fine">You’ll see the final amount, including any tax and any credit, on the payment screen before you pay.</p>' +
      '<button type="button" class="ck-btn" id="ck-pay">Continue to secure payment</button>' +
      '<button type="button" class="ck-btn sec" id="ck-open">Open my studio instead</button>' +
      '<div class="ck-trust"><span>Razorpay: UPI, cards, netbanking</span><span>Same studio, nothing to set up again</span></div>';
    var radios = body.querySelectorAll('input[name="ck-plan"]');
    for (var i = 0; i < radios.length; i++) radios[i].addEventListener('change', function () {
      S.plan = this.value;
      var all = body.querySelectorAll('.ck-pl');
      for (var j = 0; j < all.length; j++) all[j].classList.toggle('on', all[j].querySelector('input').checked);
      paintAside();
    });
    paintAside();
    body.querySelector('#ck-open').addEventListener('click', function () { goStudio(true); });
    body.querySelector('#ck-pay').addEventListener('click', function () {
      if (busy) return;
      var btn = this, tier = S.plan;
      setErr('');
      dropRecover();
      setBusy(btn, true, 'Opening payment…');
      preloadRzp();
      payPlan(tier, ex.plan === tier, ex.onTrial).then(function (r) {
        if (!r.paid) {
          setBusy(btn, false);
          recover();
          step('payment_dismissed', { existing: true, failed: !!payFail });
          return;
        }
        r.category = ex.onTrial ? 'Studio activation' : 'Studio upgrade';
        finish(r, false, tier);
      }).catch(function (e) {
        setBusy(btn, false);
        if (e.status === 401) { expired(); return; }
        setErr(e.message || 'Something went wrong. Please try again.');
        step('error', { at: 'plan_pay', error: String(e.message).slice(0, 100) });
      });
    });
  }

  // ── number verified, nothing paid yet ─────────────────────────────────
  // Pay-first: straight to payment. `now` opens Razorpay
  // without another click; after a refresh the bill waits for them instead.
  function afterVerify(now) {
    if (!PAY_FIRST) { renderDetails(); return; }
    var patch = {};
    if (VERTICAL) patch.vertical = VERTICAL;
    if (REF) patch.referral_code = REF;
    if (Object.keys(patch).length) api('login/update', patch).catch(function () { /* never in the way of paying */ });
    trackRegistered();
    if (now) S.tried = false;
    renderPlan();
    if (now) launch(TRIAL_FIRST, body.querySelector('#ck-pay'));
  }
  // Meta CompleteRegistration: a new studio was created on this number.
  function trackRegistered() {
    var rid = eduId();
    if (S.isNew && rid && once('reg|' + rid)) {
      push('sign_up', {
        event_id: 'reg_' + rid, method: 'phone_otp', educator_id: rid, subject: VERTICAL || undefined,
        content_name: 'Studio created', status: 'registered', currency: 'INR', value: 0,
        user_data: { email: eduEmail(), phone: S.phone }, ac_attribution: attribution(), page: PAGE
      });
    }
  }

  // ── step 2: name + academy ────────────────────────────────────────────
  function renderDetails() {
    S.step = 'details'; progress(2); save();
    body.innerHTML = '<h3 id="ck-t">About you and your academy</h3>' +
      '<p class="sub">This goes on your studio, website and receipts. You can change it later.</p>' +
      summary() +
      '<div class="ck-err" role="alert"></div>' +
      '<label class="l" for="ck-nm">Your full name</label>' +
      '<div class="ck-in"><input id="ck-nm" type="text" autocomplete="name" maxlength="80" placeholder="e.g. Ritu Sharma" value="' + esc(S.name || '') + '"/></div>' +
      '<label class="l" for="ck-ac">Academy name</label>' +
      '<div class="ck-in"><input id="ck-ac" type="text" autocomplete="organization" maxlength="80" placeholder="e.g. Sharma Classes" value="' + esc(S.academy || '') + '"/></div>' +
      '<button type="button" class="ck-btn" id="ck-go">Continue</button>';
    bindPlansLink();
    var nm = body.querySelector('#ck-nm'), ac = body.querySelector('#ck-ac'), go = body.querySelector('#ck-go');
    [nm, ac].forEach(function (i) { i.addEventListener('keydown', function (e) { if (e.key === 'Enter') go.click(); }); i.addEventListener('input', function () { setErr(''); }); });
    go.addEventListener('click', function () {
      if (busy) return;
      var n = nm.value.trim(), a = ac.value.trim();
      if (n.length < 2) { setErr('Please enter your name.'); nm.focus(); return; }
      if (a.length < 2) { setErr('Please enter your academy name.'); ac.focus(); return; }
      S.name = n; S.academy = a; save();
      setBusy(go, true, 'Saving…');
      // Same fields studio writes on its identity + brand steps, in one patch.
      var patch = { director_name: n, name: a };
      if (VERTICAL) patch.vertical = VERTICAL;
      if (REF) patch.referral_code = REF;
      api('login/update', patch, 'Could not save your details.').then(function () {
        S.saved = true; save();
        step('details_saved');
        identify();
        trackRegistered();
        setBusy(go, false);
        renderPlan();
      }, function (e) {
        setBusy(go, false);
        if (e.status === 401) { expired(); return; }
        // studio does not block progress on a failed profile save, and neither do we:
        // the details are flushed again after payment.
        step('error', { at: 'details_save', error: String(e.message).slice(0, 100) });
        S.saved = false; save();
        renderPlan();
      });
    });
    setTimeout(function () { (nm.value ? ac : nm).focus(); }, 60);
  }

  // ── step 3: plan + payment ────────────────────────────────────────────
  function renderPlan() {
    S.step = 'plan'; progress(PAY_STEP); save();
    if (TRIAL_FIRST) { renderTrial(); return; }
    preloadRzp();
    if (PAY_FIRST) { renderBill(); return; }
    var rows = SHOWN.map(function (k) {
      var p = PLANS[k];
      var tg = SHOWN.length < 2 ? '' : k === 'growth' ? '<span class="tg">Most popular</span>' : k === 'pro' ? '<span class="tg bv">Best value</span>' : '';
      return '<label class="ck-pl' + (S.plan === k ? ' on' : '') + '">' + tg +
        '<input type="radio" name="ck-plan" value="' + k + '"' + (S.plan === k ? ' checked' : '') + '/>' +
        '<span><b>' + p.label + '</b><small>Keep ' + p.keep + ' of every sale · ' + p.meta + '</small></span>' +
        '<span class="p">' + rs(p.fee) + '<small>/yr</small></span></label>';
    }).join('');
    body.innerHTML = '<h3 id="ck-t">Confirm your plan</h3>' +
      '<p class="sub">Everything on the left is yours for a year. Your studio opens the moment payment is confirmed.</p>' +
      '<div class="ck-err" role="alert"></div>' +
      '<div class="ck-plans" role="radiogroup" aria-label="Plan">' + rows + '</div>' +
      '<div class="ck-cp">' + (COUPON ? '' : '<button type="button" class="ck-link" id="ck-cpt">Have an activation code?</button>') +
      '<div class="ck-in" id="ck-cpw"' + (COUPON ? '' : ' hidden') + '><input id="ck-cp" type="text" autocomplete="off" maxlength="40" placeholder="Activation code" value="' + esc(COUPON) + '"/><button type="button" id="ck-cpa">Apply</button></div></div>' +
      '<div class="ck-tot"><span>Today</span><span id="ck-amt"></span></div>' +
      '<p class="ck-fine" id="ck-note">You’ll see the final amount, including any tax, on the payment screen before you pay.</p>' +
      '<button type="button" class="ck-btn" id="ck-pay">Continue to secure payment</button>' +
      (TRIAL_OK ? '<div class="ck-or">or</div><button type="button" class="ck-btn sec" id="ck-trial">Start 7-day free trial instead</button>' : '') +
      '<div class="ck-trust"><span>Razorpay: UPI, cards, netbanking</span><span>Upgrade any time, paid value credited</span></div>';
    var radios = body.querySelectorAll('input[name="ck-plan"]');
    for (var i = 0; i < radios.length; i++) radios[i].addEventListener('change', function () {
      S.plan = this.value; save();
      var all = body.querySelectorAll('.ck-pl');
      for (var j = 0; j < all.length; j++) all[j].classList.toggle('on', all[j].querySelector('input').checked);
      quote = null; paint(); paintAside();
      var c = body.querySelector('#ck-cp');
      if (c && c.value.trim()) applyCoupon(c.value.trim(), true);
    });
    var cpt = body.querySelector('#ck-cpt');
    if (cpt) cpt.addEventListener('click', function () { cpt.hidden = true; var w = body.querySelector('#ck-cpw'); w.hidden = false; w.querySelector('input').focus(); });
    var cpa = body.querySelector('#ck-cpa');
    cpa.addEventListener('click', function () { var v = body.querySelector('#ck-cp').value.trim(); if (v) applyCoupon(v); });
    body.querySelector('#ck-cp').addEventListener('keydown', function (e) { if (e.key === 'Enter') cpa.click(); });
    body.querySelector('#ck-pay').addEventListener('click', function () { if (!busy) launch(false, this); });
    var tb = body.querySelector('#ck-trial');
    if (tb) tb.addEventListener('click', function () { if (!busy) launch(true, this); });
    paint();
    if (COUPON) applyCoupon(COUPON, true);
  }
  // Trial-first: seen for a moment while the trial starts, or after a refresh.
  function renderTrial() {
    body.innerHTML = '<h3 id="ck-t">Start your free trial</h3>' +
      '<p class="sub">7 days of the full Starter plan. You name your academy inside the studio, right after this.</p>' +
      '<div class="ck-err" role="alert"></div>' +
      '<div class="pf-bill"><div><span>Starter plan, 7 days</span><span>Free</span></div><div class="t"><span>To pay today</span><span>₹0</span></div></div>' +
      '<button type="button" class="ck-btn" id="ck-pay">Start my free trial</button>';
    body.querySelector('#ck-pay').addEventListener('click', function () { if (!busy) launch(true, this); });
  }
  // Pay-first: one plan, one bill, one button. A code still works from the link (?code=).
  function renderBill() {
    body.innerHTML = '<h3 id="ck-t">Pay and open your studio</h3>' +
      '<p class="sub">You name your academy inside the studio, right after this.</p>' +
      '<div class="ck-err" role="alert"></div>' +
      '<div class="pf-bill" id="ck-bill"></div>' +
      '<button type="button" class="ck-btn" id="ck-pay"></button>';
    body.querySelector('#ck-pay').addEventListener('click', function () { if (!busy) launch(false, this); });
    paint();
    if (COUPON) applyCoupon(COUPON, true);
    // Back after a payment that was opened and never finished (a UPI app can reload the page).
    if (S.tried) recover(true);
  }
  function paintBill(el) {
    var p = PLANS[S.plan], q = quote && quote.tier === S.plan ? quote : null;
    var net = q ? q.payable_paise : p.fee, total = net + gstOf(net);
    function row(a, b, c) { return '<div' + (c ? ' class="t"' : '') + '><span>' + a + '</span><span>' + b + '</span></div>'; }
    el.innerHTML = row(esc(p.label) + ' plan, one year', rsx(q ? q.fee_paise : p.fee)) +
      (q && q.discount_paise ? row('Code ' + esc(q.code), '−' + rsx(q.discount_paise)) : '') +
      row('GST, 18%', rsx(gstOf(net))) + row('Total', rsx(total), true);
    var b = body.querySelector('#ck-pay');
    if (b && !busy) b.textContent = 'Pay ' + rsx(total);
    else if (b) b.setAttribute('data-l', 'Pay ' + rsx(total));
  }
  function grossOf() { var f = PLANS[S.plan].fee; return f + gstOf(f); }
  function paint() {
    var t1 = body && body.querySelector('#ck-tot1');
    if (t1) {
      var f1 = PLANS[S.plan].fee;
      t1.innerHTML = '<span>' + rsx(f1) + ' + 18% GST, one year</span>' + (COUPON ? '<span>Before your code</span>' : '<b>' + rsx(grossOf()) + '</b>');
      return;
    }
    var bill = body && body.querySelector('#ck-bill');
    if (bill) { paintBill(bill); return; }
    var el = body && body.querySelector('#ck-amt');
    if (!el) return;
    var p = PLANS[S.plan];
    if (quote && quote.tier === S.plan) {
      el.innerHTML = (quote.discount_paise ? '<s>' + rs(quote.fee_paise) + '</s>' : '') + '<b>' + rs(quote.payable_paise) + '</b>';
    } else {
      el.innerHTML = '<b>' + rs(p.fee) + '</b>';
    }
    // The exact amount Razorpay will ask for, so GST is never a surprise. With a code, only the server knows it.
    var note = body.querySelector('#ck-note');
    if (note) note.textContent = quote && quote.tier === S.plan
      ? 'You’ll see the final amount, including any tax, on the payment screen before you pay.'
      : 'Plus 18% GST. You pay ₹' + (p.fee * 1.18 / 100).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' on the next screen.';
  }
  function applyCoupon(code, quiet) {
    var tier = S.plan;
    api('login/onboarding/coupon/check', { code: code, tier: tier }, 'Couldn’t check that code. Try again.').then(function (j) {
      var d = j.data || {};
      if (tier !== S.plan) return;
      quote = { code: d.code || code, label: d.label, fee_paise: d.fee_paise, discount_paise: d.discount_paise || 0, payable_paise: d.payable_paise, tier: tier };
      COUPON = quote.code;
      paint();
      setErr('Code applied' + (d.label ? ': ' + d.label : '') + '.', true);
      step('coupon_applied', { coupon: COUPON });
    }, function (e) {
      if (e.status === 401) { expired(); return; }
      quote = null; paint();
      if (!quiet || COUPON) setErr(e.message);
      COUPON = '';
    });
  }

  // studio's handleComplete(), step for step: claim → (trial | pay) → flush → conversions.
  function launch(trial, btn) {
    setErr('');
    dropRecover();
    setBusy(btn, true, trial ? 'Starting your trial…' : 'Confirming your plan…');
    var tier = trial ? 'starter' : S.plan;
    var paidResult = null, startedTrial = false;
    api('login/onboarding/claim', { tier: tier }, 'Couldn’t confirm your plan just now. Please try again.').then(function (j) {
      var claim = j.data;
      if (!claim) throw new Error('Couldn’t confirm your plan just now. Please try again.');
      S.trialOk = !!claim.trial_available;
      if (!claim.must_pay) return 'open';
      if (trial) {
        if (!claim.trial_available) {
          // The trial is spent: show the plan that brings the studio back.
          if (TRIAL_FIRST) return 'used';
          var e = new Error('Your free trial has already been used. Choose a plan to open your studio.');
          e.keep = true;
          throw e;
        }
        return api('login/onboarding/trial', {}, 'Couldn’t start your free trial. Try again, or choose a plan.').then(function (t) {
          var d = t.data || {};
          if (!d.trial && !d.already_open) throw new Error('Couldn’t start your free trial. Try again, or choose a plan.');
          startedTrial = d.trial === true;
          return 'open';
        });
      }
      setBusy(btn, true, 'Opening payment…');
      return pay(tier, claim).then(function (r) {
        if (!r.paid) return 'dismissed';
        paidResult = r;
        return 'open';
      });
    }).then(function (res) {
      if (res === 'used') { setBusy(btn, false); loadExisting(false); return; }
      if (res === 'dismissed') {
        setBusy(btn, false);
        recover();
        step('payment_dismissed', { failed: !!payFail });
        return;
      }
      finish(paidResult, startedTrial, tier);
    }).catch(function (e) {
      setBusy(btn, false);
      if (e.status === 401) { expired(); return; }
      setErr(e.message || 'Something went wrong. Please try again.');
      step('error', { at: trial ? 'trial' : 'pay', error: String(e.message).slice(0, 100) });
    });
  }

  // ── payment closed or failed: other ways to pay ───────────────────────
  // UPI apps do not always open, or finish in time, from the browser inside Facebook and
  // Instagram. Each row here avoids that in its own way. payVia is read once by openRazorpay.
  var payVia = '', payFail = false;
  var UA = navigator.userAgent || '';
  var IN_APP = /FBAN|FBAV|FB_IAB|Instagram|; wv\)/i.test(UA);
  var ANDROID = /Android/i.test(UA);
  var ON_PHONE = ANDROID || /iPhone|iPad|iPod/i.test(UA);
  var VIA = {
    card: { blocks: { other: { name: 'Card or netbanking', instruments: [{ method: 'card' }, { method: 'netbanking' }] } }, sequence: ['block.other'], preferences: { show_default_blocks: false } },
    // The usual methods stay below the QR, in case a phone does not show it.
    qr: { blocks: { qr: { name: 'UPI QR code', instruments: [{ method: 'upi', flows: ['qr'] }] } }, sequence: ['block.qr'], preferences: { show_default_blocks: true } }
  };
  // This page, in Chrome, with the ad's own parameters kept. The number is verified again
  // there: a sign-in never travels in a link.
  function chromeUrl() {
    var q = new URLSearchParams(location.search);
    q.set('checkout', '1'); q.set('again', '1');
    var path = location.host + location.pathname + '?' + q.toString();
    return 'intent://' + path + '#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url=' + encodeURIComponent('https://' + path) + ';end';
  }
  function dropRecover() { var r = body.querySelector('.ck-rec'); if (r) r.remove(); body.classList.remove('rec'); }
  function recover(back) {
    var btn = body.querySelector('#ck-pay');
    if (!btn) return;
    dropRecover();
    setErr(payFail || S.tried === 'failed'
      ? 'The payment did not go through. If money left your account, please do not pay again. Message us on WhatsApp.'
      : back ? 'Your last payment was not completed here. If money left your account, please do not pay again. Message us on WhatsApp.'
      : 'Payment not completed. Try again, or choose another way to pay.');
    var help = 'Hi, I tried to pay for the AllCoaching ' + PLANS[S.plan].label + ' plan and the payment did not complete. My studio number is +91 ' + S.phone + '. Please help me pay.';
    function row(tag, attrs, title, sub) { return '<' + tag + ' ' + attrs + '><span>' + title + '<small>' + sub + '</small></span><i aria-hidden="true">→</i></' + tag + '>'; }
    var el = document.createElement('div');
    el.className = 'ck-rec';
    // A new studio can start its free trial instead, so closing the payment is not the end.
    // Someone who closed it sees the trial first; a payment that failed gets the ways to pay first.
    var failed = payFail || S.tried === 'failed';
    var trial = S.trialOk && !EXISTING && !body.querySelector('#ck-trial')
      ? '<div class="g"><p>Not ready to pay today?</p>' + row('button', 'type="button" data-via="trial"', 'Start a 7-day free trial', 'Full Starter plan. No card needed, nothing is charged.') + '</div>' : '';
    el.innerHTML = (failed ? '' : trial) + '<div class="g"><p>Other ways to pay</p>' +
      (IN_APP && ANDROID ? row('a', 'data-via="chrome" href="' + esc(chromeUrl()) + '"', 'Open in Chrome', 'If your UPI app did not open. You verify your number once more.') : '') +
      row('button', 'type="button" data-via="card"', 'Card or netbanking', 'Pay without a UPI app') +
      (ON_PHONE ? row('button', 'type="button" data-via="qr"', 'UPI QR code', 'Scan it from another phone') : '') +
      row('a', 'data-via="whatsapp" target="_blank" rel="noopener" href="' + esc('https://api.whatsapp.com/send/?phone=919889977262&text=' + encodeURIComponent(help)) + '"', 'Get help on WhatsApp', 'We can send you a payment link') + '</div>' + (failed ? trial : '');
    btn.insertAdjacentElement('afterend', el);
    body.classList.add('rec');
    el.addEventListener('click', function (e) {
      var t = e.target.closest('[data-via]');
      if (!t) return;
      var via = t.getAttribute('data-via');
      if (busy) { e.preventDefault(); return; }
      step('payment_retry', { via: via });
      if (via === 'trial') launch(true, btn);
      if (VIA[via]) { payVia = via; btn.click(); }
    });
    var er = body.querySelector('.ck-err');
    if (er && er.scrollIntoView) er.scrollIntoView({ block: 'nearest' });
  }

  var rzpLoading = null;
  function preloadRzp() {
    if (window.Razorpay) return Promise.resolve(true);
    if (!rzpLoading) {
      rzpLoading = new Promise(function (resolve) {
        var s = document.createElement('script');
        s.src = RZP_SRC; s.async = true;
        s.onload = function () { resolve(true); };
        s.onerror = function () { rzpLoading = null; resolve(false); };
        document.head.appendChild(s);
      });
    }
    return rzpLoading;
  }
  // New studio: studio's payOnboardingFee (order → Razorpay → verify).
  function pay(tier, claim) {
    var req = { tier: tier };
    if (COUPON) req.code = COUPON;
    return api('login/onboarding/pay/checkout', req, 'Couldn’t open the payment window. Please try again.').then(function (j) {
      var order = j.data || {};
      if (order.waived) return { paid: true, amountPaise: 0, waived: true };
      return openRazorpay(order, tier, claim.fee_paise, 'login/onboarding/pay/verify',
        order.label ? order.label + ' plan · one year of studio' : 'Studio activation');
    });
  }

  // Studio that already exists (trial running, or a paid plan to upgrade or renew):
  // studio's own upgradeStudioPlan (institute/plan/checkout → Razorpay → institute/plan/verify).
  // The server prices it: full year for a trial conversion or renewal, credited difference
  // for an upgrade.
  function payPlan(tier, renew, onTrial) {
    return api('institute/plan/checkout/', { tier: tier, renew: !!renew }, 'Couldn’t open the payment window. Please try again.').then(function (j) {
      var order = j.data || {};
      var desc = onTrial ? (order.label || PLANS[tier].label) + ' — your first year'
        : renew ? 'Renew ' + (order.label || PLANS[tier].label) + ' — one more year'
        : 'Upgrade to ' + (order.label || PLANS[tier].label) + ' — one year';
      return openRazorpay(order, tier, PLANS[tier].fee, 'institute/plan/verify/', desc);
    });
  }

  function openRazorpay(order, tier, fallbackPaise, verifyPath, description) {
    if (!order.order_id || !order.key_id) return Promise.reject(new Error('Couldn’t open the payment window. Please try again.'));
    return preloadRzp().then(function (ok) {
      if (!ok || !window.Razorpay) throw new Error('Couldn’t load the payment window. Check your connection and try again.');
      var value = (order.amount || fallbackPaise || 0) / 100;
      var net = exGst(order.amount || fallbackPaise);
      push('add_payment_info', {
        event_id: 'api_' + order.order_id, value: net.value, tax: net.tax, currency: 'INR',
        content_ids: [tier], content_name: PLANS[tier].label + ' plan', content_type: 'product', num_items: 1,
        page: PAGE, vertical: VERTICAL || undefined
      });
      step('payment_open', { value: value, existing: !!EXISTING });
      var via = VIA[payVia]; payVia = ''; payFail = false;
      S.tried = 'open'; save();
      return new Promise(function (resolve, reject) {
        var rz = new window.Razorpay({
          config: via ? { display: via } : undefined,
          key: order.key_id,
          order_id: order.order_id,
          amount: order.amount,
          currency: order.currency || 'INR',
          name: order.label ? 'AllCoaching · ' + order.label + ' plan' : 'AllCoaching Studio',
          description: description,
          prefill: { name: S.name || undefined, contact: S.phone || undefined, email: eduEmail() },
          theme: { color: '#2B44FF' },
          handler: function (resp) {
            var p = {
              path: verifyPath, phone: S.phone, at: Date.now(), existing: EXISTING,
              order: resp.razorpay_order_id, payment: resp.razorpay_payment_id, signature: resp.razorpay_signature,
              amountPaise: order.amount, tier: order.tier || tier, label: order.label
            };
            paidSet(p);
            confirmPaid(p).then(resolve, reject);
          },
          modal: { ondismiss: function () { resolve({ paid: false }); }, confirm_close: true }
        });
        rz.on && rz.on('payment.failed', function (r) {
          payFail = true; S.tried = 'failed'; save();
          step('error', { at: 'razorpay', error: (r && r.error && r.error.description || 'payment failed').slice(0, 100) });
        });
        rz.open();
      });
    });
  }

  // ── money taken, studio not confirmed yet ─────────────────────────────
  // Razorpay said yes, but our server's answer can still be lost (weak signal, a refresh).
  // The payment is remembered until the server confirms it, so the educator is never asked
  // to pay a second time: we ask the server again instead. Ids only, no session token.
  var PKEY = 'ac_ck_paid';
  function paidSet(p) { try { if (p) localStorage.setItem(PKEY, JSON.stringify(p)); else localStorage.removeItem(PKEY); } catch (e) {} }
  function paidGet() {
    try {
      var p = JSON.parse(localStorage.getItem(PKEY) || 'null');
      return p && p.payment && p.phone === S.phone && Date.now() - p.at < 864e5 ? p : null;
    } catch (e) { return null; }
  }
  function confirmPaid(p) {
    showWait('Confirming your payment…', 'Please don’t close this window.');
    var waits = [1500, 3000, 6000];
    function ask() {
      return api(p.path, { razorpay_order_id: p.order, razorpay_payment_id: p.payment, razorpay_signature: p.signature }).then(function (v) {
        var d = v.data || {};
        if (!d.paid && !d.plan) throw new Error('not confirmed');
        paidSet(null);
        return { paid: true, paymentId: p.payment, orderId: p.order, amountPaise: p.amountPaise, tier: p.tier, label: p.label };
      }).catch(function (e) {
        var final = e.status >= 400 && e.status < 500 && e.status !== 408 && e.status !== 429;
        if (!final && waits.length) return new Promise(function (go) { setTimeout(go, waits.shift()); }).then(ask);
        if (e.status !== 401) renderUnconfirmed(p);
        throw e;
      });
    }
    return ask();
  }
  function resumePaid(p) {
    busy = true;
    EXISTING = p.existing || null;
    confirmPaid(p).then(function (r) {
      r.category = p.existing && !p.existing.onTrial ? 'Studio upgrade' : 'Studio activation';
      finish(r, false, p.tier);
    }, function (e) {
      busy = false;
      if (e.status === 401) expired();
      step('error', { at: 'verify', error: String(e.message).slice(0, 100) });
    });
  }
  function renderUnconfirmed(p) {
    S.step = 'paid'; save(); progress(PAY_STEP);
    body.innerHTML = '<div class="ck-done"><h3 id="ck-t">We have your payment</h3>' +
      '<p class="sub">Your studio is not open yet because the confirmation did not come through. Please do not pay again. Check once more in a minute, or write to <a href="mailto:contact@allcoaching.in" style="color:#2B44FF">contact@allcoaching.in</a> with this payment id.</p>' +
      '<div class="ck-rcpt"><div><span>Payment id</span><b><code>' + esc(p.payment) + '</code></b></div></div>' +
      '<button type="button" class="ck-btn" id="ck-again">Check again</button></div>';
    body.querySelector('#ck-again').addEventListener('click', function () { if (!busy) resumePaid(p); });
  }

  function showWait(title, sub) {
    progress(PAY_STEP);
    body.innerHTML = '<div class="ck-wait"><div class="ck-orb" aria-hidden="true"><img src="/assets/logo/allcoaching-logo.webp?v=20260707" alt="" width="44" height="44"/></div><h3 id="ck-t">' + esc(title) + '</h3><p class="sub">' + esc(sub || '') + '</p></div>';
  }

  function finish(paid, startedTrial, tier) {
    busy = true;
    showWait('Opening your studio…', '');
    // Final profile flush, as studio does after payment (best effort). Never for a studio
    // that already existed: its name and subject are the educator's, not this page's.
    var flush = {};
    if (!EXISTING && S.saved !== undefined) {
      if (S.name) flush.director_name = S.name;
      if (S.academy) flush.name = S.academy;
      if (VERTICAL) flush.vertical = VERTICAL;
    }
    var flushed = Object.keys(flush).length ? api('login/update', flush).catch(function () {}) : Promise.resolve();
    flushed.then(function () {
      identify();
      var id = eduId(), email = eduEmail();
      var attr = attribution();
      var userData = { email: email, phone: S.phone };
      var last = null;

      // Purchase — exactly studio's purchase_complete. event_id = Razorpay payment id,
      // the same id the server-side CAPI Purchase sends, so Meta counts it once.
      if (paid && !paid.waived) {
        var txn = paid.paymentId || paid.orderId;
        if (txn && once('purchase|' + txn)) {
          last = ['purchase_complete', {
            transaction_id: txn,
            event_id: txn,
            value: exGst(paid.amountPaise).value,
            tax: exGst(paid.amountPaise).tax,
            currency: 'INR',
            content_category: paid.category || 'Studio activation',
            content_name: PLANS[paid.tier] ? PLANS[paid.tier].label + ' plan' : 'Studio plan',
            content_ids: [PLANS[paid.tier] ? paid.tier : 'plan'],
            content_type: 'product',
            num_items: 1,
            external_id: id,
            user_email: email,
            user_phone: S.phone,
            page: PAGE,
            page_variant: VARIANT,
            vertical: VERTICAL || undefined,
            ac_attribution: attr
          }];
        }
      }

      if (last) push(last[0], last[1]);   // purchase_complete leads, as in studio
      last = null;
      // Lead and CompleteRegistration already went out at OTP and at the details step.
      if (S.isNew && id && once('signup|' + id)) {
        push('studio_signup_complete', {
          educator_id: id, plan: paid ? (paid.tier || tier) : tier, subject: VERTICAL || undefined,
          trial: startedTrial, user_data: userData, event_id: uuid(), ac_attribution: attr, page: PAGE
        });
      }
      // Meta StartTrial: valued at zero, with the plan it converts to as predicted_ltv.
      if (startedTrial && id && once('trial|' + id)) {
        push('start_trial', {
          event_id: 'trial_' + id, educator_id: id, plan: 'starter', value: 0, currency: 'INR',
          predicted_ltv: PLANS.starter.fee / 100, content_ids: ['starter'], content_name: 'Starter plan trial',
          subject: VERTICAL || undefined, user_data: userData, ac_attribution: attr, page: PAGE
        });
      }

      // GTM fires tags in dataLayer order, so a callback on this LAST push runs only after
      // the conversion tags above have fired. The redirect waits for it.
      pushThen('lp_checkout', { step: 'done', page: PAGE, page_variant: VARIANT, vertical: VERTICAL || undefined, plan: paid ? (paid.tier || tier) : tier, trial: startedTrial, paid: !!paid }, function () {
        busy = false;
        renderDone(startedTrial, paid);
      });
    });
  }

  function renderDone(trial, paid) {
    progress(3);
    if (trial && PAY_FIRST && !TRIAL_FIRST) ov.querySelectorAll('.ck-steps span')[1].lastChild.textContent = 'Free trial';
    var realPay = paid && paid.paid && !paid.waived;
    var tier = (paid && paid.tier) || (trial ? 'starter' : S.plan);
    var P = PLANS[tier] || PLANS[S.plan];
    var ready = !!window.AC_HANDOFF_READY && !!(S.auth && S.auth.key);
    var title = trial ? 'Your 7-day trial has started'
      : realPay ? 'Payment received. Welcome aboard.'
      : 'Your studio is open';
    var sub = trial ? 'Nothing was charged. ' + (PAY_FIRST ? 'Next, name your academy in your studio.' : 'Your studio is ready for your first course.')
      : 'Your ' + P.label + ' plan is active for one year.' + (PAY_FIRST && !EXISTING ? ' Next, name your academy in your studio.' : '');
    var rows = [];
    if (S.academy) rows.push(['Academy', esc(S.academy)]);
    rows.push(['Plan', esc(P.label) + (trial ? ' · 7-day trial' : ' · 1 year')]);
    if (realPay && paid.amountPaise) rows.push(['Paid', '₹' + (paid.amountPaise / 100).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })]);
    if (paid && paid.paymentId) rows.push(['Payment id', '<code>' + esc(paid.paymentId) + '</code>']);
    if (S.phone) rows.push(['Studio login', '+91 ' + esc(S.phone.slice(0, 5) + ' ' + S.phone.slice(5))]);
    body.innerHTML = '<div class="ck-done"><div class="ck-tick"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg></div>' +
      '<h3 id="ck-t">' + title + '</h3><p class="sub">' + sub + '</p>' +
      '<div class="ck-rcpt">' + rows.map(function (r) { return '<div><span>' + r[0] + '</span><b>' + r[1] + '</b></div>'; }).join('') + '</div>' +
      '<div class="ck-bar2"><i></i></div>' +
      '<p class="ck-fine" style="text-align:center">' + (ready
        ? 'Signing you in to your studio…'
        : 'Opening your studio. Sign in with the same number, +91 ' + esc(S.phone || '') + '.') + '</p>' +
      '<button type="button" class="ck-btn" id="ck-go">Open my studio <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 5l7 7-7 7"/></svg></button></div>';
    var fresh = !EXISTING;
    body.querySelector('#ck-go').addEventListener('click', function () { goStudio(true, fresh); });
    setTimeout(function () { goStudio(true, fresh); }, 2400);
  }

  var leaving = false;
  function goStudio(done, fresh) {
    if (leaving) return;
    leaving = true;
    var auth = S.auth;
    clearSaved();
    var ready = !!window.AC_HANDOFF_READY;
    var url;
    if (ready && auth && auth.key) {
      if (auth.user && !auth.user.name && S.name) auth.user.name = S.name;
      var env = { key: auth.key, created: auth.created, user: auth.user, organizations: auth.organizations, onboardingCompleted: !!done, launched: !!fresh };
      url = STUDIO + 'handoff#auth=' + b64url(JSON.stringify(env));
    } else {
      // Studio can't take the session yet: sign in there with the same number.
      url = STUDIO + 'login';
    }
    location.href = url;
  }

  function expired() {
    S.token = null; S.auth = null; S.step = 'phone'; EXISTING = null; save();
    renderPhone();
    setErr('Your session expired. Please verify your number again.');
  }

  // ── live prices (falls back to the built-in list) ─────────────────────
  var pricingLoaded = false;
  function loadPricing() {
    if (pricingLoaded) return;
    pricingLoaded = true;
    api('login/onboarding/pricing').then(function (j) {
      var d = j.data || {};
      // Plans change on the server, so everything shown about them comes from here: price,
      // share kept, storage, video quality, live hours. The built-in list is only a fallback.
      (d.plans || []).forEach(function (p) {
        if (!PLANS[p.key]) return;
        var P = PLANS[p.key];
        if (p.signup_paise || p.fee_paise) P.fee = p.signup_paise || p.fee_paise;
        if (p.label) P.label = p.label;
        if (typeof p.commission_pct === 'number') { P.keep = (100 - p.commission_pct) + '%'; P.fee_pct = p.commission_pct + '%'; }
        var bits = [];
        if (p.storage_bytes) { P.storage = gb(p.storage_bytes); bits.push(P.storage); }
        if (p.video_max) { P.video = /4k/i.test(p.video_max) ? '4K' : p.video_max; bits.push(P.video); }
        if (p.live_hours_month) bits.push(p.live_hours_month + ' live hours a month'); bits.push(p.key === 'starter' ? 'Android app' : 'Android & iOS app (iOS after 30 days)');
        if (typeof p.premium_template === 'boolean') P.premium = p.premium_template;
        if (p.premium_template) bits.push('premium theme');
        if (bits.length) P.meta = bits.join(' · ');
      });
      window.AC_PLANS = PLANS;
      if (PAY_FIRST && (S.step === 'plan' || S.step === 'phone')) paint();
      else if (S.step === 'plan' && !busy) renderPlan();
      paintAside();
    }, function () { pricingLoaded = false; });
  }

  // ── studio handoff readiness probe ────────────────────────────────────
  function probeHandoff() {
    var s = document.createElement('script');
    s.src = HANDOFF_PROBE + '?t=' + Math.floor(Date.now() / 3.6e6);
    s.async = true;
    s.onerror = function () {};
    document.head.appendChild(s);
  }

  // ── wire up ───────────────────────────────────────────────────────────
  function bind() {
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-checkout]');
      if (!a) return;
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;
      // Plans this sheet doesn't sell (the monthly ones, see ORDER) go to studio as plain links.
      var want = a.getAttribute('data-plan');
      if (want && ORDER.indexOf(want) < 0) return;
      e.preventDefault();
      // A page can let the educator pick their subject first (data-vertical on the button).
      var v = a.getAttribute('data-vertical');
      if (v && VERTICALS.indexOf(v) >= 0) VERTICAL = v;
      open(a.getAttribute('data-plan'), a.getAttribute('data-where'));
    });
    // A number typed on the page itself (form[data-checkout-form]): the sheet opens with the code on its way.
    document.addEventListener('submit', function (e) {
      var f = e.target;
      if (!f.matches || !f.matches('[data-checkout-form]')) return;
      e.preventDefault();
      var i = f.querySelector('input'), v = i.value.replace(/\D/g, '').replace(/^(?:91|0)(?=\d{10}$)/, ''), ok = /^[6-9]\d{9}$/.test(v);
      f.classList.toggle('bad', !ok); i.setAttribute('aria-invalid', ok ? 'false' : 'true');
      if (!ok) { i.focus(); return; }
      open(f.getAttribute('data-plan'), f.getAttribute('data-where'));
      var ph = body && body.querySelector('#ck-ph'), go = body && body.querySelector('#ck-go');
      if (ph && go && !busy) { ph.value = v; go.click(); }
    });
    // Resume after a refresh mid-checkout (e.g. the OTP SMS took the educator away).
    if (S.token && (S.step === 'details' || S.step === 'plan' || paidGet()) && Q.get('checkout') !== '0') {
      open(S.plan, 'resume');
    } else if (Q.get('checkout') === '1') {
      open(S.plan, 'url');
    }
  }
  probeHandoff();
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind); else bind();

  window.ACCheckout = { open: open, close: close };
})();
