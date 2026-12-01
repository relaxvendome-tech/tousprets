/* v31 : liste du stock sur l'accueil, synchronisée avec l'appli (_outils/accueil_v31.py) */
(function(){
 var R=document.getElementById('v31-stock');if(!R||R.getAttribute('data-v31'))return;R.setAttribute('data-v31','1');
 var D=__DATA__,TIP=__TIPS__,DUR=[[3,'72 h'],[7,'1 semaine'],[14,'2 semaines'],[30,'1 mois'],[90,'3 mois']];
 function J(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v;}catch(e){return d;}}
 function O(k){var v=J(k,{});return v&&typeof v==='object'&&!Array.isArray(v)?v:{};}
 function S(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
 function N(v){v=+v;return isFinite(v)&&v>0?Math.min(v,99999):0;}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
 function days(){var d=+J('stock_days_v1',3);return DUR.some(function(x){return x[0]===d;})?d:3;}
 function dlab(){var d=days();for(var i=0;i<DUR.length;i++)if(DUR[i][0]===d)return DUR[i][1];return '72 h';}
 function cnt(k){var o=document.querySelector('#v22-calc output.v22-v[data-k="'+k+'"]');return o?(+o.textContent||0):0;}
 function hh(){return Math.max(1,cnt('a')+cnt('e')+cnt('b'));}
 function diet(){var d=O('tp_diet_v1').d;return d==='halal'||d==='sans-porc'||d==='vege'?d:'';}
 function dname(it){var d=diet();if(d==='halal'&&it.halal)return it.halal;if((d==='sans-porc'||d==='halal')&&it.noPork)return it.noPork;return it.name;}
 function tgt(pp,u,h){var r=pp*h*days()/14;return (u==='kg'||u==='litres')?Math.ceil(r*10-1e-9)/10:Math.max(1,Math.ceil(r-1e-9));}
 function f(v){return String(Math.round(v*10)/10);}
 var g={d:0,t:0};
 function row(name,unit,key,t,val,target){var ok=val>=target,n=esc(name);g.t++;if(ok)g.d++;
  return '<div class="inv-item v31-row'+(ok?' v31-ok':'')+'"><div><div class="name">'+n+'</div><div class="unit">'+unit+'</div></div><div class="stepper">'+
  '<button type="button" data-t="'+t+'" data-key="'+esc(key)+'" data-act="dec" aria-label="Un de moins : '+n+'">−</button><div class="val'+(ok?'':' low-val')+'">'+f(val)+'</div>'+
  '<button type="button" data-t="'+t+'" data-key="'+esc(key)+'" data-act="inc" aria-label="Un de plus : '+n+'">+</button></div></div>';}
 function det(id,ic,label,rows,open,tip){return '<details class="v31-d'+(g.d>=g.t?' v31-full':'')+'" data-g="'+id+'"'+(open?' open':'')+'><summary><span class="v31-di" aria-hidden="true">'+ic+'</span><span class="v31-dn">'+esc(label)+'</span><span class="v31-dc">'+g.d+'/'+g.t+'</span></summary><div class="v31-card">'+rows+'</div>'+(tip||'')+'</details>';}
 function paint(){
  var open={};[].forEach.call(R.querySelectorAll('details.v31-d[open]'),function(x){open[x.getAttribute('data-g')]=1;});
  var h=hh(),d=days(),fs=O('food_stock_v1'),ss=O('simple_stock_v1'),w=N(O('water_stock_v1').val),di=diet(),dn=0,tn=0;
  [].forEach.call(R.querySelectorAll('.v31-chip'),function(b){b.setAttribute('aria-pressed',+b.getAttribute('data-days')===d?'true':'false');});
  var sel=document.getElementById('v31diet');if(sel&&sel.value!==di)sel.value=di;
  g={d:0,t:0};var wt=h*2*d;
  R.querySelector('[data-v31="water"]').innerHTML=row('Eau potable','litres · cible '+wt+' L (2 L par personne et par jour)','eau','w',w,wt);dn+=g.d;tn+=g.t;
  var out='';
  D.F.forEach(function(c){if(di==='vege'&&(c.diet==='meat'||c.diet==='fish'))return;if(di!=='vege'&&c.diet==='vegeOnly')return;g={d:0,t:0};var r='';
   c.items.forEach(function(it){var t=tgt(it.perPerson,it.unit,h),k=c.id+'::'+(it.k||it.name);r+=row(dname(it),esc(it.unit)+' · cible '+f(t),k,'f',N(fs[k]),t);});
   out+=det(c.id,c.icon,c.label,r,open[c.id]);dn+=g.d;tn+=g.t;});
  out+=TIP.F;
  [['healthBlock','🩹','Santé & hygiène',D.H],['gearBlock','🔦','Équipement',D.G]].forEach(function(x){g={d:0,t:0};var r='';
   x[3].forEach(function(it,i){var k=x[0]+'_'+i,tg=it.perWeek?Math.max(1,Math.ceil(d/7)):it.target;r+=row(it.name,esc(it.unit)+' · cible '+tg,k,'s',N(ss[k]),tg);});
   out+=det(x[0],x[1],x[2],r,open[x[0]],TIP[x[0]]);dn+=g.d;tn+=g.t;});
  R.querySelector('[data-v31="groups"]').innerHTML=out;
  R.querySelector('[data-v31="done"]').textContent=dn;R.querySelector('[data-v31="tot"]').textContent=tn;
  R.querySelector('[data-v31="for"]').textContent=h+' personne'+(h>1?'s':'')+' · '+dlab();
  R.querySelector('.v31-bar span').style.width=(tn?Math.round(dn*100/tn):0)+'%';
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
  var nb=R.querySelector('button[data-key="'+(window.CSS&&CSS.escape?CSS.escape(k):k)+'"][data-act="'+(up?'inc':'dec')+'"]');if(nb)try{nb.focus({preventScroll:true});}catch(x){}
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
 paint();
})();
