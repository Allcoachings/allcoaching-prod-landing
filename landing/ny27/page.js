/* /landing/new-year and /landing/free-trial: funnel events, the buy bar and the feature carousel. */
(function () {
  'use strict';
  var d = document, CFG = window.AC_CHECKOUT || {}, PAGE = CFG.page || 'lp_new_year_27', dl = window.dataLayer = window.dataLayer || [];
  var $ = function (s) { return d.querySelector(s); };
  function push(ev, x) {
    var o = { event: ev, event_id: 'ob.' + Date.now().toString(36) + '.' + Math.random().toString(36).slice(2, 10), page: PAGE, page_variant: CFG.lp || 'v7', currency: 'INR' };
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

  // ── New Year: fireworks behind the hero and the closing panel, and 2027 written in sparks ──
  // Drawn only while on screen; a still picture when the visitor asked for less motion.
  var HUES = ['255,255,255', '169,190,255', '127,227,255', '186,160,255', '255,194,166'];
  function pick(a) { return a[Math.random() * a.length | 0]; }
  function sky(cv) {
    var g = cv.getContext('2d'), W, H, k = Math.min(devicePixelRatio || 1, 2), on = false, last = 0, next = 0, sparks = [], flares = [], stars = [], side = 0;
    if (!g) return;
    function size() {
      W = cv.clientWidth; H = cv.clientHeight; cv.width = W * k; cv.height = H * k; g.setTransform(k, 0, 0, k, 0, 0);
      stars = []; for (var i = 0; i < W * H / 9000; i++) stars.push([Math.random() * W, Math.random() * H * .8, Math.random() * .9 + .3, Math.random() * 6]);
      if (calm) still();
    }
    // Bursts keep to the sides on a wide screen, so the words stay easy to read.
    function burst(big) {
      side = 1 - side;
      var wide = W > 900, x = wide ? W * (side ? .8 + Math.random() * .16 : .04 + Math.random() * .16) : W * (side ? .8 : .06) + Math.random() * W * .14;
      var y = H * (wide ? .12 + Math.random() * .4 : .08 + Math.random() * .18), v = (wide ? 330 : 170) * (big ? 1.25 : .7 + Math.random() * .4), h = pick(HUES), h2 = pick(HUES), n = wide ? 110 : 60;
      flares.push({ x: x, y: y, t: 0, h: h, r: v * .55 });
      // Directions spread over a ball, seen from the front: dense in the middle, uneven at the edge.
      for (var i = 0; i < n; i++) {
        var a = i * 2.39996 + Math.random() * .25, z = 1 - 2 * (i + .5) / n, r = v * Math.sqrt(1 - z * z) * (.82 + Math.random() * .3);
        sparks.push({ x: x, y: y, u: Math.cos(a) * r, w: Math.sin(a) * r, t: 0, l: 1.3 + Math.random() * 1.1, h: Math.random() < .7 ? h : h2, p: [] });
      }
    }
    function step(s, dt) { s.p.push(s.x, s.y); if (s.p.length > 28) s.p.splice(0, 2); s.t += dt; var f = Math.pow(.13, dt); s.u *= f; s.w = s.w * f + 46 * dt; s.x += s.u * dt; s.y += s.w * dt; }
    function draw(now) {
      g.clearRect(0, 0, W, H);
      stars.forEach(function (s) { g.fillStyle = 'rgba(214,224,255,' + (.22 + .22 * Math.sin(now / 900 + s[3])) + ')'; g.beginPath(); g.arc(s[0], s[1], s[2], 0, 7); g.fill(); });
      g.globalCompositeOperation = 'lighter'; g.lineCap = 'round';
      flares.forEach(function (f) {
        var a = Math.max(0, 1 - f.t / .9), q = g.createRadialGradient(f.x, f.y, 0, f.x, f.y, f.r);
        q.addColorStop(0, 'rgba(' + f.h + ',' + (.34 * a) + ')'); q.addColorStop(1, 'rgba(' + f.h + ',0)'); g.fillStyle = q; g.fillRect(f.x - f.r, f.y - f.r, f.r * 2, f.r * 2);
      });
      sparks.forEach(function (s) {
        var a = Math.max(0, 1 - s.t / s.l), m = s.p.length; a = Math.pow(a, .8) * (s.t > s.l * .55 ? .45 + .55 * Math.random() : 1);
        // the tail in three lengths, each brighter and thicker towards the spark
        for (var j = 0; j < 3; j++) {
          var i = Math.floor(m / 2 * j / 3) * 2; if (i >= m) continue;
          g.strokeStyle = 'rgba(' + s.h + ',' + (a * (.16 + .2 * j)).toFixed(3) + ')'; g.lineWidth = .7 + j * .45;
          g.beginPath(); g.moveTo(s.p[i], s.p[i + 1]); for (i += 4; i < m; i += 4) g.lineTo(s.p[i], s.p[i + 1]); g.lineTo(s.x, s.y); g.stroke();
        }
        g.fillStyle = 'rgba(255,255,255,' + a.toFixed(3) + ')'; g.beginPath(); g.arc(s.x, s.y, 1.15, 0, 7); g.fill();
      });
      g.globalCompositeOperation = 'source-over';
    }
    function still() { sparks = []; flares = []; for (var i = 0; i < 4; i++) burst(i < 2); sparks.forEach(function (s) { for (var j = 0; j < 34; j++) step(s, .016); s.t *= .6; }); flares.forEach(function (f) { f.t = .5; }); draw(0); }
    function frame(now) {
      if (!on || d.hidden || $('.ck-ov.on')) { last = 0; if (on) setTimeout(function () { requestAnimationFrame(frame); }, 400); return; }
      var dt = Math.min(.04, last ? (now - last) / 1000 : .016); last = now;
      if (now > next) { burst(Math.random() < .3); next = now + (W > 900 ? 650 : 1000) + Math.random() * 700; }
      sparks.forEach(function (s) { step(s, dt); }); sparks = sparks.filter(function (s) { return s.t < s.l; }); flares.forEach(function (f) { f.t += dt; }); flares = flares.filter(function (f) { return f.t < .9; });
      draw(now); requestAnimationFrame(frame);
    }
    size();
    var w0 = innerWidth; addEventListener('resize', function () { if (innerWidth !== w0) { w0 = innerWidth; size(); } });
    if (!calm) new IntersectionObserver(function (e) { var v = e[e.length - 1].isIntersecting; if (v && !on) { on = true; requestAnimationFrame(frame); } else if (!v) on = false; }).observe(cv);
  }
  [].slice.call(d.querySelectorAll('[data-fx]')).forEach(sky);

  function year() {
    var b = $('.yr b'), cv = d.createElement('canvas'), g = cv.getContext('2d'), k = Math.min(devicePixelRatio || 1, 2), W = b.offsetWidth, H = b.offsetHeight, dots = [], t0 = 0;
    if (!g || !W) return;
    var cs = getComputedStyle(b); cv.width = W * k; cv.height = H * k;
    g.font = '700 ' + parseFloat(cs.fontSize) * k + 'px ' + cs.fontFamily; if ('letterSpacing' in g) g.letterSpacing = parseFloat(cs.letterSpacing) * k + 'px';
    g.textBaseline = 'middle'; g.fillText(b.textContent, 0, H * k * .53);
    var px = g.getImageData(0, 0, cv.width, cv.height).data, gap = Math.max(3, W / 104);
    for (var y = gap / 2; y < H; y += gap) for (var x = gap / 2; x < W; x += gap) {
      if (px[((y * k | 0) * cv.width + (x * k | 0)) * 4 + 3] > 120) dots.push({ x: x, y: y, a: Math.random() * 6.28, r: 30 + Math.random() * 90, p: Math.random() * 6.28, h: Math.random() < .72 ? HUES[0] : pick(HUES), d: Math.random() * .5 });
    }
    b.appendChild(cv); b.parentNode.classList.add('lit'); g.setTransform(k, 0, 0, k, 0, 0);
    var seenYr = true;
    function paint(now) {
      if (!t0) t0 = now;
      var t = calm ? 9 : (now - t0) / 1000;
      g.clearRect(0, 0, W, H);
      dots.forEach(function (o) {
        var e = Math.min(1, Math.max(0, (t - o.d) / 1.1)), q = Math.pow(1 - e, 3), tw = calm ? .92 : .74 + .26 * Math.sin(now / 420 + o.p);
        g.fillStyle = 'rgba(' + o.h + ',' + (e * tw).toFixed(3) + ')'; g.beginPath();
        g.arc(o.x + Math.cos(o.a) * o.r * q, o.y + Math.sin(o.a) * o.r * q, gap * (.3 + .1 * tw), 0, 7); g.fill();
      });
      if (!calm) { if (seenYr && !d.hidden) requestAnimationFrame(paint); else setTimeout(function () { requestAnimationFrame(paint); }, 400); }
    }
    new IntersectionObserver(function (e) { seenYr = e[e.length - 1].isIntersecting; }).observe(b);
    requestAnimationFrame(paint);
  }
  if (!$('.yr b')) return;
  if (d.fonts && d.fonts.ready) d.fonts.ready.then(year); else year();
})();
