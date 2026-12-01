#!/usr/bin/env python3
"""accueil_v31.py — la liste du stock (comme dans l'appli) sur l'accueil + menu de l'appli en haut. Idempotent.

Usage : python3 accueil_v31.py /chemin/du/site   (lancé en fin de chaîne par redesign.py, après accueil_v30)

1. Appli (app-v19.json) : ajoute à « Santé & hygiène » la sciure / litière pour chat (toilettes sèches,
   animaux) et les sacs poubelle épais ; recalcule l'empreinte du chargeur (app-v19.json?v=…).
2. Accueil : menu de l'appli en haut de l'écran d'accueil (Ma préparation, Checklist 72 h, Stock, Foyer,
   Contacts, Voisins, Par situation, Bons réflexes, Mode exercice, Tous les guides).
3. Accueil : la checklist « Pour 3 jours » (k72) et l'aperçu eau/repas sont remplacés par la liste
   complète de l'écran Stock (durée 72 h → 3 mois, préférence alimentaire, toutes les catégories,
   eau, santé & hygiène, équipement, compteurs − / +, cibles). Mêmes clés localStorage que l'appli :
   les deux restent synchronisées dans les deux sens. Le foyer de l'accueil règle le foyer de l'appli.
"""
import hashlib, html, json, math, os, re, subprocess, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
IDX = os.path.join(SITE, "index.html")
APP = os.path.join(SITE, "app-v19.json")
ICONS = "/home/claude/icons/node_modules/lucide-static/icons"

NEW_HEALTH = [
    "  {name:'Sciure ou litière pour chat (toilettes sèches, animaux)', unit:'sacs', target:1, perWeek:true},",
    "  {name:'Sacs poubelle épais (toilettes sèches, déchets)', unit:'rouleaux', target:1, perWeek:true}",
]
DUR = [(3, "72 h", "72 heures"), (7, "1 semaine", "1 semaine"), (14, "2 semaines", "2 semaines"),
       (30, "1 mois", "1 mois"), (90, "3 mois", "3 mois")]
DIETS = [("", "Aucune préférence"), ("halal", "Halal"), ("sans-porc", "Sans porc"), ("vege", "Végétarien")]
E = html.escape


# ---------------------------------------------------------------- 1. appli
def patch_app():
    raw = open(APP, encoding="utf-8").read()
    d = json.loads(raw)
    t = d["js"][0]["t"]
    if "Sciure ou litière pour chat" not in t:
        a = t.index("const HEALTH_ITEMS = [")
        b = t.index("];", a)
        body = t[a:b].rstrip()
        t = t[:a] + body + ",\n" + "\n".join(NEW_HEALTH) + "\n" + t[b:]
        d["js"][0]["t"] = t
    payload = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    if payload != raw:
        open(APP, "w", encoding="utf-8").write(payload)
    h = hashlib.md5(payload.encode("utf-8")).hexdigest()[:10]
    s = open(IDX, encoding="utf-8").read()
    s2 = re.sub(r"app-v19\.json\?v=[0-9a-f]{10}", "app-v19.json?v=" + h, s)
    if s2 != s:
        open(IDX, "w", encoding="utf-8").write(s2)
    # données du stock, lues dans le code même de l'appli (une seule source)
    a = t.index("const FOOD_CATEGORIES")
    b = t.index("/* ================= STORAGE HELPERS")
    js = t[a:b] + "\nprocess.stdout.write(JSON.stringify({F:FOOD_CATEGORIES,H:HEALTH_ITEMS,G:GEAR_ITEMS}));"
    out = subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


# ---------------------------------------------------------------- 2. menu
def icon(name):
    p = os.path.join(ICONS, name + ".svg")
    if not os.path.exists(p):
        return ""
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()
    s = re.sub(r'\s(width|height)="\d+"', ' \\1="20"', s)
    s = s.replace("<svg", '<svg aria-hidden="true" focusable="false"', 1)
    s = re.sub(r'\sclass="[^"]*"', ' class="v31-ic"', s, count=1)
    return re.sub(r"\s+", " ", s)


MENU = [
    ("#app-start", "prep", "clipboard-check", "Ma préparation"),
    ("#screen-scenarios", "kit", "list-checks", "Checklist 72 h"),
    ("#v31-stock", None, "package", "Mon stock"),
    ("#screen-profils", "profils", "users", "Mon foyer"),
    ("#screen-contacts", "contacts", "phone", "Contacts"),
    ("#screen-voisinage", "voisinage", "house", "Voisins"),
    ("#screen-scenarios", "scenarios", "cloud-lightning", "Par situation"),
    ("#screen-guides", "guides", "compass", "Bons réflexes"),
    ("#app-start", "prep", "timer", "Mode exercice"),
    ("tous-les-guides.html", None, "book-open", "Tous les guides"),
]


def menu_html():
    lis = []
    for href, go, ic, lab in MENU:
        at = (f' data-v14go="{go}"' if go else "") + (' data-v31ex="1"' if lab == "Mode exercice" else "")
        lis.append(f'<li><a href="{href}"{at}>{icon(ic)}<span>{lab}</span></a></li>')
    return ('<!--v31-menu--><nav class="v31-menu" aria-label="Menu de l’application"><ul role="list">'
            + "".join(lis) + "</ul></nav><!--/v31-menu-->")


# ---------------------------------------------------------------- 3. liste du stock (rendu serveur = état par défaut)
def fmt(v):
    return (("%.1f" % v).rstrip("0").rstrip(".")) if isinstance(v, float) else str(v)


def scaled(pp, unit, hh, days):
    raw = pp * hh * days / 14
    return math.ceil(raw * 10 - 1e-9) / 10 if unit in ("kg", "litres") else max(1, math.ceil(raw - 1e-9))


def row(name, unit, key, kind, val=0, low=True):
    lab = E(name)
    return (f'<div class="inv-item v31-row"><div><div class="name">{lab}</div><div class="unit">{unit}</div></div>'
            f'<div class="stepper"><button type="button" data-t="{kind}" data-key="{E(key)}" data-act="dec" aria-label="Un de moins : {lab}">−</button>'
            f'<div class="val{" low-val" if low else ""}" aria-live="off">{fmt(val)}</div>'
            f'<button type="button" data-t="{kind}" data-key="{E(key)}" data-act="inc" aria-label="Un de plus : {lab}">+</button></div></div>')


def simple_rows(block, items, days):
    out = []
    for i, it in enumerate(items):
        tg = max(1, math.ceil(days / 7)) if it.get("perWeek") else it["target"]
        out.append(row(it["name"], f'{E(it["unit"])} · cible {tg}', f"{block}_{i}", "s"))
    return "".join(out)


def stock_html(D, hh=2, days=3):
    chips = "".join(f'<button type="button" class="v31-chip" data-days="{d}" aria-pressed="{"true" if d == days else "false"}">{lab}</button>'
                    for d, lab, _ in DUR)
    opts = "".join(f'<option value="{v}">{l}</option>' for v, l in DIETS)
    food, n = [], 0
    for cat in D["F"]:
        if cat.get("diet") == "vegeOnly":
            continue
        rows = []
        for it in cat["items"]:
            n += 1
            tg = scaled(it["perPerson"], it["unit"], hh, days)
            rows.append(row(it["name"], f'{E(it["unit"])} · cible {fmt(tg)}', f'{cat["id"]}::{it.get("k") or it["name"]}', "f"))
        food.append(f'<div class="food-group v31-group" data-cat="{cat["id"]}"><div class="v31-gh"><span class="v31-gi" aria-hidden="true">{cat["icon"]}</span>'
                    f'<h4>{E(cat["label"])}</h4><span class="v31-gs">{E(cat["note"])}</span></div><div class="card v31-card">{"".join(rows)}</div></div>')
    water = row("Eau potable", f"litres · cible 72 heures : {hh*2*days} L (2 L/pers/jour × {hh} pers. × {days} j) (minimum officiel) · eau pour l'hygiène en plus", "eau", "w")
    return f'''<!--v31-stock--><section class="v31-stock" id="v31-stock" aria-labelledby="v31T">
<span id="checklist-72h" class="v31-anchor" data-on="1"></span><div class="v31-top"><h3 id="v31T">Cochez ce que vous avez</h3><p class="v31-sub">L’eau d’abord : 6 L par personne pour 72 h. Appuyez sur + pour chaque article déjà chez vous.</p>
<p class="v31-sum" aria-live="polite"><b data-v31="done">0</b> / <b data-v31="tot">{n + 1 + len(D["H"]) + len(D["G"])}</b> articles complets</p><div class="v31-bar" aria-hidden="true"><span></span></div></div>
<p class="v31-lab" id="v31durT">Durée du stock</p><div class="v31-chips" role="group" aria-labelledby="v31durT">{chips}</div>
<p class="note v31-note" data-v31="note">Quantités calculées pour {hh} personnes sur 72 heures. Priorité : le kit 72 h, minimum recommandé par le guide « Tous responsables » ; les durées plus longues (jusqu’à 3 mois) sont un objectif facultatif, à construire petit à petit.</p>
<p class="v31-diet"><label for="v31diet">Préférence alimentaire</label> <select id="v31diet">{opts}</select></p>
<p class="v31-warn" role="note">⚠️ N’achetez que ce que vous aimez et avez l’habitude de manger !</p>
<h4 class="v31-h">Eau</h4><div class="card v31-card" data-v31="water">{water}</div>
<p class="note tip">💡 <strong>Pourquoi 2 L par jour ?</strong> C’est la quantité pour boire fixée par le guide officiel (6 L par personne pour 72 h) ; l’hygiène demande de l’eau en plus. Bouteilles fermées, à l’abri de la lumière et de la chaleur, renouvelées avant leur date. <a href="combien-eau-stocker-par-personne.html">Le guide complet</a> · <a href="purifier-eau-pastilles-filtre.html">rendre l’eau potable</a></p>
<h4 class="v31-h">Nourriture</h4><div data-v31="food">{"".join(food)}</div>
<p class="note tip">💡 <strong>Pourquoi sans cuisson ?</strong> Sans électricité ni gaz, il faut pouvoir manger froid. Rangez au frais et au sec, mettez les plus anciens devant, et jetez toute boîte bombée ou rouillée. <a href="aliments-sans-cuisson-kit-urgence.html">Le guide complet</a> · <a href="questions-reponses-kit-urgence.html#rangement">dates DDM / DLC</a></p>
<h4 class="v31-h">Santé &amp; hygiène</h4><div class="card v31-card" data-v31="health">{simple_rows("healthBlock", D["H"], days)}</div>
<p class="note tip">💡 Gardez la copie de vos ordonnances avec les médicaments et vérifiez les dates deux fois par an. Sciure ou litière pour chat : une poignée après chaque passage dans des <a href="toilettes-seches-hygiene-sans-eau.html">toilettes sèches</a> (seau et sacs poubelle épais). <a href="trousse-de-secours-kit-urgence.html">Composer sa trousse</a></p>
<h4 class="v31-h">Équipement</h4><div class="card v31-card" data-v31="gear">{simple_rows("gearBlock", D["G"], days)}</div>
<p class="note tip warn">⚠️ <strong>Monoxyde de carbone :</strong> réchaud, barbecue et groupe électrogène ne s’utilisent jamais à l’intérieur et ne servent jamais à se chauffer. Bougies : jamais sans surveillance, préférez une lampe. <a href="groupe-electrogene-securite.html">Les règles de sécurité</a> · <a href="piles-kit-urgence.html">choisir ses piles</a></p>
<p class="note v31-note">Tout reste sur votre appareil : la même liste se retrouve dans l’appli (Ma préparation → Stock et quantités).</p>
</section><!--/v31-stock-->'''


CSS = r'''<style id="v31-css">
.v31-menu{margin:0 0 14px}
.v31-menu ul{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:4px 0 6px}
.v31-menu li{flex:0 0 auto}
.v31-menu a{display:flex;align-items:center;gap:6px;min-height:44px;padding:6px 12px;border-radius:999px;border:1px solid var(--line,#d9ded6);background:var(--bg-raised,#fff);color:var(--text,#1d2a1f);font-weight:600;font-size:14.5px;text-decoration:none;white-space:nowrap}
.v31-menu a:hover,.v31-menu a:focus-visible{border-color:var(--teal,#1f6f5c);color:var(--teal,#1f6f5c)}
.v31-menu .v31-ic{flex:none;color:var(--teal,#1f6f5c)}
.v31-stock{margin:18px 0 8px;text-align:left}
.v31-top h3{font-size:22px;margin:0 0 4px}
.v31-sub{margin:0 0 10px;color:var(--text-dim,#5A675B);font-size:15px}
.v31-sum{margin:0 0 6px;font-size:15px}
.v31-bar{height:8px;border-radius:99px;background:var(--bg-soft,#eef1ec);overflow:hidden;margin-bottom:14px}
.v31-bar span{display:block;height:100%;width:0;background:var(--teal,#1f6f5c);transition:width .3s}
.v31-lab{font-weight:700;margin:6px 0 6px}
.v31-chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}
.v31-chip{min-height:44px;padding:8px 16px;border-radius:999px;border:1px solid var(--line,#d9ded6);background:var(--bg-raised,#fff);color:var(--text,#1d2a1f);font:inherit;font-size:15px;font-weight:600;cursor:pointer}
.v31-chip[aria-pressed="true"]{background:var(--teal,#1f6f5c);border-color:var(--teal,#1f6f5c);color:#fff}
.v31-diet{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:12px 0}
.v31-diet select{min-height:44px;font:inherit;font-size:15px;padding:6px 10px;border-radius:10px;border:1px solid var(--line,#d9ded6);background:var(--bg-raised,#fff);color:var(--text,#1d2a1f)}
.v31-warn{margin:12px 0;padding:12px 14px;border:3px solid #c62828;border-radius:10px;background:#fdecea;color:#b71c1c;font-weight:800;font-size:16px;text-align:center;line-height:1.4}
.v31-h{font-size:19px;margin:22px 0 8px}
.v31-gh{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;padding:6px 2px 8px}
.v31-gh h4{font-size:17px;margin:0}
.v31-gi{font-size:19px}
.v31-gs{margin-left:auto;font-size:14px;color:var(--text-dim,#5A675B)}
.v31-card{background:var(--bg-raised,#fff);border:1px solid var(--line,#d9ded6);border-radius:14px;overflow:hidden;margin-bottom:12px}
.v31-row{display:grid;grid-template-columns:1fr auto;align-items:center;gap:10px;padding:10px 12px 10px 16px;min-height:64px;border-bottom:1px solid var(--line,#d9ded6);font-size:16px}
.v31-row:last-child{border-bottom:none}
.v31-row .name{font-weight:600}
.v31-row .unit{color:var(--text-dim,#5A675B);font-size:14px}
.v31-row .stepper{display:flex;align-items:center;gap:6px}
.v31-row .stepper button{width:44px;height:44px;border-radius:10px;background:var(--bg-soft,#eef1ec);border:1px solid var(--line,#d9ded6);color:var(--teal,#1f6f5c);font-size:22px;font-weight:600;line-height:1;cursor:pointer}
.v31-row .val{min-width:34px;text-align:center;font-size:17px;font-weight:700}
.v31-row .val.low-val{color:var(--brick,#b3261e)}
.v31-row.v31-ok .val{color:var(--ok,#256B42)}
</style>'''


JS = r'''<script id="v31-js">/* v31 : liste du stock sur l'accueil, synchronisée avec l'appli (_outils/accueil_v31.py) */
(function(){
 var R=document.getElementById('v31-stock');if(!R||R.getAttribute('data-on'))return;R.setAttribute('data-on','1');
 var D=__DATA__,DUR=[[3,'72 h','72 heures'],[7,'1 semaine','1 semaine'],[14,'2 semaines','2 semaines'],[30,'1 mois','1 mois'],[90,'3 mois','3 mois']];
 function J(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v;}catch(e){return d;}}
 function O(k){var v=J(k,{});return v&&typeof v==='object'&&!Array.isArray(v)?v:{};}
 function S(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
 function N(v){v=+v;return isFinite(v)&&v>0?Math.min(v,99999):0;}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
 function days(){var d=+J('stock_days_v1',3);return DUR.some(function(x){return x[0]===d;})?d:3;}
 function dur(){var d=days();for(var i=0;i<DUR.length;i++)if(DUR[i][0]===d)return DUR[i];return DUR[0];}
 function cnt(k){var o=document.querySelector('#v22-calc output.v22-v[data-k="'+k+'"]');return o?(+o.textContent||0):0;}
 function hh(){return Math.max(1,cnt('a')+cnt('e')+cnt('b'));}
 function diet(){var d=O('tp_diet_v1').d;return d==='halal'||d==='sans-porc'||d==='vege'?d:'';}
 function dname(it){var d=diet();if(d==='halal'&&it.halal)return it.halal;if((d==='sans-porc'||d==='halal')&&it.noPork)return it.noPork;return it.name;}
 function tgt(pp,u,h){var r=pp*h*days()/14;return (u==='kg'||u==='litres')?Math.ceil(r*10-1e-9)/10:Math.max(1,Math.ceil(r-1e-9));}
 function f(v){return String(Math.round(v*10)/10);}
 var done=0,tot=0;
 function row(name,unit,key,t,val,target){tot++;var ok=val>=target;if(ok)done++;var n=esc(name);
  return '<div class="inv-item v31-row'+(ok?' v31-ok':'')+'"><div><div class="name">'+n+'</div><div class="unit">'+unit+'</div></div><div class="stepper">'+
  '<button type="button" data-t="'+t+'" data-key="'+esc(key)+'" data-act="dec" aria-label="Un de moins : '+n+'">−</button><div class="val'+(ok?'':' low-val')+'">'+f(val)+'</div>'+
  '<button type="button" data-t="'+t+'" data-key="'+esc(key)+'" data-act="inc" aria-label="Un de plus : '+n+'">+</button></div></div>';}
 function simple(block,items,ss){var h='';items.forEach(function(it,i){var k=block+'_'+i,tg=it.perWeek?Math.max(1,Math.ceil(days()/7)):it.target;h+=row(it.name,esc(it.unit)+' · cible '+tg,k,'s',N(ss[k]),tg);});return h;}
 function paint(){
  done=0;tot=0;var h=hh(),d=days(),du=dur(),fs=O('food_stock_v1'),ss=O('simple_stock_v1'),w=N(O('water_stock_v1').val),di=diet();
  [].forEach.call(R.querySelectorAll('.v31-chip'),function(b){b.setAttribute('aria-pressed',+b.getAttribute('data-days')===d?'true':'false');});
  var sel=document.getElementById('v31diet');if(sel&&sel.value!==di)sel.value=di;
  var wt=h*2*d;
  R.querySelector('[data-v31="water"]').innerHTML=row('Eau potable','litres · cible '+du[2]+' : '+wt+' L (2 L/pers/jour × '+h+' pers. × '+d+' j)'+(d>3?' · dont minimum officiel 72 h : '+(h*6)+' L':' (minimum officiel)')+' · eau pour l’hygiène en plus','eau','w',w,wt);
  var fh='';D.F.forEach(function(c){if(di==='vege'&&(c.diet==='meat'||c.diet==='fish'))return;if(di!=='vege'&&c.diet==='vegeOnly')return;var r='';
   c.items.forEach(function(it){var t=tgt(it.perPerson,it.unit,h),k=c.id+'::'+(it.k||it.name);r+=row(dname(it),esc(it.unit)+' · cible '+f(t),k,'f',N(fs[k]),t);});
   fh+='<div class="food-group v31-group"><div class="v31-gh"><span class="v31-gi" aria-hidden="true">'+c.icon+'</span><h4>'+esc(c.label)+'</h4><span class="v31-gs">'+esc(c.note)+'</span></div><div class="card v31-card">'+r+'</div></div>';});
  R.querySelector('[data-v31="food"]').innerHTML=fh;
  R.querySelector('[data-v31="health"]').innerHTML=simple('healthBlock',D.H,ss);
  R.querySelector('[data-v31="gear"]').innerHTML=simple('gearBlock',D.G,ss);
  R.querySelector('[data-v31="note"]').textContent='Quantités calculées pour '+h+' personne'+(h>1?'s':'')+' sur '+du[2]+'. Priorité : le kit 72 h, minimum recommandé par le guide « Tous responsables » ; les durées plus longues (jusqu’à 3 mois) sont un objectif facultatif, à construire petit à petit.';
  R.querySelector('[data-v31="done"]').textContent=done;R.querySelector('[data-v31="tot"]').textContent=tot;
  R.querySelector('.v31-bar span').style.width=(tot?Math.round(done*100/tot):0)+'%';
 }
 /* l'appli, si elle est déjà chargée, reprend tout de suite les valeurs de l'accueil */
 function toApp(){
  try{document.dispatchEvent(new CustomEvent('tp-kit72'));}catch(e){}
  try{if(typeof simpleStock!=='undefined'){var ss=O('simple_stock_v1');Object.keys(simpleStock).forEach(function(k){delete simpleStock[k];});for(var k in ss)simpleStock[k]=ss[k];
   if(typeof renderSimpleList==='function'){renderSimpleList('healthBlock',HEALTH_ITEMS);renderSimpleList('gearBlock',GEAR_ITEMS);}}}catch(e){}
  try{if(typeof renderStockDaysChips==='function')renderStockDaysChips();if(typeof renderFoodCategories==='function')renderFoodCategories();if(typeof renderWater==='function')renderWater();if(typeof updateDashboard==='function')updateDashboard();}catch(e){}
 }
 R.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('button');if(!b||!R.contains(b))return;
  if(b.hasAttribute('data-days')){S('stock_days_v1',+b.getAttribute('data-days'));paint();toApp();return;}
  var t=b.getAttribute('data-t'),k=b.getAttribute('data-key'),up=b.getAttribute('data-act')==='inc';if(!t)return;
  if(t==='w'){var w=O('water_stock_v1');w.val=Math.round(up?N(w.val)+1:Math.max(0,N(w.val)-1));S('water_stock_v1',w);}
  else if(t==='f'){var fs=O('food_stock_v1'),c=N(fs[k]);fs[k]=up?Math.round((c+0.5)*10)/10:Math.max(0,Math.round((c-0.5)*10)/10);S('food_stock_v1',fs);}
  else{var ss=O('simple_stock_v1'),c2=N(ss[k]);ss[k]=up?c2+1:Math.max(0,c2-1);S('simple_stock_v1',ss);}
  paint();toApp();
  var nb=R.querySelector('button[data-key="'+(window.CSS&&CSS.escape?CSS.escape(k):k)+'"][data-act="'+(up?'inc':'dec')+'"]');if(nb&&document.activeElement!==nb)try{nb.focus({preventScroll:true});}catch(x){}
 });
 var sel=document.getElementById('v31diet');if(sel)sel.addEventListener('change',function(){S('tp_diet_v1',{d:sel.value});paint();try{if(typeof renderFoodCategories==='function'){var a=document.getElementById('dietSel');if(a)a.value=sel.value;renderFoodCategories();}}catch(x){}});
 /* foyer : gardé sur l'appareil, et repris par l'appli (onglet Foyer) */
 var C=document.getElementById('v22-calc');
 function foyer(){var o={a:cnt('a'),e:cnt('e'),b:cnt('b'),p:cnt('p')},n=Math.max(1,o.a+o.e+o.b),pr=[];S('tp_foyer_v1',o);for(var i=0;i<n;i++)pr.push({});S('profiles_v1',pr);
  try{if(typeof profiles!=='undefined'){profiles.length=0;for(var j=0;j<n;j++)profiles.push({});if(typeof renderProfiles==='function')renderProfiles();}}catch(e){}}
 if(C){var sv=J('tp_foyer_v1',null),pl=J('profiles_v1',[]);
  if((!sv||typeof sv!=='object')&&Array.isArray(pl)&&pl.length)sv={a:pl.length,e:0,b:0,p:0};
  if(sv&&typeof sv==='object'&&window.tpV22)window.tpV22(sv);
  C.addEventListener('click',function(ev){if(ev.target.closest&&ev.target.closest('.v22-b'))setTimeout(function(){foyer();paint();toApp();},0);});}
 /* une modification faite dans l'appli repeint la liste de l'accueil */
 document.addEventListener('tp-stock-app',paint);window.addEventListener('storage',paint);
 document.addEventListener('click',function(e){if(e.target.closest&&!e.target.closest('#v31-stock')&&e.target.closest('#screen-stock,#screen-profils,#settingsOverlay,nav.bottom'))setTimeout(paint,120);},true);
 /* Mode exercice : ouvre Ma préparation puis lance l'exercice */
 document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('[data-v31ex]'))setTimeout(function(){var x=document.getElementById('exOpen');if(x){x.click();try{x.scrollIntoView({block:'center'});}catch(z){}}},80);});
 paint();
})();
</script>'''

V22_HOOK = "window.tpV22=function(o){if(o)for(var k in st)if(o[k]!=null&&isFinite(+o[k]))st[k]=Math.max(min[k],Math.min(max[k],+o[k]));draw();return {a:st.a,e:st.e,b:st.b,p:st.p};};\n"


def patch_home(D):
    s = open(IDX, encoding="utf-8").read()
    o = s
    # menu en haut de l'écran d'accueil
    s = re.sub(r"\n?<!--v31-menu-->.*?<!--/v31-menu-->", "", s, flags=re.S)
    s = s.replace('<section class="screen active" id="screen-home">',
                  '<section class="screen active" id="screen-home">\n' + menu_html(), 1)
    # aperçu eau/repas : remplacé par la liste
    s = re.sub(r'\s*<ul class="v30-apercu"[^>]*>.*?</ul>', "", s, count=1, flags=re.S)
    # checklist k72 (3 jours, cases à cocher) → liste du stock
    blk = stock_html(D)
    if "<!--v31-stock-->" in s:
        s = re.sub(r"<!--v31-stock-->.*?<!--/v31-stock-->", lambda m: blk, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r'<div class="k72" id="checklist-72h".*?<!--/k72--></div>', lambda m: blk, s, count=1, flags=re.S)
        if not n:
            s = s.replace('<ul class="v22-res"', blk + '<ul class="v22-res"', 1)
    # foyer de l'accueil réglable depuis le script v31
    if "window.tpV22=" not in s:
        s = s.replace(" if(calc){calc.addEventListener('click',function(e){var b=e.target.closest('.v22-b')",
                      " " + V22_HOOK + " if(calc){calc.addEventListener('click',function(e){var b=e.target.closest('.v22-b')", 1)
    # CSS + JS (juste après le script v22, avant le chargeur de l'appli)
    s = re.sub(r'<style id="v31-css">.*?</style>\s*', "", s, flags=re.S)
    s = re.sub(r'<script id="v31-js">.*?</script>\s*', "", s, flags=re.S)
    data = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    i = s.index("</script>", s.index('<script id="v22-js">')) + len("</script>")
    s = s[:i] + "\n" + CSS + "\n" + JS.replace("__DATA__", data) + s[i:]
    if s != o:
        open(IDX, "w", encoding="utf-8").write(s)
        print("accueil_v31 : liste du stock + menu de l'appli sur l'accueil")
    else:
        print("accueil_v31 : déjà à jour")


if __name__ == "__main__":
    D = patch_app()
    patch_home(D)
