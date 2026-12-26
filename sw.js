/* Tous prêts — cache hors ligne v2. Le manifeste accélère, ne bloque jamais.
   Incrémenter CACHE_VERSION puis générer _outils/hors_ligne.py avant publication. */
const CACHE_VERSION = 'tous-prets-v433';

// Indispensables au démarrage hors ligne : leur échec fait échouer l'installation (l'ancien SW reste actif).
const CRITICAL_URLS = [
  './index.html',
  './urgence.html',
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
// Grandes icônes (512, maskable, Apple) : le navigateur les demande en ligne pour installer, inutile de les garder ici.
// Utiles mais non bloquants : mis en cache un par un, un échec est consigné sans bloquer l'installation.
const OPTIONAL_URLS = [
  './img/accueil-appli.webp',
  './share.js',
  './nav.js',
  './search.js',
  './pages.js',
  './search-index.json',
  './qrcode.min.js',
  './jsQR.js',
  './confidentialite.html',
  './mentions-legales.html',
  './accessibilite.html',
  './sources.html',
  './privacy.html',
  './diagnostic-suis-je-pret.html',
  './checklist-kit-urgence-72h.html',
  './tous-les-guides.html',
  './tous-prets-guide-hors-ligne.pdf'
];
const PRECACHE_URLS = CRITICAL_URLS.concat(OPTIONAL_URLS);
const GUIDES_CACHE = 'tous-prets-guides-gzip-v1'; // format interne, jamais servi brut
const LEGACY_GUIDES = 'tous-prets-guides';
const IMAGES_CACHE = 'tous-prets-images-v1';
const MANIFEST_URL = './cache-manifest.json';
const STATE_URL = './.tp-offline-state.json'; // local, pas une URL publiée
const MINUTE = 60 * 1000, HOUR = 60 * MINUTE, DAY = 24 * HOUR, MAX_AGE = 7 * DAY;
const IMAGE_MAX_BYTES = 20 * 1024 * 1024, IMAGE_MAX_ENTRIES = 160;
const A_RAFRAICHIR = /(hypoglycemie-diabete|electrocution-accident|brulure-chimique|brulure-thermique|arret-cardiaque|personne-inconsciente|noyade-prevention|intoxication-produits|hypothermie-rechauffement|monoxyde-de-carbone|accident-nucleaire|surdose-medicaments|risque-suicidaire)/;
const SANTE = ['medical','blessures','secours','enfants']; // rubriques de search-index.json
const scope = new URL(self.registration.scope);
const abs = u => new URL(u.url || u, scope).href;
const key = u => { const x = new URL(abs(u)); x.search = ''; x.hash = ''; return x.href; };
const rel = u => new URL(key(u)).pathname.slice(scope.pathname.length);
const corePaths = new Set(PRECACHE_URLS.map(key));
const HASH = 'X-TP-Origin-SHA256', ETAG = 'X-TP-Origin-ETag', CHECKED = 'X-TP-Checked';
const COMPACT = 'X-TP-Offline-Compact', ENCODING = 'X-TP-Storage-Encoding', GUIDE_BYTES = 'X-TP-Guide-Bytes';
let maintenance = null, nextScan = 0, imageQueue = Promise.resolve(), imageIndex = null;
let pagesEnCours = 0; // pages demandées par la personne : elles passent avant le téléchargement des guides
async function laisserPasser() { for (let n = 0; pagesEnCours > 0 && n < 100; n++) await new Promise(r => setTimeout(r, 200)); }
const writes = new Map(); // sérialiser les écritures concurrentes d'une même page

function isHash(s) { return typeof s === 'string' && /^[a-f0-9]{64}$/.test(s); }
async function rawHash(r) {
  const d = await crypto.subtle.digest('SHA-256', await r.clone().arrayBuffer());
  return Array.from(new Uint8Array(d), x=>x.toString(16).padStart(2,'0')).join('');
}
function fingerprint(r) { const h = r && r.headers.get(HASH); return isHash(h) ? h : null; }
function usable(r) { return !!r && r.ok && (!r.headers.get(ENCODING) || (r.headers.get(ENCODING)==='gzip' && typeof DecompressionStream==='function')); }
function usableGuide(r) { return usable(r) && Number(r.headers.get(GUIDE_BYTES))>=1000; }
function lastChecked(r) { return r && (Number(r.headers.get(CHECKED)) || Date.parse(r.headers.get('date') || '') || 0); }
function cleanHeaders(h) {
  const out = new Headers(h);
  out.delete('content-encoding'); out.delete('content-length'); out.delete('etag');
  return out;
}
async function cleanResponse(r) {
  if (!r.redirected) return r;
  return new Response(await r.blob(), {status:r.status,statusText:r.statusText,headers:cleanHeaders(r.headers)});
}
async function decode(r) {
  if (!r || r.headers.get(ENCODING)!=='gzip') return r;
  if (typeof DecompressionStream!=='function') throw new Error('Décompression indisponible');
  const h = cleanHeaders(r.headers); h.delete(ENCODING);
  // Matérialiser le flux : si la décompression échoue, l'appelant peut prendre le cache historique.
  const body = await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).blob();
  return new Response(body,{status:200,headers:h});
}
// Retirer UNIQUEMENT JSON-LD et balises OG/Twitter dans <head> de la copie hors ligne.
function compactText(s) {
  return s.replace(/<head(?:\s[^>]*)?>[\s\S]*?<\/head\s*>/i, head=>head
    .replace(/<script\b(?:[^>"']|"[^"]*"|'[^']*')*>[\s\S]*?<\/script\s*>/gi, t=>/^<script\b[^>]*\btype\s*=\s*(["'])application\/ld\+json\1/i.test(t)?'':t)
    .replace(/<meta\b(?:[^>"']|"[^"]*"|'[^']*')*>/gi, t=>/\b(?:name|property)\s*=\s*(["'])(?:og|twitter):[^"']+\1/i.test(t)?'':t));
}
async function cacheRepresentation(r,u,guide,sourceHash,network=false,checkedAt=0) {
  const checked=checkedAt||(network?Date.now():lastChecked(r)||Date.now());
  // Une réponse locale déjà étiquetée n'est jamais hachée à partir du HTML compacté.
  const existingHash = network ? null : fingerprint(r);
  const h = cleanHeaders(r.headers), originETag = r.headers.get(ETAG) || r.headers.get('etag');
  const wasCompact=!network && r.headers.get(COMPACT)==='1';
  const wasCompressed=!network && r.headers.get(ENCODING)==='gzip';
  const originalHash = sourceHash || existingHash || (wasCompact || wasCompressed ? null : await rawHash(r));
  if (originETag) h.set(ETAG,originETag);
  if (originalHash) h.set(HASH,originalHash); else h.delete(HASH);
  h.set(CHECKED,String(checked)); h.delete(ENCODING);if(network)h.delete(COMPACT);
  let body = await (wasCompressed ? decode(r) : Promise.resolve(r)).then(x=>x.blob());
  if (!wasCompact && rel(u).endsWith('.html') && key(u)!==key('./index.html') && /text\/html/i.test(h.get('content-type')||'')) {
    try {
      const s=new TextDecoder('utf-8',{fatal:true}).decode(await body.arrayBuffer());
      if (/<head(?:\s[^>]*)?>[\s\S]*?<\/head\s*>/i.test(s)) {
        body=new Blob([compactText(s)],{type:'text/html; charset=utf-8'}); h.set(COMPACT,'1');
      }
    } catch (_) { /* conserver le contenu original */ }
  }
  if(guide){
    if(body.size<1000||!/text\/html/i.test(h.get('Content-Type')||''))throw Error('Guide incomplet : '+rel(u));
    h.set(GUIDE_BYTES,String(body.size));
  }
  if (guide && typeof CompressionStream==='function' && typeof DecompressionStream==='function') {
    try {
      const zipped=await new Response(body.stream().pipeThrough(new CompressionStream('gzip'))).blob();
      if (zipped.size<body.size) {
        const check=await new Response(zipped.stream().pipeThrough(new DecompressionStream('gzip'))).blob();
        if (check.size===body.size && await rawHash(new Response(check))===await rawHash(new Response(body))) {
          body=zipped; h.set(ENCODING,'gzip');
        }
      }
    } catch (_) { /* API absente, compression/décompression échouée : garder le corps normal */ }
  }
  return new Response(body,{status:r.status,statusText:r.statusText,headers:h});
}
async function cacheOne(cache,u,r,guide=false,hash=null,network=false,checkedAt=0,onlyMissing=false,attendu=null) {
  const p=await cacheRepresentation(r,u,guide,hash,network,checkedAt);
  const k=key(u), lock=(guide?'guide:':'core:')+k;
  // La migration/les lots ne doivent pas écraser une page plus récente reçue
  // pendant leur compression. Même règle pour les téléchargements simultanés.
  const task=(writes.get(lock)||Promise.resolve()).catch(()=>{}).then(async()=>{
    const old=await cache.match(k),ok=guide?usableGuide(old):usable(old);
    if(ok&&(onlyMissing||lastChecked(old)>lastChecked(p)))return old;
    if(ok&&attendu&&fingerprint(old)===attendu&&fingerprint(p)!==attendu)return old; // la version du manifeste est déjà là
    await cache.put(k,p);return p;
  });
  writes.set(lock,task);
  try{return await task;}finally{if(writes.get(lock)===task)writes.delete(lock);}
}
// Un SHA-256 connu et égal dispense totalement du réseau et de toute lecture du corps.
// Sinon, validation HTTP utile entre publications et téléchargement de la réponse réelle.
// Un désaccord avec le manifeste NE BLOQUE PAS : on conserve le vrai SHA et réessaie plus tard.
async function fetchReal(u,old,expected) {
  // Empreinte attendue différente : le fichier a changé. « no-cache » met aussi à jour le cache du navigateur,
  // sinon l'ancienne page y resterait affichée jusqu'à 10 minutes.
  const etag=!expected && old && (old.headers.get(ETAG)||old.headers.get('etag'));
  const h=new Headers(), checkedAt=Date.now(); if(etag)h.set('If-None-Match',etag); // heure du départ, pas de l'arrivée
  const r=await fetch(new Request(abs(u),{cache:etag?'no-store':'no-cache',headers:h,priority:'low'}));
  if(r.status===304 && usable(old))return {r:old,hash:fingerprint(old),network:false,checkedAt};
  if(!r.ok||r.status!==200)throw Object.assign(Error(abs(u)+' ('+r.status+')'),{http:r.status});
  const hash=await rawHash(r);
  if(expected && hash!==expected)console.warn('[Tous prêts] fichier différent du manifeste, copie réelle conservée :',rel(u));
  return {r,hash,network:true,checkedAt};
}
function validManifest(m) { return !!m && m.version===CACHE_VERSION && m.sha256 && typeof m.sha256==='object' && !Array.isArray(m.sha256); }
function expected(m,u) { const v=m && Object.prototype.hasOwnProperty.call(m.sha256,rel(u)) && m.sha256[rel(u)]; return isHash(v)?v:null; }
async function currentManifest(core) {
  try {const r=await core.match(MANIFEST_URL);const m=r&&await r.json();return validManifest(m)?m:null;}catch(_){return null;}
}
async function loadState(core) {
  try {const r=await core.match(STATE_URL);const s=r&&await r.json();if(s&&s.attempts&&typeof s.attempts==='object')return s;}catch(_){}
  return {debut:Date.now(),manifestAt:0,lastScan:0,attempts:{}};
}
async function saveState(core,s) {
  try {await core.put(STATE_URL,new Response(JSON.stringify(s),{headers:{'Content-Type':'application/json'}}));}catch(_){/* quota : l'application reste utilisable */}
}
async function rereadManifest(core,s,force=false) {
  const old=await currentManifest(core);
  // Relu une fois par jour ; dès 10 minutes s'il manque (le réseau de GitHub garde l'ancien jusqu'à 10 minutes).
  if(!force && Date.now()-(s.manifestAt||0)<(old?DAY:10*MINUTE))return old;
  s.manifestAt=Date.now(); await saveState(core,s);
  try {
    const r=await fetch(new Request(MANIFEST_URL,{cache:'no-cache'}));
    if(!r.ok)return old;
    const m=await r.clone().json();
    if(!validManifest(m))return old; // jamais utiliser un manifeste d'une autre version
    await core.put(MANIFEST_URL,r);return m;
  }catch(_){return old;}
}
function attemptTarget(hash) { return hash || 'http:'+CACHE_VERSION; }
// Copie différente du manifeste, ou page refusée par le serveur : un essai par heure. Copie absente : un essai par minute.
function mayTry(s,u,hash,absent=false) { const a=s.attempts[rel(u)];return !a||a.target!==attemptTarget(hash)||Date.now()-a.at>=(absent&&!a.http?MINUTE:HOUR); }
function markTry(s,u,hash) { s.attempts[rel(u)]={at:Date.now(),target:attemptTarget(hash)}; }
function versioned(k) { return /^tous-prets-v\d+$/.test(k); }
const numero=k=>Number(k.slice(12)); // tous-prets-v432 → 432
// Seulement les versions PLUS ANCIENNES : la suivante peut être en cours d'installation pendant que celle-ci travaille.
async function oldVersions() {return (await caches.keys()).filter(k=>versioned(k)&&numero(k)<numero(CACHE_VERSION)).sort((a,b)=>numero(b)-numero(a));}
async function namedMatch(name,u) {return caches.match(key(u),{cacheName:name,ignoreSearch:true});}
async function priorResponse(u,versions) {
  for(const name of versions){const r=await namedMatch(name,u);if(usable(r))return r;}
  return null;
}
async function precacheOne(core,u,versions,m,s) {
  const hash=expected(m,u);let old=await core.match(key(u))||await priorResponse(u,versions);
  if(usable(old)&&!fingerprint(old)&&old.headers.get(COMPACT)!=='1') {
    // Migration de la version v430 : lire une fois l'ancien fichier pour établir sa signature.
    old=await cacheRepresentation(old,u,false,null,false);
  }
  if(usable(old)&&hash&&fingerprint(old)===hash){await core.put(key(u),old);return;}
  if(usable(old)&&!mayTry(s,u,hash)){await core.put(key(u),old);return;}
  markTry(s,u,hash);
  const fresh=await fetchReal(u,old,hash);
  await cacheOne(core,u,fresh.r,false,fresh.hash,fresh.network,fresh.checkedAt);
}
self.addEventListener('install',event=>event.waitUntil((async()=>{
  const core=await caches.open(CACHE_VERSION),versions=await oldVersions(),s=await loadState(core);
  if(versions.length){const prior=await loadState(await caches.open(versions[0]));s.attempts={...prior.attempts,...s.attempts};}
  // Nouvelle version : relire le manifeste une fois, même si précédent contrôle récent.
  const m=await rereadManifest(core,s,true);
  // L'absence réelle d'un fichier critique peut empêcher l'installation, pas un SHA différent.
  await Promise.all(CRITICAL_URLS.map(u=>precacheOne(core,u,versions,m,s)));
  for(const u of OPTIONAL_URLS){
    try {await precacheOne(core,u,versions,m,s);}catch(e){const old=await priorResponse(u,versions);if(old){try{await cacheOne(core,u,old);}catch(_){}}console.warn('[Tous prêts] précache partiel :',u,String(e));}
  }
  await saveState(core,s);await self.skipWaiting();
})()));

// Téléchargements de fond, trois à la fois. L'essai est noté juste avant la requête : si le navigateur
// arrête le service worker en route, les pages restantes repartent au passage suivant.
async function telecharger(core,s,todo,ranger) {
  let i=0,n=0;
  async function worker(){
    while(i<todo.length&&!s.plein){
      const {u,old,hash}=todo[i++];
      await laisserPasser();
      markTry(s,u,hash);
      if(++n%25===0)await saveState(core,s);
      try{await ranger(u,await fetchReal(u,old,hash));}
      catch(e){ // copie précédente conservée
        if(e&&e.http)s.attempts[rel(u)].http=e.http;
        plein(e,s);
      }
    }
  }
  await Promise.all([worker(),worker(),worker()]);
}
// Rafraîchir aussi les ressources du précache qui n'ont pas la bonne empreinte.
async function refreshCore(core,m,s) {
  const todo=[];
  for(const u of PRECACHE_URLS){
    const old=await core.match(key(u)),hash=expected(m,u),ok=usable(old);
    if(ok&&hash&&fingerprint(old)===hash)continue;
    if(ok&&!hash&&Date.now()-lastChecked(old)<MAX_AGE)continue;
    if(mayTry(s,u,hash,!ok))todo.push({u,old,hash});
  }
  await telecharger(core,s,todo,(u,f)=>cacheOne(core,u,f.r,false,f.hash,f.network,f.checkedAt,false,expected(m,u)));
}
// Migration locale : le cache historique reste lisible tant que tous les guides ne sont pas présents.
function plein(e,s) { if(e&&e.name==='QuotaExceededError')s.plein=Date.now(); return !!s.plein; }
async function migrateGuides(cache,urls,s) {
  if(!(await caches.has(LEGACY_GUIDES)))return;
  for(const u of urls){
    const current=await cache.match(key(u));if(usableGuide(current))continue;
    const old=await namedMatch(LEGACY_GUIDES,u);if(!usable(old))continue;
    try {await cacheOne(cache,u,old,true,null,false,0,true);}catch(e){if(plein(e,s))return;/* sinon : garder la copie historique */}
  }
}
// Les lots sont facultatifs. Chaque ligne atteste son SHA du HTML PUBLIC d'origine.
// Un lot ancien valide fournit ses pages inchangées ; les pages modifiées se téléchargent seules.
async function fillMissingPacks(core,cache,m,s,urls) {
  if(!m||!Array.isArray(m.packs)||typeof DecompressionStream!=='function')return;
  const allowed=new Set(urls.map(rel));
  for(const lot of m.packs){
    try {
      if(!lot||!/^offline-guides\/lot-\d{2}\.json\.gz$/.test(lot.url)||!Array.isArray(lot.pages)||!isHash(lot.sha256))continue;
      const missing=new Set();for(const p of lot.pages)if(allowed.has(p)&&!usableGuide(await cache.match(key(p))))missing.add(p);
      if(!missing.size||missing.size<Math.ceil(lot.pages.length/2)||!mayTry(s,lot.url,lot.sha256,true))continue;
      await laisserPasser();
      markTry(s,lot.url,lot.sha256);await saveState(core,s);
      const r=await fetch(new Request('./'+lot.url,{cache:'no-store',priority:'low'}));
      if(!r.ok||await rawHash(r)!==lot.sha256)continue;
      const [dictionary,rows]=await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).json();
      if(!Array.isArray(dictionary)||!Array.isArray(rows)||dictionary.some(x=>typeof x!=='string'))continue;
      for(const row of rows){
        if(!Array.isArray(row)||row.length!==4)continue;
        const [u,originalHash,compactHash,reduced]=row;
        if(!missing.has(u)||!allowed.has(u)||!isHash(originalHash)||originalHash!==expected(m,u)||!isHash(compactHash)||typeof reduced!=='string')continue;
        const html=reduced.replace(/\x1e(\d+)\x1f/g,(t,n)=>dictionary[Number(n)]===undefined?t:dictionary[Number(n)]);
        if(html.length<1000||/[\x1e\x1f]/.test(html))continue;
        const h=new Headers({'Content-Type':'text/html; charset=utf-8'});h.set(HASH,originalHash);h.set(COMPACT,'1');h.set(CHECKED,String(Date.now()));
        const body=new Response(html,{headers:h});if(await rawHash(body)!==compactHash)continue;
        await cacheOne(cache,u,body,true,originalHash,false,0,true);
      }
    }catch(e){if(plein(e,s))return;/* lot invalide ou API absente : télécharger les pages manquantes une par une */}
  }
}
async function fillGuides(core,m,s) {
  const index=await core.match(key('./search-index.json'));if(!index)return 1;
  const list=await index.json();
  const urls=[...new Set(list.map(x=>'./'+x.u).filter(u=>/\.html$/.test(u)))];
  const sante=new Set(list.filter(x=>SANTE.includes(x.s)||A_RAFRAICHIR.test(x.u)).map(x=>'./'+x.u));
  if(!urls.length)return 1;
  const cache=await caches.open(GUIDES_CACHE);
  // 1. Migrer les copies anciennes (y compris les fichiers du précache), sans réseau.
  await migrateGuides(cache,urls,s);if(s.plein)return 0;
  for(const u of urls){
    const fromCore=await core.match(key(u));if(!usable(fromCore))continue;
    const old=await cache.match(key(u)),hash=expected(m,u);
    if(!usableGuide(old)||(fingerprint(fromCore)!==fingerprint(old)&&lastChecked(fromCore)>lastChecked(old))){
      try{await cacheOne(cache,u,fromCore,true);}catch(_){}
    }
  }
  // 2. Un lot n'est téléchargé que pour une vraie série de pages manquantes.
  await fillMissingPacks(core,cache,m,s,urls);if(s.plein)return 0;
  // 3. Comparer les en-têtes seulement. Jamais de lecture du corps pour une copie identique.
  urls.sort((a,b)=>Number(sante.has(b))-Number(sante.has(a)));
  const todo=[];
  for(const u of urls){
    const old=await cache.match(key(u)),hash=expected(m,u),ok=usableGuide(old);
    if(ok&&hash&&fingerprint(old)===hash)continue;
    // Sans manifeste valable : santé et secours revus une fois par version (jusqu'à réussite), le reste après 7 jours. Jamais tout.
    if(ok&&!hash&&(sante.has(u)?lastChecked(old)>s.debut:Date.now()-lastChecked(old)<MAX_AGE))continue;
    if(mayTry(s,u,hash,!ok))todo.push({u,old:ok?old:null,hash});
  }
  await telecharger(core,s,todo,async(u,f)=>{
    // Ne jamais remplacer une copie hors ligne par une réponse vide ou qui n'est pas une page.
    if(f.network&&(!/text\/html/i.test(f.r.headers.get('Content-Type')||'')||(await f.r.clone().blob()).size<1000))return;
    await cacheOne(cache,u,f.r,true,f.hash,f.network,f.checkedAt,false,expected(m,u));
  });
  let absents=0,refuses=0;
  for(const u of urls)if(!usableGuide(await cache.match(key(u)))){if((s.attempts[rel(u)]||{}).http)refuses++;else absents++;}
  // Suppression historique seulement une fois toutes les pages prêtes au nouveau format.
  if(!absents&&!refuses&&await caches.has(LEGACY_GUIDES))await caches.delete(LEGACY_GUIDES);
  return absents;
}
// Entretien : ménage des anciennes versions, puis guides comparés au manifeste. Une fois par heure quand tout est
// enregistré ; repris dès la page suivante si un guide manque ou si le téléchargement a été interrompu.
async function maintain(){
  const core=await caches.open(CACHE_VERSION),s=await loadState(core);
  if(s.fini&&Date.now()-s.lastScan<HOUR){nextScan=s.lastScan+HOUR;return;}
  if(s.plein&&Date.now()-s.plein<6*HOUR){nextScan=s.plein+6*HOUR;return;} // mémoire du téléphone pleine : ne pas insister
  s.plein=0;
  const versions=await oldVersions();
  if(versions.length){await migrateImages(versions);await Promise.all(versions.map(name=>caches.delete(name)));}
  const m=await rereadManifest(core,s);
  await refreshCore(core,m,s);
  const absents=s.plein?0:await fillGuides(core,m,s);
  s.lastScan=Date.now();s.fini=!!m&&!absents&&!s.plein;
  nextScan=s.plein?s.plein+6*HOUR:s.lastScan+(s.fini?HOUR:absents?MINUTE:10*MINUTE);
  await saveState(core,s);
}
function maybeMaintain(event){
  if(!maintenance&&navigator.onLine!==false&&Date.now()>=nextScan)
    maintenance=maintain().catch(e=>{nextScan=Date.now()+MINUTE;console.warn('[Tous prêts] entretien interrompu :',String(e));}).finally(()=>{maintenance=null;});
  if(maintenance)event.waitUntil(maintenance);
}

// Cache images persistant, FIFO borné avant chaque insertion.
function imagePath(u){const x=new URL(abs(u));return x.origin===scope.origin&&x.pathname.startsWith(scope.pathname+'img/')&&/\.(?:png|jpe?g|webp|avif|gif|svg|ico)$/i.test(x.pathname)&&!corePaths.has(key(u));}
async function imageSize(r){const n=Number(r.headers.get('X-TP-Image-Bytes'));return n>0?n:(await r.clone().blob()).size;}
async function storeImage(u,r,checked=Date.now()){
  if(!r||!r.ok||r.status!==200)return;
  const body=await r.blob(),size=body.size;if(size>IMAGE_MAX_BYTES)return;
  const h=cleanHeaders(r.headers),etag=r.headers.get(ETAG)||r.headers.get('etag');if(etag)h.set(ETAG,etag);
  h.set('X-TP-Image-Bytes',String(size));h.set(CHECKED,String(checked));const copy=new Response(body,{status:200,headers:h});
  const task=imageQueue.catch(()=>{}).then(async()=>{
    const c=await caches.open(IMAGES_CACHE);
    if(!imageIndex){imageIndex=new Map();for(const q of await c.keys()){const x=await c.match(q);if(x)imageIndex.set(q.url,await imageSize(x));}}
    const k=key(u);if(imageIndex.has(k)){await c.delete(k);imageIndex.delete(k);}
    let total=size+[...imageIndex.values()].reduce((a,b)=>a+b,0);
    for(const [url,bytes] of imageIndex){if(total<=IMAGE_MAX_BYTES&&imageIndex.size+1<=IMAGE_MAX_ENTRIES)break;await c.delete(url);imageIndex.delete(url);total-=bytes;}
    await c.put(k,copy);imageIndex.set(k,size);
  });imageQueue=task;return task;
}
async function migrateImages(versions){
  const c=await caches.open(IMAGES_CACHE);
  for(const name of versions){const old=await caches.open(name);for(const q of await old.keys())if(imagePath(q)&&!await c.match(key(q))){try{const r=await old.match(q);if(r)await storeImage(q,r,lastChecked(r)||Date.now());}catch(_){}}}
}
const imagesRefreshing=new Set(), imageAttempts=new Map();
async function refreshImage(u,old){
  const k=key(u);if(imagesRefreshing.has(k)||Date.now()-(imageAttempts.get(k)||0)<HOUR)return;imagesRefreshing.add(k);imageAttempts.set(k,Date.now());
  try {
    const h=new Headers(),etag=old.headers.get(ETAG)||old.headers.get('etag');if(etag)h.set('If-None-Match',etag);
    const r=await fetch(new Request(k,{cache:etag?'no-store':'no-cache',headers:h}));
    if(r.status===304)await storeImage(k,old.clone());else if(r.ok&&r.status===200)await storeImage(k,r);
  }catch(_){}finally{imagesRefreshing.delete(k);}
}
// Rien d'autre ici : tant que « activate » n'est pas terminé, le navigateur met TOUTES les pages en attente.
// Avant la v432, les 443 guides se téléchargeaient à cet endroit : 30 secondes d'attente au premier lancement en 3G.
self.addEventListener('activate',event=>event.waitUntil(self.clients.claim()));
// L'accueil demande les guides une fois l'appli prête ; sinon, la prochaine requête s'en charge.
self.addEventListener('message',event=>{if(event.data==='guides')maybeMaintain(event);});

// GitHub laisse le navigateur garder une page 10 minutes : on redemande toujours si elle a changé (réponse vide si non).
function aJour(req){try{return new Request(req,{cache:'no-cache'});}catch(_){return req;}} // vieux navigateurs : requête inchangée
function pageKey(req){const u=new URL(req.url);return u.pathname===scope.pathname||u.pathname===scope.pathname+'index.html'?key('./index.html'):u.pathname.endsWith('.html')?key(req):req;}
async function currentMatch(u){
  const copies=[];
  for(const name of [CACHE_VERSION,GUIDES_CACHE,LEGACY_GUIDES,IMAGES_CACHE]){const r=await namedMatch(name,u);if(name===GUIDES_CACHE?usableGuide(r):usable(r))copies.push(r);}
  copies.sort((a,b)=>lastChecked(b)-lastChecked(a)); // la plus récente d'abord ; l'ordre des caches en cas d'égalité
  for(const r of copies){try{return await decode(r);}catch(_){/* copie suivante si la décompression échoue */}}
  return undefined;
}
function putInCache(event,u,r,demande=Date.now()){
  if(r&&r.ok&&r.status===200&&r.type==='basic'){
    const copy=r.clone(),k=key(u),html=new URL(k).pathname.endsWith('.html'),core=corePaths.has(k);
    event.waitUntil((async()=>{
      // Les réponses réseau sont gardées avec leur VRAIE empreinte, sans modifier la page servie.
      if(html&&!core){if(!/text\/html/i.test(copy.headers.get('content-type')||'')||(await copy.clone().blob()).size<1000)return;}
      const c=await caches.open(html&&!core?GUIDES_CACHE:CACHE_VERSION),hash=await rawHash(copy),old=await c.match(k);
      const attendu=expected(await currentManifest(await caches.open(CACHE_VERSION)),k),bon=html&&!core?usableGuide(old):usable(old);
      // Déjà la bonne copie, ou réponse gardée par le navigateur (jusqu'à 10 minutes) plus vieille que celle du manifeste.
      if(bon&&(fingerprint(old)===hash||(attendu&&fingerprint(old)===attendu)))return;
      await cacheOne(c,u,copy,html&&!core,hash,true,demande,false,attendu);
    })().catch(()=>{}));
  }return r;
}
const PAGE_ABSENTE = '<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page non disponible sans internet</title>' +
  '<style>body{font:1.125rem/1.5 system-ui,sans-serif;max-width:34rem;margin:0 auto;padding:1rem;color-scheme:light dark}a{display:block;padding:.7rem 0}</style>' +
  '<main><h1>Cette page n’est pas disponible sans internet</h1><p>Elle n’est pas encore enregistrée sur votre téléphone. Réessayez quand la connexion revient.</p>' +
  '<p><strong>Danger immédiat ? Appelez le <a href="tel:112" style="display:inline">112</a>.</strong></p>' +
  '<a href="urgence.html">Que faire maintenant ?</a><a href="tous-les-guides.html">Les guides enregistrés</a><a href="index.html">Accueil</a></main></html>';

function sansAttendre(event,net,u,delai){
  let t;const fallback=new Promise(res=>{t=setTimeout(()=>currentMatch(u).then(c=>c&&res(c)).catch(()=>{}),delai);});
  event.waitUntil(net.catch(()=>{}).then(()=>clearTimeout(t)));return Promise.race([net,fallback]);
}
async function offlinePage(u){return await currentMatch(u)||new Response(PAGE_ABSENTE,{status:503,headers:{'Content-Type':'text/html; charset=utf-8'}});}
self.addEventListener('fetch',event=>{
  const req=event.request,u=new URL(req.url);if(req.method!=='GET'||u.origin!==scope.origin)return;
  const isPage=req.mode==='navigate'||u.pathname.endsWith('/')||u.pathname.endsWith('/index.html');
  maybeMaintain(event);
  if(isPage){
    const k=pageKey(req),reponse=fetch(aJour(req)),fin=()=>{pagesEnCours--;};
    pagesEnCours++;reponse.then(fin,fin);
    const demande=Date.now();
    // Page supprimée (404, 410) : le dire. Serveur en panne ou qui limite (403, 429, 5xx) : la copie enregistrée.
    const net=reponse.then(async r=>{if(r.ok)return putInCache(event,k,r,demande);if(r.type==='opaqueredirect'||r.status===404||r.status===410)return r;return await currentMatch(k)||r;}).then(cleanResponse);
    event.respondWith(sansAttendre(event,net,k,4000).catch(()=>offlinePage(k)));return;
  }
  if(/\.(css|js|json)$/.test(u.pathname)){
    const net=fetch(req).then(async r=>r.ok?putInCache(event,req,r):await currentMatch(req)||r);
    event.respondWith(sansAttendre(event,net,req,1500).catch(async()=>await currentMatch(req)||Response.error()));return;
  }
  if(imagePath(req)){
    event.respondWith((async()=>{
      const old=await namedMatch(IMAGES_CACHE,req);
      if(old){if(navigator.onLine!==false&&Date.now()-lastChecked(old)>=MAX_AGE)event.waitUntil(refreshImage(req,old.clone()));return old;}
      const r=await fetch(req);if(r.ok&&r.status===200)event.waitUntil(storeImage(req,r.clone()).catch(()=>{}));return r;
    })());return;
  }
  event.respondWith(currentMatch(req).then(c=>c||fetch(req).then(r=>putInCache(event,req,r))));
});
