# -*- coding: utf-8 -*-
"""landing_v25 : la checklist du kit 72 h avec les quantités exactes, au cœur de l'accueil (idempotent).
Dans le calculateur (#v22-calc, juste sous le Hero) : une liste de courses à cocher, aliment par aliment,
avec la quantité exacte pour le foyer indiqué (même calcul que l'écran Stock de l'appli : base 14 jours
ramenée à 3 jours, arrondie au-dessus ; eau 6 L par personne).
Cocher une ligne complète le stock correspondant de l'appli (food_stock_v1 / water_stock_v1) ; décocher retire
la quantité de la ligne. Bébé et animaux : lignes supplémentaires (tp_kit72_v1). HTML indexable (foyer de 2 adultes).
Lancé par redesign.py après landing_v24.py, avant app_v19.py."""
import os, re, sys, html, math

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
F = os.path.join(ROOT, 'index.html')
DAYS = 3
DEC = ('kg', 'litres')
SING = {'boîtes': 'boîte', 'paquets': 'paquet', 'unités': 'unité', 'pots': 'pot', 'sachets': 'sachet', 'litres': 'litre'}

# (groupe, clé appli « catId::k|name » ou id local, libellé, unité, quantité par personne sur 14 jours, sans cuisson, lien guide)
GROUPS = [
    ('Eau', [
        ('w', 'eau', 'Eau potable en bouteille', 'litres', None, True, 'combien-eau-stocker-par-personne.html'),
    ]),
    ('Repas salés', [
        ('f', 'poissons::thon', 'Thon en conserve', 'boîtes', 2, True, None),
        ('f', 'poissons::sardines', 'Sardines en conserve', 'boîtes', 2, True, None),
        ('f', 'poissons::maquereaux', 'Maquereaux en conserve', 'boîtes', 2, True, None),
        ('f', 'viandes::plats', 'Plats cuisinés en conserve (cassoulet, chili, raviolis)', 'boîtes', 4, True, None),
        ('f', 'viandes::pate', 'Pâté ou rillettes en conserve', 'boîtes', 2, True, None),
        ('f', 'proteines::Légumineuses en conserve (lentilles, pois chiches, haricots)', 'Lentilles, pois chiches ou haricots en conserve', 'boîtes', 4, True, None),
        ('f', 'legumes::Légumes en conserve', 'Légumes en conserve', 'boîtes', 5, True, None),
        ('f', 'feculents::Pain longue conservation / biscottes', 'Pain longue conservation ou biscottes', 'paquets', 3, True, None),
        ('f', 'feculents::Riz / pâtes / semoule', 'Riz, pâtes ou semoule (si vous avez un réchaud)', 'kg', 2.5, False, None),
    ]),
    ('Petit-déjeuner, fruits et réconfort', [
        ('f', 'boissons::Lait UHT', 'Lait UHT', 'litres', 2, True, None),
        ('f', 'legumes::Compotes en gourde', 'Compotes en gourde', 'unités', 4, True, None),
        ('f', 'legumes::Fruits secs / fruits au sirop', 'Fruits secs ou fruits au sirop', 'unités', 4, True, None),
        ('f', 'graisses::Oléagineux (amandes, noix, cacahuètes)', 'Amandes, noix ou cacahuètes', 'kg', 0.2, True, None),
        ('f', 'graisses::Beurre de cacahuète / pâte à tartiner', 'Beurre de cacahuète ou pâte à tartiner', 'pots', 0.5, True, None),
        ('f', 'sucres::Biscuits secs', 'Biscuits secs', 'paquets', 2, True, None),
        ('f', 'sucres::Chocolat / barres énergétiques', 'Chocolat ou barres de céréales', 'unités', 6, True, None),
    ]),
]
# lignes affichées seulement s'il y a un bébé / un animal (quantité par bébé ou par animal, pour 3 jours)
EXTRA = [
    ('Bébé', 'b', [
        ('bb-lait', 'Lait infantile habituel (poudre ou briques prêtes à l’emploi)', 1, 'boîtes', 'kit-urgence-bebe.html'),
        ('bb-couches', 'Couches', 24, 'unités', None),
        ('bb-pots', 'Petits pots ou gourdes adaptés à son âge', 9, 'unités', None),
        ('bb-eau', 'Eau minérale adaptée aux biberons', 6, 'litres', None),
    ]),
    ('Animaux', 'p', [
        ('pp-food', 'Nourriture habituelle (jours de repas)', 3, 'jours', 'kit-urgence-animaux.html'),
        ('pp-eau', 'Eau pour l’animal (chat ou petit chien)', 1.5, 'litres', None),
    ]),
]


def target(pp14, unit, hh):
    raw = pp14 * hh * DAYS / 14
    return math.ceil(raw * 10 - 1e-9) / 10 if unit in DEC else max(1, math.ceil(raw - 1e-9))


def fmt(v, unit):
    n = ('%g' % v).replace('.', ',')
    u = unit
    if v <= 1 and unit in SING:
        u = SING[unit]
    if unit == 'litres':
        u = 'L'
    return n, u


def section(hh=2):
    e = html.escape
    out, n = [], 0
    for g, rows in GROUPS:
        lis = []
        for kind, key, lab, unit, pp, sans, href in rows:
            n += 1
            v = 6 * hh if kind == 'w' else target(pp, unit, hh)
            q, u = fmt(v, unit)
            rid = 'k72r-%d' % n
            lis.append('<li class="k72-i" data-t="%s" data-key="%s" data-u="%s"%s><label><input type="checkbox" class="k72-c"%s>'
                       '<span class="k72-n">%s</span><span class="k72-q"><b>%s</b> %s</span></label>%s%s</li>'
                       % (kind, e(key), unit, '' if kind == 'w' else ' data-pp="%g"' % pp,
                          '' if sans else ' aria-describedby="%s"' % rid, e(lab), q, u,
                          '' if sans else '<span class="k72-r" id="%s">Réchaud</span>' % rid,
                          ('<a class="k72-a" href="%s">Guide</a>' % href) if href else ''))
        out.append('<div class="k72-g"><h4 class="k72-h">%s</h4><ul class="k72-ul" role="list">%s</ul></div>' % (e(g), ''.join(lis)))
    for g, who, rows in EXTRA:
        lis = []
        for key, lab, per, unit, href in rows:
            q, u = fmt(per, unit)
            lis.append('<li class="k72-i" data-t="x" data-key="%s" data-u="%s" data-per="%g"><label><input type="checkbox" class="k72-c">'
                       '<span class="k72-n">%s</span><span class="k72-q"><b>%s</b> %s</span></label>%s</li>'
                       % (key, unit, per, e(lab), q, u, ('<a class="k72-a" href="%s">Guide</a>' % href) if href else ''))
        out.append('<div class="k72-g k72-opt" data-show="%s" hidden><h4 class="k72-h">%s</h4><ul class="k72-ul" role="list">%s</ul>'
                   '<p class="k72-ind">Repères indicatifs, par %s : à adapter %s.</p></div>'
                   % (who, e(g), ''.join(lis), 'bébé' if who == 'b' else 'animal',
                      'à son âge et aux conseils de votre pédiatre' if who == 'b' else 'à son espèce, à sa taille et aux conseils de votre vétérinaire'))
    return ('<div class="k72" id="checklist-72h" aria-labelledby="k72T"><!--k72-->'
            '<div class="k72-top"><h3 class="k72-title" id="k72T">Ma liste de courses pour 3 jours</h3>'
            '<p class="k72-for">Quantités exactes pour <b data-k72="hh">%d</b> personne<span data-k72="s">s</span> : cochez ce que vous avez déjà.</p>'
            '<div class="k72-prog"><div class="k72-bar" aria-hidden="true"><span></span></div><p class="k72-pt" aria-live="polite" aria-atomic="true"><b data-k72="done">0</b> sur <b data-k72="tot">%d</b> cochés</p></div></div>'
            '<div class="k72-gs">%s</div><p class="k72-note">Des aliments du quotidien, faciles à trouver en supermarché, qui se mangent sans cuisson. '
            'Consommez-les par rotation et rachetez-les au fur et à mesure. Vos coches sont gardées sur cet appareil et reprises dans l’appli (écran Stock).</p>'
            '<!--/k72--></div>' % (hh, n, ''.join(out)))


CSS = """#v22-calc .v22-res>li:nth-child(-n+2){display:none!important}
.k72{margin:16px 0 16px;padding:18px;border:1px solid var(--line);border-radius:14px;background:var(--bg-raised)}
.k72-title{margin:0 0 4px;font-size:1.25rem;line-height:1.25}.k72-for{margin:0 0 12px;color:var(--text-dim)}
.k72-prog{display:flex;align-items:center;gap:12px;margin:0 0 6px}.k72-bar{flex:1;height:8px;border-radius:8px;background:var(--line);overflow:hidden}
.k72-bar span{display:block;height:100%;width:0;background:var(--ok,#18753C);transition:width .25s}.k72-pt{margin:0;font-size:.95rem;white-space:nowrap}
.k72-g{margin-top:14px}.k72-g[hidden]{display:none!important}
.k72-h{margin:0 0 6px;font-size:.85rem;letter-spacing:.06em;text-transform:uppercase;color:var(--text-dim)}
.k72-ul{list-style:none;margin:0;padding:0;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.k72-i{display:flex;align-items:center;border-top:1px solid var(--line)}.k72-i:first-child{border-top:0}
.k72-i label{flex:1;display:flex;align-items:center;gap:12px;min-height:48px;padding:8px 12px;cursor:pointer}
.k72-c{flex:none;width:22px;height:22px;margin:0;accent-color:var(--ok,#18753C)}
.k72-n{flex:1;line-height:1.3}.k72-n a{color:inherit;text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:3px}
.k72-q{flex:none;font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--text)}.k72-q b{font-size:1.1rem}
.k72-r{flex:none;margin-right:12px;padding:2px 8px;border-radius:6px;font-size:.78rem;background:var(--line);color:var(--text-dim)}
.k72-i:has(.k72-c:checked){background:color-mix(in srgb,var(--ok,#18753C) 9%,transparent)}
.k72-i:has(.k72-c:checked) .k72-n{color:var(--text-dim);text-decoration:line-through;text-decoration-color:var(--text-dim)}
.k72-i label:has(.k72-c:focus-visible){outline:3px solid var(--gold);outline-offset:-3px}
.k72-a{flex:none;margin-right:12px;font-size:.88rem;color:var(--teal);font-weight:600}
.k72-ind{margin:6px 0 0;font-size:.88rem;color:var(--text-dim)}
.k72-note{margin:14px 0 0;font-size:.92rem;color:var(--text-dim)}
@media (min-width:900px){.k72-gs{column-count:2;column-gap:20px}.k72-g{break-inside:avoid}.k72-gs>.k72-g{margin-top:0}}
.k72-gs>.k72-g{margin:0 0 14px}.k72-gs{margin-top:10px}"""

JS = r"""(function(){
 var R=document.getElementById('checklist-72h');if(!R||R.getAttribute('data-on'))return;R.setAttribute('data-on','1');
 var DEC={kg:1,litres:1},SING={'boîtes':'boîte','paquets':'paquet','unités':'unité','pots':'pot','sachets':'sachet','litres':'litre','jours':'jour'};
 function J(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v;}catch(e){return d;}}
 function S(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
 function cnt(k){var o=document.querySelector('#v22-calc output.v22-v[data-k="'+k+'"]');return o?(+o.textContent||0):0;}
 function tgt(pp,u,hh){var r=pp*hh*3/14;return DEC[u]?Math.ceil(r*10-1e-9)/10:Math.max(1,Math.ceil(r-1e-9));}
 function fm(v,u){var n=String(Math.round(v*10)/10).replace('.',',');var w=u;if(v<=1&&SING[u])w=SING[u];if(u==='litres')w='L';return [n,w];}
 function q(li,hh,b,p){var t=li.getAttribute('data-t'),u=li.getAttribute('data-u');
  if(t==='w')return 6*hh;if(t==='f')return Math.round(tgt(+li.getAttribute('data-pp'),u,hh)*10)/10;
  var who=li.closest('.k72-g').getAttribute('data-show');return +li.getAttribute('data-per')*(who==='b'?b:p);}
 function has(li,v){var t=li.getAttribute('data-t'),k=li.getAttribute('data-key');
  if(t==='w')return (+(J('water_stock_v1',{}).val)||0)>=v;
  if(t==='f')return (+(J('food_stock_v1',{})[k])||0)>=v;
  return !!J('tp_kit72_v1',{})[k];}
 function paint(){
  var a=cnt('a'),e=cnt('e'),b=cnt('b'),p=cnt('p'),hh=Math.max(1,a+e+b),done=0,tot=0;
  [].forEach.call(R.querySelectorAll('.k72-opt'),function(g){var w=g.getAttribute('data-show');g.hidden=!(w==='b'?b:p);});
  [].forEach.call(R.querySelectorAll('.k72-i'),function(li){
   var v=q(li,hh,b,p),f=fm(v,li.getAttribute('data-u')),qq=li.querySelector('.k72-q');li._v=v;
   qq.innerHTML='<b>'+f[0]+'</b> '+f[1];
   var c=li.querySelector('.k72-c'),on=has(li,v);c.checked=on;
   if(!li.closest('.k72-g').hidden){tot++;if(on)done++;}});
  R.querySelector('[data-k72="hh"]').textContent=hh;R.querySelector('[data-k72="s"]').textContent=hh>1?'s':'';
  var pt=R.querySelector('.k72-pt'),nt='<b data-k72="done">'+done+'</b> sur <b data-k72="tot">'+tot+'</b> cochés';if(pt.innerHTML!==nt)pt.innerHTML=nt;
  R.querySelector('.k72-bar span').style.width=(tot?Math.round(done*100/tot):0)+'%';
 }
 R.addEventListener('change',function(ev){var c=ev.target;if(!c.classList||!c.classList.contains('k72-c'))return;
  var li=c.closest('.k72-i'),t=li.getAttribute('data-t'),k=li.getAttribute('data-key'),v=li._v;
  if(t==='w'){var w=J('water_stock_v1',{});if(!w||typeof w!=='object'||Array.isArray(w))w={};w.val=c.checked?Math.max(+w.val||0,v):Math.max(0,Math.round(((+w.val||0)-v)*10)/10);S('water_stock_v1',w);}
  else if(t==='f'){var fs=J('food_stock_v1',{});if(!fs||typeof fs!=='object'||Array.isArray(fs))fs={};if(c.checked)fs[k]=Math.max(+fs[k]||0,v);else fs[k]=Math.max(0,Math.round(((+fs[k]||0)-v)*10)/10);S('food_stock_v1',fs);}
  else{var x=J('tp_kit72_v1',{});if(!x||typeof x!=='object')x={};if(c.checked)x[k]=1;else delete x[k];S('tp_kit72_v1',x);}
  paint();try{document.dispatchEvent(new CustomEvent('tp-kit72'));}catch(e){}});
 var C=document.getElementById('v22-calc');
 /* le foyer saisi est gardé sur l'appareil et rétabli à la visite suivante */
 if(C){var sv=J('tp_foyer_v1',null);if(sv&&typeof sv==='object'){['a','e','b','p'].forEach(function(k){var n=Math.max(0,Math.min(20,+sv[k]||0)),g=60;
   while(cnt(k)!==n&&g--){var bt=C.querySelector('.v22-b[data-k="'+k+'"][data-d="'+(cnt(k)<n?1:-1)+'"]');if(!bt||bt.disabled)break;bt.click();}});}
  C.addEventListener('click',function(ev){if(ev.target.closest&&ev.target.closest('.v22-b'))setTimeout(function(){S('tp_foyer_v1',{a:cnt('a'),e:cnt('e'),b:cnt('b'),p:cnt('p')});paint();},0);});}
 document.addEventListener('tp-stock-app',paint);window.addEventListener('storage',paint);
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',paint);else paint();
})();"""

APP_JS = r"""<script id="v25-app">/* v25 : l'appli reprend les coches de la checklist de l'accueil (_outils/landing_v25.py) */
(function(){
 function J(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v;}catch(e){return d;}}
 document.addEventListener('tp-kit72',function(){try{
  var fs=J('food_stock_v1',{});if(typeof foodStock!=='undefined'&&fs&&typeof fs==='object'&&!Array.isArray(fs)){Object.keys(foodStock).forEach(function(k){delete foodStock[k];});Object.assign(foodStock,fs);}
  var w=J('water_stock_v1',{});if(typeof waterStock!=='undefined'&&w&&typeof w==='object')waterStock.val=Math.round(+w.val||0);
  if(typeof renderFoodCategories==='function')renderFoodCategories();if(typeof renderWater==='function')renderWater();if(typeof updateDashboard==='function')updateDashboard();
 }catch(e){console.error(e);}});
 /* une modification faite dans l'écran Stock repeint la checklist de l'accueil */
 function ping(e){if(e.target.closest&&e.target.closest('#screen-stock'))setTimeout(function(){try{document.dispatchEvent(new CustomEvent('tp-stock-app'));}catch(x){}},60);}
 ['click','change','input'].forEach(function(t){document.addEventListener(t,ping,true);});
})();
</script>"""


PRE = ('<script id="v25-pre">/* préférences d\'affichage appliquées avant le premier rendu (évite un décalage de mise en page) */'
       '(function(){try{var h=document.documentElement,t=localStorage.getItem("tp_a11y_textsize");'
       'if(t==="large"||t==="xlarge")h.classList.add("ts-"+t);var m=localStorage.getItem("theme_v1");'
       'if(m){try{m=JSON.parse(m);}catch(e){}if(m&&m!=="auto"&&/^[a-z0-9-]{1,20}$/.test(m))h.setAttribute("data-theme",m);}}catch(e){}})();</script>')


def main():
    s = open(F, encoding='utf-8').read()
    o = s
    s = re.sub(r'<div class="k72" id="checklist-72h".*?<!--/k72--></div>', '', s, flags=re.S)
    i = s.find('<ul class="v22-res"')
    if i < 0:
        sys.exit('landing_v25 : calculateur introuvable')
    s = s[:i] + section() + s[i:]
    # titre du calculateur : la checklist est le but du site
    s = s.replace('<p class="v22-kick">Simulateur gratuit</p><h2 id="v22T">Votre kit 72 h en 10 secondes</h2><p class="v22-sub">Indiquez qui vit chez vous : les quantités se calculent tout de suite.</p>',
                  '<p class="v22-kick">Checklist gratuite</p><h2 id="v22T">Votre checklist kit 72 h, quantités exactes</h2><p class="v22-sub">Indiquez qui vit chez vous : la liste se calcule tout de suite, cochez ce que vous avez déjà.</p>')
    s = re.sub(r'<style id="v25-css">.*?</style>\n?', '', s, flags=re.S).replace('</head>', '<style id="v25-css">' + CSS + '</style>\n</head>', 1)
    s = re.sub(r'<script id="v25-js">.*?</script>\n?', '', s, flags=re.S)
    k = s.find('<!--/az-->')
    if k < 0:
        sys.exit('landing_v25 : lancer landing_v24 avant')
    s = s[:k] + '<script id="v25-js">' + JS + '</script>' + s[k:]
    s = re.sub(r'<script id="v25-pre">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'(<meta http-equiv="Content-Security-Policy"[^>]*>)', lambda m: m.group(1) + PRE, s, count=1)
    s = re.sub(r'<script id="v25-app">.*?</script>\n?', '', s, flags=re.S)
    b = s.rfind('</body>')
    s = s[:b] + APP_JS + '\n' + s[b:]
    if s != o:
        open(F, 'w', encoding='utf-8').write(s)
    print('landing_v25 :', 'mis à jour' if s != o else 'rien à faire')


if __name__ == '__main__':
    main()
