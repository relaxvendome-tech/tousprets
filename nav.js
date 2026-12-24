/* nav.js — navigation v4 de tousprets.fr (menu mobile, sous-menu « Outils pratiques »). Sans dépendance. */
(function () {
  'use strict';
  var nav = document.getElementById('mainnav');
  var toggle = document.querySelector('.nav-toggle');
  if (!nav || !toggle) return;
  var closeBtn = nav.querySelector('.mn-close');
  var subBtn = nav.querySelector('.mn-btn');
  var sub = subBtn ? document.getElementById(subBtn.getAttribute('aria-controls')) : null;
  var mq = window.matchMedia('(max-width: 900px)');
  var backdrop = null;
  var hoverTimer = null;
  var hoverOpened = false;

  function focusables() {
    return Array.prototype.filter.call(
      nav.querySelectorAll('a[href], button:not([disabled])'),
      function (el) { return el.offsetParent !== null; }
    );
  }

  /* ---------- Tiroir mobile ---------- */
  function isOpen() { return nav.classList.contains('is-open'); }

  function openMenu() {
    nav.classList.add('is-open');
    toggle.setAttribute('aria-expanded', 'true');
    nav.setAttribute('role', 'dialog');
    nav.setAttribute('aria-modal', 'true');
    document.documentElement.classList.add('mn-lock');
    backdrop = document.createElement('div');
    backdrop.className = 'mn-backdrop';
    backdrop.addEventListener('click', function () { closeMenu(true); });
    nav.parentNode.insertBefore(backdrop, nav);
    var cur = nav.querySelector('[aria-current]');
    if (cur && cur.classList.contains('mn-sa')) setSub(true);
    (closeBtn || focusables()[0]).focus();
  }

  function closeMenu(returnFocus) {
    if (!isOpen()) return;
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    nav.removeAttribute('role');
    nav.removeAttribute('aria-modal');
    document.documentElement.classList.remove('mn-lock');
    if (backdrop) { backdrop.remove(); backdrop = null; }
    if (returnFocus) toggle.focus();
  }

  toggle.addEventListener('click', function () { isOpen() ? closeMenu(true) : openMenu(); });
  if (closeBtn) closeBtn.addEventListener('click', function () { closeMenu(true); });

  nav.addEventListener('keydown', function (e) {
    if (!isOpen() || e.key !== 'Tab') return;
    var f = focusables();
    if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });

  function onMq() { if (!mq.matches) closeMenu(false); setSub(false); }
  if (mq.addEventListener) mq.addEventListener('change', onMq); else if (mq.addListener) mq.addListener(onMq);

  /* ---------- Sous-menu « Outils pratiques » ---------- */
  function subOpen() { return subBtn && subBtn.getAttribute('aria-expanded') === 'true'; }
  function setSub(open) { if (subBtn) subBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); }
  function subLinks() { return sub ? Array.prototype.slice.call(sub.querySelectorAll('a')) : []; }

  if (subBtn && sub) {
    subBtn.addEventListener('click', function () {
      if (hoverOpened) { hoverOpened = false; setSub(true); return; }
      setSub(!subOpen());
    });
    subBtn.addEventListener('keydown', function (e) {
      if (mq.matches) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); setSub(true); subLinks()[0].focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); setSub(true); var l = subLinks(); l[l.length - 1].focus(); }
    });
    sub.addEventListener('keydown', function (e) {
      if (mq.matches) return;
      var l = subLinks(), i = l.indexOf(document.activeElement);
      if (e.key === 'ArrowDown') { e.preventDefault(); l[(i + 1) % l.length].focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); l[(i - 1 + l.length) % l.length].focus(); }
      else if (e.key === 'Home') { e.preventDefault(); l[0].focus(); }
      else if (e.key === 'End') { e.preventDefault(); l[l.length - 1].focus(); }
    });
    var li = subBtn.parentNode;
    li.addEventListener('pointerenter', function (e) {
      if (e.pointerType !== 'mouse' || mq.matches) return;
      clearTimeout(hoverTimer);
      if (!subOpen()) { hoverOpened = true; setSub(true); }
    });
    li.addEventListener('pointerleave', function (e) {
      if (e.pointerType !== 'mouse' || mq.matches) return;
      clearTimeout(hoverTimer);
      hoverOpened = false;
      hoverTimer = setTimeout(function () { if (!li.contains(document.activeElement)) setSub(false); }, 250);
    });
    li.addEventListener('focusout', function (e) {
      if (mq.matches) return;
      if (!li.contains(e.relatedTarget)) setSub(false);
    });
  }

  /* ---------- Échap et clic extérieur ---------- */
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' && e.key !== 'Esc') return;
    if (subOpen() && !mq.matches) {
      var inSub = sub && sub.contains(document.activeElement);
      setSub(false);
      if (inSub) subBtn.focus();
    } else if (isOpen()) {
      closeMenu(true);
    }
  });
  document.addEventListener('click', function (e) {
    if (isOpen() && !nav.contains(e.target) && !toggle.contains(e.target)) closeMenu(false);
    if (!mq.matches && subOpen() && subBtn && !subBtn.parentNode.contains(e.target)) setSub(false);
  });
})();

/* play.js — renvoi vers l'appli Google Play (site) et demande d'avis neutre (appli). Sans cookie : localStorage/sessionStorage. */
(function () {
  'use strict';
  var PKG = 'app.thesurvivaliste.prep';
  var STORE = 'https://play.google.com/store/apps/details?id=' + PKG;
  var ls = {}, ss = {};
  try { ls = window.localStorage; ss = window.sessionStorage; } catch (e) { return; }
  function g(s, k) { try { return s.getItem(k); } catch (e) { return null; } }
  function p(s, k, v) { try { s.setItem(k, v); } catch (e) {} }
  var ref = document.referrer || '';
  if (ref.indexOf('android-app://' + PKG) === 0) { p(ss, 'tp_inapp', '1'); p(ls, 'tp_hasapp', '1'); }
  var inApp = g(ss, 'tp_inapp') === '1' || /appassets\.androidplatform\.net/.test(location.host);
  var standalone = window.matchMedia && window.matchMedia('(display-mode: standalone)').matches;
  var android = /Android/i.test(navigator.userAgent);
  var now = Date.now(), DAY = 864e5;
  function track(name) { try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: name, title: name, event: true }); } catch (e) {} }

  function css() {
    if (document.getElementById('tp-play-css')) return;
    var s = document.createElement('style');
    s.id = 'tp-play-css';
    s.textContent = '.tp-play{position:fixed;left:12px;right:12px;bottom:12px;z-index:9000;max-width:560px;margin:0 auto;background:#fff;color:#14233A;border:1px solid #D6DEE8;border-radius:14px;box-shadow:0 8px 28px rgba(15,36,64,.22);padding:14px 44px 14px 14px;font:15px/1.4 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;display:flex;gap:12px;align-items:center}' +
      '.tp-play img{width:44px;height:44px;border-radius:10px;flex:none}' +
      '.tp-play p{margin:0;flex:1}.tp-play strong{display:block}' +
      '.tp-play .tp-go{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 16px;border-radius:10px;background:#1E4F8C;color:#fff;font-weight:700;text-decoration:none;white-space:nowrap}' +
      '.tp-play .tp-go:hover,.tp-play .tp-go:focus-visible{background:#173F70}' +
      '.tp-play .tp-x{position:absolute;top:4px;right:4px;width:40px;height:40px;border:0;background:transparent;color:#4A5B72;font-size:22px;line-height:1;cursor:pointer;border-radius:8px}' +
      '.tp-play .tp-x:focus-visible,.tp-play .tp-go:focus-visible,.tp-play .tp-later:focus-visible{outline:3px solid #D9731A;outline-offset:2px}' +
      '.tp-play .tp-later{border:0;background:none;color:#4A5B72;text-decoration:underline;min-height:44px;padding:0 8px;font:inherit;cursor:pointer}' +
      '.tp-play .tp-acts{display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin-top:8px}' +
      '@media (max-width:480px){.tp-play{flex-wrap:wrap}.tp-play>p{flex:1 1 calc(100% - 56px)}.tp-play>.tp-go{flex:1 1 100%}}' +
      '@media print{.tp-play{display:none}}';
    document.head.appendChild(s);
  }

  function box(html, label) {
    css();
    var d = document.createElement('div');
    d.className = 'tp-play';
    d.setAttribute('role', 'region');
    d.setAttribute('aria-label', label);
    d.innerHTML = html;
    document.body.appendChild(d);
    return d;
  }

  /* 0) Lien Google Play visible en haut de chaque page, et mesure des clics. Rien dans l'appli ni sur iPhone/iPad. */
  function topLink() {
    var ios = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    if (inApp || standalone || ios) { document.documentElement.classList.add('tp-noplay'); return; }
    var wrap = document.querySelector('header .band .wrap');
    if (wrap && !document.querySelector('.play-cta')) {
      var s = document.createElement('style');
      s.textContent = 'header .band .wrap{align-items:center}header .band a.tp-top{display:inline-flex;align-items:center;gap:6px;min-height:36px;margin:4px 0;padding:0 14px;border-radius:999px;background:#fff;color:#0F2440;font-weight:700;font-size:.9375rem;line-height:1.2;text-decoration:none;white-space:nowrap}header .band a.tp-top:hover{background:#E8F0FA;color:#0F2440;text-decoration:none}header .band a.tp-top:focus-visible{outline:3px solid #F4B37A;outline-offset:2px}@media (max-width:560px){header .band .wrap{justify-content:space-between;gap:6px 8px}header .band a.tp-top{padding:0 12px;font-size:.875rem}header .band a.tp-top svg{display:none}}';
      document.head.appendChild(s);
      var a = document.createElement('a');
      a.className = 'tp-top';
      a.href = STORE + '&referrer=' + encodeURIComponent('utm_source=tousprets.fr&utm_medium=haut-de-page');
      a.rel = 'noopener';
      a.setAttribute('aria-label', 'Installer l’appli Android gratuite depuis Google Play');
      a.innerHTML = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/></svg>Installer l’appli';
      wrap.appendChild(a);
    }
    document.addEventListener('click', function (e) {
      var l = e.target.closest && e.target.closest('a[href*="play.google.com/store/apps/details"]');
      if (!l || l.classList.contains('tp-go')) return;
      track(l.classList.contains('play-cta') ? 'play-clic-accueil' : l.classList.contains('tp-top') ? 'play-clic-haut' : 'play-clic-autre');
    });
  }
  topLink();

  /* 1) Sur le site (navigateur Android) : proposer l'appli Google Play. */
  function storeBanner() {
    if (inApp || standalone || !android || g(ls, 'tp_hasapp') === '1') return;
    var until = +g(ls, 'tp_play_x') || 0;
    if (until > now) return;
    var href = STORE + '&referrer=' + encodeURIComponent('utm_source=tousprets.fr&utm_medium=banniere&utm_campaign=site');
    var d = box('<img src="icon-192.png" alt="" width="44" height="44"><p><strong>L’appli Tous prêts</strong>Gratuite, sans publicité, utilisable sans Internet.</p>' +
      '<a class="tp-go" href="' + href + '" rel="noopener">Installer</a>' +
      '<button type="button" class="tp-x" aria-label="Fermer la proposition d’installer l’appli">×</button>', 'Application Android');
    d.querySelector('.tp-go').addEventListener('click', function () { track('play-banniere-clic'); p(ls, 'tp_play_x', String(now + 14 * DAY)); });
    d.querySelector('.tp-x').addEventListener('click', function () { track('play-banniere-fermee'); p(ls, 'tp_play_x', String(now + 30 * DAY)); d.remove(); });
  }

  /* 2) Dans l'appli : demander un avis, sans filtrer ni récompenser (règles Google Play). */
  function reviewAsk() {
    var today = new Date().toISOString().slice(0, 10);
    var days = (g(ls, 'tp_days') || '').split(',').filter(Boolean);
    if (days.indexOf(today) < 0) { days.push(today); p(ls, 'tp_days', days.slice(-10).join(',')); }
    if (g(ls, 'tp_avis') === 'fait' || g(ls, 'tp_avis') === 'non') return;
    if (days.length < 3 || (+g(ls, 'tp_avis_apres') || 0) > now) return;
    if (g(ss, 'tp_avis_vu') === '1') return;
    p(ss, 'tp_avis_vu', '1');
    /* L'appli embarquée ne sait pas lire les liens intent:// : elle reçoit un lien market:// */
    var market = /appassets\.androidplatform\.net/.test(location.host) ? 'market://details?id=' + PKG :
      'intent://details?id=' + PKG + '#Intent;scheme=market;package=com.android.vending;S.browser_fallback_url=' + encodeURIComponent(STORE) + ';end';
    var d = box('<img src="icon-192.png" alt="" width="44" height="44"><p><strong>Votre avis sur Google Play</strong>Il aide d’autres familles à trouver l’appli. Il ne prend qu’une minute.' +
      '<span class="tp-acts"><a class="tp-go" href="' + market + '">Donner mon avis</a><button type="button" class="tp-later">Plus tard</button><button type="button" class="tp-later tp-no">Ne plus demander</button></span></p>' +
      '<button type="button" class="tp-x" aria-label="Fermer">×</button>', 'Avis sur l’application');
    d.querySelector('.tp-go').addEventListener('click', function () { track('avis-play-clic'); p(ls, 'tp_avis', 'fait'); setTimeout(function () { d.remove(); }, 300); });
    function later() { p(ls, 'tp_avis_apres', String(now + 21 * DAY)); d.remove(); }
    d.querySelector('.tp-later').addEventListener('click', later);
    d.querySelector('.tp-x').addEventListener('click', later);
    d.querySelector('.tp-no').addEventListener('click', function () { p(ls, 'tp_avis', 'non'); d.remove(); });
  }

  function start() {
    if (inApp) setTimeout(reviewAsk, 20000); else setTimeout(storeBanner, 6000);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

/* guides-app.js — catalogue complet des guides dans l'écran « Guides » de l'appli (source : search-index.json). */
(function () {
  'use strict';
  var SECTIONS = [['kit','Kit d’urgence 72 h'],['naturels','Catastrophes naturelles'],['technologiques','Risques technologiques et menaces'],['pannes','Pannes et coupures'],['secours','Premiers secours'],['blessures','Accidents et blessures'],['medical','Urgences médicales'],['enfants','Bébés et enfants'],['vulnerables','Personnes vulnérables'],['maison','Sécurité de la maison'],['eau','Eau et hygiène'],['alimentation','Stock alimentaire'],['energie','Énergie et chauffage'],['apres','Après une catastrophe'],['outremer','Outre-mer'],['alerte','Alerte et information']];
  var tries = 0;
  function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function css() {
    if (document.getElementById('tp-allg-css')) return;
    var s = document.createElement('style'); s.id = 'tp-allg-css';
    s.textContent = '#tpAllGuides{margin:18px 0}#tpAllGuides h3{font-size:1.05rem;margin:0 0 8px}#tpAllGuides details{border:1px solid var(--line,#D6DEE8);border-radius:12px;background:var(--bg-raised,#fff);margin:6px 0}#tpAllGuides summary{cursor:pointer;padding:12px 14px;min-height:44px;font-weight:600;list-style-position:inside}#tpAllGuides summary span{color:var(--text-dim,#4A5B72);font-weight:400}#tpAllGuides ul{margin:0;padding:0 14px 10px;list-style:none}#tpAllGuides li a{display:block;padding:9px 0;min-height:44px;box-sizing:border-box;border-top:1px solid #EAF0F7;color:var(--teal,#1E4F8C);text-decoration:none}#tpAllGuides li a:hover,#tpAllGuides li a:focus-visible{text-decoration:underline}#tpAllHits a{display:block;padding:10px 12px;margin:4px 0;border:1px solid var(--line,#D6DEE8);border-radius:10px;background:var(--bg-raised,#fff);color:var(--teal,#1E4F8C);text-decoration:none}#tpAllHits small{display:block;color:var(--text-dim,#4A5B72)}';
    document.head.appendChild(s);
  }
  function build(list) {
    var host = document.getElementById('guideContent');
    if (!host || document.getElementById('tpAllGuides')) return;
    css();
    var by = {}; list.forEach(function (x) { if (x.s) (by[x.s] = by[x.s] || []).push(x); });
    var n = list.filter(function (x) { return x.s; }).length;
    var box = document.createElement('div'); box.id = 'tpAllGuides';
    var html = '<div id="tpAllHits" aria-live="polite"></div><h3>Tous les guides (' + n + ')</h3><p class="v14-hint">Classés par thème. Consultables sans Internet après une première ouverture.</p>';
    SECTIONS.forEach(function (s) {
      var L = by[s[0]]; if (!L) return;
      L.sort(function (a, b) { return a.t.localeCompare(b.t, 'fr'); });
      html += '<details><summary>' + esc(s[1]) + ' <span>(' + L.length + ')</span></summary><ul>' + L.map(function (x) { return '<li><a href="' + esc(x.u) + '">' + esc(x.t) + '</a></li>'; }).join('') + '</ul></details>';
    });
    box.innerHTML = html;
    host.parentNode.insertBefore(box, host.nextSibling);
    var input = document.getElementById('guideSearch'), hits = document.getElementById('tpAllHits');
    if (!input) return;
    function run() {
      var q = norm(input.value.trim());
      if (q.length < 3) { hits.innerHTML = ''; return; }
      var words = q.split(/\s+/);
      /* v73 : les guides d'abord, puis les autres pages du site (rubriques, aide, sources) */
      var hit = function (x) { var h = norm(x.t + ' ' + x.d + ' ' + x.k); return words.every(function (w) { return h.indexOf(w) >= 0; }); };
      var T = window.TPSearch && TPSearch.cherche ? TPSearch.cherche(list, input.value) : list.filter(hit);
      var g = T.filter(function (x) { return x.s; });
      var autres = T.filter(function (x) { return !x.s; });
      var r = g.concat(autres).slice(0, 12);
      var titre = autres.length && !g.length ? 'Pages du site (' : (autres.length ? 'Sur le site (' : 'Guides du site (');
      hits.innerHTML = r.length ? '<h3>' + titre + r.length + ')</h3>' + r.map(function (x) { return '<a href="' + esc(x.u) + '">' + esc(x.t) + '<small>' + esc(x.d) + '</small></a>'; }).join('') : '';
    }
    input.addEventListener('input', run);
    var clr = document.getElementById('clearGuideSearch'); if (clr) clr.addEventListener('click', function () { setTimeout(run, 0); });
  }
  function wait() {
    if (document.getElementById('guideContent')) {
      fetch('search-index.json').then(function (r) { return r.json(); }).then(build).catch(function () {});
    } else if (tries++ < 900 && /(^\/$|index\.html$)/.test(location.pathname)) setTimeout(wait, 1000);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wait); else wait();
})();

/* audio.js — « Écouter ce guide » : lecture à voix haute par la synthèse vocale du téléphone (hors ligne, rien n'est envoyé). */
(function () {
  'use strict';
  if (!('speechSynthesis' in window)) return;
  var main = document.querySelector('main'), h1 = main && main.querySelector('h1');
  if (!h1 || !document.querySelector('section.essentiel, #faq')) return;
  var EN = main.lang === 'en', LIRE = EN ? '🔊 Listen to this guide' : '🔊 Écouter ce guide', STOP = EN ? '⏹ Stop reading' : '⏹ Arrêter la lecture', LG = EN ? 'en-GB' : 'fr-FR';
  var btn = document.createElement('button');
  btn.type = 'button'; btn.className = 'tp-listen noprint'; btn.setAttribute('aria-pressed', 'false'); btn.textContent = LIRE;
  btn.style.cssText = 'display:flex;align-items:center;min-height:44px;margin:-54px 0 10px;padding:0 16px;border-radius:22px;border:1px solid var(--teal,#1E4F8C);background:var(--bg-raised,#fff);color:var(--teal,#1E4F8C);font:600 1rem/1.4 var(--sans,Inter,system-ui,sans-serif);cursor:pointer';
  var lead = main.querySelector('.lead'); (lead || h1).insertAdjacentElement('afterend', btn);
  // Navigateur d'avant Chrome 120 : la feuille de style ne réserve pas la place du bouton, on n'empiète pas sur le texte
  if (parseFloat(getComputedStyle(lead || h1).paddingBottom) < 40) btn.style.setProperty('margin', '8px 0 10px', 'important');
  function text() {
    var parts = [h1.textContent];
    main.querySelectorAll('.lead, section.essentiel li, main section[id]:not(#sources):not(#faq):not(#voir-aussi):not(.tp-parcours) h2, main section[id]:not(#sources):not(#faq):not(#voir-aussi):not(.tp-parcours) p, main section[id]:not(#sources):not(#faq):not(#voir-aussi):not(.tp-parcours) li, main section[id]:not(#sources):not(#faq):not(#voir-aussi):not(.tp-parcours) tr')
      .forEach(function (e) { var t = e.cells ? Array.prototype.map.call(e.cells, function (c) { return c.textContent.trim(); }).filter(Boolean).join(' : ') : e.textContent.trim(); if (t && parts.indexOf(t) < 0) parts.push(t); });
    return parts;
  }
  var on = false;
  function stop() { speechSynthesis.cancel(); on = false; btn.textContent = LIRE; btn.setAttribute('aria-pressed', 'false'); }
  btn.addEventListener('click', function () {
    if (on) { stop(); return; }
    on = true; btn.textContent = STOP; btn.setAttribute('aria-pressed', 'true');
    var v = speechSynthesis.getVoices().filter(function (x) { return x.lang.slice(0, 2).toLowerCase() === LG.slice(0, 2); })[0];
    var P = text();
    P.forEach(function (p, i) {
      var u = new SpeechSynthesisUtterance(p); u.lang = LG; if (v) u.voice = v; u.rate = 1;
      if (i === P.length - 1) u.onend = stop;
      speechSynthesis.speak(u);
    });
  });
  window.addEventListener('pagehide', function () { speechSynthesis.cancel(); });
})();

/* eco.js — mode économie extrême : fond noir (économe sur écrans OLED), aucune animation, images masquées. Mémorisé sur l'appareil. */
(function () {
  'use strict';
  var K = 'tp_eco_v1', root = document.documentElement;
  function css() {
    if (document.getElementById('tp-eco-css')) return;
    var s = document.createElement('style'); s.id = 'tp-eco-css';
    s.textContent = 'html.tp-eco,html.tp-eco body{background:#000!important;color:#ddd!important}html.tp-eco *{animation:none!important;transition:none!important;box-shadow:none!important}' +
      'html.tp-eco :is(main,section,article,div,header,footer,nav,aside,details,form,li,p,ul,ol,dl){background-color:transparent!important;border-color:#333!important;color:#ddd!important}' +
      'html.tp-eco :is(h1,h2,h3,strong,b,summary,dt,dd,.brand-n,.brand){color:#fff!important}html.tp-eco a{color:#9cc3ff!important}' +
      'html.tp-eco :is(img,picture,figure,video,svg.deco){display:none!important}html.tp-eco :is(button,input,textarea,select){background:#111!important;color:#fff!important;border-color:#444!important}' +
      '.tp-eco-btn{position:fixed;left:10px;bottom:10px;z-index:9400;min-height:44px;padding:0 14px;border-radius:22px;border:1px solid #444;background:#000;color:#fff;font:600 14px system-ui,sans-serif;cursor:pointer}';
    document.head.appendChild(s);
  }
  function set(on) {
    css(); root.classList.toggle('tp-eco', on);
    try { on ? localStorage.setItem(K, '1') : localStorage.removeItem(K); } catch (e) {}
    var b = document.getElementById('tpEcoOff');
    if (on && !b) { b = document.createElement('button'); b.id = 'tpEcoOff'; b.className = 'tp-eco-btn'; b.type = 'button'; b.textContent = '🔋 Quitter le mode économie'; b.addEventListener('click', function () { set(false); }); document.body.appendChild(b); }
    if (!on && b) b.remove();
  }
  window.tpEco = set;
  try { if (localStorage.getItem(K) === '1') { if (document.body) set(true); else document.addEventListener('DOMContentLoaded', function () { set(true); }); } } catch (e) {}
})();
