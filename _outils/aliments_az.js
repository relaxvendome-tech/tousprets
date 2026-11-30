(function(){
function init(){
var S=document.getElementById('aliments');
if(!S||S.getAttribute('data-az'))return;
S.setAttribute('data-az','1');
var K='tp_aliments_v1',q='',f='all',
Q=S.querySelector('.az-q'),L=S.querySelector('.az-list'),C=S.querySelector('.az-count'),M=S.querySelector('.az-more'),
I=[].slice.call(S.querySelectorAll('.az-item')),T=[].slice.call(S.querySelectorAll('.az-letter')),
B=[].slice.call(S.querySelectorAll('.az-f'));
function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').trim()}
function load(){try{var o=JSON.parse(localStorage.getItem(K));return o&&typeof o==='object'?o:{}}catch(e){return {}}}
function save(o){try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}try{window.tpAzSync&&window.tpAzSync(o)}catch(e){}}
function expand(){
if(L)L.classList.remove('az-compact');
[].forEach.call(S.querySelectorAll('.az-x'),function(e){e.classList.remove('az-x')});
if(M){M.setAttribute('aria-expanded','true');M.hidden=true;M.style.display='none'}
}
function apply(){
var n=0,i,c;
I.forEach(function(li){
var ok=(!q||(li._n||(li._n=norm(li.querySelector('.az-name').textContent+' '+(li.getAttribute('data-n')||'')))).indexOf(q)>-1)&&(f==='all'||(f==='sans'?li.getAttribute('data-k')==='sans':li.getAttribute('data-c')===f));
li.classList.toggle('az-hide',!ok);
if(ok)n++;
});
T.forEach(function(s){
var has=!!s.querySelector('.az-item:not(.az-hide)'),
a=S.querySelector('.az-index a[href="#'+s.id+'"],.az-index .az-l[data-h="'+s.id+'"]');
s.classList.toggle('az-hide',!has);
if(a){a.classList.toggle('az-off',!has);
if(has){a.removeAttribute('aria-disabled');a.removeAttribute('tabindex')}
else{a.setAttribute('aria-disabled','true');a.setAttribute('tabindex','-1')}}
});
if(C)C.textContent=n?n+' aliment'+(n>1?'s':''):'Aucun aliment ne correspond.';
}
function paint(b,on){
var t=b.querySelector('.az-add-t'),li=b.closest('.az-item'),nm=li.querySelector('.az-name');
nm=nm?nm.textContent.trim().toLowerCase():'';
b.setAttribute('aria-pressed',on?'true':'false');
if(t)t.textContent=on?'Ajouté ✓':'Ajouter';
b.setAttribute('aria-label','Ajouter '+nm+' à ma liste');
}
function toggle(b){
var li=b.closest('.az-item'),id=li.getAttribute('data-id'),o=load(),on=b.getAttribute('aria-pressed')!=='true';
if(on){
var nm=li.querySelector('.az-name'),d=li.querySelector('.az-b-d');
o[id]={n:nm?nm.textContent.trim():id,k:li.getAttribute('data-k'),d:d?d.textContent.trim():'',t:Date.now()};
}else delete o[id];
paint(b,on);save(o);
}
S.addEventListener('click',function(e){
var t=e.target,b;
if(!t.closest)return;
if((b=t.closest('.az-add'))&&S.contains(b)){toggle(b);return}
if((b=t.closest('.az-f'))&&S.contains(b)){
f=b.getAttribute('data-f')||'all';
B.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
expand();apply();return;
}
if((b=t.closest('.az-more'))&&S.contains(b)){expand();var fi=S.querySelector('.az-item:not(.az-hide) .az-add');if(fi){try{fi.focus()}catch(x){}}return}
if((b=t.closest('.az-index a.az-l'))&&S.contains(b)){
e.preventDefault();
if(b.getAttribute('aria-disabled')==='true')return;
var s=document.getElementById((b.getAttribute('href')||'').slice(1));
if(!s)return;
expand();
var h=s.querySelector('.az-lt'),r=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
try{s.scrollIntoView({behavior:r?'auto':'smooth',block:'start'})}catch(x){s.scrollIntoView()}
if(h){h.setAttribute('tabindex','-1');try{h.focus({preventScroll:true})}catch(x){h.focus()}}
}
});
if(Q)Q.addEventListener('input',function(){q=norm(Q.value);expand();apply()});
var o=load();
I.forEach(function(li){
var b=li.querySelector('.az-add');
if(b)paint(b,!!o[li.getAttribute('data-id')]);
});
apply();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
window.tpAz={init:init};
})();
