/**
 * Chiringuito Dolce Vita — interacciones y animaciones sutiles
 */
(function () {
  "use strict";

  // Header: fondo al hacer scroll
  var header = document.getElementById('site-header');
  function onScroll() {
    if (window.scrollY > 40) header.classList.add('scrolled');
    else header.classList.remove('scrolled');
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Menú móvil
  var toggle = document.getElementById('menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () { nav.classList.toggle('open'); });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); });
    });
  }

  // ---- Reveal robusto (no depende solo de IntersectionObserver) ----
  var revs = Array.prototype.slice.call(
    document.querySelectorAll('.reveal, .reveal-left, .reveal-right')
  );

  function revealEl(el) {
    if (el.classList.contains('in')) return;
    el.classList.add('in');
    if (el.dataset.counted !== '1' && el.querySelector) startCounters(el);
  }

  function checkReveals() {
    var vh = window.innerHeight || document.documentElement.clientHeight;
    for (var i = revs.length - 1; i >= 0; i--) {
      var el = revs[i];
      var r = el.getBoundingClientRect();
      if (r.top < vh * 0.9 && r.bottom > 0) {
        revealEl(el);
        revs.splice(i, 1);
      }
    }
  }

  window.addEventListener('scroll', checkReveals, { passive: true });
  window.addEventListener('resize', checkReveals);
  window.addEventListener('load', checkReveals);
  checkReveals();

  // Red de seguridad: nada puede quedar invisible permanentemente
  setTimeout(function () {
    document.querySelectorAll('.reveal, .reveal-left, .reveal-right').forEach(function (el) {
      el.classList.add('in');
    });
    // Si la animación no avanzó (rAF throttled), fija el valor final directo
    document.querySelectorAll('[data-count]').forEach(function (el) {
      if (el.textContent === '0' || el.dataset.counted !== '1') {
        var meta = parseFloat(el.dataset.count);
        var dec = el.dataset.decimal ? parseInt(el.dataset.decimal) : 0;
        el.textContent = dec
          ? (meta / Math.pow(10, dec)).toFixed(dec).replace('.', ',')
          : String(Math.round(meta));
        el.dataset.counted = '1';
      }
    });
  }, 2600);

  // ---- Contadores ----
  function animateCount(el) {
    if (el.dataset.counted === '1') return;
    el.dataset.counted = '1';
    var meta = parseFloat(el.dataset.count);
    var dec = el.dataset.decimal ? parseInt(el.dataset.decimal) : 0;
    var dur = 1500, t0 = null;
    function step(ts) {
      if (!t0) t0 = ts;
      var p = Math.min((ts - t0) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      var val = meta * eased;
      if (dec) el.textContent = (val / Math.pow(10, dec)).toFixed(dec).replace('.', ',');
      else el.textContent = Math.round(val);
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  function startCounters(scope) {
    (scope.querySelectorAll ? scope.querySelectorAll('[data-count]') : []).forEach(animateCount);
  }
  function runAllCounters() {
    document.querySelectorAll('[data-count]').forEach(animateCount);
  }
})();
