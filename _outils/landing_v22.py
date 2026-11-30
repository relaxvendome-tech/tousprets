# -*- coding: utf-8 -*-
"""landing_v22 : effet « wow » utile sur l'accueil (consensus Gemini, DeepSeek, Perplexity, Mistral). Idempotent.
1. « Votre kit 72 h en 10 secondes » : 4 compteurs (adultes, enfants, bébés, animaux) qui recalculent
   l'eau (6 L par personne, guide « Tous responsables »), les repas sans cuisson (3 par jour), et les besoins
   des bébés et des animaux, avec chiffres animés (coupés si prefers-reduced-motion).
2. Les 8 indispensables deviennent cochables (amélioration progressive : sans JS, la liste reste une liste de liens),
   jauge « x/8 déjà prêts », état gardé sur l'appareil (localStorage, rien n'est envoyé).
Lancé par redesign.py après landing_v21.py, avant app_v19.py.
Usage : python3 landing_v22.py /chemin/du/site"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
F = os.path.join(ROOT, 'index.html')

CALC = """<section class="v22-calc" id="v22-calc" aria-labelledby="v22T">
 <div class="v22-head"><p class="v22-kick">Simulateur gratuit</p><h2 id="v22T">Votre kit 72 h en 10 secondes</h2><p class="v22-sub">Indiquez qui vit chez vous : les quantités se calculent tout de suite.</p></div>
 <div class="v22-steps" role="group" aria-label="Composition du foyer">
  <div class="v22-st"><span class="v22-lab" id="v22l-a">Adultes</span><div class="v22-ctl"><button type="button" class="v22-b" data-k="a" data-d="-1" aria-label="Un adulte de moins">−</button><output class="v22-v" data-k="a" aria-labelledby="v22l-a">2</output><button type="button" class="v22-b" data-k="a" data-d="1" aria-label="Un adulte de plus">+</button></div></div>
  <div class="v22-st"><span class="v22-lab" id="v22l-e">Enfants</span><div class="v22-ctl"><button type="button" class="v22-b" data-k="e" data-d="-1" aria-label="Un enfant de moins">−</button><output class="v22-v" data-k="e" aria-labelledby="v22l-e">0</output><button type="button" class="v22-b" data-k="e" data-d="1" aria-label="Un enfant de plus">+</button></div></div>
  <div class="v22-st"><span class="v22-lab" id="v22l-b">Bébés</span><div class="v22-ctl"><button type="button" class="v22-b" data-k="b" data-d="-1" aria-label="Un bébé de moins">−</button><output class="v22-v" data-k="b" aria-labelledby="v22l-b">0</output><button type="button" class="v22-b" data-k="b" data-d="1" aria-label="Un bébé de plus">+</button></div></div>
  <div class="v22-st"><span class="v22-lab" id="v22l-p">Animaux</span><div class="v22-ctl"><button type="button" class="v22-b" data-k="p" data-d="-1" aria-label="Un animal de moins">−</button><output class="v22-v" data-k="p" aria-labelledby="v22l-p">0</output><button type="button" class="v22-b" data-k="p" data-d="1" aria-label="Un animal de plus">+</button></div></div>
 </div>
 <ul class="v22-res" role="list" aria-live="polite">
  <li><span class="v22-ic"><svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" > <path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z" /> </svg></span><span class="v22-big"><b data-r="eau">12</b> L</span><span class="v22-t">d'eau potable, soit 6 L par personne</span></li>
  <li><span class="v22-ic"><svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" > <path d="M2 12h20" /> <path d="M20 12v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8" /> <path d="m4 8 16-4" /> <path d="m8.86 6.78-.45-1.81a2 2 0 0 1 1.45-2.43l1.94-.48a2 2 0 0 1 2.43 1.46l.45 1.8" /> </svg></span><span class="v22-big"><b data-r="repas">18</b></span><span class="v22-t">repas sans cuisson, 3 par jour et par personne</span></li>
  <li><span class="v22-ic"><svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" > <path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z" /> <path d="m8.5 8.5 7 7" /> </svg></span><span class="v22-big"><b>3</b> j</span><span class="v22-t">de traitements et les copies des ordonnances</span></li>
  <li><span class="v22-ic"><svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" > <path d="M16.247 7.761a6 6 0 0 1 0 8.478" /> <path d="M19.075 4.933a10 10 0 0 1 0 14.134" /> <path d="M4.925 19.067a10 10 0 0 1 0-14.134" /> <path d="M7.753 16.239a6 6 0 0 1 0-8.478" /> <circle cx="12" cy="12" r="2" /> </svg></span><span class="v22-big"><b>1</b></span><span class="v22-t">radio à piles ou à manivelle, et une lampe avec piles</span></li>
  <li class="v22-opt" data-show="b" hidden><span class="v22-ic"><svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" > <path d="M10 16c.5.3 1.2.5 2 .5s1.5-.2 2-.5" /> <path d="M15 12h.01" /> <path d="M19.38 6.813A9 9 0 0 1 20.8 10.2a2 2 0 0 1 0 3.6 9 9 0 0 1-17.6 0 2 2 0 0 1 0-3.6A9 9 0 0 1 12 3c2 0 3.5 1.1 3.5 2.5s-.9 2.5-2 2.5c-.8 0-1.5-.4-1.5-1" /> <path d="M9 12h.01" /> </svg></span><span class="v22-big"><b data-r="bb">0</b></span><span class="v22-t">bébé(s) : lait infantile, eau et couches pour 3 jours</span></li>
  <li class="v22-opt" data-show="p" hidden><span class="v22-ic"><svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" > <circle cx="11" cy="4" r="2" /> <circle cx="18" cy="8" r="2" /> <circle cx="20" cy="16" r="2" /> <path d="M9 10a5 5 0 0 1 5 5v3.5a3.5 3.5 0 0 1-6.84 1.045Q6.52 17.48 4.46 16.84A3.5 3.5 0 0 1 5.5 10Z" /> </svg></span><span class="v22-big"><b data-r="pp">0</b></span><span class="v22-t">animal(aux) : eau, nourriture et laisse ou caisse pour 3 jours</span></li>
 </ul>
 <p class="v22-cta"><a class="lp-btn lp-btn1" href="#app-start" data-v14go="prep">Créer ma checklist complète</a><small>Gratuit, sans inscription, vos réponses restent sur votre appareil.</small></p>
</section>"""

JS = r"""<script id="v22-js">/* v22 : simulateur de foyer et indispensables cochables (_outils/landing_v22.py) */
(function(){
 var R=matchMedia('(prefers-reduced-motion: reduce)').matches, st={a:2,e:0,b:0,p:0}, max={a:12,e:12,b:6,p:10}, min={a:1,e:0,b:0,p:0};
 var calc=document.getElementById('v22-calc');
 function anim(el,to){var from=+el.textContent||0;if(R||from===to){el.textContent=to;return;}var t0=performance.now(),d=380;(function f(t){var k=Math.min(1,(t-t0)/d),e=1-Math.pow(1-k,3);el.textContent=Math.round(from+(to-from)*e);if(k<1)requestAnimationFrame(f);})(t0);}
 function draw(){
  if(!calc)return;var n=st.a+st.e+st.b;
  calc.querySelectorAll('output.v22-v').forEach(function(o){o.textContent=st[o.dataset.k];});
  calc.querySelectorAll('.v22-b').forEach(function(b){var k=b.dataset.k,d=+b.dataset.d;b.disabled=(d<0&&st[k]<=min[k])||(d>0&&st[k]>=max[k]);});
  anim(calc.querySelector('[data-r=eau]'),n*6);anim(calc.querySelector('[data-r=repas]'),(st.a+st.e)*9);
  anim(calc.querySelector('[data-r=bb]'),st.b);anim(calc.querySelector('[data-r=pp]'),st.p);
  calc.querySelectorAll('[data-show]').forEach(function(li){li.hidden=!st[li.dataset.show];});
 }
 if(calc){calc.addEventListener('click',function(e){var b=e.target.closest('.v22-b');if(!b||b.disabled)return;var k=b.dataset.k;st[k]=Math.max(min[k],Math.min(max[k],st[k]+ +b.dataset.d));
  b.classList.remove('v22-pop');void b.offsetWidth;b.classList.add('v22-pop');draw();});draw();}
 /* 8 indispensables cochables (la liste est plus bas dans la page : on attend le DOM) */
 function ess(){
 var ol=document.querySelector('ol.v15-ess');if(!ol||ol.classList.contains('v22-ess'))return;var K='tp_v22_ess',got={};try{got=JSON.parse(localStorage.getItem(K)||'{}')||{};}catch(e){}
 var lis=[].slice.call(ol.children),bar=document.createElement('div');bar.className='v22-prog';
 bar.innerHTML='<div class="v22-track" role="progressbar" aria-valuemin="0" aria-valuemax="'+lis.length+'" aria-label="Indispensables déjà prêts"><span></span></div><p class="v22-msg" aria-live="polite"></p>';
 ol.parentNode.insertBefore(bar,ol.nextSibling);
 function prog(){var c=0;lis.forEach(function(li,i){var on=!!got[i];li.classList.toggle('v22-ok',on);li.querySelector('.v22-tick').setAttribute('aria-pressed',on);if(on)c++;});
  var tr=bar.querySelector('.v22-track');tr.setAttribute('aria-valuenow',c);tr.querySelector('span').style.width=(c/lis.length*100)+'%';
  bar.querySelector('.v22-msg').textContent=c===lis.length?'Bravo, l’essentiel est prêt. Complétez avec la checklist détaillée de votre foyer.':c+' sur '+lis.length+' déjà prêts chez vous. Cochez ce que vous avez.';
  bar.classList.toggle('v22-full',c===lis.length);}
 lis.forEach(function(li,i){var nm=(li.querySelector('strong')||li).textContent.trim(),b=document.createElement('button');b.type='button';b.className='v22-tick';
  b.setAttribute('aria-label','J’ai déjà : '+nm);b.addEventListener('click',function(){got[i]=!got[i];try{localStorage.setItem(K,JSON.stringify(got));}catch(e){}prog();});li.insertBefore(b,li.firstChild);});
 ol.classList.add('v22-ess');prog();
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',ess);else ess();
})();
</script>"""

CSS = """<style id="v22-css">
.v22-calc{margin:20px 0 8px;padding:22px 18px;border-radius:20px;background:linear-gradient(160deg,#fff 0%,var(--teal-soft) 100%);border:1px solid var(--line);box-shadow:0 10px 30px -18px rgba(20,35,58,.45)}
.v22-kick{margin:0 0 4px;font-size:.78rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--gold)}
.v22-calc h2{margin:0;font-size:1.45rem;line-height:1.2;color:var(--text)}
.v22-sub{margin:6px 0 14px;color:var(--text-dim)}
.v22-steps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.v22-st{background:var(--bg-raised);border:1px solid var(--line);border-radius:14px;padding:10px 10px 8px;text-align:center}
.v22-lab{display:block;font-weight:700;font-size:.92rem;margin-bottom:6px}
.v22-ctl{display:flex;align-items:center;justify-content:space-between;gap:6px}
.v22-b{width:44px;height:44px;min-height:44px;border-radius:50%;border:2px solid var(--teal);background:#fff;color:var(--teal);font-size:1.4rem;font-weight:800;line-height:1;cursor:pointer;transition:transform .12s,background .12s}
.v22-b:hover{background:var(--teal-soft)}.v22-b:active{transform:scale(.92)}.v22-b:disabled{opacity:.35;cursor:default}
.v22-b:focus-visible,.v22-tick:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.v22-v{font-size:1.6rem;font-weight:800;min-width:2ch;color:var(--text);font-variant-numeric:tabular-nums}
.v22-res{list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:minmax(0,1fr);gap:8px}
.v22-res li[hidden]{display:none!important}.v22-res li{display:flex;align-items:center;gap:12px;background:var(--bg-raised);border-radius:14px;padding:10px 14px;border:1px solid var(--line)}
.v22-ic{display:inline-flex;align-items:center;justify-content:center;flex:0 0 40px;width:40px;height:40px;border-radius:12px;background:var(--teal-soft);color:var(--teal)}.v22-ic svg{width:22px;height:22px}.v22-big{font-size:1.5rem;font-weight:800;color:var(--teal);min-width:3.6ch;font-variant-numeric:tabular-nums;white-space:nowrap}
.v22-t{color:var(--text);line-height:1.35}
.v22-cta{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;margin:16px 0 0}.v22-cta small{color:var(--text-dim)}
.v22-pop{animation:v22pop .25s ease}@keyframes v22pop{50%{transform:scale(1.15)}}
.v22-ess li{display:flex;align-items:center;gap:8px}.v22-ess li>a{flex:1}
.v22-tick{flex:0 0 auto;width:30px;height:30px;min-height:30px;padding:0;border-radius:8px;border:2px solid var(--line);background:#fff;cursor:pointer;position:relative;transition:background .15s,border-color .15s}
.v22-tick::after{content:"";position:absolute;left:9px;top:4px;width:7px;height:13px;border:solid #fff;border-width:0 3px 3px 0;transform:rotate(45deg) scale(0);transition:transform .18s}
.v22-tick[aria-pressed="true"]{background:#2E7D4F;border-color:#2E7D4F}.v22-tick[aria-pressed="true"]::after{transform:rotate(45deg) scale(1)}
.v22-ess li.v22-ok>a{opacity:.78}
.v22-prog{margin:12px 0 4px}.v22-track{height:10px;border-radius:99px;background:var(--bg-soft);overflow:hidden}
.v22-track span{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,var(--teal),var(--gold));transition:width .4s ease}
.v22-full .v22-track span{background:#2E7D4F}.v22-msg{margin:6px 0 0;font-size:.95rem;color:var(--text-dim)}.v22-full .v22-msg{color:#2E7D4F;font-weight:700}
@media (min-width:640px){.v22-steps{grid-template-columns:repeat(4,minmax(0,1fr))}.v22-res{grid-template-columns:repeat(2,minmax(0,1fr))}.v22-calc{padding:28px 30px}}
@media (min-width:900px){html:not(.in-app):has(#screen-home.active) .v22-calc{width:min(1120px,calc(100vw - 64px));margin-left:calc((100% - min(1120px,100vw - 64px))/2)!important;box-sizing:border-box}}
@media (prefers-reduced-motion:reduce){.v22-b,.v22-tick,.v22-tick::after,.v22-track span{transition:none}.v22-pop{animation:none}}
:root[data-theme="dark"] .v22-calc{background:var(--bg-raised)}
</style>"""


def main():
    s = open(F, encoding='utf-8').read()
    o = s
    log = []
    if 'id="v22-calc"' in s:
        s2 = re.sub(r'<section class="v22-calc" id="v22-calc".*?</section>', lambda m: CALC, s, count=1, flags=re.S)
        if s2 != s:
            s = s2
            log.append('simulateur mis à jour')
    else:
        i = s.find('<ul class="v14-doors"')
        if i < 0:
            sys.exit('landing_v22 : ancre v14-doors introuvable')
        s = s[:i] + CALC + '\n' + s[i:]
        log.append('simulateur ajouté')
    if JS not in s:
        s = re.sub(r'<script id="v22-js">.*?</script>\n?', '', s, flags=re.S)
        i = s.find('id="v22-calc"')
        e = s.find('</section>', i) + len('</section>')
        s = s[:e] + '\n' + JS + s[e:]
    if CSS not in s:
        s = re.sub(r'<style id="v22-css">.*?</style>\n?', '', s, flags=re.S)
        s = s.replace('</head>', CSS + '\n</head>', 1)
    if s != o:
        open(F, 'w', encoding='utf-8').write(s)
        log.append('CSS/JS à jour')
    print('landing_v22 :', ', '.join(log) if log else 'rien à faire')


if __name__ == '__main__':
    main()
