/*
  Service worker — Tous prêts 
  - Statiques (icônes, manifest, *) : cache d'abord.
  - Navigation / index.html : réseau d'abord, repli sur le cache hors ligne.
  - Anciens caches supprimés à l'activation.
  IMPORTANT : incrémente CACHE_VERSION à chaque mise à jour.
*/
const CACHE_VERSION = 'tous-prets-v429';

// Indispensables au démarrage hors ligne : leur échec fait échouer l'installation (l'ancien SW reste actif).
const CRITICAL_URLS = [
  './index.html',
  './app-v19.json',
  './manifest.json',
  './logo.svg',
  './style.css',
  './accueil.css',
  './sitebar.css',
  './accueil-v78.css',
  './secours.js',
  './outils.js',
  './fonts/inter-latin-wght-normal.woff2',
  './icon-192.png'
];
// Utiles mais non bloquants : mis en cache un par un, un échec est consigné sans bloquer l'installation.
const OPTIONAL_URLS = [
  './img/accueil-appli.webp',
  './share.js',
  './nav.js',
  './search.js',
  './pages.js',
  './search-index.json',
  './icon-512.png',
  './icon-512-maskable.png',
  './apple-touch-icon.png',
  './qrcode.min.js',
  './jsQR.js',
  './confidentialite.html',
  './mentions-legales.html',
  './accessibilite.html',
  './sources.html',
  './urgence.html',
  './privacy.html',
  './diagnostic-suis-je-pret.html',
  './checklist-kit-urgence-72h.html',
  './tous-les-guides.html',
  './tous-prets-guide-hors-ligne.pdf'
];
const PRECACHE_URLS = CRITICAL_URLS.concat(OPTIONAL_URLS);
// v190 « bible hors ligne » : tous les guides sont enregistrés sur l'appareil, dans un cache
// qui survit aux changements de version (re-téléchargés seulement s'ils ont plus de 7 jours).
const GUIDES_CACHE = 'tous-prets-guides';
const GUIDES_MAX_AGE = 7 * 24 * 3600 * 1000;
// Copies vides possibles le 23 déc. 2026 (v365) : re-téléchargées sans attendre 7 jours.
const A_VERIFIER = /cyberattaque-(massive-scenario|distributeurs-supermarches|dangers-vie)/;
// Consignes de santé corrigées dans cette version : re-téléchargées dès la mise à jour, sans attendre 7 jours.
const A_RAFRAICHIR = /(hypoglycemie-diabete|electrocution-accident|brulure-chimique|brulure-thermique|arret-cardiaque|personne-inconsciente|noyade-prevention|intoxication-produits|hypothermie-rechauffement|monoxyde-de-carbone|accident-nucleaire|surdose-medicaments|risque-suicidaire)/;
let guidesFilling = null;
let nextAttempt = 0;
async function fillGuides(maj) {
  try {
    const cache = await caches.open(GUIDES_CACHE);
    let list = [];
    try { list = await (await fetch('./search-index.json', { cache: 'no-cache' })).json(); }
    catch (e) { const c = await caches.match('./search-index.json'); if (c) list = await c.json(); }
    const urls = [...new Set(list.map((x) => './' + x.u).filter((u) => /\.html$/.test(u)))];
    const todo = [];
    for (const u of urls) {
      const c = await cache.match(u);
      const d = c && Date.parse(c.headers.get('date') || '');
      if (!c || !d || Date.now() - d > GUIDES_MAX_AGE || (maj && A_RAFRAICHIR.test(u)) || (A_VERIFIER.test(u) && (await c.clone().blob()).size < 1000)) todo.push(u);
    }
    let i = 0;
    const worker = async () => {
      while (i < todo.length) {
        const u = todo[i++];
        try { const r = await fetch(new Request(u, { cache: 'no-cache' })); if (r.ok) { const p = await cleanResponse(r); if ((await p.clone().blob()).size > 1000) await cache.put(u, p); } }
        catch (e) { return; } // hors ligne : on réessaiera plus tard
      }
    };
    await Promise.all([worker(), worker(), worker()]);
  } catch (e) { /* silencieux */ }
}

async function precacheOne(cache, u) {
  // cache: 'reload' contourne le cache HTTP pour ne pas pré-cacher une version périmée
  const res = await fetch(new Request(u, { cache: 'reload' }));
  if (!res.ok) throw new Error(u + ' (' + res.status + ')');
  await cache.put(u, await cleanResponse(res));
}

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_VERSION);
    // 1. Fichiers critiques : tous requis.
    await Promise.all(CRITICAL_URLS.map((u) => precacheOne(cache, u)));
    // 2. Fichiers optionnels : un par un, échecs consignés (non bloquants).
    const failed = [];
    for (const u of OPTIONAL_URLS) {
      try { await precacheOne(cache, u); } catch (e) { failed.push(String(e && e.message || u)); }
    }
    if (failed.length) console.warn('[SW ' + CACHE_VERSION + '] précache partiel, fichiers ignorés :', failed);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE_VERSION && k !== GUIDES_CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
      .then(() => { guidesFilling = fillGuides(true).finally(() => { guidesFilling = null; nextAttempt = Date.now() + 15 * 60 * 1000; }); return guidesFilling; })
  );
});

// Une réponse « redirected » ne peut pas servir une navigation (erreur Chrome) : on la reconstruit.
async function cleanResponse(res) {
  if (!res.redirected) return res;
  const body = await res.blob();
  return new Response(body, { status: res.status, statusText: res.statusText, headers: res.headers });
}

function pageKey(req) {
  const url = new URL(req.url);
  if (url.pathname === '/' || url.pathname === '/index.html') return './index.html';
  if (url.pathname.endsWith('.html')) return url.origin + url.pathname;
  return req;
}

function putInCache(event, request, response) {
  if (response && response.ok && response.status === 200 && response.type === 'basic') {
    const copy = response.clone();
    const isHtml = request !== './index.html' && /\.html$/.test(new URL(request.url || request, self.location.href).pathname);
    event.waitUntil(caches.open(isHtml ? GUIDES_CACHE : CACHE_VERSION).then(async (cache) => { const p = await cleanResponse(copy); if (isHtml && (await p.clone().blob()).size < 1000) return; await cache.put(request, p); }).catch(() => {}));
  }
  return response;
}

// Page jamais enregistrée : le dire, au lieu d'afficher l'accueil sous une autre adresse.
const PAGE_ABSENTE = '<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page non disponible sans internet</title>' +
  '<style>body{font:1.125rem/1.5 system-ui,sans-serif;max-width:34rem;margin:0 auto;padding:1rem;color-scheme:light dark}a{display:block;padding:.7rem 0}</style>' +
  '<main><h1>Cette page n’est pas disponible sans internet</h1><p>Elle n’est pas encore enregistrée sur votre téléphone. Réessayez quand la connexion revient.</p>' +
  '<p><strong>Danger immédiat ? Appelez le <a href="tel:112" style="display:inline">112</a>.</strong></p>' +
  '<a href="urgence.html">Que faire maintenant ?</a><a href="tous-les-guides.html">Les guides enregistrés</a><a href="index.html">Accueil</a></main></html>';

// Réseau très lent : sans réponse après le délai (page 4 s, style et scripts 1,5 s), la copie enregistrée sert.
// Le téléchargement continue et la met à jour.
function sansAttendre(event, net, key, delai) {
  let t;
  const copie = new Promise((res) => { t = setTimeout(() => caches.match(key, { ignoreSearch: true }).then((c) => c && res(c)), delai); });
  event.waitUntil(net.catch(() => {}).then(() => clearTimeout(t)));
  return Promise.race([net, copie]);
}

function offlinePage(req) {
  return caches.match(req, { ignoreSearch: true })
    .then((c) => c || (req === './index.html' ? caches.match('./index.html') : new Response(PAGE_ABSENTE, { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' } })))
    .then((c) => c || new Response('<!doctype html><meta charset="utf-8"><title>Hors ligne</title><p>Hors ligne.</p>',
      { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' } }));
}

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  const isPage = req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('/index.html');

  if (isPage) {
    // v190 : à la première visite en ligne, télécharge en tâche de fond tous les guides pour l'usage sans internet
    if (!guidesFilling && navigator.onLine !== false && Date.now() >= nextAttempt) {
      guidesFilling = fillGuides().finally(() => {
        nextAttempt = Date.now() + 15 * 60 * 1000;
        guidesFilling = null;
      });
    }
    if (guidesFilling) event.waitUntil(guidesFilling);
    const key = pageKey(req);
    // Réseau d'abord, repli cache
    const net = fetch(req)
      .then((res) => {
        if (res.ok) return putInCache(event, key, res);
        if (res.status < 500) return res;
        return caches.match(key).then((c) => c || res);
      })
      .then((res) => cleanResponse(res));
    event.respondWith(sansAttendre(event, net, key, 4000).catch(() => offlinePage(key)));
    return;
  }

  // CSS / JS / JSON : réseau d'abord (évite une page neuve avec un style périmé), repli cache hors ligne
  if (/\.(css|js|json)$/.test(url.pathname)) {
    const net = fetch(req).then((res) => (res.ok ? putInCache(event, req, res) : res));
    event.respondWith(sansAttendre(event, net, req, 1500)
      .catch(() => caches.match(req, { ignoreSearch: true }).then((c) => c || Response.error())));
    return;
  }

  // Cache d'abord pour les autres statiques (images, polices)
  event.respondWith(
    caches.match(req, { ignoreSearch: true }).then((cached) => cached || fetch(req).then((res) => putInCache(event, req, res)))
  );
});

/* v14 */

/* v14b */
