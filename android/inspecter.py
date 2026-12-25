"""Inspecte l'appli ouverte sur le téléphone virtuel, en mode avion, et échoue si quelque chose manque.
--ancienne : simple état des lieux de la version déjà publiée, sans faire échouer l'essai."""
import json, subprocess, sys, time, urllib.request, websocket
ANCIENNE = '--ancienne' in sys.argv
P = 'app.thesurvivaliste.prep'; A = 'https://appassets.androidplatform.net/assets/site/'
def adb(c): return subprocess.run(['adb', 'shell', c], capture_output=True, text=True, timeout=90).stdout.strip()
def brancher():
    pages = json.load(urllib.request.urlopen('http://127.0.0.1:9222/json', timeout=15))
    return websocket.create_connection([p for p in pages if p['type'] == 'page'][0]['webSocketDebuggerUrl'], suppress_origin=True, timeout=25)
w = brancher()
n = 0
def js(e, geste=False):
    """Évalue dans la page ; si le téléphone virtuel se fige, remet l'appli devant et réessaie deux fois."""
    global w
    for k in range(3):
        try: return evalue(e, geste)
        except (TimeoutError, OSError, websocket.WebSocketException):
            if k == 2: raise
            adb('am start -n %s/fr.tousprets.app.MainActivity' % P); time.sleep(5); w = brancher()
def evalue(e, geste):
    global n; n += 1
    w.send(json.dumps({'id': n, 'method': 'Runtime.evaluate', 'params': {'expression': e, 'returnByValue': True, 'awaitPromise': True, 'userGesture': geste}}))
    while True:
        r = json.loads(w.recv())
        if r.get('id') == n:
            r = r.get('result', {})
            return 'ERREUR ' + r['exceptionDetails'].get('exception', {}).get('description', '')[:150] if 'exceptionDetails' in r else r.get('result', {}).get('value')
def va(p):
    js("location.href=%s" % json.dumps(A + p)); time.sleep(1.5)
    for _ in range(20):
        if js("document.readyState==='complete'&&location.href.includes(%s)" % json.dumps(p)) is True: break
        time.sleep(.5)
    time.sleep(1)
def photo(nom): open('essai/%s.png' % nom, 'wb').write(subprocess.run(['adb', 'exec-out', 'screencap', '-p'], capture_output=True, timeout=60).stdout)
def devant(): return adb("dumpsys activity activities | grep -m1 -E 'topResumedActivity|mResumedActivity'")
def revenir():
    if P not in devant(): adb('input keyevent 4'); time.sleep(2)
    if P not in devant(): adb('am start -n %s/fr.tousprets.app.MainActivity' % P); time.sleep(3)
def clic(page, sel):
    """Touche un lien depuis un guide et dit où l'on arrive."""
    va(page); r = js("(()=>{const a=document.querySelector(%s);if(!a)return 'lien absent';a.click();return ''})()" % json.dumps(sel), True)
    time.sleep(4)
    return r or js("(document.querySelector('#screen-home')?'accueil ouvert':'PAGE D’ERREUR')+(document.querySelector('#screen-prep')?.offsetParent?', Ma préparation visible':'')+' ('+location.pathname.split('/').pop()+location.hash+')'")
IMG = "[...document.images].filter(i=>i.getBoundingClientRect().top<innerHeight&&i.offsetWidth&&!(i.complete&&i.naturalWidth)).map(i=>i.src).join()"
BANDEAU = "['home','prep','scenarios','guides','stock','profils','contacts','voisinage'].filter(s=>{try{showScreen(s)}catch(e){return false};const b=document.getElementById('installBanner');return b&&b.offsetParent}).join()"
lignes, ko = [], []
def verifie(nom, val, ok=True):
    lignes.append('%s %s : %s' % ('OK' if ok else 'KO', nom, str(val).replace('\n', ' ')[:160]))
    if not ok: ko.append(nom)
def fin(titre):
    print('::notice title=%s::%s' % (titre, '%0A'.join(lignes)))
    if ko and not ANCIENNE: print('::error::Échecs : ' + ', '.join(ko)); sys.exit(1)
G = 'coupure-electricite-que-faire.html'
if ANCIENNE:
    verifie("Bandeau « Installez l'app » sur les écrans", js(BANDEAU) or 'absent')
    verifie("Logo depuis un guide", clic(G, 'a[href="./"]')); photo('0_ancienne_logo')
    verifie("Lien vers l'appli depuis un guide", clic(G, 'a[href^="./#"]'))
    fin('Version publiée 2.0.2'); sys.exit(0)

v = js("document.title+' | '+document.body.innerText.slice(0,120)"); verifie('Accueil', v, v and 'Tous prêts' in v); photo('1_accueil')
v = adb('settings get global airplane_mode_on'); verifie('Mode avion', 'actif' if v == '1' else v, v == '1')
verifie('Réseau', js("fetch('https://tousprets.fr/robots.txt',{mode:'no-cors'}).then(()=>'présent',()=>'coupé')"))
v = js(IMG); verifie('Images de l’accueil manquantes', v or 'aucune', not v)
v = js(BANDEAU); verifie("Bandeau « Installez l'app »", v or 'absent', not v)
js("showScreen('prep')"); time.sleep(1); photo('2_preparation')
for s in ('scenarios', 'guides', 'stock', 'profils', 'contacts', 'voisinage'): js("showScreen('%s');scrollTo(0,0)" % s); time.sleep(1); photo('7_' + s)
v = js("showScreen('stock');document.querySelector('#screen-stock').innerText.slice(0,60)"); verifie('Stock', v, v and 'Stock' in v)
v = js("document.getElementById('openEmergency').click();document.body.innerText.includes('Mode urgence')"); verifie('Mode urgence', v, v is True); time.sleep(1); photo('3_urgence')
js("localStorage.setItem('essai','1')")
for p in (G, 'tous-les-guides.html', 'inondation-que-faire.html', 'faux-conseiller-bancaire-que-faire.html'):
    va(p); v = js("document.querySelector('h1')?.innerText"); i = js(IMG); verifie(p, '%s ; images manquantes : %s' % (v, i or 'aucune'), bool(v) and not i)
# Toutes les pages et toutes les images, dans le vrai moteur du téléphone (photos AVIF comprises), une par une pour ménager la mémoire
va('index.html'); js("""(async()=>{const ko=[],I=new Set();let n=0,k=0;window.__ou='pages';
for(const p of new Set((await(await fetch('search-index.json')).json()).map(x=>x.u.split('#')[0]))){const r=await fetch(p);if(!r.ok){ko.push(p);continue}n++;
for(const m of (await r.text()).matchAll(/<img[^>]+src="([^"]+)"/g))I.add(m[1])}
for(const s of I){window.__ou=(++k)+' '+s;try{const b=await(await fetch(s)).blob();if(/svg/.test(b.type))continue;const i=await createImageBitmap(b);if(!i.width)ko.push(s);i.close()}catch(e){ko.push(s)}}
window.__tout={n:n,images:I.size,avif:[...I].filter(s=>s.endsWith('.avif')).length,ko:ko}})().catch(e=>{window.__tout={ko:[String(e)]}});1""")
for _ in range(90):
    time.sleep(2); v = js("window.__tout?JSON.stringify(window.__tout):''")
    if v: break
    ou = js("window.__ou") or 'page rechargée'
v = json.loads(v or json.dumps({'ko': ['arrêt à : ' + ou]})); verifie('Toutes les pages et images', '%s pages, %s images dont %s AVIF, %d en échec %s' % (v.get('n'), v.get('images'), v.get('avif'), len(v['ko']), v['ko'][:4]), not v['ko'] and v.get('n', 0) > 400)
v = js("['share','print','saveFile','saveImage','openFile','keepAwake','speak','stopSpeaking'].filter(k=>typeof TPAndroid[k]!=='function').join()"); verifie('Pont Android complet après réduction du code', v or '8 fonctions', not v)
va(G); photo('4_guide')
v = js("(()=>{const b=document.querySelector('.tp-listen'),r=document.createRange();if(!b)return 'bouton absent';r.selectNodeContents(b.previousElementSibling);const e=Math.round(b.getBoundingClientRect().top-Math.max(...[...r.getClientRects()].map(x=>x.bottom)));return e})()"); verifie('Bouton Écouter sous le texte (écart en px)', v, isinstance(v, (int, float)) and v >= 0)
va('tous-les-guides.html'); photo('8_tous_les_guides'); lignes.append('.. moteur ' + str(js("navigator.userAgent.match(/Chrome\\/\\d+/)[0]")))
v = js("[!!window.__tpBridge,!!document.querySelector('.tp-listen'),typeof navigator.share].join()"); verifie('Pont, bouton Écouter, partage', v, v == 'true,true,function')
v = clic(G, 'a.brand[href="./"]'); verifie('Logo depuis un guide', v, 'accueil ouvert' in str(v)); photo('5_retour_logo')
v = clic(G, 'a[href="./#screen-prep"]'); verifie('Bouton Ma préparation', v, 'Ma préparation visible' in str(v)); photo('6_retour_preparation')
def eveil():
    """L'outil d'inspection garde lui-même l'écran allumé : on le débranche le temps de la mesure."""
    global w
    w.close(); time.sleep(3)
    r = 'allumé par l’appli' if P in adb("dumpsys window | grep -i mHoldScreenWindow") else 'libre'
    w = brancher(); return r
a = eveil(); js("navigator.wakeLock.request('screen').then(l=>{window.__l=l;return 1})"); time.sleep(2); b = eveil()
js("window.__l&&__l.release()"); time.sleep(2); c = eveil()
if b == 'libre': lignes.append('.. ' + adb("dumpsys window | grep -iE 'holdscreen|keep_screen_on' | cut -c1-260 | head -4").replace('\n', ' / '))
verifie('Écran (avant, pendant, après le métronome)', '%s, %s, %s' % (a, b, c), (a, b, c) == ('libre', 'allumé par l’appli', 'libre'))
va('tous-les-guides.html'); js("document.querySelector('a[download][href$=\".pdf\"]').click()", True); time.sleep(4)
v = adb("run-as %s ls -l cache/pdf" % P); verifie('PDF copié et envoyé au lecteur', v.split()[-4:] and ' '.join(v.split()[-5:]), '.pdf' in v); revenir()
verifie('Page conservée après le PDF', js("location.pathname.split('/').pop()"), js("location.pathname.split('/').pop()") == 'tous-les-guides.html')
js("location.href='flux.xml'"); time.sleep(4); verifie('Fichier absent de l’appli', 'ouvert ailleurs' if P not in devant() else 'page conservée'); revenir()
verifie('Page conservée après flux.xml', js("location.pathname.split('/').pop()"), js("location.pathname.split('/').pop()") == 'tous-les-guides.html')
js("(()=>{const a=document.createElement('a');a.download='essai.png';a.href='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';document.body.appendChild(a);a.click();a.remove()})()", True); time.sleep(4)
v = devant(); verifie('Image de la fiche santé : choix du dossier', v[-90:], 'documentsui' in v.lower()); revenir()
def systeme(nom, code, attendu, attente=4):
    """Lance une fonction confiée au téléphone et vérifie que le bon écran Android s'ouvre."""
    js(code, True); time.sleep(attente); v = devant(); verifie(nom, v.split(' u0 ')[-1][:80], any(x in v.lower() for x in attendu))
    for _ in range(3):
        if P in devant(): break
        adb('input keyevent 4'); time.sleep(2)
    revenir()
systeme('Sauvegarde : choix du dossier', "(()=>{const a=document.createElement('a');a.download='essai.json';a.href=URL.createObjectURL(new Blob(['{}'],{type:'application/json'}));document.body.appendChild(a);a.click();a.remove()})()", ['documentsui'])
systeme('Appel du 112 (composé, pas lancé)', "location.href='tel:112'", ['dialer', 'phone', 'contacts'])
systeme('SMS au 114', "location.href='sms:114?body=Essai'", ['messaging', 'mms', 'sms'])
systeme('Partage', "navigator.share({title:'Essai',text:'Essai',url:'https://tousprets.fr/'})", ['chooser', 'resolver'])
systeme('Impression', "window.print()", ['print'], 8)
systeme('Ma position : demande d’autorisation', "navigator.geolocation.getCurrentPosition(()=>{},()=>{})", ['permission'])
# Avec un vrai appui : Chrome saute, au retour, les écrans ouverts sans geste de l'utilisateur
va('index.html'); js("[...document.querySelectorAll('nav.bottom button,nav.bottom a')].find(b=>/Ma préparation/.test(b.innerText)).click()", True); time.sleep(2)
v0 = js("!!document.querySelector('#screen-prep')?.offsetParent"); adb('input keyevent 4'); time.sleep(2)
v = js("document.querySelector('#screen-home')?.offsetParent?'accueil':'autre écran ('+location.pathname.split('/').pop()+location.hash+')'"); v = v if v0 is True else 'Ma préparation non ouverte'; verifie('Bouton retour depuis Ma préparation', '%s, appli %s' % (v, 'ouverte' if P in devant() else 'fermée'), v == 'accueil' and P in devant())
js("(()=>{const m=__tpMuet,l=__tpLu;window.__tpMuet=()=>{window.__voie='voix française absente du téléphone virtuel, bouton réinitialisé';m()};window.__tpLu=i=>{window.__voie='phrase lue par la voix d’Android';l(i)};speechSynthesis.speak(new SpeechSynthesisUtterance('Appelez le 15 ou le 112.'))})()", True); time.sleep(12)
v = js("window.__voie||'aucune réponse'"); verifie('Lecture vocale', v, v != 'aucune réponse')
verifie('Données conservées', js("localStorage.getItem('essai')"), js("localStorage.getItem('essai')") == '1')
v = js("typeof window.goatcounter?.count"); verifie('Statistiques', 'aucune' if v == 'undefined' else v, v == 'undefined')
verifie('Appli toujours ouverte', bool(adb('pidof ' + P)), bool(adb('pidof ' + P)))
fin('Version 2.1.0')
