/* outils.js — appli : suivi des péremptions (écran Stock) et quiz des bons réflexes (écran Guides). Tout reste sur l'appareil. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); }, tries = 0, KEY = 'tp_peremptions_v1';
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function css() {
    if ($('tp-out-css')) return;
    var s = document.createElement('style'); s.id = 'tp-out-css';
    s.textContent = '.tpo{border:1px solid var(--line,#D6DEE8);border-radius:14px;background:var(--bg-raised,#fff);padding:14px;margin:14px 0}.tpo h3{margin:0 0 6px;font-size:17px}' +
      '.tpo-f{display:flex;gap:8px;flex-wrap:wrap}.tpo-f input{flex:1 1 140px;min-height:44px;border:1px solid var(--line,#D6DEE8);border-radius:10px;padding:8px;font:16px inherit}' +
      '.tpo button{min-height:44px;border-radius:10px;border:1px solid var(--teal,#1E4F8C);background:#1E4F8C;color:#fff;font:600 15px var(--sans,Inter,system-ui,sans-serif);padding:0 14px;cursor:pointer}' +
      '.tpo ul{list-style:none;margin:10px 0 0;padding:0}.tpo li{display:flex;align-items:center;gap:8px;padding:8px 0;border-top:1px solid #EAF0F7}.tpo li span{flex:1}' +
      '.tpo .x{background:var(--bg-raised,#fff);color:var(--brick,#B8352A);border-color:var(--brick,#B8352A);min-width:44px;padding:0}.tpo .bad{color:var(--brick,#B8352A);font-weight:700}.tpo .soon{color:var(--v14-warn,#A84E0C);font-weight:700}' +
      '.tpo-q button.opt{display:block;width:100%;text-align:left;margin:6px 0;background:var(--bg-raised,#fff);color:var(--text,#14233A);border-color:var(--line,#D6DEE8)}' +
      '.tpo-q button.ok{background:#E6F4EA;color:#14233A;border-color:#2E7D32}.tpo-q button.ko{background:#FBE9E7;color:#14233A;border-color:#B8352A}.tpo-n{color:var(--text-dim,#4A5B72);font-size:14px}';
    document.head.appendChild(s);
  }
  /* ---------- péremptions ---------- */
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
  function save(l) { try { localStorage.setItem(KEY, JSON.stringify(l)); } catch (e) {} }
  function days(d) { return Math.round((new Date(d + 'T12:00:00') - new Date()) / 864e5); }
  function renderPer(box) {
    var l = load().sort(function (a, b) { return a.d < b.d ? -1 : 1; });
    var n = l.filter(function (x) { return days(x.d) <= 30; }).length;
    box.innerHTML = '<h3>Dates de péremption</h3><p class="tpo-n">Eau, conserves, médicaments, piles : notez la date la plus proche de chaque produit. ' + (n ? '<strong class="soon">' + n + ' produit(s) à remplacer sous 30 jours.</strong>' : 'Aucun produit à remplacer dans les 30 jours.') + '</p>' +
      '<form class="tpo-f" id="tpoForm"><input id="tpoName" placeholder="Produit (ex. eau 6 L)" required aria-label="Produit"><input id="tpoDate" type="date" required aria-label="Date de péremption"><button type="submit">Ajouter</button></form>' +
      '<ul>' + l.map(function (x, i) { var j = days(x.d), cls = j < 0 ? 'bad' : j <= 30 ? 'soon' : ''; return '<li><span>' + esc(x.n) + '</span><span class="' + cls + '">' + new Date(x.d + 'T12:00:00').toLocaleDateString('fr-FR') + (j < 0 ? ' · périmé' : j <= 30 ? ' · dans ' + j + ' j' : '') + '</span><button type="button" class="x" data-i="' + i + '" aria-label="Retirer ' + esc(x.n) + '">✕</button></li>'; }).join('') + '</ul>';
    $('tpoForm').addEventListener('submit', function (e) { e.preventDefault(); var L = load(); L.push({ n: $('tpoName').value.trim().slice(0, 80), d: $('tpoDate').value }); save(L); renderPer(box); });
    box.querySelectorAll('.x').forEach(function (b) { b.addEventListener('click', function () { var L = load().sort(function (a, c) { return a.d < c.d ? -1 : 1; }); L.splice(+b.dataset.i, 1); save(L); renderPer(box); }); });
  }
  /* ---------- quiz ---------- */
  var Q = [
    ['Quel numéro d’urgence fonctionne dans toute l’Union européenne ?', ['112', '911', '15'], 0, 'Le 112 est le numéro d’urgence européen. En France, le 15 (Samu), le 17 et le 18 restent utilisables.'],
    ['Une personne est inconsciente et ne respire pas normalement. Que faites-vous ?', ['La mettre en position latérale de sécurité', 'Appeler le 15 ou le 112 et commencer le massage cardiaque', 'Attendre qu’elle reprenne connaissance'], 1, 'Sans respiration normale : alerter et masser sans attendre, et faire apporter un défibrillateur.'],
    ['À quel rythme se fait le massage cardiaque chez l’adulte ?', ['60 à 80 par minute', '100 à 120 par minute', '150 par minute'], 1, 'Le référentiel des premiers secours indique 100 à 120 compressions par minute, sur 5 à 6 cm.'],
    ['Combien d’eau prévoir par personne pour 72 heures ?', ['2 litres', '6 litres', '20 litres'], 1, 'Le guide « Tous responsables » recommande 6 litres par personne pour trois jours.'],
    ['La sirène d’alerte retentit en dehors de l’essai mensuel. Que faites-vous ?', ['Aller chercher les enfants à l’école', 'Se mettre à l’abri dans un bâtiment et écouter la radio', 'Téléphoner aux proches pour les prévenir'], 1, 'Mettez-vous à l’abri, écoutez la radio et ne saturez pas les réseaux. Les enfants sont pris en charge par l’école.'],
    ['Pendant une coupure de courant, où utiliser un groupe électrogène ?', ['Dans le garage, porte ouverte', 'Uniquement à l’extérieur, loin des ouvertures', 'Dans une pièce aérée'], 1, 'Un groupe électrogène dégage du monoxyde de carbone, mortel même dans un garage ouvert.'],
    ['Votre route est inondée. Que faites-vous ?', ['Traverser doucement en voiture', 'Faire demi-tour : ne jamais s’engager dans l’eau', 'Traverser à pied'], 1, '30 cm d’eau suffisent à emporter une voiture. Faites demi-tour.'],
    ['Combien de temps tient un congélateur plein et fermé pendant une coupure ?', ['Environ 6 heures', 'Environ 48 heures', 'Une semaine'], 1, 'Repère des autorités sanitaires : environ 48 heures plein, 24 heures à moitié rempli, porte fermée.'],
    ['Vous ne pouvez pas parler aux secours (danger, handicap). Que faites-vous ?', ['Envoyer un SMS au 114', 'Envoyer un e-mail à la mairie', 'Attendre'], 0, 'Le 114 reçoit les SMS d’urgence et peut déclencher les secours.'],
    ['Une odeur de gaz dans le logement : que ne faut-il surtout pas faire ?', ['Ouvrir les fenêtres', 'Allumer la lumière ou un appareil électrique', 'Sortir du logement'], 1, 'Une étincelle peut provoquer une explosion : ni interrupteur, ni flamme. Aérez, sortez, appelez depuis l’extérieur.']
  ];
  function renderQuiz(box, i, score) {
    if (i >= Q.length) { box.innerHTML = '<h3>Testez vos réflexes</h3><p><strong>' + score + ' / ' + Q.length + '</strong> bonnes réponses. ' + (score >= 8 ? 'Excellents réflexes.' : 'Relisez les guides concernés pour être prêt le jour J.') + '</p><button type="button" id="tpoAgain">Recommencer</button>'; $('tpoAgain').addEventListener('click', function () { renderQuiz(box, 0, 0); }); return; }
    var q = Q[i];
    box.innerHTML = '<h3>Testez vos réflexes</h3><p class="tpo-n">Question ' + (i + 1) + ' sur ' + Q.length + '</p><div class="tpo-q"><p><strong>' + esc(q[0]) + '</strong></p>' + q[1].map(function (o, k) { return '<button type="button" class="opt" data-k="' + k + '">' + esc(o) + '</button>'; }).join('') + '<p id="tpoExp" aria-live="polite"></p></div>';
    box.querySelectorAll('.opt').forEach(function (b) {
      b.addEventListener('click', function () {
        var ok = +b.dataset.k === q[2];
        box.querySelectorAll('.opt').forEach(function (x) { x.disabled = true; if (+x.dataset.k === q[2]) x.classList.add('ok'); });
        if (!ok) b.classList.add('ko');
        $('tpoExp').innerHTML = (ok ? '✅ ' : '❌ ') + esc(q[3]) + ' <button type="button" id="tpoNext">' + (i + 1 < Q.length ? 'Question suivante' : 'Voir le score') + '</button>';
        $('tpoNext').addEventListener('click', function () { renderQuiz(box, i + 1, score + (ok ? 1 : 0)); });
      });
    });
  }
  function mount() {
    var done = 0;
    var st = $('screen-stock'), gc = $('guideContent');
    if (st && !$('tpoPer')) { css(); var b = document.createElement('div'); b.className = 'tpo'; b.id = 'tpoPer'; var t = st.querySelector('.section-title'); t && t.nextSibling ? st.insertBefore(b, t.nextSibling) : st.appendChild(b); renderPer(b); }
    if (gc && !$('tpoQuiz')) { css(); var q = document.createElement('div'); q.className = 'tpo'; q.id = 'tpoQuiz'; gc.parentNode.insertBefore(q, gc); renderQuiz(q, 0, 0); }
    if ($('tpoPer')) done++; if ($('tpoQuiz')) done++;
    return done === 2;
  }
  function wait() { if (!mount() && tries++ < 900) setTimeout(wait, 1000); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wait); else wait();
})();

/* hors connexion : bandeau rassurant + rappel des péremptions à l'ouverture (une fois par jour) */
(function () {
  'use strict';
  function bar(id, html, bg) {
    if (document.getElementById(id)) return null;
    var d = document.createElement('div'); d.id = id; d.setAttribute('role', 'status');
    d.style.cssText = 'position:sticky;top:0;z-index:9500;padding:10px 44px 10px 14px;font:600 15px/1.4 system-ui,sans-serif;color:#14233A;background:' + bg + ';border-bottom:1px solid #D6DEE8';
    d.innerHTML = html + '<button type="button" aria-label="Fermer" style="position:absolute;right:4px;top:2px;width:40px;height:40px;border:0;background:none;font-size:22px;cursor:pointer">×</button>';
    d.querySelector('button').addEventListener('click', function () { d.remove(); });
    document.body.insertBefore(d, document.body.firstChild); return d;
  }
  function offline() {
    var o = document.getElementById('tpOff');
    if (navigator.onLine) { if (o) o.remove(); return; }
    bar('tpOff', '📴 Pas d’Internet : l’appli fonctionne quand même. Guides, mode urgence, fiche santé et lampe restent disponibles. Économisez votre batterie : mode avion dès que possible.', '#FCEBD9');
  }
  window.addEventListener('online', offline); window.addEventListener('offline', offline);
  function remind() {
    try {
      var today = new Date().toISOString().slice(0, 10); if (localStorage.getItem('tp_rappel_j') === today) return;
      var L = JSON.parse(localStorage.getItem('tp_peremptions_v1') || '[]'), n = L.filter(function (x) { return (new Date(x.d + 'T12:00:00') - new Date()) / 864e5 <= 30; }).length;
      if (!n) return; localStorage.setItem('tp_rappel_j', today);
      bar('tpRem', '📅 ' + n + ' produit(s) de votre kit périmé(s) ou à remplacer dans les 30 jours. <a href="#screen-stock">Voir le stock</a>', '#FFF4DC');
    } catch (e) {}
  }
  function start() { offline(); remind(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
