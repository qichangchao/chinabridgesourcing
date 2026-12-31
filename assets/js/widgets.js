/* CBS floating chat widget + back-to-top. Loaded on every page (defer). */
(function () {
  'use strict';

  /* ---- WhatsApp chat widget ------------------------------------------- */
  var widget = document.querySelector('[data-chat-widget]');
  if (widget) {
    var toggle = widget.querySelector('[data-chat-toggle]');
    var panel = widget.querySelector('.chat-widget__panel');
    var closeBtn = widget.querySelector('[data-chat-close]');

    var setOpen = function (open, moveFocus) {
      if (!panel || !toggle) return;
      panel.hidden = !open;
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.classList.toggle('chat-open', open);
      if (moveFocus) {
        var target = open ? panel.querySelector('a, button') : toggle;
        if (target) target.focus({ preventScroll: true });
      }
    };

    toggle.addEventListener('click', function () { setOpen(panel.hidden, true); });
    if (closeBtn) closeBtn.addEventListener('click', function () { setOpen(false, true); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && panel && !panel.hidden) setOpen(false, true);
    });
    document.addEventListener('click', function (e) {
      if (panel && !panel.hidden && !widget.contains(e.target)) setOpen(false, false);
    });
  }

  /* ---- Back to top ----------------------------------------------------- */
  var toTop = document.querySelector('[data-to-top]');
  if (toTop) {
    var sync = function () {
      var y = window.pageYOffset || document.documentElement.scrollTop || 0;
      var doc = document.documentElement;
      var nearBottom = (y + window.innerHeight) >= (doc.scrollHeight - 150);
      toTop.classList.toggle('is-visible', y > 640 && !nearBottom);
    };
    window.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
    toTop.addEventListener('click', function () {
      var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      try {
        window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
      } catch (err) {
        window.scrollTo(0, 0);
      }
    });
  }
})();
