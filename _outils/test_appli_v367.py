"""Tests de l'appli (v367). Serveur local requis : python3 -m http.server 8123"""
import json,sys
from playwright.sync_api import sync_playwright as S
U='http://localhost:8123/index.html'; bad=0
INIT="(()=>{const m=window.matchMedia.bind(window);window.matchMedia=q=>/standalone/.test(q)?{matches:true,media:q,addListener(){},addEventListener(){}}:m(q)})();"
def ok(n,c,x=''):
    global bad; bad+=not c; print('OK ' if c else 'KO ',n,x)
with S() as p:
    b=p.chromium.launch()
    def ouvre(data={},app=True,sw='block',w=390,scheme='light'):
        c=b.new_context(viewport={'width':w,'height':844},service_workers=sw,color_scheme=scheme,accept_downloads=True)
        c.add_init_script((INIT if app else '')+"if(!sessionStorage.t){sessionStorage.t=1;"+''.join(f"localStorage.setItem({json.dumps(k)},{json.dumps(v)});" for k,v in data.items())+"}")
        g=c.new_page(); g.E=[]; g.on('pageerror',lambda e:g.E.append(str(e))); g.goto(U); g.wait_for_timeout(1100); return c,g
    L=lambda g,k:g.evaluate(f"JSON.parse(localStorage.getItem('{k}'))")
    c,g=ouvre()
    ok('1 stock visible dans l’appli installée',g.locator('#v31-stock').is_visible() and g.locator('details.v31-d').count()==10,g.locator('details.v31-d').count())
    ok('1 pas de débordement',g.evaluate('document.documentElement.scrollWidth')<=390); ok('1 prochaine action visible',g.locator('#tpNext .tpn-b').is_visible())
    g.locator('#tpNext .tpn-b').click(); g.wait_for_timeout(500); ok('1 le bouton ouvre Mon foyer',g.locator('#screen-profils').is_visible()); ok('1 aucune erreur',not g.E,g.E); c.close()
    c,g=ouvre({'tp_foyer_v1':'{"a":2,"e":1,"b":0,"p":1}','profiles_v1':'[{},{},{}]'})
    g.evaluate("showScreen('profils')"); g.locator('#addProfile').click(); f=L(g,'tp_foyer_v1'); ok('2 foyer +1 synchronisé',f=={'a':3,'e':1,'b':0,'p':1} and len(L(g,'profiles_v1'))==4,f)
    g.locator('#removeProfile').click(); g.locator('#removeProfile').click(); g.locator('#removeProfile').click(); f=L(g,'tp_foyer_v1'); ok('2 foyer −3 garde l’enfant ou l’adulte',f['a']+f['e']+f['b']==1 and f['p']==1,f)
    g.reload(); g.wait_for_timeout(1100); ok('2 même nombre après rechargement',g.locator('#hhCount').text_content()=='1' and '1 personne' in g.locator('[data-v31="for"]').text_content()); c.close()
    c,g=ouvre({'food_stock_v1':json.dumps({'legumineuses::x':1.5})})
    v=g.locator('#v31-stock .val[data-q="w"]'); v.click(); g.keyboard.type('120'); g.keyboard.press('Enter'); g.wait_for_timeout(200); ok('3 eau saisie directement',L(g,'water_stock_v1')['val']==120 and g.locator('#v31-stock .val[data-q="w"]').text_content()=='120')
    d=g.locator('details.v31-d').nth(0); d.locator('summary').click(); r=d.locator('.val[data-q="f"]').nth(0); k=r.get_attribute('data-key'); r.click(); g.keyboard.type('2,5'); g.keyboard.press('Enter'); g.wait_for_timeout(200); ok('3 riz 2,5 kg',L(g,'food_stock_v1')[k]==2.5)
    d.locator('button[data-act="inc"][data-pas="1"]').nth(0).click(); s=L(g,'food_stock_v1'); ok('3 paquet : +1',1 in s.values(),s); ok('3 ancienne valeur 1,5 conservée',s.get('legumineuses::x')==1.5)
    g.evaluate("showScreen('stock')"); g.wait_for_timeout(300); a=g.locator('#waterBlock .val'); ok('3 écran Stock synchronisé',a.text_content()=='120'); a.click(); g.keyboard.type('18'); g.keyboard.press('Enter'); g.wait_for_timeout(200); ok('3 saisie depuis l’écran Stock',L(g,'water_stock_v1')['val']==18 and g.locator('#waterBlock .val').text_content()=='18',g.locator('#waterBlock .val').text_content())
    g.locator('#waterBlock button[data-act="inc"]').click(); ok('3 puis +1',L(g,'water_stock_v1')['val']==19)
    a=g.locator('#waterBlock .val'); a.click(); g.keyboard.type('abc'); g.keyboard.press('Enter'); g.wait_for_timeout(150); ok('3 saisie invalide ignorée',L(g,'water_stock_v1')['val']==19 and g.locator('#waterBlock .val').text_content()=='19')
    a=g.locator('#waterBlock .val'); a.click(); g.keyboard.type('5'); g.keyboard.press('Escape'); g.wait_for_timeout(150); ok('3 Échap annule',L(g,'water_stock_v1')['val']==19); ok('3 aucune erreur',not g.E,g.E); c.close()
    D={'water_stock_v1':'{"val":15}','food_stock_v1':'{"a::b":3}'}
    c,g=ouvre(D); g.once('dialog',lambda x:x.dismiss()); g.evaluate("document.getElementById('exportData').click()"); g.wait_for_timeout(200); ok('4 export annulé : pas de date',L(g,'tp_last_backup_v1') is None)
    g.once('dialog',lambda x:x.accept())
    with g.expect_download() as dl: g.evaluate("document.getElementById('exportData').click()")
    sv=json.load(open(dl.value.path())); g.wait_for_timeout(200); ok('4 export réussi : date et contenu',L(g,'tp_last_backup_v1') and sv['data']['water_stock_v1']==D['water_stock_v1'])
    sv['data']['water_stock_v1']='{"val":18}'; sv['data']['food_stock_v1']='{}'; M=[]; g.on('dialog',lambda x:(M.append(x.message),x.accept()))
    g.evaluate("()=>{const o=Storage.prototype.setItem;let n=0;Storage.prototype.setItem=function(k,v){if(k==='water_stock_v1'&&v.includes('18')&&!n++)throw new Error('plein');return o.call(this,k,v)}}")
    g.evaluate("t=>{document.getElementById('importText').value=t;document.getElementById('doImport').click()}",json.dumps(sv)); g.wait_for_timeout(400); ok('4 restauration en échec : tout est conservé',L(g,'water_stock_v1')=={'val':15} and L(g,'food_stock_v1')=={'a::b':3} and any('conservées' in m for m in M),M[-1:])
    g.evaluate("t=>{document.getElementById('importText').value=t;document.getElementById('doImport').click()}",json.dumps(sv)); g.wait_for_timeout(1500); ok('4 restauration réussie',L(g,'water_stock_v1')=={'val':18}); c.close()
    c,g=ouvre(sw='allow'); g.wait_for_function("navigator.serviceWorker.controller||navigator.serviceWorker.ready.then(()=>1)"); g.evaluate("navigator.serviceWorker.ready"); g.wait_for_timeout(5000); c.set_offline(True); g.reload(); g.wait_for_timeout(1500)
    g.locator('#openEmergency').click(); g.wait_for_timeout(400); g.locator('[data-tps="cpr"]').first.click(); g.wait_for_timeout(400); ok('5 massage cardiaque en 2 touches hors ligne',g.locator('#tpsPanel').is_visible()); ok('5 stock hors ligne',g.locator('#v31-stock').count()==1); c.close()
    c,g=ouvre(app=False); ok('6 site web : pas de carte appli',not g.locator('#tpNext').is_visible() and g.locator('#v31-stock').is_visible()); c.close()
    # 8. défauts propres à l'appli Android (site servi sur appassets.androidplatform.net, sans mode « standalone »)
    import mimetypes,os
    c=b.new_context(viewport={'width':390,'height':844},service_workers='block',user_agent='Mozilla/5.0 (Linux; Android 14; wv) AppleWebKit/537.36 Version/4.0 Chrome/126.0.0.0 Mobile Safari/537.36'); A='https://appassets.androidplatform.net/assets/site/'
    def sert(r):
        f=r.request.url.split('?')[0].split('#')[0].replace(A,'')
        r.fulfill(body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if r.request.url.startswith(A) and os.path.isfile(f) else r.abort()
    c.route('**/*',sert); g=c.new_page(); g.E=[]; g.on('pageerror',lambda e:g.E.append(str(e))); g.goto(A+'index.html'); g.wait_for_timeout(1500)
    vus=[s for s in('home','prep','scenarios','guides','stock','profils','contacts','voisinage') if (g.evaluate("s=>showScreen(s)",s),g.locator('#installBanner').is_visible())[1]]
    ok('8 Android : aucun bandeau « Installez l’app »',not vus,vus)
    g.evaluate("localStorage.setItem('food_stock_v1',JSON.stringify({'feculents::Riz / pâtes / semoule':2.5}))"); g.goto(A+'index.html?r=1'); g.wait_for_timeout(1500); g.evaluate("showScreen('stock')"); v=g.locator('#screen-stock .val[data-key="feculents::Riz / pâtes / semoule"]'); ok('8 virgule décimale',v.text_content()=='2,5',v.text_content())
    v.click(); ok('8 libellé de saisie',(g.locator('#screen-stock input.val-in').get_attribute('aria-label') or '').startswith('Nouvelle quantité'),g.locator('#screen-stock input.val-in').get_attribute('aria-label')); g.keyboard.press('Escape'); ok('8 aucune erreur',not g.E,g.E); c.close()
    for w,s in((360,'dark'),(1280,'light')):
        c,g=ouvre({'profiles_v1':'[{},{}]'},w=w,scheme=s); ok(f'7 largeur {w} {s}',g.evaluate('document.documentElement.scrollWidth')<=w and not g.E); g.screenshot(path=f'/tmp/t{w}.png'); c.close()
print('ÉCHECS',bad); sys.exit(bad>0)
