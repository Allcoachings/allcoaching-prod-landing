/* /landing/new-year: funnel events, the buy bar and the feature carousel. */
(function () {
  'use strict';
  var d = document, PAGE = 'lp_new_year_27', dl = window.dataLayer = window.dataLayer || [];
  var $ = function (s) { return d.querySelector(s); };
  function push(ev, x) {
    var o = { event: ev, event_id: 'ob.' + Date.now().toString(36) + '.' + Math.random().toString(36).slice(2, 10), page: PAGE, page_variant: 'v6', currency: 'INR' };
    for (var k in x) o[k] = x[k];
    dl.push(o);
  }
  push('ob_view', {});
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-ev]');
    if (a) push(a.getAttribute('data-ev'), { where: a.getAttribute('data-where') || '', plan: a.getAttribute('data-plan') || '' });
  });

  // ── scroll depth, the parts seen, and the buy bar ──
  var sent = {}, stick = $('#stick'), hero = $('#hero-cta'), plans = $('#plans'), seen = 0;
  var parts = [].slice.call(d.querySelectorAll('[data-ch]'));
  var names = stick.getAttribute('data-parts').split('|');
  function onScroll() {
    var p = (scrollY + innerHeight) / d.documentElement.scrollHeight * 100, now = 0, r = plans.getBoundingClientRect();
    [50, 90].forEach(function (x) { if (p >= x && !sent[x]) { sent[x] = 1; push('ob_scroll', { depth: x }); } });
    parts.forEach(function (el, i) { if (el.getBoundingClientRect().top < innerHeight * .55) now = i + 1; });
    if (now !== seen) {
      if (now > (sent.part || 0)) { sent.part = now; push('ob_part', { part: names[now - 1] }); }
      seen = now;
    }
    stick.classList.toggle('on', hero.getBoundingClientRect().bottom < 0 && (r.top > innerHeight * .7 || r.bottom < innerHeight * .3));
  }
  addEventListener('scroll', onScroll, { passive: true });

  // ── all features: one category card at a time, moving right to left, without an end ──
  var fr = $('#fr'), n = fr.children.length, calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  var hold = false, vis = false, wait = 0;
  [].slice.call(fr.children).forEach(function (el) {
    var c = el.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.querySelector('.mo').tabIndex = -1; fr.appendChild(c);
  });
  function go(dir) {
    var step = fr.children[1].offsetLeft - fr.children[0].offsetLeft, i = Math.round(fr.scrollLeft / step);
    // the second half is a copy of the first, so this jump cannot be seen
    if (dir > 0 && i >= n) { i -= n; fr.scrollTo({ left: i * step, behavior: 'instant' }); }
    if (dir < 0 && i < 1) { i += n; fr.scrollTo({ left: i * step, behavior: 'instant' }); }
    fr.scrollTo({ left: (i + dir) * step, behavior: calm ? 'instant' : 'smooth' });
  }
  function rest() { wait = Date.now() + 6000; }
  // "See all" opens every card together, so the row stays level; it also stops the movement for reading
  fr.addEventListener('click', function (e) {
    if (!e.target.closest('.mo')) return;
    var open = fr.classList.toggle('open');
    [].slice.call(fr.querySelectorAll('.mo')).forEach(function (b) { b.setAttribute('aria-expanded', open); b.textContent = open ? 'Show less' : b.getAttribute('data-more'); });
    rest(); if (open) push('ob_features_open', {});
  });
  $('#f-prev').addEventListener('click', function () { rest(); go(-1); });
  $('#f-next').addEventListener('click', function () { rest(); go(1); });
  fr.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') hold = true; });
  fr.addEventListener('pointerleave', function () { hold = false; });
  fr.addEventListener('focus', function () { if (fr.matches(':focus-visible')) hold = true; });
  fr.addEventListener('blur', function () { hold = false; });
  ['touchstart', 'touchmove', 'wheel', 'keydown'].forEach(function (t) { fr.addEventListener(t, rest, { passive: true }); });
  new IntersectionObserver(function (e) { vis = e[e.length - 1].isIntersecting; }, { threshold: .3 }).observe(fr);
  setInterval(function () { if (!calm && !hold && !fr.classList.contains('open') && vis && !d.hidden && Date.now() > wait && !$('.ck-ov')) go(1); }, 3200);
})();
