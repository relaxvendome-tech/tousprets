/* Tous prêts — recherche dans les guides (hors ligne, sans service externe) */
(function () {
  var form = document.querySelector('form.search');
  var input = form && form.querySelector('input');
  var list = form && form.querySelector('.search-res');
  var data = null, results = [];
  function norm(s) { return ' ' + (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').replace(/\bblack out/g, 'blackout') + ' '; }
  function texte(p) { return norm(p.t + ' ' + p.d + ' ' + p.k + ' ' + (p.u || '').replace('.html', '')); }
  var attente = null;
  /* Un seul téléchargement à la fois ; un échec n'est pas retenu, la frappe suivante réessaie. */
  function load(cb) {
    if (data) return cb();
    if (!attente) attente = fetch('search-index.json').then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { data = j; }).catch(function () {}).then(function () { attente = null; });
    attente.then(cb);
  }
  var SYN = {courant:'electricite coupure', panne:'coupure', blackout:'coupure electricite', tremblement:'seisme', incendie:'feu', flamme:'feu',
    nucleaire:'iode', radioactif:'iode nucleaire', ouragan:'cyclone', typhon:'cyclone', chaleur:'canicule', froid:'vague', neige:'froid voiture',
    chien:'animaux', chat:'animaux', bebe:'bebe', enfant:'enfants ecole', vieux:'agee', senior:'agee', handicape:'handicap', fauteuil:'handicap',
    sirene:'alerte signal', alarme:'alerte', torche:'lampe', lampe:'lampe frontale', batterie:'batterie', telephone:'recharger', boire:'eau', potable:'eau',
    manger:'aliments', nourriture:'aliments', conserve:'aliments', sac:'sac', valise:'sac', liste:'checklist', imprimer:'checklist', prix:'pas cher', gratuit:'gratuit',
    medicament:'trousse medicaments', pharmacie:'trousse', guerre:'tensions', attentat:'attaque', piratage:'cyberattaque', gaz:'groupe monoxyde', co:'monoxyde'};
  function lev1(a, b) { if (Math.abs(a.length - b.length) > 1) return false; var i = 0, j = 0, e = 0;
    while (i < a.length && j < b.length) { if (a[i] === b[j]) { i++; j++; continue; } if (++e > 1) return false;
      if (a.length > b.length) i++; else if (b.length > a.length) j++; else { i++; j++; } } return e + (a.length - i) + (b.length - j) <= 1; }
  function fuzzy(w, p) { if (p._a.indexOf(' ' + w + ' ') >= 0) return 2.4; if (w.length > 2 && p._a.indexOf(' ' + w) >= 0) return 2; if (SYN[w]) { var sy = SYN[w].split(' '); if (sy.some(function (x) { return p._t.indexOf(' ' + x) >= 0; })) return 3; if (sy.some(function (x) { return p._a.indexOf(' ' + x) >= 0; })) return 1; }
    if (w.length >= 5) { if (!p._w) p._w = p._a.trim().split(' '); for (var k = 0; k < p._w.length; k++) if (lev1(w, p._w[k])) return 1; } return 0; }
  function words(q) {
    var STOP = ' de la le les du des en un une et au aux mon ma mes que quoi faire comment pour avec sur dans est il on se cas en je ne pas plus tu nous vous ils elle elles son sa ses ce cette ces qui qu si suis ai ont sont ete mais ou quel quelle quels quelles y a depuis hier aujourd hui maintenant demain chez pres moi toi quelqu tres trop ';
    var nq = norm(q).replace(/ tremblements? de terre /g, ' seisme ').replace(/ feux? de foret /g, ' feu foret ').replace(/ (?:panne|plus|pas|coupure) de courant | (?:panne|plus|pas) d electricite /g, ' coupure electricite ').replace(/ (?:plus|pas) d eau /g, ' coupure eau ').replace(/ (?:plus|pas) de gaz /g, ' coupure gaz ');
    return nq.trim().split(/\s+/).filter(function (w) { return w.length > 1 && STOP.indexOf(' ' + w + ' ') < 0; });
  }
  /* Score d'un enregistrement { _t: titre normalisé, _a: tout le texte normalisé, u: url } ; null = ne correspond pas */
  function score(ws, p) {
    var sc = 0, miss = 0;
    for (var i = 0; i < ws.length; i++) {
      var f = fuzzy(ws[i], p); if (!f) { miss++; continue; }
      sc += (p._t.indexOf(' ' + ws[i]) >= 0 ? 3 : f) + ((p.u || '').indexOf(ws[i]) >= 0 ? 2 : 0) + (SYN[ws[i]] && f < 3 && SYN[ws[i]].split(' ').some(function (x) { return p._t.indexOf(' ' + x) >= 0; }) ? 1 : 0);
    }
    if (!sc || miss > Math.floor(ws.length / 2)) return null;
    return sc - miss;
  }
  /* Fiches classées, la meilleure d'abord. p.m = recherches courantes dont ce guide est la réponse principale (« feu », « eau »…) */
  /* Faute de frappe : un mot inconnu est remplacé par le mot le plus proche (une lettre d'écart) des titres et recherches phares */
  function corrige(liste, w) {
    if (w.length < 5 || SYN[w]) return w;
    var v = liste._v;
    if (!v) { v = liste._v = Object.create(null); liste.forEach(function (p) {
      [[p.t, 3], [p.m, 10], [p.d + ' ' + p.k, 0]].forEach(function (s) { norm(s[0]).trim().split(' ').forEach(function (m) { v[m] = (v[m] || 0) + s[1]; }); }); }); }
    if (w in v) return w;
    var best = w, poids = 0;
    for (var m in v) if (v[m] > poids && lev1(w, m)) { best = m; poids = v[m]; }
    return best;
  }
  function cherche(liste, q) {
    var ws = words(q).map(function (w) { return corrige(liste, w); }), cle = ';' + ws.join(' ') + ';';
    if (!ws.length) return [];
    return liste.map(function (p) {
      if (!p._t) { p._t = norm(p.t); p._a = texte(p); }
      var s = score(ws, p);
      if (p.m && (';' + p.m + ';').indexOf(cle) >= 0) s = (s || 0) + 20;
      return s === null ? null : { p: p, s: s };
    }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).map(function (x) { return x.p; });
  }
  /* API partagée avec pages.js (filtres du hub, des questions, du glossaire) et nav.js (écran « Guides » de l'appli) */
  window.TPSearch = { norm: norm, words: words, score: score, cherche: cherche };
  if (!form || !input || !list) return;
  function find(q) { return cherche(data, q).slice(0, 7); }
  var dit = document.createElement('p');
  dit.className = 'sr'; dit.setAttribute('role', 'status'); form.appendChild(dit);
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function message(h, annonce) { list.innerHTML = '<li class="none">' + h + '</li>'; list.hidden = false; dit.textContent = annonce; }
  function render() {
    if (!input.value.trim()) { list.hidden = true; list.innerHTML = ''; dit.textContent = ''; return; }
    if (!data) return message('La recherche n’a pas pu charger. Vérifiez la connexion, puis retapez, ou ouvrez <a href="urgence.html">Que faire ?</a>.', 'La recherche n’a pas pu charger.');
    results = find(input.value);
    list.innerHTML = results.length ? results.map(function (p) {
      var u = /^[a-z0-9-]+\.html(#[\w-]*)?$/i.test(p.u || '') ? p.u : 'tous-les-guides.html';
      return '<li><a href="' + esc(u) + '"><em class="sr-cat">' + esc(p.c || '') + '</em><strong>' + esc(p.t) + '</strong><span>' + esc(p.d) + '</span></a></li>';
    }).join('') : '<li class="none">Aucun guide trouvé pour cette recherche. Essayez un mot plus simple (« eau », « radio », « coupure ») ou parcourez <a href="tous-les-guides.html">tous les guides</a>.</li>';
    list.hidden = false;
    dit.textContent = results.length > 1 ? results.length + ' résultats. Touche Tabulation pour les parcourir.' : results.length ? '1 résultat.' : 'Aucun guide trouvé.';
  }
  input.addEventListener('input', function () { if (!data && input.value.trim()) message('Recherche en cours…', 'Recherche en cours.'); load(render); });
  input.addEventListener('focus', function () { if (input.value) load(render); });
  form.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !list.hidden) { e.preventDefault(); input.focus(); list.hidden = true; dit.textContent = ''; } });
  document.addEventListener('click', function (e) { if (!form.contains(e.target)) list.hidden = true; });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    load(function () { results = data ? find(input.value) : []; if (results[0]) location.href = /^[a-z0-9-]+\.html(#[\w-]*)?$/i.test(results[0].u || '') ? results[0].u : 'tous-les-guides.html'; else render(); });
  });
  var q = new URLSearchParams(location.search).get('q');
  if (q) { input.value = q; load(render); }
})();
