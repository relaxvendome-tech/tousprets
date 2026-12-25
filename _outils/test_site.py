"""Tests du site (navigateur réel, serveur local lancé par le script). Complète test_appli_v367.py.
Usage : python3 _outils/test_site.py [dossier_de_l_ancienne_version]   (l'ancienne version sert à tester la mise à jour du service worker)"""
import functools, glob, http.server, json, os, sys, threading, warnings
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); ANC = next((a for a in sys.argv[1:] if a[0] != '-'), None)
racine = [ROOT]; bad = 0
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p): self.directory = racine[0]; return super().translate_path(p)
    def log_message(self, *a): pass
    def send_head(self): del self.headers['If-Modified-Since']; return super().send_head()  # deux versions servies à la même adresse
    def end_headers(self): self.send_header('Cache-Control', 'no-cache'); super().end_headers()
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=s.serve_forever, daemon=True).start()
U = 'http://localhost:%d/' % s.server_port
def ok(n, c, x=''):
    global bad; bad += not c; print('OK ' if c else 'KO ', n, '' if c else x)
LARGEURS = () if '--rapide' in sys.argv else (360, 390, 768, 1440)
G = json.load(open(os.path.join(ROOT, '_outils/catalogue.json'), encoding='utf-8')); N = G['compteurs']['guides']
TOUTES = sorted(os.path.basename(x) for x in glob.glob(ROOT + '/*.html'))
with sync_playwright() as p:
    b = p.chromium.launch()
    # 1. toutes les pages : erreurs JavaScript et débordement, à 360 px ; échantillon aux autres largeurs
    ech = ['index', 'tous-les-guides', 'urgence', 'kit-de-survie-72h', 'dangers-cyberattaques-consequences', 'cyberattaque-massive-scenario-heure-par-heure', 'arret-cardiaque-massage-defibrillateur',
           'charte-editoriale', 'frigo-congelateur-coupure-electricite', 'kit-urgence-par-departement', 'combien-eau-stocker-par-personne', 'diagnostic-suis-je-pret']
    for w in LARGEURS:
        c = b.new_context(viewport={'width': w, 'height': 850}, service_workers='block'); g = c.new_page(); err = []; deb = []
        g.on('pageerror', lambda e: err.append(g.url.split('/')[-1] + ' ' + str(e)[:90]))
        for f in (TOUTES if w == 360 else [e + '.html' for e in ech]):
            g.goto(U + f, wait_until='load')
            if g.evaluate('document.documentElement.scrollWidth') > w: deb.append(f)
        n = len(TOUTES) if w == 360 else len(ech)
        ok('%d px, %d pages : aucune erreur JavaScript' % (w, n), not err, err[:5]); ok('%d px, %d pages : aucun débordement' % (w, n), not deb, deb[:8]); c.close()
    # 2. catalogue : compteur sans JavaScript, recherche, filtre
    c = b.new_context(java_script_enabled=False); g = c.new_page(); g.goto(U + 'tous-les-guides.html')
    ok('compteur exact sans JavaScript', g.locator('#gf-n').text_content() == '%d guides' % N, g.locator('#gf-n').text_content()); ok('cartes = compteur', g.locator('a.gcard[data-u]').count() == N); c.close()
    c = b.new_context(service_workers='block'); g = c.new_page(); g.goto(U + 'tous-les-guides.html'); g.wait_for_timeout(500)
    g.fill('#gq', 'cyberattaque'); g.wait_for_timeout(300); v = g.locator('a.gcard[data-u]:visible').count()
    ok('recherche « cyberattaque »', 0 < v < N and g.locator('a.gcard[href="dangers-cyberattaques-consequences.html"]').is_visible(), v)
    g.fill('#gq', ''); g.locator('.chip[data-v="eau"]').click(); ok('filtre rubrique Eau', g.locator('a.gcard[data-u]:visible').count() == sum(e.get('rubrique') == 'eau' for e in G['pages'].values()))
    # 3. clavier
    g.goto(U + 'kit-de-survie-72h.html'); g.keyboard.press('Tab'); ok('clavier : premier Tab = lien d’évitement', g.evaluate("document.activeElement.classList.contains('skip')"))
    g.keyboard.press('Enter'); ok('clavier : évitement vers le contenu', g.url.endswith('#contenu'))
    vus = 0
    for _ in range(12):
        g.keyboard.press('Tab'); vus += g.evaluate("(()=>{const e=document.activeElement,s=getComputedStyle(e);return e!==document.body&&(s.outlineStyle!=='none'||s.boxShadow!=='none')?1:0})()")
    ok('clavier : focus visible', vus >= 11, vus); c.close()
    # 4. ancres historiques du guide cyberattaque
    c = b.new_context(service_workers='block'); g = c.new_page()
    for a in ('projection', 'ruptures', 'dab', 'quitter', 'dangers-reels'):
        g.goto(U + 'dangers-cyberattaques-consequences.html#' + a); ok('ancre #' + a, g.locator('[id="%s"]' % a).count() == 1)
    c.close()
    # 5. hors ligne, puis mise à jour du service worker depuis l'ancienne version
    def attendre(g, n, sec=150):
        for _ in range(sec):
            k = g.evaluate("caches.keys().then(async n=>Math.max(0,...await Promise.all(n.filter(x=>x.startsWith('tous-prets-guides')).map(async x=>(await (await caches.open(x)).keys()).length))))")
            if k >= n: return k
            g.wait_for_timeout(1000)
        return k
    c = b.new_context(); g = c.new_page(); don = {'water_stock_v1': '{"val":15}', 'food_stock_v1': '{"a::b":3}', 'profiles_v1': '[{},{}]'}
    if ANC: racine[0] = ANC
    g.goto(U + 'index.html'); g.evaluate("d=>Object.entries(d).forEach(([k,v])=>localStorage.setItem(k,v))", don); g.evaluate("navigator.serviceWorker.ready.then(()=>1)")
    if ANC:
        attendre(g, 380); v0 = g.evaluate("caches.keys()"); racine[0] = ROOT; g.goto(U + 'index.html'); g.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update())"); g.wait_for_timeout(25000)
        v1 = g.evaluate("caches.keys()"); vers = lambda l: [x for x in l if x[12:].isdigit()]; nv = vers(v1); ok('mise à jour : %s remplace %s' % (nv, vers(v0)), len(nv) == 1 and nv[0] not in v0, v1)
        ok('mise à jour : données conservées', all(g.evaluate("k=>localStorage.getItem(k)", k) for k in don) and g.evaluate("localStorage.getItem('water_stock_v1')") == don['water_stock_v1'])
    n = attendre(g, G['compteurs']['hors_ligne'] - 2); ok('hors ligne : %d guides et pages enregistrés' % n, n >= G['compteurs']['hors_ligne'] - 2, n)
    f = g.evaluate("""async()=>{const m=(await (await fetch('cache-manifest.json')).json()).sha256,n=(await caches.keys()).find(x=>x.startsWith('tous-prets-guides-gzip'));let k=0;if(n){const c=await caches.open(n);for(const r of await c.keys()){const u=new URL(r.url).pathname.slice(1);if(m[u]&&m[u]===(await c.match(r)).headers.get('X-TP-Origin-SHA256'))k++}}return k}"""); ok('hors ligne : %d guides à jour d’après le manifeste' % f, f >= G['compteurs']['hors_ligne'] - 2, f)
    c.set_offline(True)
    for f, mot in (('arret-cardiaque-massage-defibrillateur.html', 'basculez doucement la tête'), ('dangers-cyberattaques-consequences.html', 'dangers'), ('mega-incendie-evacuation-massive.html', 'incendie'), ('urgence.html', '112'), ('index.html', 'kit')):
        g.goto(U + f); ok('hors ligne : ' + f, mot in g.content()); 
    c.close()
print('ÉCHECS', bad); sys.exit(bad > 0)
