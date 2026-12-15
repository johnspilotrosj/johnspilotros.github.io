/* Dry Creek Services: menu, header state, reveal-on-scroll, quote form. No dependencies. */
(function () {
  'use strict';
  var root = document.documentElement;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* old /services/#slug links go to the new service pages */
  var legacy = { '#dryer-vent-cleaning': 1, '#landscaping': 1, '#junk-removal': 1, '#power-washing': 1 };
  if (location.pathname === '/services/' && legacy[location.hash]) { location.replace('/' + location.hash.slice(1) + '/'); return; }

  var head = $('.site-head');
  var onScroll = function () { head.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var burger = $('#burger');
  var menu = $('#mobile-menu');
  function setMenu(open) {
    menu.hidden = !open;
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (open) { var first = $('a', menu); if (first) first.focus(); }
  }
  burger.addEventListener('click', function () { setMenu(menu.hidden); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { setMenu(false); burger.focus(); } });
  window.addEventListener('resize', function () { if (window.innerWidth > 1100 && !menu.hidden) setMenu(false); });

  /* reveal on scroll: content is visible by default; only hidden once JS has confirmed it can show it again */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && 'IntersectionObserver' in window) {
    root.classList.add('js');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    $$('.reveal').forEach(function (el, i) {
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight) { el.classList.add('in'); return; }
      el.style.transitionDelay = (i % 4) * 70 + 'ms';
      io.observe(el);
    });
  }

  /* quote form */
  var form = $('#quote-form');
  if (form) {
    var sel = $('#service');
    var want = new URLSearchParams(location.search).get('service');
    if (want && sel) $$('option', sel).forEach(function (o) { if (o.getAttribute('data-slug') === want) sel.value = o.value; });
    /* ?from=doorhanger (QR codes, ads, outreach links) preselects how they heard about us */
    var src = $('#source');
    var from = new URLSearchParams(location.search).get('from');
    if (from && src) $$('option', src).forEach(function (o) { if (o.getAttribute('data-key') === from) src.value = o.value; });
    var status = $('#form-status');
    var submit = $('#quote-submit');
    var label = submit.innerHTML;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.querySelector('[name=_gotcha]').value) return;
      submit.disabled = true;
      submit.textContent = 'Sending...';
      status.className = 'form-status';
      status.textContent = '';
      var data = new FormData(form);
      data.append('_replyto', form.querySelector('[name=email]').value);
      data.append('_subject', 'Quote request: ' + (sel ? sel.value : 'service'));
      fetch(form.action, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) { return r.ok; })
        .catch(function () { return false; })
        .then(function (ok) {
          submit.disabled = false;
          submit.innerHTML = label;
          if (ok) {
            form.reset();
            status.className = 'form-status ok';
            status.textContent = 'Request sent. We will be in touch today.';
          } else {
            status.className = 'form-status err';
            status.textContent = 'Could not send. Please call (208) 985-5394.';
          }
        });
    });
  }
})();
