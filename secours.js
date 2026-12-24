/* secours.js — boîte à outils de secours du « Mode urgence » de l'appli (hors ligne, rien n'est envoyé).
   1. Massage cardiaque guidé (métronome 110/min, repères PSC : 100 à 120 compressions/min, 5 à 6 cm chez l'adulte)
   2. Ma position GPS à dicter aux secours (calculée sur le téléphone, jamais transmise par l'appli)
   3. Fiche santé et contacts à prévenir (enregistrée uniquement sur l'appareil)
   4. Signal SOS sonore et lumineux */
(function () {
  'use strict';
  var KEY = 'tp_ice_v1', tries = 0, ctx = null, wake = null;
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  function audio() { try { ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume(); } catch (e) { ctx = null; } return ctx; }
  function beep(freq, dur, vol) {
    var c = audio(); if (!c) return;
    var o = c.createOscillator(), g = c.createGain();
    o.frequency.value = freq; o.type = 'square'; g.gain.value = vol || 0.4;
    o.connect(g); g.connect(c.destination); o.start(); o.stop(c.currentTime + dur);
  }
  function keepAwake(on) {
    try {
      if (on && navigator.wakeLock && !wake) navigator.wakeLock.request('screen').then(function (w) { wake = w; }).catch(function () {});
      if (!on && wake) { wake.release(); wake = null; }
    } catch (e) {}
  }

  function css() {
    if ($('tp-sec-css')) return;
    var s = document.createElement('style'); s.id = 'tp-sec-css';
    s.textContent =
      '.tps-tools{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:16px 0 6px}' +
      '.tps-tools button{min-height:64px;border:2px solid #D6DEE8;border-radius:14px;background:#fff;color:#14233A;font:600 15px/1.25 inherit;padding:10px;text-align:left;cursor:pointer}' +
      '.tps-tools button[aria-expanded="true"]{border-color:#1E4F8C;background:#E3ECF8}' +
      '.tps-tools button span{display:block;font-weight:400;font-size:13px;color:#4A5B72}' +
      '.tps-panel{border:1px solid #D6DEE8;border-radius:14px;background:#fff;padding:14px;margin:8px 0 14px}' +
      '.tps-panel h3{margin:0 0 8px;font-size:17px}.tps-panel ol,.tps-panel ul{padding-left:20px;margin:6px 0}.tps-panel li{margin:4px 0}' +
      '.tps-big{display:block;width:100%;min-height:56px;border:0;border-radius:12px;background:#B8352A;color:#fff;font:700 18px inherit;margin:10px 0;cursor:pointer}' +
      '.tps-big.tps-alt{background:#1E4F8C}.tps-row{display:flex;gap:8px;flex-wrap:wrap}.tps-row>*{flex:1 1 140px}' +
      '.tps-sec{min-height:48px;border:1px solid #1E4F8C;border-radius:10px;background:#fff;color:#1E4F8C;font:600 15px inherit;text-align:center;text-decoration:none;display:flex;align-items:center;justify-content:center;cursor:pointer}' +
      '.tps-pulse{width:120px;height:120px;border-radius:50%;margin:8px auto;background:#F3D6D3;display:flex;align-items:center;justify-content:center;font:700 28px inherit;color:#B8352A;transition:transform .08s}' +
      '.tps-pulse.on{transform:scale(1.15);background:#B8352A;color:#fff}' +
      '.tps-coord{font:700 22px/1.4 ui-monospace,Menlo,Consolas,monospace;background:#EAF0F7;border-radius:10px;padding:10px;margin:8px 0;word-break:break-word}' +
      '.tps-note{font-size:13px;color:#4A5B72;margin:6px 0}' +
      '.tps-form label{display:block;font-weight:600;font-size:14px;margin:10px 0 4px}' +
      '.tps-form input,.tps-form textarea{width:100%;box-sizing:border-box;min-height:44px;border:1px solid #D6DEE8;border-radius:10px;padding:10px;font:16px inherit}' +
      '.tps-card dt{font-weight:600;color:#4A5B72;font-size:13px;margin-top:8px}.tps-card dd{margin:2px 0 0;font-size:18px}' +
      '#tpsFlash{position:fixed;inset:0;z-index:2147483646;background:#000;display:none;align-items:flex-end;justify-content:center}' +
      '#tpsFlash.on{display:flex}#tpsFlash.lit{background:#fff}' +
      '#tpsFlash button{margin:0 0 40px;min-height:56px;padding:0 28px;border-radius:28px;border:2px solid #888;background:#222;color:#fff;font:700 18px inherit}' +
      '@media print{.tps-tools,.tps-big,.tps-row{display:none}}';
    document.head.appendChild(s);
  }

  /* ---------- 1. Massage cardiaque ---------- */
  var cpr = { t: null, n: 0, start: 0 };
  function cprPanel() {
    return '<h3>Massage cardiaque : adulte inconscient qui ne respire pas normalement</h3>' +
      '<div class="tps-row"><a class="tps-big" href="tel:15">Appeler le 15</a><a class="tps-big tps-alt" href="tel:112">Appeler le 112</a></div>' +
      '<ol><li>Mettez le haut-parleur : le médecin régulateur vous guide.</li><li>Faites apporter un défibrillateur s’il y en a un.</li>' +
      '<li>Talon de la main au centre de la poitrine, l’autre main par-dessus, bras tendus.</li>' +
      '<li>Enfoncez de 5 à 6 cm et relâchez complètement, au rythme du métronome.</li>' +
      '<li>Ne vous arrêtez pas jusqu’à l’arrivée des secours ou la reprise d’une respiration normale. Relayez-vous toutes les 2 minutes si possible.</li></ol>' +
      '<div class="tps-pulse" id="tpsPulse" aria-hidden="true">110</div>' +
      '<p class="tps-note" id="tpsCprInfo" aria-live="polite">Rythme : 110 compressions par minute (repère 100 à 120).</p>' +
      '<button type="button" class="tps-big" id="tpsCprBtn">Démarrer le métronome</button>' +
      '<p class="tps-note">Enfant ou nourrisson : suivez les consignes du 15. <a href="arret-cardiaque-massage-defibrillateur.html">Le guide complet</a>.</p>';
  }
  function say(s) { try { if (!('speechSynthesis' in window)) return; var u = new SpeechSynthesisUtterance(s); u.lang = 'fr-FR'; u.rate = 1.05; speechSynthesis.speak(u); } catch (e) {} }
  function cprToggle() {
    var btn = $('tpsCprBtn'), pulse = $('tpsPulse'), info = $('tpsCprInfo');
    if (cpr.t) { clearInterval(cpr.t); cpr.t = null; keepAwake(false); btn.textContent = 'Démarrer le métronome'; info.textContent = 'Métronome arrêté après ' + cpr.n + ' compressions.'; return; }
    audio(); cpr.n = 0; cpr.start = Date.now(); keepAwake(true);
    say('Appelez le 15 ou le 112. Mains au centre de la poitrine, bras tendus. Appuyez fort, au rythme du bip.');
    btn.textContent = 'Arrêter le métronome';
    cpr.t = setInterval(function () {
      cpr.n++; beep(cpr.n % 30 === 0 ? 1320 : 880, 0.06, 0.5);
      pulse.classList.add('on'); pulse.textContent = (cpr.n % 30) || 30; setTimeout(function () { pulse.classList.remove('on'); }, 120);
      var s = Math.floor((Date.now() - cpr.start) / 1000);
      if (cpr.n % 120 === 0) say(s >= 110 && s % 120 >= 100 || s % 120 < 20 ? 'Deux minutes. Relayez-vous si possible. Continuez.' : 'Continuez, appuyez fort.');
      if (cpr.n % 30 === 0) info.textContent = cpr.n + ' compressions · ' + Math.floor(s / 60) + ' min ' + (s % 60) + ' s' + (s >= 120 && s % 120 < 20 ? ' · relayez-vous si quelqu’un peut prendre le relais' : '');
    }, 545);
  }

  /* ---------- 2. Ma position ---------- */
  function dms(v, pos, neg) { var a = Math.abs(v), d = Math.floor(a), m = Math.floor((a - d) * 60), s = ((a - d - m / 60) * 3600).toFixed(1); return d + '° ' + m + '′ ' + s + '″ ' + (v >= 0 ? pos : neg); }
  function posPanel() {
    return '<h3>Ma position à donner aux secours</h3>' +
      '<p class="tps-note">Le GPS du téléphone fonctionne sans Internet. L’appli calcule la position sur l’appareil et ne l’envoie à personne.</p>' +
      '<button type="button" class="tps-big tps-alt" id="tpsPosBtn">Afficher ma position</button>' +
      '<div id="tpsPosOut" aria-live="polite"></div>';
  }
  function posGet() {
    var out = $('tpsPosOut');
    if (!navigator.geolocation) { out.innerHTML = '<p>Votre téléphone ne permet pas de lire la position ici. Décrivez un repère proche (numéro de route, borne, commerce, bâtiment).</p>'; return; }
    out.innerHTML = '<p class="tps-note">Recherche du signal GPS… À l’extérieur, cela prend quelques secondes.</p>';
    navigator.geolocation.getCurrentPosition(function (p) {
      var la = p.coords.latitude, lo = p.coords.longitude, acc = Math.round(p.coords.accuracy);
      var txt = 'Latitude ' + la.toFixed(5) + ', longitude ' + lo.toFixed(5) + ' (précision ' + acc + ' m)';
      out.innerHTML = '<div class="tps-coord">' + la.toFixed(5) + ', ' + lo.toFixed(5) + '</div>' +
        '<p class="tps-note">Soit ' + dms(la, 'N', 'S') + ' — ' + dms(lo, 'E', 'O') + '. Précision : environ ' + acc + ' m.</p>' +
        '<p>Dictez lentement : « latitude ' + la.toFixed(5).replace('.', ' virgule ') + ', longitude ' + lo.toFixed(5).replace('.', ' virgule ') + ' ».</p>' +
        '<div class="tps-row"><a class="tps-sec" href="tel:112">Appeler le 112</a><a class="tps-sec" href="sms:114?body=' + encodeURIComponent('Urgence. Ma position : ' + txt) + '">SMS au 114</a>' +
        '<a class="tps-sec" href="sms:?body=' + encodeURIComponent('Je suis ici : ' + txt) + '">Envoyer à un proche</a></div>';
    }, function (e) {
      out.innerHTML = '<p>' + (e.code === 1 ? 'L’accès à la position est refusé. Autorisez-le dans les réglages du téléphone pour cette appli, ou décrivez un repère proche.' : 'Position introuvable pour le moment. Sortez à découvert, patientez puis réessayez, ou décrivez un repère proche.') + '</p>';
    }, { enableHighAccuracy: true, timeout: 30000, maximumAge: 60000 });
  }

  /* ---------- 3. Fiche santé ---------- */
  var FIELDS = [['nom', 'Nom et prénom'], ['naissance', 'Année de naissance'], ['sang', 'Groupe sanguin (si connu)'], ['allergies', 'Allergies'], ['traitements', 'Traitements en cours'], ['sante', 'Problèmes de santé à signaler'], ['ice1', 'Personne à prévenir (nom et téléphone)'], ['ice2', 'Deuxième personne à prévenir'], ['medecin', 'Médecin traitant (nom et téléphone)'], ['rdv1', 'Point de rassemblement près du logement'], ['rdv2', 'Point de rassemblement hors du quartier']];
  function iceLoad() { try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { return {}; } }
  function icePanel() {
    var d = iceLoad(), has = FIELDS.some(function (f) { return d[f[0]]; });
    var card = '<dl class="tps-card">' + FIELDS.filter(function (f) { return d[f[0]]; }).map(function (f) { return '<dt>' + esc(f[1]) + '</dt><dd>' + esc(d[f[0]]) + '</dd>'; }).join('') + '</dl>';
    return '<h3>Fiche santé et personnes à prévenir</h3>' +
      '<p class="tps-note">À montrer aux secours ou à un témoin. Elle reste uniquement sur ce téléphone : rien n’est envoyé.</p>' +
      (has ? card + '<div class="tps-row"><button type="button" class="tps-sec" id="tpsIceEdit">Modifier</button><button type="button" class="tps-sec" id="tpsIcePrint">Imprimer</button></div><button type="button" class="tps-big tps-alt" id="tpsIceImg">Créer l’image pour l’écran verrouillé</button><p class="tps-note">Enregistrez l’image puis choisissez-la comme fond d’écran de verrouillage : les secours la verront sans déverrouiller votre téléphone.</p>' : '') +
      '<form class="tps-form" id="tpsIceForm"' + (has ? ' hidden' : '') + '>' +
      FIELDS.map(function (f) { var big = /allergies|traitements|sante/.test(f[0]); return '<label for="tpsI_' + f[0] + '">' + esc(f[1]) + '</label>' + (big ? '<textarea id="tpsI_' + f[0] + '" rows="2">' + esc(d[f[0]] || '') + '</textarea>' : '<input id="tpsI_' + f[0] + '" value="' + esc(d[f[0]] || '') + '"' + (/ice|medecin|rdv/.test(f[0]) ? ' inputmode="text" autocomplete="off"' : '') + '>'); }).join('') +
      '<button type="submit" class="tps-big tps-alt">Enregistrer sur ce téléphone</button>' +
      (has ? '<button type="button" class="tps-sec" id="tpsIceDel">Effacer la fiche</button>' : '') + '</form>';
  }
  function iceBind(root) {
    var f = $('tpsIceForm');
    if (f) f.addEventListener('submit', function (e) {
      e.preventDefault(); var d = {};
      FIELDS.forEach(function (x) { var v = ($('tpsI_' + x[0]) || {}).value; if (v && v.trim()) d[x[0]] = v.trim().slice(0, 300); });
      try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (err) {}
      show(root, 'ice', true);
    });
    var ed = $('tpsIceEdit'); if (ed) ed.addEventListener('click', function () { f.hidden = false; ed.parentNode.hidden = true; });
    var im = $('tpsIceImg'); if (im) im.addEventListener('click', function () {
      var d = iceLoad(), c = document.createElement('canvas'), W = 1080, H = 2340; c.width = W; c.height = H; var g = c.getContext('2d');
      g.fillStyle = '#0F2440'; g.fillRect(0, 0, W, H); g.fillStyle = '#B8352A'; g.fillRect(60, 760, W - 120, 120);
      g.fillStyle = '#fff'; g.font = 'bold 64px sans-serif'; g.fillText('EN CAS D’URGENCE', 90, 842);
      var y = 960; FIELDS.forEach(function (f) { if (!d[f[0]]) return; g.font = '34px sans-serif'; g.fillStyle = '#9FB3CC'; g.fillText(f[1].toUpperCase(), 90, y); y += 56; g.font = 'bold 48px sans-serif'; g.fillStyle = '#fff';
        var words = String(d[f[0]]).split(' '), line = ''; words.forEach(function (w) { if (g.measureText(line + w).width > W - 180) { g.fillText(line, 90, y); y += 60; line = ''; } line += w + ' '; }); g.fillText(line, 90, y); y += 84; });
      g.font = '36px sans-serif'; g.fillStyle = '#9FB3CC'; g.fillText('Urgences : 15 · 17 · 18 · 112 · SMS 114', 90, Math.min(y + 40, H - 120));
      var a = document.createElement('a'); a.download = 'fiche-urgence-ecran-verrouille.png'; a.href = c.toDataURL('image/png'); document.body.appendChild(a); a.click(); a.remove();
    });
    var pr = $('tpsIcePrint'); if (pr) pr.addEventListener('click', function () { window.print(); });
    var del = $('tpsIceDel'); if (del) del.addEventListener('click', function () { if (confirm('Effacer la fiche santé de ce téléphone ?')) { try { localStorage.removeItem(KEY); } catch (err) {} show(root, 'ice', true); } });
  }

  /* ---------- 4. Signal SOS ---------- */
  var sos = { t: null, flash: null };
  function sosPanel() {
    return '<h3>Signal SOS pour se faire repérer</h3>' +
      '<p class="tps-note"><strong>Si vous vous cachez d’un danger, n’utilisez pas la sirène :</strong> elle révélerait votre position. Appelez le 17 ou le 112, ou envoyez un SMS au 114.</p>' +
      '<button type="button" class="tps-big" id="tpsSirenBtn">Sirène sonore</button>' +
      '<button type="button" class="tps-big tps-alt" id="tpsFlashBtn">Écran clignotant SOS</button>' +
      '<p class="tps-note">Signal de détresse international : 3 sons ou 3 éclats répétés. Montez le volume au maximum. <a href="signaux-detresse-sifflet-lampe-visuels.html">Les signaux de détresse</a>.</p>';
  }
  function siren() {
    var b = $('tpsSirenBtn');
    if (sos.t) { clearInterval(sos.t); sos.t = null; b.textContent = 'Sirène sonore'; keepAwake(false); return; }
    audio(); keepAwake(true); b.textContent = 'Arrêter la sirène'; var i = 0;
    var run = function () { var k = i++ % 8; if (k < 3) beep(2800, 0.45, 0.9); };
    run(); sos.t = setInterval(run, 600);
  }
  function flash() {
    var o = $('tpsFlash');
    if (!o) { o = document.createElement('div'); o.id = 'tpsFlash'; o.innerHTML = '<button type="button">Arrêter</button>'; document.body.appendChild(o); o.querySelector('button').addEventListener('click', flash); }
    if (sos.flash) { clearTimeout(sos.flash); sos.flash = null; o.className = ''; keepAwake(false); return; }
    keepAwake(true); o.className = 'on';
    var seq = [1,1,1,1,1,3,3,1,3,1,3,3,1,1,1,1,1,7], i = 0, U = 220; /* S O S : ··· ——— ··· (allumé/éteint en unités) */
    var step = function () { var on = i % 2 === 0; o.className = on ? 'on lit' : 'on'; var u = seq[i % seq.length]; i++; sos.flash = setTimeout(step, u * U); };
    step();
  }


  /* ---------- 5. Lampe ---------- */
  var lamp = { track: null };
  function lampPanel() {
    return '<h3>Lampe</h3><p class="tps-note">Utilise le flash du téléphone. Si votre téléphone ne le permet pas dans l’appli, l’écran devient blanc à pleine luminosité.</p>' +
      '<button type="button" class="tps-big tps-alt" id="tpsLampBtn">Allumer la lampe</button>' +
      '<p class="tps-note">La lampe consomme beaucoup : éteignez-la dès que possible et préférez une lampe à piles ou à dynamo.</p>';
  }
  function lampToggle() {
    var b = $('tpsLampBtn');
    if (lamp.track) { try { lamp.track.stop(); } catch (e) {} lamp.track = null; b.textContent = 'Allumer la lampe'; return; }
    var white = function () { var o = document.createElement('div'); o.id = 'tpsFlash'; o.className = 'on lit'; o.style.background = '#fff'; o.innerHTML = '<button type="button">Éteindre</button>'; document.body.appendChild(o); keepAwake(true); o.querySelector('button').addEventListener('click', function () { o.remove(); keepAwake(false); }); };
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { white(); return; }
    navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } }).then(function (s) {
      var tr = s.getVideoTracks()[0], cap = tr.getCapabilities ? tr.getCapabilities() : {};
      if (!cap.torch) { tr.stop(); white(); return; }
      tr.applyConstraints({ advanced: [{ torch: true }] }).then(function () { lamp.track = tr; b.textContent = 'Éteindre la lampe'; }).catch(function () { tr.stop(); white(); });
    }).catch(white);
  }
  /* ---------- 6. Économiser la batterie ---------- */
  function batPanel() {
    return '<h3>Économisez au maximum votre batterie</h3><ol>' +
      '<li><strong>Mettez votre téléphone en mode avion</strong> quand vous n’attendez pas d’appel : c’est le plus efficace. Les appels d’urgence restent possibles dès que vous le désactivez.</li>' +
      '<li>Activez le mode économie d’énergie et baissez la luminosité.</li><li>Fermez les applis inutiles, coupez Wi-Fi, Bluetooth, GPS et données mobiles.</li>' +
      '<li>Allumez le téléphone à heures fixes pour lire les messages, puis éteignez-le.</li><li>Écoutez les consignes à la radio à piles plutôt qu’en ligne.</li>' +
      '<li>Gardez le téléphone au chaud (poche intérieure) : le froid vide la batterie.</li></ol>' +
      '<button type="button" class="tps-big tps-alt" id="tpsEcoBtn">Activer le mode économie extrême</button><p class="tps-note">Fond noir, sans images ni animations, sur toute l’appli et les guides. Réversible à tout moment.</p>' +
      '<div id="tpsBat" class="tps-note" aria-live="polite"></div><p class="tps-note"><a href="recharger-telephone-coupure-courant.html">Recharger son téléphone sans courant</a></p>';
  }
  function batInfo() { var el = $('tpsBat'); if (el && navigator.getBattery) navigator.getBattery().then(function (b) { el.textContent = 'Batterie actuelle : ' + Math.round(b.level * 100) + ' %' + (b.charging ? ' (en charge)' : ''); }).catch(function () {}); }
  /* ---------- 7. Messages types ---------- */
  var SMS = [['Je vais bien', 'Je vais bien et je suis en sécurité. J’économise ma batterie, je rallume mon téléphone à heures fixes.'], ['J’ai besoin d’aide', 'J’ai besoin d’aide. Je suis à : [lieu]. Situation : [blessé / isolé / sans eau]. Ma batterie est faible.'], ['Rendez-vous', 'Rendez-vous au point de rassemblement prévu. Si impossible, rendez-vous au second point. Je t’attends.'], ['Évacuation', 'Nous évacuons sur ordre des autorités. Nous allons vers : [lieu]. Je te rappelle dès que possible.']];
  function smsPanel() {
    return '<h3>Messages à envoyer en un geste</h3><p class="tps-note">Un SMS passe souvent quand les appels ne passent plus. Choisissez le message, puis le destinataire. Complétez les crochets.</p>' +
      SMS.map(function (m) { return '<a class="tps-sec" style="margin:6px 0" href="sms:?body=' + encodeURIComponent(m[1]) + '">' + esc(m[0]) + '</a>'; }).join('') +
      '<button type="button" class="tps-big" id="tpsHelpGps">Demander de l’aide avec ma position</button>' +
      '<p class="tps-note">Pour les secours, sans pouvoir parler : <a href="sms:114">SMS au 114</a>.</p>';
  }

  /* ---------- montage ---------- */
  function show(root, which, force) {
    var p = $('tpsPanel'), btns = root.querySelectorAll('button[data-tps]');
    if (!force && p.dataset.open === which) { p.hidden = true; p.dataset.open = ''; stopAll(); btns.forEach(function (b) { b.setAttribute('aria-expanded', 'false'); }); return; }
    stopAll(); p.dataset.open = which; p.hidden = false;
    btns.forEach(function (b) { b.setAttribute('aria-expanded', String(b.getAttribute('data-tps') === which)); });
    p.innerHTML = { cpr: cprPanel, pos: posPanel, ice: icePanel, sos: sosPanel, lamp: lampPanel, bat: batPanel, sms: smsPanel }[which]();
    if (which === 'lamp') $('tpsLampBtn').addEventListener('click', lampToggle);
    if (which === 'bat') { batInfo(); $('tpsEcoBtn').addEventListener('click', function () { if (window.tpEco) window.tpEco(!document.documentElement.classList.contains('tp-eco')); }); }
    if (which === 'sms') $('tpsHelpGps').addEventListener('click', function () {
      var go = function (pos) { location.href = 'sms:?body=' + encodeURIComponent('J’ai besoin d’aide.' + (pos ? ' Ma position : ' + pos : '') + ' Situation : '); };
      if (!navigator.geolocation) return go('');
      this.textContent = 'Recherche de la position…';
      navigator.geolocation.getCurrentPosition(function (p) { go(p.coords.latitude.toFixed(5) + ', ' + p.coords.longitude.toFixed(5) + ' (±' + Math.round(p.coords.accuracy) + ' m)'); }, function () { go(''); }, { enableHighAccuracy: true, timeout: 20000, maximumAge: 120000 });
    });
    if (which === 'cpr') $('tpsCprBtn').addEventListener('click', cprToggle);
    if (which === 'pos') $('tpsPosBtn').addEventListener('click', posGet);
    if (which === 'ice') iceBind(root);
    if (which === 'sos') { $('tpsSirenBtn').addEventListener('click', siren); $('tpsFlashBtn').addEventListener('click', flash); }
    p.scrollIntoView({ block: 'nearest' });
  }
  function stopAll() {
    if (cpr.t) { clearInterval(cpr.t); cpr.t = null; }
    if (sos.t) { clearInterval(sos.t); sos.t = null; }
    if (sos.flash) { clearTimeout(sos.flash); sos.flash = null; var o = $('tpsFlash'); if (o) o.className = ''; }
    if (lamp.track) { try { lamp.track.stop(); } catch (e) {} lamp.track = null; }
    keepAwake(false);
  }
  function mount() {
    var ov = $('emergencyOverlay'); if (!ov || $('tpsTools')) return;
    css();
    var body = ov.querySelector('.overlay-body'), grid = ov.querySelector('.num-grid');
    var root = document.createElement('div'); root.id = 'tpsTools';
    root.innerHTML = '<p class="tps-panel" style="margin:14px 0 0;border-color:#D9731A;background:#FCEBD9"><strong>🔋 Mettez votre téléphone en mode avion</strong> dès que vous n’attendez pas d’appel et économisez au maximum votre batterie.</p>' + '<div class="tps-tools" role="group" aria-label="Outils de secours">' +
      '<button type="button" data-tps="cpr" aria-expanded="false" aria-controls="tpsPanel">❤️ Massage cardiaque<span>Métronome et gestes</span></button>' +
      '<button type="button" data-tps="pos" aria-expanded="false" aria-controls="tpsPanel">📍 Ma position<span>À dicter aux secours</span></button>' +
      '<button type="button" data-tps="ice" aria-expanded="false" aria-controls="tpsPanel">🩺 Fiche santé<span>Allergies, traitements, proches</span></button>' +
      '<button type="button" data-tps="sos" aria-expanded="false" aria-controls="tpsPanel">📢 Signal SOS<span>Sirène, écran clignotant</span></button>' +
      '<button type="button" data-tps="lamp" aria-expanded="false" aria-controls="tpsPanel">🔦 Lampe<span>Flash du téléphone</span></button>' +
      '<button type="button" data-tps="bat" aria-expanded="false" aria-controls="tpsPanel">🔋 Batterie<span>Mode avion, économies</span></button>' +
      '<button type="button" data-tps="sms" aria-expanded="false" aria-controls="tpsPanel">✉️ Messages types<span>Prévenir ses proches</span></button>' +
      '</div><div class="tps-panel" id="tpsPanel" hidden></div>';
    (grid && grid.nextSibling) ? body.insertBefore(root, grid.nextSibling) : body.appendChild(root);
    root.querySelectorAll('button[data-tps]').forEach(function (b) { b.addEventListener('click', function () { show(root, b.getAttribute('data-tps')); }); });
    var close = $('closeEmergency'); if (close) close.addEventListener('click', stopAll);
  }
  var wantUrg = /[?&]urgence=1|#urgence/.test(location.href);
  if (wantUrg && window.tpBoot) { try { window.tpBoot(); } catch (e) {} }
  function wait() { if ($('emergencyOverlay')) { mount(); if (wantUrg) { wantUrg = false; var o = $('openEmergency'); if (o) o.click(); } } else if (tries++ < 900) setTimeout(wait, 1000); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wait); else wait();
})();

/* Bouton retour : il ferme la fenêtre ouverte (Urgence, Réglages, Exercice, Atelier) au lieu de changer l'écran derrière. */
(function () {
  var F = { emergencyOverlay: ['active', 'closeEmergency'], settingsOverlay: ['active', 'closeSettings'], exWrap: ['ex-open', 'exClose'], vxAtelier: ['vx-on', 'vxAtelierClose'] }, ouverte = null, muet = false;
  if (!window.MutationObserver || !history.pushState) return;
  function etat() {
    var id = null, e;
    for (var k in F) { e = document.getElementById(k); if (e && e.classList.contains(F[k][0])) id = k; }
    if (id && !ouverte) { ouverte = id; if (!(history.state && history.state.tpFenetre)) history.pushState({ tpFenetre: id }, ''); }
    else if (id) ouverte = id;
    else if (ouverte) { ouverte = null; if (history.state && history.state.tpFenetre) { muet = true; history.back(); } }
  }
  new MutationObserver(etat).observe(document.documentElement, { subtree: true, attributes: true, attributeFilter: ['class'] });
  addEventListener('popstate', function (e) { /* avant l'appli : l'écran derrière ne bouge pas */
    if (muet) { muet = false; e.stopImmediatePropagation(); return; }
    if (!ouverte) return;
    var b = document.getElementById(F[ouverte][1]); ouverte = null; e.stopImmediatePropagation(); if (b) b.click();
  }, true);
})();
