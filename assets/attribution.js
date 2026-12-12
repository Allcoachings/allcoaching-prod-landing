/* AllCoaching attribution — where each educator really came from.

   - Reads utm_*, gclid, gbraid, wbraid, fbclid, twclid, msclkid from the URL.
   - Stores the first touch and the last touch in a 90-day cookie on
     .allcoaching.in (`ac_attr`), readable by the studio on the same parent
     domain. v3 (2-Dec-26): the FIRST visit is always kept, with the page it
     landed on and where it came from, even with no tags and no referrer (the
     ChatGPT, WhatsApp and Instagram apps often send none) — before, such a
     visitor was simply "Direct".
   - v3: a random visitor id (`vid`) in the same cookie. Each page view is sent
     to the CRM (admin.allcoaching.in/crm/visit/: the id, the page, where it
     came from and the tags — nothing personal), so a lead can be shown every
     page it read before it got in touch. The studio sends the id with the
     sign-up.
   - v3: WhatsApp buttons pre-fill "… (Ref: AC-<ID>)", so a WhatsApp lead is
     joined to the pages it read.
   - v4 (12-Dec-26): Microsoft Clarity (loaded by GTM) is told the visitor id,
     and the page's Clarity project / user / session ids go to the CRM as a
     second beacon (`kind: "replay"`), so each page view on a lead opens its
     screen recording. Only those ids are sent.
   - Sets `_fbc` (Meta click ID format) when an fbclid arrives, so the studio
     and the Conversions API can send it even before the pixel loads.
   - Appends the last-touch params to every studio.allcoaching.in link.
   - Pushes them to dataLayer as `ac_attribution` for GTM. */
(function () {
  var KEYS = /^(utm_[a-z_]+|gclid|gbraid|wbraid|fbclid|twclid|msclkid)$/;
  var DOMAIN = /allcoaching\.in$/.test(location.hostname) ? '; domain=.allcoaching.in' : '';
  var MAX = 60 * 60 * 24 * 90;
  var VISIT_URL = 'https://admin.allcoaching.in/crm/visit/';

  function readCookie(name) {
    var m = document.cookie.match(new RegExp('(?:^|; )' + name + '=([^;]*)'));
    return m ? decodeURIComponent(m[1]) : null;
  }
  function writeCookie(name, value) {
    document.cookie = name + '=' + encodeURIComponent(value) + '; path=/; max-age=' + MAX + DOMAIN + '; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '');
  }
  function outsideRef() {
    try {
      var r = document.referrer || '';
      if (!r) return '';
      return /(^|\.)allcoaching\.in$/.test(new URL(r).hostname) ? '' : r.slice(0, 200);
    } catch (e) { return ''; }
  }
  function newVid() {
    var s = '';
    try {
      var a = new Uint8Array(10);
      (window.crypto || window.msCrypto).getRandomValues(a);
      for (var i = 0; i < a.length; i++) s += (a[i] % 36).toString(36);
    } catch (e) {
      s = (Date.now().toString(36) + Math.random().toString(36).slice(2)).slice(0, 10);
    }
    return s;
  }

  var now = {}, has = false;
  try {
    new URLSearchParams(location.search).forEach(function (v, k) {
      if (KEYS.test(k) && v) { now[k] = v.slice(0, 200); has = true; }
    });
  } catch (e) {}

  var store = {};
  try { store = JSON.parse(readCookie('ac_attr') || '{}') || {}; } catch (e) { store = {}; }
  var changed = false;
  if (!store.vid || !/^[a-z0-9]{8,16}$/.test(store.vid)) { store.vid = newVid(); changed = true; }
  // The studio may have flattened the cookie (utm_* / referrer / landing_page
  // at the top level): that already is a first touch.
  var hadFirst = !!(store.first || store.landing_page || store.referrer || store.utm_source || store.gclid);
  var ref = outsideRef();
  if (has) {
    now.ts = Date.now();
    now.lp = location.pathname;
    if (ref) now.ref = ref;
    if (!hadFirst) store.first = now;
    store.last = now;
    changed = true;
    if (now.fbclid && !readCookie('_fbc')) writeCookie('_fbc', 'fb.1.' + now.ts + '.' + now.fbclid);
  } else if (!hadFirst) {
    // No tags. Keep the first visit anyway: the page they landed on (a blog
    // post, the pricing page) and, when there is one, the outside site that
    // sent them (Google, YouTube, ChatGPT…).
    store.first = { ts: Date.now(), lp: location.pathname };
    if (ref) store.first.ref = ref;
    changed = true;
  }
  if (changed) { try { writeCookie('ac_attr', JSON.stringify(store)); } catch (e) {} }

  // One page view to the CRM. sendBeacon with a plain-text body: no preflight,
  // and it survives the page being closed.
  try {
    var view = { vid: store.vid, url: location.href.slice(0, 500), title: (document.title || '').slice(0, 200) };
    if (document.referrer) view.ref = document.referrer.slice(0, 300);
    Object.keys(now).forEach(function (k) { if (KEYS.test(k)) view[k] = now[k]; });
    var body = JSON.stringify(view);
    if (navigator.sendBeacon) navigator.sendBeacon(VISIT_URL, new Blob([body], { type: 'text/plain' }));
    else fetch(VISIT_URL, { method: 'POST', body: body, mode: 'no-cors', keepalive: true });
  } catch (e) {}

  // Microsoft Clarity. The stub queues calls until GTM loads Clarity (the same
  // stub Clarity's own snippet uses, so neither replaces the other).
  try {
    var clarity = window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
    clarity('identify', store.vid, undefined, undefined, 'AC-' + store.vid.toUpperCase());
    clarity('set', 'ac_vid', store.vid);
    var pageUrl = location.href.slice(0, 500);
    clarity('metadata', function (m) {
      try {
        if (!m || !m.projectId || !m.userId || !m.sessionId) return;
        var rb = JSON.stringify({ kind: 'replay', vid: store.vid, url: pageUrl,
          clarity: [m.projectId, m.userId, m.sessionId].join('/') });
        if (navigator.sendBeacon) navigator.sendBeacon(VISIT_URL, new Blob([rb], { type: 'text/plain' }));
        else fetch(VISIT_URL, { method: 'POST', body: rb, mode: 'no-cors', keepalive: true });
      } catch (e) {}
    }, false);
  } catch (e) {}

  var last = store.last || {};
  var qs = new URLSearchParams();
  Object.keys(last).forEach(function (k) { if (KEYS.test(k)) qs.set(k, last[k]); });
  var q = qs.toString();

  var dl = window.dataLayer = window.dataLayer || [];
  if (q) dl.push({ event: 'ac_attribution', ac_first: store.first || null, ac_last: last });

  function tagOne(a) {
    if (!q || !a || a.getAttribute('data-attr') === '1') return;
    try {
      var u = new URL(a.href);
      qs.forEach(function (v, k) { if (!u.searchParams.has(k)) u.searchParams.set(k, v); });
      a.href = u.toString();
      a.setAttribute('data-attr', '1');
    } catch (e) {}
  }

  // WhatsApp buttons: pre-fill a message carrying the visitor's Ref, so the
  // CRM can join the chat to the pages they read. An existing message keeps
  // its words; the Ref goes on the end.
  var REF = 'Ref: AC-' + store.vid.toUpperCase();
  var WA = 'a[href*="api.whatsapp.com/send"], a[href*="wa.me/"], a[href*="whatsapp://send"]';
  function tagWa(a) {
    if (!a || a.getAttribute('data-wa-ref') === '1') return;
    try {
      var u = new URL(a.href);
      var text = u.searchParams.get('text') || "Hi AllCoaching, I'd like to know more about starting my own academy.";
      if (text.indexOf('Ref: AC-') < 0) text += ' (' + REF + ')';
      // %20, not "+": some WhatsApp versions show a "+" for each space.
      u.searchParams.delete('text');
      var h = u.toString();
      a.href = h + (h.indexOf('?') < 0 ? '?' : '&') + 'text=' + encodeURIComponent(text);
      a.setAttribute('data-wa-ref', '1');
    } catch (e) {}
  }

  function tag() {
    var i, links = document.querySelectorAll('a[href*="studio.allcoaching.in"]');
    if (q) for (i = 0; i < links.length; i++) tagOne(links[i]);
    var wa = document.querySelectorAll(WA);
    for (i = 0; i < wa.length; i++) tagWa(wa[i]);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tag); else tag();
  // Links added after load (plan cards, the monthly/yearly toggle, chat
  // widgets) are tagged at the moment they are clicked.
  function onPress(e) {
    var t = e.target;
    if (!t || !t.closest) return;
    var a = t.closest('a[href*="studio.allcoaching.in"]');
    if (a) tagOne(a);
    var w = t.closest(WA);
    if (w) tagWa(w);
  }
  document.addEventListener('mousedown', onPress, true);
  document.addEventListener('touchstart', onPress, { capture: true, passive: true });
  document.addEventListener('click', onPress, true);
  document.addEventListener('keydown', function (e) { if (e.key === 'Enter') onPress(e); }, true);
})();
