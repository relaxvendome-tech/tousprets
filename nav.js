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
    var market = 'intent://details?id=' + PKG + '#Intent;scheme=market;package=com.android.vending;S.browser_fallback_url=' + encodeURIComponent(STORE) + ';end';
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
