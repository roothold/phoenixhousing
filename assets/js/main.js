// Phoenix Housing Group site scripts
(function () {
  document.documentElement.classList.remove('no-js');

  // Mobile navigation
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  function setNav(open) {
    if (!toggle || !nav) { return; }
    if (open) { var hb = document.querySelector('.site-header').getBoundingClientRect().bottom; document.documentElement.style.setProperty('--nav-top', Math.round(hb) + 'px'); }
    nav.classList.toggle('open', open);
    document.body.classList.toggle('nav-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () { setNav(!nav.classList.contains('open')); });
    nav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setNav(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { setNav(false); toggle.focus(); } });
    window.matchMedia('(min-width: 1080px)').addEventListener('change', function (m) { if (m.matches) { setNav(false); } });
  }

  // Header hairline once the page scrolls
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // Scroll reveal
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Hero embers: a few warm sparks drifting upward after the dawn sequence.
  (function () {
    var canvas = document.querySelector('.hero-embers');
    if (!canvas || !canvas.getContext) { return; }
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { return; }
    var ctx = canvas.getContext('2d');
    var hero = canvas.parentNode;
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var W = 0, H = 0, parts = [], running = false, visible = true, raf = 0, last = 0;
    var COLORS = ['255,214,140', '246,190,90', '227,163,42', '214,120,60'];
    function size() {
      W = hero.clientWidth; H = hero.clientHeight;
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var target = Math.round(Math.min(46, Math.max(16, W / 30)));
      while (parts.length < target) { parts.push(spawn(true)); }
      parts.length = target;
    }
    function spawn(anywhere) {
      return {
        x: W * (0.15 + Math.random() * 0.7) + (Math.random() - 0.5) * W * 0.2,
        y: anywhere ? H * (0.35 + Math.random() * 0.65) : H + 10 + Math.random() * 40,
        r: 0.6 + Math.random() * 1.8,
        vy: 12 + Math.random() * 34,
        sway: 6 + Math.random() * 18, phase: Math.random() * 6.28, freq: 0.4 + Math.random() * 0.9,
        life: 0, max: 5 + Math.random() * 7,
        c: COLORS[(Math.random() * COLORS.length) | 0]
      };
    }
    function frame(t) {
      if (!running) { return; }
      var dt = Math.min(0.05, (t - (last || t)) / 1000); last = t;
      ctx.clearRect(0, 0, W, H);
      ctx.globalCompositeOperation = 'lighter';
      for (var i = 0; i < parts.length; i++) {
        var p = parts[i];
        p.life += dt; p.y -= p.vy * dt; p.phase += p.freq * dt;
        var x = p.x + Math.sin(p.phase) * p.sway;
        var k = p.life / p.max;
        var a = (k < 0.15 ? k / 0.15 : 1 - (k - 0.15) / 0.85) * 0.85;
        if (k >= 1 || p.y < -20) { parts[i] = spawn(false); continue; }
        var g = ctx.createRadialGradient(x, p.y, 0, x, p.y, p.r * 5);
        g.addColorStop(0, 'rgba(' + p.c + ',' + a.toFixed(3) + ')');
        g.addColorStop(0.35, 'rgba(' + p.c + ',' + (a * 0.35).toFixed(3) + ')');
        g.addColorStop(1, 'rgba(' + p.c + ',0)');
        ctx.fillStyle = g;
        ctx.beginPath(); ctx.arc(x, p.y, p.r * 5, 0, 6.2832); ctx.fill();
      }
      raf = requestAnimationFrame(frame);
    }
    function update() {
      var should = visible && !document.hidden;
      if (should && !running) { running = true; last = 0; raf = requestAnimationFrame(frame); }
      if (!should && running) { running = false; cancelAnimationFrame(raf); }
    }
    size();
    window.addEventListener('resize', function () { size(); }, { passive: true });
    document.addEventListener('visibilitychange', update);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) { visible = e[0].isIntersecting; update(); }).observe(hero);
    }
    // Let the dawn sequence lead; embers arrive as "rise again." lands.
    setTimeout(function () { canvas.classList.add('on'); update(); }, 1600);
  })();

  // Pre-select a contact topic from the URL, e.g. /contact?topic=media
  var params = new URLSearchParams(window.location.search);
  var topicKey = params.get('topic');
  if (topicKey) {
    document.querySelectorAll('select[data-topic-select]').forEach(function (sel) {
      Array.prototype.forEach.call(sel.options, function (o) { if (o.getAttribute('data-key') === topicKey) { sel.value = o.value; } });
    });
  }

  // Forms: submit in the background, then always land on the branded thank-you page
  var ENDPOINT = 'https://formsubmit.co/ajax/admin@phoenixhousinggroup.com';
  document.querySelectorAll('form[data-phg-form]').forEach(function (form) {
    form.addEventListener('submit', function (ev) {
      // "At least one" checkbox groups (e.g. best days to call)
      var groups = form.querySelectorAll('[data-require-one]');
      for (var i = 0; i < groups.length; i++) {
        if (!groups[i].querySelector('input:checked')) {
          ev.preventDefault();
          var first = groups[i].querySelector('input');
          if (first) { first.setCustomValidity('Please choose at least one option.'); first.reportValidity(); first.addEventListener('change', function () { this.setCustomValidity(''); }, { once: true }); }
          return;
        }
      }
      if (!window.fetch || !window.FormData) { return; } // very old browsers: normal POST into the hidden frame
      ev.preventDefault();
      var btn = form.querySelector('button[type=submit]');
      var label = btn ? btn.innerHTML : '';
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      var note = form.querySelector('.form-error');
      if (note) { note.remove(); }
      var data = new FormData(form);
      data.delete('_next'); data.delete('_captcha');
      var smsBox = form.querySelector('input[name="sms_consent"]');
      if (smsBox) { data.set('sms_consent', smsBox.checked ? 'Yes, opted in to text messages' : 'No, did not opt in'); }
      fetch(ENDPOINT, { method: 'POST', headers: { 'Accept': 'application/json' }, body: data })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, body: j }; }); })
        .then(function (res) {
          if (res.ok || (res.body && String(res.body.message || '').toLowerCase().indexOf('activat') > -1)) {
            window.location.href = '/thank-you';
          } else { throw new Error(res.body && res.body.message ? res.body.message : 'Send failed'); }
        })
        .catch(function () {
          if (btn) { btn.disabled = false; btn.innerHTML = label; }
          var p = document.createElement('p');
          p.className = 'form-error';
          p.setAttribute('role', 'alert');
          p.textContent = 'Sorry, your message could not be sent just now. Please try again in a moment.';
          form.appendChild(p);
        });
    });
  });

  // "Other" fields: reveal a text box when Other is chosen
  document.querySelectorAll('input[type=checkbox][data-toggle]').forEach(function (cb) {
    var target = document.getElementById(cb.getAttribute('data-toggle'));
    if (!target) { return; }
    cb.addEventListener('change', function () { target.hidden = !cb.checked; if (cb.checked) { target.focus(); } else { target.value = ''; } });
  });
  var ins = document.getElementById('in-insurance');
  if (ins) {
    var insOther = ins.parentNode.querySelector('.other-field');
    ins.addEventListener('change', function () { var show = ins.value === 'Other insurance'; insOther.hidden = !show; if (!show) { insOther.value = ''; } });
  }

  // Footer year
  var y = document.querySelector('[data-year]');
  if (y) { y.textContent = new Date().getFullYear(); }
})();
