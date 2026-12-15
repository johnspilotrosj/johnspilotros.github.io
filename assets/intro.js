/* Dry Creek Services: homepage logo intro.
 *
 * The gate (_build/intro-gate.js, inlined in the homepage <head>) decides whether to play and adds `intro-pending`
 * to <html>, which hides the header logo and the hero. This script draws the mark
 * (foothills, sun, creek) large in the middle of the screen, builds the name letter
 * by letter, then shrinks each piece into its exact place in the header and hands
 * back to the page. A tap, click, key or scroll skips it.
 *
 * All styling lives in site.css; this script only uses the Web Animations API and
 * CSSOM properties, which the site's Content-Security-Policy allows.
 */
(function () {
  'use strict';
  var html = document.documentElement;
  if (!html.classList.contains('intro-pending') || !Element.prototype.animate) {
    html.classList.remove('intro-pending');
    return;
  }

  var EASE = 'cubic-bezier(.22,1,.36,1)';
  var FLY = 'cubic-bezier(.65,0,.35,1)';

  function start() {
    try { run(); } catch (err) { html.classList.remove('intro-pending'); }
  }

  clearTimeout(window.__introFailsafe);
  // Opened in a background tab: show the page for now, play when the tab is first shown.
  if (document.visibilityState === 'hidden') {
    html.classList.remove('intro-pending');
    var onShow = function () {
      if (document.visibilityState !== 'visible') return;
      document.removeEventListener('visibilitychange', onShow);
      if (window.scrollY > 40) return; // they already scrolled into the page
      html.classList.add('intro-pending');
      start();
    };
    document.addEventListener('visibilitychange', onShow);
    return;
  }
  start();

  function split(text) {
    return text.split('').map(function (ch) {
      return '<span class="ch">' + (ch === ' ' ? '&nbsp;' : ch) + '</span>';
    }).join('');
  }

  function run() {
    var real = document.querySelector('.site-head .logo');
    var realMark = real && real.querySelector('.logo-mark');
    var realText = real && real.querySelector('.logo-text');
    if (!realMark || !realText) { html.classList.remove('intro-pending'); return; }

    // Size the big logo so it fills most of a phone screen and caps out on desktop.
    var logoW = real.getBoundingClientRect().width || 190;
    var k = Math.max(1.3, Math.min(3.4, (window.innerWidth * 0.84) / logoW));

    var ov = document.createElement('div');
    ov.className = 'dc-intro';
    ov.setAttribute('aria-hidden', 'true');
    ov.style.setProperty('--k', String(k));
    ov.innerHTML = '<div class="dc-intro-bg"></div>' +
      '<div class="dc-intro-logo">' + realMark.outerHTML +
      '<span class="dc-intro-text"><span class="dc-intro-name">' + split('Dry Creek') + '</span>' +
      '<span class="dc-intro-sub">' + split('Services') + '</span></span></div>' +
      '<div class="dc-intro-skip">' + (matchMedia('(hover: hover)').matches ? 'Click' : 'Tap') + ' to skip</div>';
    document.body.appendChild(ov);
    html.classList.add('intro-live');

    var q = function (s) { return ov.querySelector(s); };
    var bg = q('.dc-intro-bg'), mark = q('.logo-mark'), text = q('.dc-intro-text'),
        name = q('.dc-intro-name'), sub = q('.dc-intro-sub'), skip = q('.dc-intro-skip');
    var anims = [];
    var done = false;
    var push = function (a) { anims.push(a); return a; };

    push(skip.animate([{ opacity: 0 }, { opacity: .6 }], { duration: 600, delay: 900, fill: 'forwards' }));

    // 1. Draw the mark: ridge, sun, then the two creek lines.
    var strokes = Array.prototype.slice.call(mark.querySelectorAll('path'));
    strokes.forEach(function (s, i) {
      var len = s.getTotalLength();
      s.style.strokeDasharray = len;
      s.style.strokeDashoffset = len;
      push(s.animate([{ strokeDashoffset: len }, { strokeDashoffset: 0 }],
        { duration: i === 0 ? 900 : 650, delay: 150 + i * 210, easing: EASE, fill: 'forwards' }));
    });
    var markDone = 150 + strokes.length * 210 + 200;

    // 2. Build the name, draw the amber rule, then spell out SERVICES.
    var fontReady = Promise.race([
      document.fonts && document.fonts.load ? document.fonts.load('800 1em "Bricolage Grotesque"') : Promise.resolve(),
      new Promise(function (r) { setTimeout(r, 700); })
    ]).catch(function () {});

    fontReady.then(function () {
      if (done) return;
      var nameCh = Array.prototype.slice.call(name.querySelectorAll('.ch'));
      var subCh = Array.prototype.slice.call(sub.querySelectorAll('.ch'));
      nameCh.forEach(function (c, i) {
        push(c.animate([{ opacity: 0, transform: 'translateY(.5em) scale(.9)' }, { opacity: 1, transform: 'none' }],
          { duration: 560, delay: markDone + i * 45, easing: EASE, fill: 'forwards' }));
      });
      var ruleStart = markDone + nameCh.length * 45 + 80;
      var rule = (2 * k) + 'px';
      push(sub.animate([{ backgroundSize: '0% ' + rule }, { backgroundSize: '100% ' + rule }],
        { duration: 600, delay: ruleStart, easing: EASE, fill: 'forwards' }));
      var subStart = ruleStart + 260;
      subCh.forEach(function (c, i) {
        push(c.animate([{ opacity: 0, transform: 'translateY(-.4em)' }, { opacity: 1, transform: 'none' }],
          { duration: 420, delay: subStart + i * 50, easing: EASE, fill: 'forwards' }));
      });
      var built = subStart + subCh.length * 50 + 420 + 500; // plus a short hold
      var clock = push(ov.animate([], { duration: built })); // same clock as the drawing
      clock.finished.then(fly, function () {});
    });

    // 3. Shrink each piece into the real header logo (FLIP) while the backdrop fades.
    function fly() {
      if (done) return;
      // Swap the letter spans for plain text so kerning matches the header exactly.
      name.textContent = 'Dry Creek';
      sub.textContent = 'Services';
      ov.classList.add('dc-landing'); // colors shift from the dark screen to the header's
      var pairs = [[mark, realMark], [text, realText]];
      var last = null;
      pairs.forEach(function (p) {
        var from = p[0].getBoundingClientRect(), to = p[1].getBoundingClientRect();
        if (!to.width) {
          push(p[0].animate([{ opacity: 1 }, { opacity: 0 }], { duration: 400, fill: 'forwards' }));
          return;
        }
        var s = to.width / from.width;
        last = push(p[0].animate([{ transform: 'none' },
          { transform: 'translate(' + (to.left - from.left) + 'px,' + (to.top - from.top) + 'px) scale(' + s + ')' }],
          { duration: 900, easing: FLY, fill: 'forwards' }));
      });
      push(bg.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 650, delay: 200, easing: 'ease-out', fill: 'forwards' }));
      skip.remove();
      if (last) last.onfinish = finish; else finish();
    }

    // 4. Hand back: show the real logo and fade the hero in.
    function finish() {
      if (done) return;
      done = true;
      ['click', 'keydown', 'wheel', 'touchstart'].forEach(function (t) { window.removeEventListener(t, finish, true); });
      html.classList.remove('intro-pending', 'intro-live');
      var hero = document.querySelectorAll('.hero-copy > *, .hero .trust');
      Array.prototype.forEach.call(hero, function (el, i) {
        el.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }],
          { duration: 700, delay: i * 60, easing: EASE, fill: 'backwards' });
      });
      var fade = ov.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 160, fill: 'forwards' });
      fade.onfinish = function () { anims.forEach(function (a) { a.cancel(); }); ov.remove(); };
    }

    ['click', 'keydown', 'wheel', 'touchstart'].forEach(function (t) {
      window.addEventListener(t, finish, { capture: true, passive: true });
    });
  }
})();
