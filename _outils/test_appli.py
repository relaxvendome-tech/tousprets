#!/usr/bin/env python3
"""Parcours au téléphone que les contrôles statiques ne voient pas (Playwright).
Lancer un serveur à la racine (python3 -m http.server 8754), puis : python3 _outils/test_appli.py [url]"""
import sys
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8754/'
KO = []
def ok(nom, cond, vu=''):
    print('OK ' if cond else 'ÉCHEC', nom, '' if cond else vu)
    if not cond: KO.append(nom)

def recherche(nav):
    c = nav.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); g = c.new_page()
    g.goto(B + 'urgence.html'); g.wait_for_function('window.TPSearch')
    for q, attendu in [('innondation', 'inondation-que-faire'), ('malaize', 'malaise'), ('carte bleu volé', 'fraude-carte-bancaire'),
                       ('CB volée', 'fraude-carte-bancaire'), ('incendi', 'incendie-habitation')]:
        g.fill('#q', ''); g.fill('#q', q); g.wait_for_timeout(250)
        u = g.evaluate("(document.querySelector('.search-res a')||{}).getAttribute?.('href')") or ''
        ok('recherche « %s » : bon guide en tête' % q, attendu in u, u)
    ok('nombre de résultats annoncé', 'résultat' in (g.evaluate("(document.querySelector('form.search [role=status]')||{}).textContent") or ''))
    g.focus('#q'); g.keyboard.press('Tab'); g.keyboard.press('Tab'); g.keyboard.press('Escape')
    ok('Échap depuis un résultat : liste fermée, focus dans le champ',
       g.evaluate("document.querySelector('.search-res').hidden && document.activeElement.id==='q'"))
    c.close()

def lien_preparation(nav):
    c = nav.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); g = c.new_page()
    g.goto(B + '#ma-preparation'); g.wait_for_timeout(2500)
    ok('lien #ma-preparation en première visite : écran Ma préparation',
       g.evaluate("!!document.querySelector('#screen-prep.active')"))
    c.close()

def ecouter_tableau(nav):
    c = nav.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); g = c.new_page()
    g.add_init_script("window.lu=[];window.SpeechSynthesisUtterance=function(t){this.text=t};Object.defineProperty(window,'speechSynthesis',{value:{speak:u=>lu.push(u.text),cancel(){},getVoices:()=>[]}})")
    g.goto(B + 'black-out-que-faire.html'); g.click('.tp-listen')
    ok('Écouter ce guide : les lignes des tableaux sont lues', g.evaluate(
        "[...document.querySelectorAll('main section[id]:not(#sources):not(#faq):not(#voir-aussi) tbody tr')].every(r=>lu.some(t=>t.startsWith(r.cells[0].textContent.trim()+' : ')))"))
    c.close()

def recherche_reseau(nav):
    c = nav.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); g = c.new_page()
    n = []
    g.route('**/search-index.json', lambda r: (n.append(1), r.abort() if len(n) == 1 else r.continue_()))
    g.goto(B + 'urgence.html'); g.wait_for_function('window.TPSearch')
    g.fill('#q', 'malaise'); g.wait_for_timeout(500)
    t = g.inner_text('.search-res')
    ok('réseau coupé : la recherche dit qu’elle n’a pas chargé', 'pas pu charger' in t, t[:80])
    g.fill('#q', ''); g.fill('#q', 'malaise'); g.wait_for_timeout(800)
    ok('réseau revenu : la recherche réessaie et trouve', g.locator('.search-res a').count() > 0)
    g.goto(B + 'urgence.html'); g.wait_for_function('window.TPSearch'); n.clear(); n.append(1)
    g.locator('#q').press_sequentially('malaise', delay=5); g.wait_for_timeout(800)
    ok('une seule demande de la liste pendant la frappe', len(n) == 2, len(n) - 1)
    c.close()

def hors_ligne(nav):
    c = nav.new_context(viewport={'width': 360, 'height': 740}); g = c.new_page()
    g.goto(B); g.evaluate('navigator.serviceWorker.ready'); g.wait_for_timeout(1000)
    g.goto(B + 'tempete-que-faire.html'); g.wait_for_timeout(500)
    c.set_offline(True)
    g.goto(B + 'tempete-que-faire.html'); ok('hors ligne : un guide enregistré s’ouvre', 'Tempête' in g.inner_text('h1'))
    g.goto(B + 'page-jamais-vue.html'); ok('hors ligne : page absente annoncée clairement', 'pas disponible sans internet' in g.inner_text('h1'), g.inner_text('h1'))
    c.close()

def texte_200(nav):
    for u in ['', 'urgence.html', 'tous-les-guides.html', 'kit-de-survie-72h.html', 'checklist-kit-urgence-72h.html', 'coupure-electricite-que-faire.html']:
        c = nav.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); g = c.new_page()
        s = c.new_cdp_session(g); s.send('Page.enable'); s.send('Page.setFontSizes', {'fontSizes': {'standard': 32, 'fixed': 26}})
        g.goto(B + u); g.wait_for_timeout(1500 if not u else 300)
        w = g.evaluate('document.documentElement.scrollWidth')
        ok('texte à 200 %% sans défilement horizontal : /%s' % u, w <= 362, w)
        croise = g.evaluate("""(()=>{const a=document.querySelector('header .site-head .brand, .topbar .brand');
          const t=a&&(a.querySelector('.brand-n,.brand-name')||a).getBoundingClientRect();
          return !!t&&[...document.querySelectorAll('.nav-toggle,#openSettings,#openEmergency')].some(b=>{const r=b.getBoundingClientRect();return r.width&&r.left<t.right-2&&r.right>t.left+2&&r.top<t.bottom-2&&r.bottom>t.top+2})})()""")
        ok('texte à 200 %% : nom du site non recouvert : /%s' % u, not croise)
        c.close()

def bouton_urgence(nav):
    c = nav.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); g = c.new_page()
    g.route('**/app-v19.json*', lambda r: r.abort())
    g.goto(B); g.click('#openEmergency'); g.wait_for_timeout(1500)
    ok('bouton Urgence sans réseau : ouvre « Que faire ? »', g.url.endswith('urgence.html'), g.url)
    c.close()

def avis_dans_l_appli(nav):
    A = 'https://appassets.androidplatform.net/assets/site/'
    c = nav.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); g = c.new_page()
    g.route(A + '**', lambda r: r.fulfill(response=r.fetch(url=r.request.url.replace(A, B))))
    g.add_init_script("localStorage.setItem('tp_days','2026-01-01,2026-01-02,2026-01-03')")
    g.clock.install(); g.goto(A + 'urgence.html'); g.wait_for_load_state(); g.clock.run_for(25000)
    h = g.get_attribute('.tp-play .tp-go', 'href') or ''
    ok('dans l’appli, « Donner mon avis » utilise un lien market://', h.startswith('market://'), h[:40])
    c.close()

def bouton_retour(nav):
    c = nav.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); g = c.new_page()
    g.goto(B + '#ma-preparation'); g.wait_for_timeout(2500); g.click('#openEmergency'); g.wait_for_timeout(600)
    ouvert = g.evaluate("!!document.querySelector('#emergencyOverlay.active')"); g.go_back(); g.wait_for_timeout(500)
    ok('retour : la fenêtre Urgence se ferme, l’écran derrière ne change pas',
       ouvert and g.evaluate("!document.querySelector('#emergencyOverlay.active') && !!document.querySelector('#screen-prep.active')"))
    c.close()

TESTS = [recherche, bouton_retour, lien_preparation, ecouter_tableau, recherche_reseau, hors_ligne, texte_200, bouton_urgence, avis_dans_l_appli]
if __name__ == '__main__':
    with sync_playwright() as p:
        nav = p.chromium.launch()
        for t in TESTS: t(nav)
        nav.close()
    print('ÉCHECS', len(KO)); sys.exit(1 if KO else 0)
