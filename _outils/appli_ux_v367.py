#!/usr/bin/env python3
"""v367 : appli installée = foyer et stock sur l'accueil, prochaine action, saisie directe, sauvegarde sûre, hors ligne renforcé."""
import json,hashlib,re
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
d=json.load(open('app-v19.json')); J=d['js']; t=J[0]['t']
# foyer : une seule source de vérité
t=sub(t,"  save('profiles_v1', profiles);\n  renderProfiles(); renderFoodCategories(); renderWater(); updateDashboard();\n}","""  save('profiles_v1', profiles);
  // même foyer sur l'accueil : on ajuste adultes, enfants, bébés sans perdre la composition
  try{
    let o = JSON.parse(localStorage.getItem('tp_foyer_v1')||'null');
    if(!o || typeof o!=='object' || Array.isArray(o)) o = {a:n,e:0,b:0,p:0};
    ['a','e','b','p'].forEach(k=>{ o[k] = Math.max(0, Math.floor(Number(o[k])||0)); });
    let diff = n-(o.a+o.e+o.b);
    if(diff>0) o.a += diff;
    while(diff<0){ if(o.a>1) o.a--; else if(o.e>0) o.e--; else if(o.b>0) o.b--; else o.a--; diff++; }
    localStorage.setItem('tp_foyer_v1', JSON.stringify(o));
    if(window.tpV22) window.tpV22(o);
    document.dispatchEvent(new CustomEvent('tp-stock-app'));
  }catch(e){}
  renderProfiles(); renderFoodCategories(); renderWater(); updateDashboard();
}""")
# pas de demi-boîte
t=sub(t,"""<button data-key="${key}" data-act="dec">−</button>
          <div class="val ${low?'low-val':''}">${val}</div>
          <button data-key="${key}" data-act="inc">+</button>""","""<button data-key="${key}" data-act="dec" data-pas="${/^(kg|litres)$/.test(item.unit)?0.5:1}">−</button>
          <div class="val ${low?'low-val':''}" role="button" tabindex="0" data-q="f" data-key="${key}" aria-label="Quantité ${val}, modifier : ${dietName(item)}">${val}</div>
          <button data-key="${key}" data-act="inc" data-pas="${/^(kg|litres)$/.test(item.unit)?0.5:1}">+</button>""")
t=sub(t,"foodStock[key] = btn.dataset.act==='inc' ? Math.round((cur+0.5)*10)/10 : Math.max(0, Math.round((cur-0.5)*10)/10);","""const up = btn.dataset.act==='inc';
      foodStock[key] = btn.dataset.pas==='1' ? (up ? Math.floor(cur)+1 : Math.max(0, Math.ceil(cur)-1)) : (up ? Math.round((cur+0.5)*10)/10 : Math.max(0, Math.round((cur-0.5)*10)/10));""")
t=sub(t,"""<div class="val ${low?'low-val':''}">${waterStock.val}</div>""","""<div class="val ${low?'low-val':''}" role="button" tabindex="0" data-q="w" data-key="eau" aria-label="Quantité ${waterStock.val} litres, modifier : eau potable">${waterStock.val}</div>""")
t=sub(t,"""<div class="val ${low?'low-val':''}">${val}</div>""","""<div class="val ${low?'low-val':''}" role="button" tabindex="0" data-q="s" data-key="${key}" aria-label="Quantité ${val}, modifier : ${item.name}">${val}</div>""")
# sauvegarde : date enregistrée seulement si le fichier est créé ; restauration tout ou rien
t=sub(t,"    document.body.removeChild(a);\n    URL.revokeObjectURL(url);\n","    document.body.removeChild(a);\n    setTimeout(()=>URL.revokeObjectURL(url), 10000);\n    document.dispatchEvent(new CustomEvent('tp-sauvegarde-faite'));\n")
t=sub(t,"  clean.forEach(([k,v])=>{ try{ localStorage.setItem(k, v); }catch(e){} });\n","""  const avant = clean.map(([k])=>[k, localStorage.getItem(k)]);
  try{ clean.forEach(([k,v])=>localStorage.setItem(k, v)); }
  catch(e){
    avant.forEach(([k])=>{ try{ localStorage.removeItem(k); }catch(x){} });
    avant.forEach(([k,v])=>{ if(v!==null) try{ localStorage.setItem(k, v); }catch(x){} });
    alert('Restauration impossible : la mémoire de l\\'appareil est pleine ou bloquée. Vos données actuelles ont été conservées.');
    return;
  }
""")
J[0]['t']=t
u=J[14]['t']
u=sub(u,"var ex=$('exportData');if(ex)ex.addEventListener('click',function(){wr('tp_last_backup_v1',Date.now());setTimeout(renderDash,50)});","document.addEventListener('tp-sauvegarde-faite',function(){wr('tp_last_backup_v1',Date.now());setTimeout(renderDash,50)});")
u=sub(u,"  var h='<p class=\"v14-level\">","""  var hm=$('tpNext');if(hm&&document.documentElement.classList.contains('in-app')){hm.hidden=false;hm.innerHTML='<p class="tpn-k">Votre prochaine action</p><p class="tpn-t">'+esc(na.t)+'</p><button type="button" class="tpn-b" data-v14go="'+na.go+'"'+(na.item?' data-v14item="'+na.item+'"':'')+'>'+na.b+'</button>';}
  var h='<p class=\"v14-level\">""")
J[14]['t']=u
raw=json.dumps(d,ensure_ascii=False,separators=(',',':')); open('app-v19.json','w').write(raw)
h=open('index.html').read()
h=re.sub(r"app-v19\.json\?v=[0-9a-f]+","app-v19.json?v="+hashlib.md5(raw.encode()).hexdigest()[:10],h)
h=sub(h,'<section class="v77-crises"','<div id="tpNext" class="tp-next" role="region" aria-label="Votre prochaine action" hidden></div><section class="v77-crises"')
h=sub(h,".catch(function(e){console.warn('[v19]',e);});}\n  window.tpBoot",".catch(function(e){loading=null;console.warn('[v19]',e);});}\n  window.tpBoot")
h=sub(h,"  if(go){start();return;}","  if(go){start();window.addEventListener('load',function(){if(!done)sw();});window.addEventListener('online',function(){if(!done)start();});return;}")
h=sub(h,"setTimeout(function(){load().catch(function(){})},1200);","setTimeout(function(){load().catch(function(){loading=null})},1200);")
h=sub(h,"var ok=val>=target,n=esc(name);g.t++;","var ok=val>=target,n=esc(name),pas=/^(kg|litres)\\b/.test(unit)?0.5:1;g.t++;")
h=sub(h,"""data-act="dec" aria-label="Un de moins : '+n+'">−</button><div class="val'+(ok?'':' low-val')+'">'+f(val)+'</div>'+""","""data-act="dec" data-pas="'+pas+'" aria-label="Un de moins : '+n+'">−</button><div class="val'+(ok?'':' low-val')+'" role="button" tabindex="0" data-q="'+t+'" data-key="'+esc(key)+'" aria-label="Quantité '+f(val)+', modifier : '+n+'">'+f(val)+'</div>'+""")
h=sub(h,"""data-act="inc" aria-label="Un de plus : '+n+'">+</button></div></div>';}""","""data-act="inc" data-pas="'+pas+'" aria-label="Un de plus : '+n+'">+</button></div></div>';}""")
h=sub(h,"fs[k]=up?Math.round((c+0.5)*10)/10:Math.max(0,Math.round((c-0.5)*10)/10);S(","fs[k]=b.getAttribute('data-pas')==='1'?(up?Math.floor(c)+1:Math.max(0,Math.ceil(c)-1)):(up?Math.round((c+0.5)*10)/10:Math.max(0,Math.round((c-0.5)*10)/10));S(")
h=sub(h," var sel=document.getElementById('v31diet');if(sel)sel.addEventListener('change'",""" /* toucher la quantité pour la saisir au clavier (accueil et écran Stock) */
 function saisie(v){if(v.querySelector('input'))return;var t=v.getAttribute('data-q'),k=v.getAttribute('data-key'),old=v.textContent,fini=false,i=document.createElement('input'),lb=v.getAttribute('aria-label')||'';
 i.type='text';i.inputMode=t==='f'?'decimal':'numeric';i.className='val-in';i.maxLength=6;i.value=old==='0'?'':old.replace('.',',');i.setAttribute('aria-label',lb.replace(/^Quantité [^,]*, modifier/,'Nouvelle quantité'));
 v.textContent='';v.removeAttribute('role');v.removeAttribute('tabindex');v.appendChild(i);i.focus();i.select();
 function fin(ok){if(fini)return;fini=true;var s=i.value.trim().replace(',','.'),n=s===''?(old==='0'?0:NaN):+s;
 if(ok&&isFinite(n)&&n>=0){n=Math.min(n,99999);n=t==='f'?Math.round(n*10)/10:Math.round(n);
 if(t==='w'){var w=O('water_stock_v1');w.val=n;S('water_stock_v1',w);}else{var c=t==='f'?'food_stock_v1':'simple_stock_v1',o=O(c);o[k]=n;S(c,o);}
 try{localStorage.setItem('tp_last_change_v1',JSON.stringify(Date.now()));}catch(e){}}
 var app=!R.contains(v);paint();toApp();
 var q='.val[data-key="'+(window.CSS&&CSS.escape?CSS.escape(k):k)+'"]',z=(app?document.getElementById('screen-stock')||document:R).querySelector(q);
 if(z){if(document.body.contains(v)&&v.querySelector('input'))z.textContent=old;if(ok===2)try{z.focus({preventScroll:true});}catch(e){}}}
 i.addEventListener('blur',function(){fin(1);});i.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();fin(2);}else if(e.key==='Escape'){e.preventDefault();e.stopPropagation();fin(0);}});}
 document.addEventListener('click',function(e){var v=e.target.closest&&e.target.closest('.val[data-q]');if(v)saisie(v);});
 document.addEventListener('keydown',function(e){if(e.key!=='Enter'&&e.key!==' ')return;var v=e.target;if(v&&v.matches&&v.matches('.val[data-q]')){e.preventDefault();saisie(v);}});
 var sel=document.getElementById('v31diet');if(sel)sel.addEventListener('change'""")
open('index.html','w').write(h)
c=open('accueil-v78.css').read()
c=sub(c,"html.in-app #landing.lp>*:not(.v77-crises){display:none!important}","html.in-app #landing.lp>*:not(.v77-crises):not(#v22-calc):not(#tpNext){display:none!important}")
c=c.replace("Dans l'appli : le bloc d'accueil du site reste masqué, sauf les accès aux crises","Dans l'appli : le bloc d'accueil du site reste masqué, sauf la prochaine action, les crises, le foyer et le stock")
c+='''
/* v367 : prochaine action sur l'accueil de l'appli, saisie directe des quantités */
.tp-next[hidden]{display:none!important}
.tp-next{display:grid;gap:6px;margin:12px 0 4px;padding:14px 16px;background:var(--primary-s,#E3ECF8);border-left:4px solid var(--primary,#1E4F8C);border-radius:12px;color:var(--text,#14233A)}
.tp-next p{margin:0}
.tpn-k{font-size:.875rem;font-weight:600}
.tpn-t{font-size:1.0625rem;font-weight:700;line-height:1.35}
.tpn-b{justify-self:start;min-height:44px;margin-top:4px;padding:8px 16px;border:0;border-radius:10px;background:#1E4F8C;color:#fff;font-family:inherit;font-size:1rem;font-weight:600;line-height:1.2;cursor:pointer}
.stepper .val[data-q]{min-width:44px;min-height:44px;display:flex;align-items:center;justify-content:center;border-radius:8px;cursor:pointer;text-decoration:underline;text-decoration-style:dotted;text-underline-offset:4px}
.stepper .val-in{width:58px;min-height:44px;padding:4px;border:2px solid #1E4F8C;border-radius:8px;text-align:center;font-family:inherit;font-size:16px;font-weight:700;background:var(--surface,#fff);color:var(--text,#14233A)}
@media (prefers-color-scheme:dark){.stepper .val-in{border-color:#8DB4E8}}
'''
open('accueil-v78.css','w').write(c)
w=open('sw.js').read()
w=sub(w,"  './secours.js',\n  './outils.js',\n",""); w=sub(w,"  './accueil-v78.css',\n","  './accueil-v78.css',\n  './secours.js',\n  './outils.js',\n")
w=re.sub(r'tous-prets-v\d+','tous-prets-v367',w,count=1); open('sw.js','w').write(w)
