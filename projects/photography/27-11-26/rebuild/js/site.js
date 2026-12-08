/* Runtime for the rebuilt site. Replaces Showit's 87 KB engine + jQuery.
   Handles: entrance fades, block show/hide, block states, simple galleries, scroll triggers. */
(function () {
  var doc = document, root = doc.documentElement, B = window.__blocks || {};
  var mq = window.matchMedia('(min-width:768px)');
  var lay = function () { return mq.matches ? 'd' : 'm'; };
  var one = function (s, c) { return (c || doc).querySelector(s); };
  var all = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };
  // blog posts number repeated blocks ("comments-form(1)"), so fall back to the block's slug
  var blockEl = function (slug) { return doc.getElementById(slug) || doc.querySelector('[data-bid="' + slug + '"]'); };

  // phones: once the page scrolls, the top menu bar becomes a floating frosted bar so the logo
  // and menu icon never sit loose over photos or text; at the very top it stays as designed
  (function () {
    var st = doc.createElement('style');
    st.textContent = '@media (max-width:767px){' +
      '.sib-top-menu-white::before,.sib-top-menu-black::before{content:"";position:absolute;z-index:0;left:calc(6*var(--u));right:calc(6*var(--u));top:calc(4*var(--u));bottom:0;' +
      'border-radius:calc(14*var(--u));opacity:0;transition:opacity .25s ease;pointer-events:none;box-shadow:0 2px 16px rgba(0,0,0,.10);' +
      '-webkit-backdrop-filter:blur(16px) saturate(140%);backdrop-filter:blur(16px) saturate(140%)}' +
      '.sib-top-menu-white::before{background:rgba(28,25,22,.40)}' +
      '.sib-top-menu-black::before{background:rgba(243,240,234,.80)}' +
      '.sib-top-menu-black>.ss-bg,.sib-top-menu-black>.ss{transition:opacity .25s ease,background-color .25s ease}' +
      '.scr .sib-top-menu-white::before,.scr .sib-top-menu-black::before{opacity:1}' +
      '.scr .sib-top-menu-black>.ss-bg{opacity:0}.scr .sib-top-menu-black>.ss{background-color:transparent!important}' +
      '.sie-top-menu-black_view-1_15{transition:transform .25s ease}' +
      '.scr .sie-top-menu-black_view-1_15{transform:translateX(calc(8*var(--u)))}' +
      // 8 Dec 2026 (Hadi): on phones the bar slides away when scrolling down and returns as soon as the reader scrolls up
      '.sib-top-menu-white,.sib-top-menu-black{transition:transform .3s ease;will-change:transform}}' +
      // desktop: the menu scrolls away as designed; when the reader scrolls back UP it slides in
      // as a floating frosted bar, and slides out again as soon as they scroll down
      '@media (min-width:768px){' +
      '.sib-top-menu-white,.sib-top-menu-black{position:sticky;top:calc(-1*var(--mh,200px));z-index:40;transition:transform .3s ease}' +
      '.mnt .sib-top-menu-white,.mnt .sib-top-menu-black{transition:none}' +
      '.sib-menu-open,.sib-menu-open-1{z-index:60!important}' +
      '.sib-sticky-closed-menu,.sib-sticky-closed-menu-1,.sib-sticky-menu{display:none!important}' +
      '.sib-top-menu-white::before,.sib-top-menu-black::before{content:"";position:absolute;z-index:0;left:16px;right:16px;top:calc(8*var(--u));height:calc(86*var(--u));' +
      'border-radius:18px;opacity:0;transition:opacity .25s ease;pointer-events:none;box-shadow:0 4px 24px rgba(0,0,0,.10);' +
      '-webkit-backdrop-filter:blur(18px) saturate(140%);backdrop-filter:blur(18px) saturate(140%)}' +
      '.sib-top-menu-white::before{background:rgba(28,25,22,.42)}' +
      '.sib-top-menu-black::before{background:rgba(243,240,234,.82)}' +
      '.sib-top-menu-black>.ss-bg,.sib-top-menu-black>.ss{transition:opacity .25s ease,background-color .25s ease}' +
      '.sie-top-menu-white_view-1_2{transition:opacity .25s ease}' +
      '.mup .sib-top-menu-white::before,.mup .sib-top-menu-black::before{opacity:1}' +
      '.mup .sib-top-menu-black>.ss-bg{opacity:0}.mup .sib-top-menu-black>.ss{background-color:transparent!important}' +
      '.mup .sie-top-menu-white_view-1_2{opacity:0}' +
      '[class*="sie-top-menu-white_view-"][class$="_13"],[class*="sie-top-menu-black_view-"][class$="_13"]{transition:transform .25s ease}' +
      '.mup [class*="sie-top-menu-white_view-"][class$="_13"],.mup [class*="sie-top-menu-black_view-"][class$="_13"]{transform:translateX(14px)}}';
    doc.head.appendChild(st);
    var on = false, up = false, down = false, lastY = window.scrollY || 0;
    var bar = function () { return one('.sib-top-menu-white') || one('.sib-top-menu-black'); };
    var chk = function () {
      var y = window.scrollY || 0, s = y > 10;
      if (s !== on) { on = s; root.classList.toggle('scr', s); }
      var b = bar(); if (!b) { lastY = y; return; }
      if (!mq.matches) {
        // phones (8 Dec 2026): hide the bar when scrolling down past it, bring it back on any scroll up or at the top
        var ph = b.offsetHeight;
        all('[class*="sie-"]', b).forEach(function (e) { var r = e.getBoundingClientRect(), t = b.getBoundingClientRect().top; if (r.height && r.bottom - t > ph) ph = r.bottom - t; });
        var pd = y - lastY;
        if (y <= 10) down = false;
        else if (pd > 4 && y > ph) down = true;
        else if (pd < -4) down = false;
        if (Math.abs(pd) > 4 || y <= 10) lastY = y;
        if (up) { up = false; root.classList.remove('mup'); }
        root.classList.toggle('mdn', down);
        b.style.transform = down ? 'translateY(-' + Math.ceil(ph + 16) + 'px)' : '';
        return;
      }
      // the block itself can be 1px tall with the menu overflowing it, so measure what it shows
      var bt = b.getBoundingClientRect().top, h = b.offsetHeight;
      all('[class*="sie-"]', b).forEach(function (e) { var r = e.getBoundingClientRect(); if (r.height && r.bottom - bt > h) h = r.bottom - bt; });
      h = Math.ceil(Math.max(h, 120 * parseFloat(getComputedStyle(root).getPropertyValue('--u') || 1) || 0)) + 4;
      root.style.setProperty('--mh', h + 'px');
      var d = y - lastY;
      if (y <= 10) up = false;
      else if (d < -4 && y > h) up = true;     // scrolling back up, past the menu: bring the bar in
      else if (d > 4) up = false;              // scrolling down: let it go
      if (Math.abs(d) > 4 || y <= 10) lastY = y;
      root.classList.toggle('mup', up);
      // while the bar is in and the page is near the top, pin it exactly to the top edge
      root.classList.toggle('mnt', up && y < h);
      b.style.transform = up ? 'translateY(' + Math.min(y, h) + 'px)' : '';
    };
    addEventListener('scroll', chk, { passive: true }); addEventListener('resize', chk); chk();
  })();

  // true viewport width without the scrollbar, for edge-locked elements
  var setVw = function () { root.style.setProperty('--vw', root.clientWidth + 'px'); };
  setVw(); addEventListener('resize', setVw);

  // entrance fades
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { (e.target._tr || e.target).classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    // the wrapper has no box of its own; watch the element it wraps, which can sit far from its block
    all('.tr').forEach(function (el) { var t = one('.se', el) || el; t._tr = el; io.observe(t); });
  } else { all('.tr').forEach(function (el) { el.classList.add('in'); }); }

  // block states
  function setState(slug, idx) {
    var b = blockEl(slug); if (!b) return;
    var ss = all(':scope > .ss', b); if (!ss.length) return;
    idx = ((idx % ss.length) + ss.length) % ss.length;
    ss.forEach(function (s, i) { s.classList.toggle('sactive', i === idx); });
    b.dataset.si = idx;
  }
  Object.keys(B).forEach(function (slug) {
    var aav = B[slug].aav; if (!aav) return;
    var b = blockEl(slug); if (!b || all(':scope > .ss', b).length < 2) return;
    var secs = parseFloat(aav[lay()] || aav.d || aav.m); if (!secs) return;
    setInterval(function () {
      var r = b.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
      setState(slug, (+b.dataset.si || 0) + 1);
    }, Math.max(secs, 1.5) * 1000 + 1000);
  });

  // show / hide
  function show(slug, on) {
    var b = blockEl(slug); if (!b) return;
    var vis = (B[slug] || {}).vis; if (on && vis && vis !== lay()) return;   // block does not exist on this layout
    b.style.display = on ? 'block' : 'none';
    if (on) { b.style.opacity = 0; requestAnimationFrame(function () { b.style.transition = 'opacity .5s'; b.style.opacity = 1; }); }
  }
  function step(g, dir) {
    var im = all('img', g); if (im.length < 2) return;
    var i = im.findIndex(function (x) { return x.classList.contains('on'); });
    if (i < 0) i = 0;
    im[i].classList.remove('on'); im[(i + dir + im.length) % im.length].classList.add('on');
  }
  function run(a, src) {
    if (a.type === 'show') show(a.block, true);
    else if (a.type === 'hide') show(a.block, false);
    else if (a.type === 'change') setState(a.block, +a.state || 0);
    else if (a.type === 'gallery') {
      var sc = src.closest('.sb') || doc, dir = /prev|back|left/i.test(a.action || '') ? -1 : 1;
      var f = one('.sf', sc); if (f && f._go) return f._go(dir);
      var g = one('.sg', sc); if (g) step(g, dir);
    }
  }
  doc.addEventListener('click', function (ev) {
    var sl = ev.target.closest('[data-state*="|"]');
    if (sl) { ev.preventDefault(); var q = sl.getAttribute('data-state').split('|'), bl = blockEl(q[0]);
      if (bl) { var cur = +bl.dataset.si || 0; setState(q[0], q[1] === 'next' ? cur + 1 : q[1] === 'prev' ? cur - 1 : +q[1] || 0); } }
    var t = ev.target.closest('[data-pc]'); if (!t) return;
    try { JSON.parse(t.getAttribute('data-pc')).forEach(function (a) { run(a, t); }); } catch (e) {}
  });

  // hover menus (6 Dec 2026): on devices with a real pointer, the Portfolio item opens its submenu on hover and closes on leaving the menu bar
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    all('.sb[id^="top-menu-"]').forEach(function (bar) {
      if (all(':scope > .ss', bar).length < 2) return;
      var slug = bar.id, timer;
      function openMenu() { clearTimeout(timer); setState(slug, 1); }
      function closeMenu() { clearTimeout(timer); timer = setTimeout(function () { setState(slug, 0); }, 180); }
      all('[data-state^="' + slug + '|"]', bar).forEach(function (a) {
        if (!/portfolio/i.test(a.textContent)) return;
        a.addEventListener('mouseenter', openMenu);
        a.addEventListener('click', function (ev) { ev.preventDefault(); ev.stopPropagation(); setState(slug, (+bar.dataset.si || 0) ? 0 : 1); }, true);
      });
      bar.addEventListener('mouseleave', closeMenu);
      all('a', bar).forEach(function (a) {
        if (/portfolio/i.test(a.textContent)) return;
        a.addEventListener('mouseenter', function () { if (a.closest('.ss') && /elopement|couples|portrait/i.test(a.textContent)) return; closeMenu(); });
      });
    });
  }

  // simple galleries
  all('.sg').forEach(function (g) {
    var aa = parseFloat(g.dataset.aa);
    if (aa) setInterval(function () { var r = g.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight) step(g, 1); }, aa * 1000 + 750);
    else g.addEventListener('click', function () { step(g, 1); });
  });

  // filmstrip galleries: selected cell centred, neighbours scaled down, wraps round
  all('.sf').forEach(function (f) {
    var track = one('.sf-track', f), cells = all('.sf-cell', track), n = cells.length; if (!n) return;
    // triple the set so the strip can wrap without a visible jump
    [0, 1].forEach(function () { cells.forEach(function (c) { var k = c.cloneNode(true); k.setAttribute('aria-hidden', 'true'); k.alt = ''; track.appendChild(k); }); });
    var allc = all('.sf-cell', track), i = n;
    function place(anim) {
      var c = allc[i]; track.style.transition = anim ? '' : 'none';
      allc.forEach(function (x, k) { x.classList.toggle('on', k === i); });
      var x = f.clientWidth / 2 - (c.offsetLeft + c.offsetWidth / 2);
      track.style.transform = 'translate3d(' + x + 'px,0,0)';
      if (!anim) { track.offsetWidth; track.style.transition = ''; }
    }
    f._go = function (dir) {
      i += dir; place(true);
      if (i >= 2 * n || i < n) setTimeout(function () { i = ((i % n) + n) % n + n; place(false); }, 650);
    };
    var ready = function () { place(false); };
    ready(); addEventListener('load', ready); addEventListener('resize', ready);
    allc.forEach(function (c) { if (!c.complete) c.addEventListener('load', ready, { once: true }); });
    var aa = parseFloat(f.dataset.aa);
    if (aa) setInterval(function () { var r = f.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight && !doc.hidden) f._go(1); }, Math.max(aa, 2) * 1000);
    var sx = null; f.addEventListener('pointerdown', function (e) { sx = e.clientX; });
    f.addEventListener('pointerup', function (e) { if (sx === null) return; var d = e.clientX - sx; sx = null; if (Math.abs(d) > 40) f._go(d < 0 ? 1 : -1); });
  });

  // tile galleries: masonry into the shortest column
  function tile(g) {
    var cols = +(mq.matches ? g.dataset.colsD : g.dataset.colsM) || 2, items = all('.stg-item', g);
    var cs = getComputedStyle(g), pad = parseFloat(cs.paddingLeft), W = g.clientWidth - 2 * pad, cw = W / cols, hts = [];
    for (var c = 0; c < cols; c++) hts.push(0);
    items.forEach(function (it) {
      var im = one('img', it), k = hts.indexOf(Math.min.apply(null, hts));
      it.style.width = cw + 'px'; it.style.left = (pad + k * cw) + 'px'; it.style.top = (pad + hts[k]) + 'px';
      var ip = parseFloat(getComputedStyle(it).paddingLeft);
      hts[k] += (cw - 2 * ip) * (im.getAttribute('height') / im.getAttribute('width')) + 2 * ip;
    });
    g.style.height = (Math.max.apply(null, hts) + 2 * pad) + 'px';
  }
  all('.stg').forEach(function (g) { tile(g); addEventListener('resize', function () { tile(g); grow(); }); });

  // blog posts, "The Latest": each excerpt sits directly under its own title, whatever the title's
  // length, and the section grows to fit the longest column (Showit pinned two of the three
  // excerpts to the section bottom, so they drifted away from their titles)
  function stackLatest(b) {
    var xs = [];
    [1, 2, 3].forEach(function (n) { var x = one('.sie-the-latest_view-' + n + '_3', b); if (x) { x.style.top = ''; x.style.left = ''; xs.push(x); } });
    if (lay() !== 'd') return;
    b.style.setProperty('--dh', '0px');
    var base = b.offsetHeight, need = 0;
    [1, 2, 3].forEach(function (n) {
      var t = one('.sie-the-latest_view-' + n + '_2', b), x = one('.sie-the-latest_view-' + n + '_3', b);
      if (!t || !x) return;
      var tw = one('.se-wpt', t), xw = one('.se-wpt', x);
      var top = t.offsetTop + (tw ? tw.offsetHeight : t.offsetHeight) + 14;
      x.style.top = top + 'px'; x.style.left = t.offsetLeft + 'px';
      need = Math.max(need, top + (xw ? xw.offsetHeight : x.offsetHeight) + 40);
    });
    b.style.setProperty('--dh', Math.max(0, Math.round(need - base)) + 'px');
  }

  // dynamic-height blocks grow or shrink with their live content (forms, tile galleries)
  function grow() {
    Object.keys(B).forEach(function (slug) {
      if (!B[slug].dh || B[slug].dh.indexOf(lay()) < 0) return;
      // blog post loops repeat a block several times on one page: size every copy on its own
      all('[data-bid="' + slug + '"]').forEach(function (b) { var delta = null;
      var prev = b.style.getPropertyValue('--dh'); b.style.setProperty('--dh', '0px');   // measure against the designed height
      all('.stg, .si-embed, .se-wpt', b).forEach(function (d) {
        var se = d.closest('.se'); if (!se) return;
        // an embed's real height is its content, not the box Showit drew for it
        var hgt;
        if (d.classList.contains('stg')) hgt = d.offsetHeight;
        else { var keep = d.style.height; d.style.height = 'auto'; hgt = d.offsetHeight; d.style.height = keep; }   // natural content height
        if (!hgt) return;
        var diff = hgt - se.offsetHeight; delta = delta === null ? diff : Math.max(delta, diff);
      });
      b.style.setProperty('--dh', delta === null ? (prev || '0px') : Math.max(0, Math.round(delta)) + 'px');   // blocks grow, never shrink
      if (slug === 'the-latest') stackLatest(b);
      });
    });
  }
  grow(); addEventListener('load', grow);
  if ('ResizeObserver' in window) { var ro = new ResizeObserver(grow); all('.si-embed, .stg, .se-wpt').forEach(function (d) { ro.observe(d); }); }

  // drifting backgrounds: half-speed parallax or fixed, as Showit drew them
  var pars = [], reduce = window.matchMedia('(prefers-reduced-motion:reduce)').matches;
  function parSetup() {
    all('.bgc > .sb-bg').forEach(function (im) { im.style.cssText = im._st || ''; });
    pars = []; if (reduce) return;
    var L = lay(), vh = innerHeight;
    Object.keys(B).forEach(function (slug) {
      var cfg = (B[slug].par || {})[L], b = blockEl(slug); if (!cfg || !b) return;
      Object.keys(cfg).forEach(function (name) {
        var img = one(name ? '.sis-' + slug + '_' + name + ' > .bgc > .sb-bg.bg-' + L + ', .sis-' + slug + '_' + name + ' > .sb-bg.bg-' + L
                           : ':scope > .ss-bg > .bgc > .sb-bg.bg-' + L + ', :scope > .ss-bg > .sb-bg.bg-' + L, b);
        if (!img) return;
        if (!img.parentNode.classList.contains('bgc')) {   // clip box, so the taller image never spills out of its block
          var cs = getComputedStyle(img);   // the stylesheet targets the image as a direct child, so carry its look across
          img._st = 'display:block;object-fit:' + cs.objectFit + ';object-position:' + cs.objectPosition + ';opacity:' + cs.opacity + ';';
          var w = doc.createElement('div'); w.className = 'bgc'; w.style.cssText = 'position:absolute;inset:0;overflow:hidden;pointer-events:none';
          img.parentNode.insertBefore(w, img); w.appendChild(img);
        }
        var h = b.offsetHeight, P = cfg[name];
        if (P === 1) {   // fixed background: pinned by the browser itself and clipped to its block, so nothing is moved by script
          img.parentNode.style.clipPath = 'inset(0)';
          img.style.cssText = (img._st || '') + 'position:fixed;top:0;left:0;right:auto;bottom:auto;width:100%;height:100vh;height:100lvh';
          return;
        }
        img.parentNode.style.clipPath = '';
        img.style.cssText = (img._st || '') + 'top:0;bottom:auto;height:' + Math.ceil(h + (vh - h) * P) + 'px;will-change:transform';
        pars.push({ b: b, img: img, P: P });
      });
    });
    parTick();
  }
  function parTick() {
    for (var i = 0; i < pars.length; i++) {
      var p = pars[i], r = p.b.getBoundingClientRect();
      var near = r.bottom > -innerHeight && r.top < 2 * innerHeight;
      if (near !== p.near) { p.near = near; p.img.style.willChange = near ? 'transform' : 'auto'; }   // only hold a layer while it is close
      if (r.bottom < -50 || r.top > innerHeight + 50) continue;
      p.img.style.transform = 'translate3d(0,' + Math.round(-r.top * p.P) + 'px,0)';
    }
  }
  parSetup(); addEventListener('resize', parSetup); addEventListener('load', parSetup);
  var ptick = false;
  addEventListener('scroll', function () { if (ptick || !pars.length) return; ptick = true; requestAnimationFrame(function () { ptick = false; parTick(); }); }, { passive: true });

  // stuck blocks that later sections have completely covered are switched off, so a browser that is
  // slow to repaint on a fast scroll has nothing underneath to show through
  var stick = [], flow = [];
  var cst = doc.createElement('style'); cst.textContent = '.sb.cov,.sb.cov *{visibility:hidden!important}'; doc.head.appendChild(cst);
  function covSetup() {
    stick.forEach(function (s) { s.b.classList.remove('cov'); });
    stick = []; flow = [];
    all('.sb').forEach(function (b, i) {
      var cs = getComputedStyle(b), z = +cs.zIndex || 0;
      if (cs.display === 'none') return;
      if (cs.position === 'sticky') return stick.push({ b: b, i: i, z: z, off: false });
      var bg = one(':scope > .ss-bg', b);
      if (cs.position === 'relative' && bg && /^rgb\(/.test(getComputedStyle(bg).backgroundColor)) flow.push({ b: b, i: i, z: z });
    });
    covTick();
  }
  function covTick() {
    var vh = innerHeight;
    stick.forEach(function (s) {
      var r = s.b.getBoundingClientRect(), top = Math.max(r.top, 0), bot = Math.min(r.bottom, vh), on = false;
      if (bot > top) {
        var c = top - 400;   // margin, so the block is back well before any of it can be seen
        for (var k = 0; k < flow.length; k++) {
          var f = flow[k]; if (f.i < s.i || f.z < s.z) continue;
          var q = f.b.getBoundingClientRect(); if (!q.height || q.bottom <= c) continue;
          if (q.top > c + 1) break;
          c = q.bottom; if (c >= bot) { on = true; break; }
        }
      }
      if (on !== s.off) { s.off = on; s.b.classList.toggle('cov', on); }
    });
  }
  covSetup(); addEventListener('resize', covSetup); addEventListener('load', covSetup);
  var ctick = false;
  addEventListener('scroll', function () { if (ctick || !stick.length) return; ctick = true; requestAnimationFrame(function () { ctick = false; covTick(); }); }, { passive: true });

  // scroll triggers. A block can itself be sticky, so its natural position is tracked
  // with two in-flow sentinels rather than by observing the block.
  var trig = [];
  Object.keys(B).forEach(function (slug) {
    var ps = B[slug].ps, b = blockEl(slug); if (!ps || !b) return;
    var top = doc.createElement('i'), end = doc.createElement('i');
    top.style.cssText = end.style.cssText = 'display:block;height:0;pointer-events:none';
    b.parentNode.insertBefore(top, b); b.parentNode.insertBefore(end, b.nextSibling);
    trig.push({ b: b, ps: ps, top: top, end: end, seen: false, fired: {}, off: false });
  });
  function checkTrig() {
    trig.forEach(function (t) {
      if (getComputedStyle(t.b).display === 'none') return;
      var on = t.top.getBoundingClientRect().top < innerHeight && t.end.getBoundingClientRect().top > 0;
      var wentOff = !on && t.seen && !t.off, cameOn = on && (!t.seen || t.off);
      t.ps.forEach(function (a, i) {
        var hit = (a.trigger === 'offscreen' && wentOff) || (a.trigger === 'onscreen' && cameOn);
        if (hit && !(a.once && t.fired[i])) { t.fired[i] = 1; run(a, t.b); }
      });
      if (on) { t.seen = true; t.off = false; } else if (t.seen) t.off = true;
    });
  }
  if (trig.length) {
    var tick = false;
    addEventListener('scroll', function () { if (tick) return; tick = true; requestAnimationFrame(function () { tick = false; checkTrig(); }); }, { passive: true });
    checkTrig();
  }
})();
