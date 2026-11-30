# -*- coding: utf-8 -*-
"""app_v19 : l'accueil reste une vitrine SEO, l'application se charge à la demande (même URL).

Problème : index.html contient en dur les 7 écrans de l'appli (préparation, checklist, guides, stock,
foyer, contacts, voisinage) et les fenêtres Réglages / Mode urgence : environ 2 500 mots d'interface
qui diluent le sujet « kit d'urgence 72h » de la page d'accueil.

Solution (sans changer d'URL, donc sans toucher à start_url, au service worker ni à l'appli Android) :
1. Les écrans de l'appli et les deux fenêtres sont rangés dans des <template data-v19> à leur place
   exacte : le contenu d'un <template> est inerte, ni affiché ni indexé.
2. Les scripts de l'appli passent en type="text/x-tp-app" (non exécutés).
3. Un petit chargeur en fin de page remet tout en place et lance les scripts dans l'ordre :
   - tout de suite si l'appli est installée (PWA / Android), si l'URL vise un écran (#screen-…, #app-start)
     ou si l'utilisateur a déjà des données enregistrées ;
   - sinon au premier geste de l'utilisateur (pointeur, toucher, clavier).
   Les écouteurs DOMContentLoaded / load posés après coup sont rejoués.

Usage : python3 app_v19.py /chemin/du/site          (applique)
        python3 app_v19.py /chemin/du/site --undo   (restaure la forme d'origine, lancé en début de redesign.py)"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
UNDO = '--undo' in sys.argv
F = os.path.join(ROOT, 'index.html')
SCREENS = ['screen-prep', 'screen-scenarios', 'screen-guides', 'screen-stock', 'screen-profils', 'screen-contacts', 'screen-voisinage']
MODALS = ['settingsOverlay', 'emergencyOverlay']
APP_JS_START = '/* ================= SCENARIOS'
XT = ' type="text/x-tp-app"'
LOADER_ID = 'v19-boot'

LOADER = r'''<script id="v19-boot">/* v19 : l'application se charge à la demande depuis app-v19.json (_outils/app_v19.py) */
(function(){
  var SRC='app-v19.json?v=__HASH__', data=null, loading=null, done=false, pending=null;
  function fresh(o,skipType){var n=document.createElement('script');for(var i=0;i<o.attributes.length;i++){var a=o.attributes[i];if(!(skipType&&(a.name==='type'||a.name==='data-v19s')))n.setAttribute(a.name,a.value);}n.text=o.text;return n;}
  function load(){if(data)return Promise.resolve(data);if(!loading)loading=fetch(SRC).then(function(r){if(!r.ok)throw new Error('app '+r.status);return r.json();}).then(function(j){data=j;return j;});return loading;}
  function boot(){
    if(done||!data)return done;done=true;
    var late=document.readyState!=='loading', q=[];
    var dA=document.addEventListener, wA=window.addEventListener;
    if(late){
      document.addEventListener=function(t,f,o){if(t==='DOMContentLoaded'){q.push(f);return;}return dA.call(document,t,f,o);};
      window.addEventListener=function(t,f,o){if(t==='DOMContentLoaded'||(t==='load'&&document.readyState==='complete')){q.push(f);return;}return wA.call(window,t,f,o);};
    }
    try{
      var ts=document.querySelectorAll('template[data-v19]');
      for(var i=0;i<ts.length;i++){var k=ts[i].getAttribute('data-v19'),tp=document.createElement('template');tp.innerHTML=data.slots[k]||'';var fr=tp.content,ss=fr.querySelectorAll('script');for(var j=0;j<ss.length;j++)ss[j].parentNode.replaceChild(fresh(ss[j],false),ss[j]);ts[i].parentNode.replaceChild(fr,ts[i]);}
      var xs=document.querySelectorAll('script[data-v19s]');
      for(var m=0;m<xs.length;m++){var d=data.js[+xs[m].getAttribute('data-v19s')],n=document.createElement('script');for(var at in d.a)n.setAttribute(at,d.a[at]);n.text=d.t;xs[m].parentNode.replaceChild(n,xs[m]);}
    }finally{
      if(late){document.addEventListener=dA;window.addEventListener=wA;}
    }
    for(var z=0;z<q.length;z++){try{q[z].call(window,new Event('DOMContentLoaded'));}catch(e){console.error(e);}}
    document.documentElement.classList.add('tp-app-on');
    return true;
  }
  function start(){return load().then(function(){boot();if(pending){var p=pending;pending=null;p.click();}}).catch(function(e){console.warn('[v19]',e);});}
  window.tpBoot=start;
  var go=document.documentElement.classList.contains('in-app')||/^#(screen-|app-start)/.test(location.hash);
  try{if(!go&&localStorage.length>0)go=true;}catch(e){}
  if(go){start();return;}
  /* premier geste : on injecte tout de suite si l'appli est déjà préchargée, sinon on la charge et on rejoue le clic */
  ['pointerdown','touchstart','keydown'].forEach(function(t){document.addEventListener(t,function(){if(!boot())start();},{capture:true,passive:true});});
  document.addEventListener('click',function(e){if(done)return;var el=e.target.closest&&e.target.closest('[data-v14go],[data-screen],a[href^="#screen-"],a[href="#app-start"],#openSettings,#openEmergency');if(!el)return;e.preventDefault();e.stopPropagation();pending=el;start();},true);
  window.addEventListener('hashchange',function(){if(/^#(screen-|app-start)/.test(location.hash))start();});
  function inter(){try{var f=new FontFace('Inter',"url(fonts/inter-latin-wght-normal.woff2) format('woff2')",{weight:'100 900',display:'swap'});f.load().then(function(x){document.fonts.add(x)},function(){})}catch(e){}}
  function sw(){try{if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});}catch(e){}}
  function pre(){inter();sw();setTimeout(function(){load().catch(function(){})},1200);}
  if(document.readyState==='complete')pre();else window.addEventListener('load',pre);
})();
</script>'''


def block_end(s, start, tag):
    """Fin (index après la balise fermante) de l'élément <tag> ouvert à `start`, en tenant compte de l'imbrication."""
    pat = re.compile(r'<(/?)%s\b[^>]*>' % tag)
    depth = 0
    for m in pat.finditer(s, start):
        if m.group(0).endswith('/>'):
            continue
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError('balise %s non fermée à %d' % (tag, start))


def apply(s):
    if 'data-v19' in s:
        return s
    # 1. écrans : de screen-prep à la fin de screen-voisinage (frères consécutifs)
    a = s.find('<section class="screen" id="%s"' % SCREENS[0])
    b = s.find('<section class="screen" id="%s"' % SCREENS[-1])
    if a < 0 or b < 0:
        raise SystemExit('app_v19 : écrans introuvables, rien fait')
    e = block_end(s, b, 'section')
    zone = s[a:e]
    for sid in SCREENS:
        if 'id="%s"' % sid not in zone:
            raise SystemExit('app_v19 : %s hors zone, rien fait' % sid)
    s = s[:a] + '<template data-v19="ecrans">' + zone + '</template>' + s[e:]
    # 2. fenêtres modales
    for mid in MODALS:
        m = re.search(r'<(div|section|dialog)\b[^>]*\bid="%s"' % mid, s)
        if not m:
            continue
        e = block_end(s, m.start(), m.group(1))
        s = s[:m.start()] + '<template data-v19="%s">' % mid + s[m.start():e] + '</template>' + s[e:]
    # 3. scripts de l'appli (à partir du script principal SCENARIOS)
    p = s.find(APP_JS_START)
    if p < 0:
        raise SystemExit('app_v19 : script principal introuvable, rien fait')
    p = s.rfind('<script', 0, p)
    head, tail = s[:p], s[p:]
    tail = re.sub(r'<script(?![^>]*\bsrc=)(?![^>]*ld\+json)(?![^>]*\btype=)([^>]*)>', lambda m: '<script' + XT + m.group(1) + '>', tail)
    s = head + tail
    # 4. chargeur juste avant </body>
    i = s.rfind('</body>')
    s = s[:i] + LOADER + '\n' + s[i:]
    return externalize(s)


JSON_F = os.path.join(ROOT, 'app-v19.json')
SW_F = os.path.join(ROOT, 'sw.js')


def externalize(s):
    """Sort le contenu des <template data-v19> et des scripts de l'appli vers app-v19.json ; il ne reste que des emplacements vides."""
    import json, hashlib
    slots, js = {}, []
    def tpl(m):
        slots[m.group(1)] = m.group(2)
        return '<template data-v19="%s"></template>' % m.group(1)
    s = re.sub(r'<template data-v19="([^"]+)">(.*?)</template>', tpl, s, flags=re.S)
    def scr(m):
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        attrs.pop('type', None)
        js.append({'a': attrs, 't': m.group(2), 'r': m.group(1)})
        return '<script type="text/x-tp-app" data-v19s="%d"></script>' % (len(js) - 1)
    s = re.sub(r'<script type="text/x-tp-app"([^>]*)>(.*?)</script>', scr, s, flags=re.S)
    payload = json.dumps({'slots': slots, 'js': js}, ensure_ascii=False, separators=(',', ':'))
    h = hashlib.md5(payload.encode('utf-8')).hexdigest()[:10]
    open(JSON_F, 'w', encoding='utf-8').write(payload)
    s = s.replace('__HASH__', h)
    # hors ligne : app-v19.json parmi les fichiers indispensables du service worker
    if os.path.exists(SW_F):
        w = open(SW_F, encoding='utf-8').read()
        if "'./app-v19.json'" not in w:
            w = w.replace("  './index.html',\n", "  './index.html',\n  './app-v19.json',\n", 1)
            open(SW_F, 'w', encoding='utf-8').write(w)
    return s


def internalize(s):
    """Inverse d'externalize : remet le contenu de app-v19.json dans index.html."""
    import json
    if 'data-v19s=' not in s and not re.search(r'<template data-v19="[^"]+"></template>', s):
        return s
    d = json.load(open(JSON_F, encoding='utf-8'))
    s = re.sub(r'<template data-v19="([^"]+)"></template>', lambda m: '<template data-v19="%s">%s</template>' % (m.group(1), d['slots'].get(m.group(1), '')), s)
    s = re.sub(r'<script type="text/x-tp-app" data-v19s="(\d+)"></script>', lambda m: (lambda j: j['raw'] if 'raw' in j else '<script type="text/x-tp-app"%s>%s</script>' % (j['r'], j['t']))(d['js'][int(m.group(1))]), s)
    return s


def undo(s):
    s = internalize(s)
    if 'data-v19' not in s and XT not in s and LOADER_ID not in s:
        return s
    s = re.sub(r'<template data-v19="[^"]*">', '', s)
    # les </template> ajoutés : ceux qui suivent la fin d'un bloc déplacé ; aucun autre <template> sur la page
    if '<template' not in s:
        s = s.replace('</template>', '')
    s = s.replace('<script' + XT, '<script')
    s = re.sub(r'<script id="%s">.*?</script>\n?' % LOADER_ID, '', s, flags=re.S)
    return s


if __name__ == '__main__':
    s = open(F, encoding='utf-8').read()
    t = undo(s) if UNDO else apply(s)
    if t != s:
        open(F, 'w', encoding='utf-8').write(t)
    print('app_v19 :', 'forme d\'origine restaurée' if UNDO else 'appli chargée à la demande', '(%d → %d octets)' % (len(s), len(t)))
