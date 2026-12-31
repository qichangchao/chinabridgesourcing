/* China Bridge Sourcing — interaction layer (no dependencies) */
(function () {
  'use strict';

  var doc = document.documentElement;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function on(el, ev, fn, opts) { if (el) el.addEventListener(ev, fn, opts); }

  /* ----------------------------------------------------------------------
     Scroll progress + nav state (rAF throttled)
     ---------------------------------------------------------------------- */
  var progressBar = $('.scroll-progress__bar');
  var siteNav = $('.site-nav');
  var ticking = false;
  function paintScroll() {
    var y = window.pageYOffset || doc.scrollTop || 0;
    if (progressBar) {
      var max = doc.scrollHeight - window.innerHeight;
      var ratio = max > 0 ? Math.min(Math.max(y / max, 0), 1) : 0;
      progressBar.style.transform = 'scaleX(' + ratio + ')';
    }
    if (siteNav) siteNav.classList.toggle('is-scrolled', y > 24);
    ticking = false;
  }
  function requestScrollPaint() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(paintScroll);
    }
  }
  on(window, 'scroll', requestScrollPaint, { passive: true });
  on(window, 'resize', requestScrollPaint);
  paintScroll();

  /* ----------------------------------------------------------------------
     Mobile menu
     ---------------------------------------------------------------------- */
  var navToggle = $('.nav-toggle');
  var mobileMenu = $('#mobile-menu');
  var menuLinks = mobileMenu ? $$('a', mobileMenu) : [];

  function setMenu(open, restoreFocus) {
    if (!navToggle || !mobileMenu) return;
    navToggle.setAttribute('aria-expanded', String(open));
    mobileMenu.classList.toggle('is-open', open);
    mobileMenu.setAttribute('aria-hidden', String(!open));
    document.body.classList.toggle('menu-open', open);
    menuLinks.forEach(function (link, i) {
      link.style.transitionDelay = open ? Math.min(60 + i * 45, 360) + 'ms' : '0ms';
    });
    if (open) {
      window.setTimeout(function () { if (menuLinks[0]) menuLinks[0].focus(); }, reduceMotion ? 0 : 220);
    } else if (restoreFocus !== false) {
      navToggle.focus();
    }
  }

  if (navToggle && mobileMenu) {
    navToggle.setAttribute('aria-controls', 'mobile-menu');
    navToggle.addEventListener('click', function () {
      var open = navToggle.getAttribute('aria-expanded') !== 'true';
      setMenu(open);
    });
    mobileMenu.addEventListener('click', function (e) {
      if (e.target.closest('a')) setMenu(false, false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && mobileMenu.classList.contains('is-open')) {
        setMenu(false);
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 1040 && mobileMenu.classList.contains('is-open')) setMenu(false, false);
    });
  }

  /* ----------------------------------------------------------------------
     Scroll reveals
     ---------------------------------------------------------------------- */
  $$('[data-reveal-stagger]').forEach(function (group) {
    $$('[data-reveal]', group).forEach(function (el, i) {
      if (!el.style.getPropertyValue('--reveal-delay')) el.style.setProperty('--reveal-delay', (i * 70) + 'ms');
    });
  });

  var revealEls = $$('[data-reveal]');
  if (!hasIO || reduceMotion) {
    revealEls.forEach(function (el) { el.classList.add('is-visible'); });
  } else {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach(function (el) { revealObserver.observe(el); });
  }

  /* ----------------------------------------------------------------------
     Manifesto: each word activates as it crosses a reading line
     ---------------------------------------------------------------------- */
  $$('.reveal-text').forEach(function (el) {
    var text = (el.getAttribute('data-text') || el.textContent || '').replace(/\s+/g, ' ').trim();
    if (!text) return;
    var words = text.split(' ');
    var accentWords = (el.getAttribute('data-accent') || '').toLowerCase().split(',').map(function (w) { return w.trim(); }).filter(Boolean);
    el.setAttribute('aria-label', text);
    el.textContent = '';
    var frag = document.createDocumentFragment();
    var spans = [];
    words.forEach(function (word, i) {
      var span = document.createElement('span');
      span.className = 'word';
      span.setAttribute('aria-hidden', 'true');
      span.textContent = word;
      var bare = word.toLowerCase().replace(/[^a-z0-9]/g, '');
      if (accentWords.indexOf(bare) !== -1) span.classList.add('word--accent');
      frag.appendChild(span);
      if (i < words.length - 1) frag.appendChild(document.createTextNode(' '));
      spans.push(span);
    });
    el.appendChild(frag);

    if (!hasIO || reduceMotion) {
      spans.forEach(function (s) { s.classList.add('is-in'); });
      return;
    }
    var wordObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          wordObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '-30% 0px -44% 0px', threshold: 0 });
    spans.forEach(function (s) { wordObserver.observe(s); });
  });

  /* ----------------------------------------------------------------------
     Fee estimator
     ---------------------------------------------------------------------- */
  var FEE_STEPS = [100, 250, 300, 500, 750, 1000, 2500, 5000, 10000, 25000];

  function formatMoney(value, decimals) {
    var n = decimals === undefined ? (Number.isInteger(value) ? 0 : 2) : decimals;
    return '$' + value.toLocaleString('en-US', { minimumFractionDigits: n, maximumFractionDigits: n });
  }

  function feeFor(value) {
    if (value <= 500) {
      return { rate: '10%', rateLong: '10% service fee', fee: value * 0.10, tier: 'small', sub: '10% of a ' + formatMoney(value) + ' product order.' };
    }
    if (value <= 1000) {
      return { rate: '5%', rateLong: '5% service fee', fee: value * 0.05, tier: 'standard', sub: '5% of a ' + formatMoney(value) + ' product order.' };
    }
    return { rate: 'Below 5%', rateLong: 'Volume rate below 5%', fee: null, tier: 'volume', sub: 'Volume rate: the larger the order, the lower the percentage. Exact fee in your contract.' };
  }

  $$('[data-fee-estimator]').forEach(function (root) {
    var range = $('[data-fee-range]', root);
    var amountEl = $('[data-fee-amount]', root);
    var rateEl = $('[data-fee-rate]', root);
    var valueEl = $('[data-fee-value]', root);
    var subEl = $('[data-fee-sub]', root);
    var wrap = $('.range', root);
    var tiers = $$('[data-fee-tier]', root);
    if (!range || !amountEl) return;

    function setValue(value, fromSlider) {
      var closest = 0;
      FEE_STEPS.forEach(function (step, i) {
        if (Math.abs(step - value) < Math.abs(FEE_STEPS[closest] - value)) closest = i;
      });
      var v = FEE_STEPS[closest];
      var result = feeFor(v);
      if (!fromSlider) range.value = String(closest);

      amountEl.textContent = result.fee === null ? 'Custom' : formatMoney(result.fee, 2);
      amountEl.classList.toggle('is-custom', result.fee === null);
      if (rateEl) rateEl.textContent = result.rate;
      if (valueEl) valueEl.textContent = formatMoney(v);
      if (subEl) subEl.textContent = result.sub;
      if (wrap) wrap.style.setProperty('--pct', (closest / (FEE_STEPS.length - 1) * 100) + '%');
      range.setAttribute('aria-valuetext', formatMoney(v) + ' order value. ' + result.rateLong + '.');
      tiers.forEach(function (tier) {
        var active = tier.getAttribute('data-fee-tier') === result.tier;
        tier.classList.toggle('is-active', active);
        tier.setAttribute('aria-pressed', String(active));
      });
    }

    on(range, 'input', function () { setValue(FEE_STEPS[parseInt(range.value, 10)] || 100, true); });
    $$('[data-fee-value]', root).forEach(function (btn) {
      on(btn, 'click', function () { setValue(parseInt(btn.getAttribute('data-fee-value'), 10), false); });
    });
    setValue(FEE_STEPS[parseInt(range.value, 10)] || 750, true);
  });

  /* ----------------------------------------------------------------------
     Tab sets: product explorer, OEM/ODM toggle, process rail
     ---------------------------------------------------------------------- */
  function initTabset(root, options) {
    if (!root) return;
    var opts = options || {};
    var buttons = $$('[role="tab"]', root);
    if (!buttons.length) return;

    function panelFor(btn) {
      var id = btn.getAttribute('aria-controls');
      return id ? document.getElementById(id) : null;
    }

    function activate(btn, focus) {
      buttons.forEach(function (b) {
        var selected = b === btn;
        b.setAttribute('aria-selected', String(selected));
        b.setAttribute('tabindex', selected ? '0' : '-1');
        var panel = panelFor(b);
        if (!panel) return;
        if (selected) {
          panel.hidden = false;
          panel.classList.remove('is-entering');
          void panel.offsetWidth;
          panel.classList.add('is-entering');
        } else {
          panel.hidden = true;
          panel.classList.remove('is-entering');
        }
      });
      if (focus) btn.focus();
      if (opts.onChange) opts.onChange(btn);
    }

    buttons.forEach(function (btn, i) {
      btn.addEventListener('click', function () { activate(btn, false); });
      btn.addEventListener('keydown', function (e) {
        var key = e.key;
        var next = -1;
        var vertical = opts.vertical;
        if (key === 'ArrowRight' || key === 'ArrowDown') next = (i + 1) % buttons.length;
        else if (key === 'ArrowLeft' || key === 'ArrowUp') next = (i - 1 + buttons.length) % buttons.length;
        else if (key === 'Home') next = 0;
        else if (key === 'End') next = buttons.length - 1;
        else return;
        if (key === 'ArrowUp' && !vertical) return;
        if (key === 'ArrowDown' && !vertical) return;
        e.preventDefault();
        activate(buttons[next], true);
      });
    });
  }

  $$('[data-explorer]').forEach(function (root) { initTabset(root, { vertical: false }); });
  $$('[data-duo]').forEach(function (root) { initTabset(root, { vertical: false }); });
  $$('[data-process]').forEach(function (root) { initTabset(root, { vertical: true }); });

  /* ----------------------------------------------------------------------
     FAQ accordion
     ---------------------------------------------------------------------- */
  $$('[data-faq]').forEach(function (root) {
    var items = $$('.faq-item', root);
    items.forEach(function (item) {
      var btn = $('.faq-q', item);
      var panel = btn ? document.getElementById(btn.getAttribute('aria-controls')) : null;
      if (!btn || !panel) return;
      btn.addEventListener('click', function () {
        var isOpen = btn.getAttribute('aria-expanded') === 'true';
        // close siblings for a calm, single-open reading rhythm
        items.forEach(function (other) {
          if (other === item) return;
          var ob = $('.faq-q', other);
          var op = ob ? document.getElementById(ob.getAttribute('aria-controls')) : null;
          if (!ob || !op) return;
          ob.setAttribute('aria-expanded', 'false');
          other.classList.remove('is-open');
          op.hidden = true;
        });
        if (isOpen) {
          btn.setAttribute('aria-expanded', 'false');
          item.classList.remove('is-open');
          panel.hidden = true;
        } else {
          btn.setAttribute('aria-expanded', 'true');
          item.classList.add('is-open');
          panel.hidden = false;
          panel.classList.remove('is-entering');
          void panel.offsetWidth;
          if (!reduceMotion) panel.classList.add('is-entering');
        }
      });
    });
  });

  /* ----------------------------------------------------------------------
     Insights filter
     ---------------------------------------------------------------------- */
  $$('[data-filter-bar]').forEach(function (bar) {
    var buttons = $$('[data-filter]', bar);
    var scope = bar.getAttribute('data-filter-scope') ? document.getElementById(bar.getAttribute('data-filter-scope')) : document;
    var cards = $$('[data-category]', scope);
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var filter = btn.getAttribute('data-filter');
        buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
        cards.forEach(function (card) {
          var match = filter === 'all' || card.getAttribute('data-category') === filter;
          card.hidden = !match;
        });
      });
    });
  });

  /* ----------------------------------------------------------------------
     Copy helpers
     ---------------------------------------------------------------------- */
  function copyText(text, button, fallbackEl) {
    function done(ok) {
      if (!button) return;
      if (button._copyTimer) window.clearTimeout(button._copyTimer);
      if (!button._copyOriginalHTML) button._copyOriginalHTML = button.innerHTML;
      button.textContent = ok ? 'Copied' : 'Press Ctrl+C';
      button._copyTimer = window.setTimeout(function () {
        button.innerHTML = button._copyOriginalHTML;
        button._copyOriginalHTML = '';
        button._copyTimer = null;
      }, 2000);
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { legacy(); });
    } else {
      legacy();
    }
    function legacy() {
      if (fallbackEl && fallbackEl.select) {
        fallbackEl.focus();
        fallbackEl.select();
        try { done(document.execCommand('copy')); } catch (err) { done(false); }
      } else {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
        document.body.removeChild(ta);
        done(ok);
      }
    }
  }

  $$('[data-copy]').forEach(function (btn) {
    on(btn, 'click', function () {
      var targetSel = btn.getAttribute('data-copy-target');
      var target = targetSel ? $(targetSel) : null;
      var text = target ? (target.value !== undefined ? target.value : target.textContent) : btn.getAttribute('data-copy');
      copyText(text || '', btn, target && target.select ? target : null);
    });
  });

  /* ----------------------------------------------------------------------
     Contact brief form (client-side only; hands off to WhatsApp or email)
     ---------------------------------------------------------------------- */
  $$('[data-contact-form]').forEach(function (form) {
    var summary = $('[data-form-summary]', form);
    var result = $('[data-form-result]', form);
    var preview = $('#brief-preview');
    var waLink = $('#brief-wa');
    var emailLink = $('#brief-email');
    var editBtn = $('[data-edit-brief]', form);
    var copyBtn = $('[data-copy-brief]');
    var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

    function fieldWrap(input) { return input.closest('.field'); }
    function errorEl(input) { return fieldWrap(input) ? $('.field__error', fieldWrap(input)) : null; }

    function setError(input, message) {
      var wrap = fieldWrap(input);
      var err = errorEl(input);
      if (wrap) wrap.classList.add('is-invalid');
      input.setAttribute('aria-invalid', 'true');
      if (err) {
        if (!err.id) err.id = input.name + '-error';
        input.setAttribute('aria-describedby', err.id);
        err.textContent = message;
      }
    }

    function clearError(input) {
      var wrap = fieldWrap(input);
      var err = errorEl(input);
      if (wrap) wrap.classList.remove('is-invalid');
      input.removeAttribute('aria-invalid');
      if (err) err.textContent = '';
    }

    var fields = {
      name: form.elements.namedItem('name'),
      email: form.elements.namedItem('email'),
      company: form.elements.namedItem('company'),
      product: form.elements.namedItem('product'),
      quantity: form.elements.namedItem('quantity'),
      destination: form.elements.namedItem('destination'),
      service: form.elements.namedItem('service'),
      message: form.elements.namedItem('message')
    };

    Object.keys(fields).forEach(function (key) {
      var input = fields[key];
      if (!input) return;
      on(input, 'input', function () { if (fieldWrap(input) && fieldWrap(input).classList.contains('is-invalid')) clearError(input); });
      on(input, 'change', function () { if (fieldWrap(input) && fieldWrap(input).classList.contains('is-invalid')) clearError(input); });
    });

    function validate() {
      var errors = [];
      function req(key, message) {
        var input = fields[key];
        if (!input) return;
        var value = input.value.trim();
        if (!value) { setError(input, message); errors.push(input); }
        else clearError(input);
      }
      req('name', 'Please add your name.');
      if (fields.email) {
        var email = fields.email.value.trim();
        if (!email) { setError(fields.email, 'Please add your email address.'); errors.push(fields.email); }
        else if (!emailPattern.test(email)) { setError(fields.email, 'That email looks incomplete. Use a format like name@company.com.'); errors.push(fields.email); }
        else clearError(fields.email);
      }
      req('product', 'Tell us what product or category you need.');
      req('service', 'Choose the service that fits best.');
      if (fields.message) {
        var msg = fields.message.value.trim();
        if (!msg) { setError(fields.message, 'Please add a few details about your project.'); errors.push(fields.message); }
        else if (msg.length < 10) { setError(fields.message, 'Please add a little more detail so we can respond usefully.'); errors.push(fields.message); }
        else clearError(fields.message);
      }
      return errors;
    }

    function getVal(key) {
      var input = fields[key];
      return input ? input.value.trim() : '';
    }

    function buildMessage() {
      var lines = [];
      lines.push('Hello CBS team,');
      lines.push('');
      lines.push('I would like to discuss a sourcing project.');
      lines.push('');
      lines.push('Name: ' + getVal('name'));
      if (getVal('company')) lines.push('Company: ' + getVal('company'));
      lines.push('Email: ' + getVal('email'));
      lines.push('Product or category: ' + getVal('product'));
      if (getVal('quantity')) lines.push('Quantity or order value: ' + getVal('quantity'));
      if (getVal('destination')) lines.push('Destination: ' + getVal('destination'));
      lines.push('Service needed: ' + getVal('service'));
      lines.push('');
      lines.push('Project details:');
      lines.push(getVal('message'));
      lines.push('');
      lines.push('Sent from the China Bridge Sourcing website.');
      return lines.join('\n');
    }

    on(form, 'submit', function (e) {
      e.preventDefault();
      var errors = validate();
      if (errors.length) {
        if (summary) {
          summary.textContent = 'Please fix the highlighted fields and try again.';
          summary.classList.add('is-visible');
        }
        errors[0].focus();
        if (result) result.hidden = true;
        return;
      }
      if (summary) { summary.textContent = ''; summary.classList.remove('is-visible'); }

      var message = buildMessage();
      var subject = 'Sourcing inquiry: ' + getVal('product') + ' | ' + getVal('name');
      if (preview) preview.value = message;
      if (waLink) waLink.href = 'https://wa.me/8618972981890?text=' + encodeURIComponent(message);
      if (emailLink) emailLink.href = 'mailto:tubestochina@gmail.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(message);
      if (result) {
        result.hidden = false;
        result.classList.remove('is-entering');
        void result.offsetWidth;
        if (!reduceMotion) result.classList.add('is-entering');
        result.focus({ preventScroll: true });
        window.setTimeout(function () {
          result.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'nearest' });
        }, 60);
      }
    });

    on(editBtn, 'click', function () {
      if (result) result.hidden = true;
      if (fields.product) fields.product.focus();
    });

    on(copyBtn, 'click', function () {
      if (preview) copyText(preview.value, copyBtn, preview);
    });

    on(waLink, 'click', function () {
      if (summary && !result) {
        summary.textContent = 'Opening WhatsApp. If nothing happens, use the email option below.';
        summary.classList.add('is-visible');
      }
    });
  });

  /* ----------------------------------------------------------------------
     Misc
     ---------------------------------------------------------------------- */
  $$('[data-year]').forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  // Mark external links that open in a new tab with safe rel attributes
  $$('a[target="_blank"]').forEach(function (a) {
    var rel = (a.getAttribute('rel') || '').split(/\s+/).filter(Boolean);
    if (rel.indexOf('noopener') === -1) rel.push('noopener');
    if (rel.indexOf('noreferrer') === -1) rel.push('noreferrer');
    a.setAttribute('rel', rel.join(' '));
  });
})();
