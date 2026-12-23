"""Inspecte la page affichée dans l'appli (téléphone en mode avion) et échoue si quelque chose manque."""
import json, sys, time, urllib.request, websocket
pages = json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
w = websocket.create_connection([p for p in pages if p['type'] == 'page'][0]['webSocketDebuggerUrl'], suppress_origin=True, timeout=30)
n = 0
def js(e):
    global n; n += 1
    w.send(json.dumps({'id': n, 'method': 'Runtime.evaluate', 'params': {'expression': e, 'returnByValue': True, 'awaitPromise': True}}))
    while True:
        r = json.loads(w.recv())
        if r.get('id') == n: return r['result']['result'].get('value')
def va(p):
    js("location.href='https://appassets.androidplatform.net/assets/site/%s'" % p); time.sleep(5)
IMG = "[...document.images].filter(i=>i.getBoundingClientRect().top<innerHeight&&i.offsetWidth&&!(i.complete&&i.naturalWidth)).map(i=>i.src).join()"
ko = []
def verifie(nom, val, ok):
    print('::notice title=%s::%s' % (nom, str(val).replace('\n', ' ')[:300]))
    if not ok: ko.append(nom)
v = js("document.title+' | '+document.body.innerText.slice(0,160)"); verifie('Accueil', v, v and 'Tous prêts' in v)
verifie('Réseau coupé', js("fetch('https://tousprets.fr/robots.txt',{mode:'no-cors'}).then(()=>'réseau présent',()=>'hors ligne')"), True)
v = js(IMG); verifie('Images manquantes, accueil', v or 'aucune', not v)
v = js("showScreen('stock');document.querySelector('#screen-stock').innerText.slice(0,80)"); verifie('Stock', v, v and 'Stock' in v)
v = js("document.getElementById('openEmergency').click();document.body.innerText.includes('Mode urgence')"); verifie('Mode urgence', v, v)
js("localStorage.setItem('essai','1')")
for p in ('coupure-electricite-que-faire.html', 'tous-les-guides.html', 'inondation-que-faire.html'):
    va(p); v = js("document.querySelector('h1')?.innerText"); verifie(p, v, bool(v)); v = js(IMG); verifie('Images manquantes, ' + p, v or 'aucune', not v)
verifie('Données conservées', js("localStorage.getItem('essai')"), js("localStorage.getItem('essai')") == '1')
v = js("typeof window.goatcounter?.count"); verifie('Statistiques', v, v == 'undefined')
if ko: print('::error::Échecs : ' + ', '.join(ko)); sys.exit(1)
