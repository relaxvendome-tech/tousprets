# -*- coding: utf-8 -*-
"""calc_sources_v48 : sous le calculateur de l'accueil (#v22-calc), ajoute
1) un bouton « Imprimer ma liste » (liste à cocher sur papier, comme pretatenir.fr),
2) un encadré « D'où viennent ces quantités ? » qui distingue les repères officiels
   des estimations de la rédaction, avec la date de consultation (comme guidekitdesurvie.fr).
Idempotent. Usage : python3 calc_sources_v48.py /chemin/du/site"""
import os, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/tousprets"
ANCHOR = '</section><!--/v31-stock-->'

BLOCK = '''<div class="v48-src" id="v48-src">
<p class="v48-act"><button type="button" class="lp-btn v48-print">🖨️ Imprimer ma liste</button><small>Une liste à cocher sur papier, avec les quantités de votre foyer.</small></p>
<details class="v48-d"><summary>D’où viennent ces quantités ?</summary>
<ul>
<li><strong>Eau : 6 litres par personne pour 72 h</strong>, en bouteilles. Repère officiel du guide « Tous responsables » (SGDSN), repris sur <a href="https://www.info.gouv.fr/risques/se-preparer-a-une-situation-durgence" rel="noopener" target="_blank">info.gouv.fr</a>. Au-delà de 72 h, l’outil garde le même rythme, soit 2 litres par personne et par jour.</li>
<li><strong>Liste des objets</strong> (radio et lampe à piles, trousse de secours, médicaments, copies des papiers, double des clés, argent liquide) : guide « Tous responsables ».</li>
<li><strong>Nourriture, piles, hygiène</strong> : les autorités ne donnent pas de quantité. Les cibles affichées sont des <strong>estimations de la rédaction</strong> de Tous prêts, à adapter à vos habitudes.</li>
<li><strong>Entretien</strong> : vérifier le kit au moins une fois par an (info.gouv.fr), idéalement deux fois (guide « Tous responsables ») : dates de péremption et piles.</li>
</ul>
<p class="v48-date">Sources consultées le 7 décembre 2026. <a href="sources.html">Toutes nos sources</a></p>
</details>
</div>'''

CSS = '''<style id="v48-css">
.v48-src{margin:14px 0 0}
.v48-act{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 10px}
.v48-act small{color:var(--muted,#555)}
.v48-d{border:1px solid rgba(0,0,0,.12);border-radius:12px;padding:10px 14px;background:rgba(255,255,255,.6)}
.v48-d summary{cursor:pointer;font-weight:700}
.v48-d ul{margin:10px 0 6px;padding-left:1.2em}
.v48-d li{margin:0 0 6px}
.v48-date{font-size:.9em;color:var(--muted,#555);margin:6px 0 0}
#v48-pr{display:none}
@media print{
 html.v48-printing body>*:not(#v48-pr){display:none!important}
 html.v48-printing #v48-pr{display:block;font:12pt/1.4 system-ui,sans-serif;color:#000}
 #v48-pr h1{font-size:16pt;margin:0 0 4pt}
 #v48-pr h2{font-size:12pt;margin:10pt 0 2pt;border-bottom:1px solid #000}
 #v48-pr ul{list-style:none;padding:0;margin:0}
 #v48-pr li{padding:2pt 0;break-inside:avoid}
 #v48-pr .q{color:#333}
 #v48-pr footer{margin-top:12pt;font-size:9pt}
}
</style>'''

JS = '''<script id="v48-js">/* v48 : impression de la liste du calculateur (_outils/calc_sources_v48.py) */
(function(){
 var btn=document.querySelector('.v48-print'),calc=document.getElementById('v22-calc');if(!btn||!calc)return;
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
 function build(){
  var groups=[],cur=null;
  [].forEach.call(calc.querySelectorAll('.v31-row'),function(r){
   if(r.closest('[hidden]'))return;
   var d=r.closest('details'),g=d&&d.querySelector('.v31-dn')?d.querySelector('.v31-dn').textContent.trim():'Eau';
   if(!cur||cur.n!==g){cur={n:g,i:[]};groups.push(cur);}
   var n=r.querySelector('.name'),u=r.querySelector('.unit'),v=r.querySelector('.val');
   cur.i.push({n:n?n.textContent.trim():'',u:u?u.textContent.trim():'',v:v?v.textContent.trim():'0'});
  });
  var sum='';[].some.call(calc.querySelectorAll('p,span,div'),function(e){var t=e.textContent.trim();if(e.children.length<3&&/personnes?\\s·/.test(t)&&t.length<60){sum=t.replace(/^\\d+\\s*\\/\\s*\\d+\\s*·\\s*/,'');return true;}});
  var h='<h1>Mon kit d’urgence — Tous prêts</h1><p>'+esc(sum)+' · imprimé le '+new Date().toLocaleDateString('fr-FR')+'</p>';
  groups.forEach(function(g){h+='<h2>'+esc(g.n)+'</h2><ul>'+g.i.map(function(x){return '<li>☐ '+esc(x.n)+' <span class="q">— '+esc(x.u)+(x.v!=='0'?' · déjà : '+esc(x.v):'')+'</span></li>';}).join('')+'</ul>';});
  h+='<footer>Eau : 6 L par personne pour 72 h (guide « Tous responsables »). Autres quantités : estimations de la rédaction. Vérifiez le kit au moins une fois par an, idéalement deux. tousprets.fr — site citoyen indépendant, non officiel.</footer>';
  var box=document.getElementById('v48-pr');if(!box){box=document.createElement('div');box.id='v48-pr';document.body.appendChild(box);}
  box.innerHTML=h;
 }
 btn.addEventListener('click',function(){build();document.documentElement.classList.add('v48-printing');
  try{if(window.gc)gc('liste-imprimee');}catch(e){}
  window.print();});
 window.addEventListener('afterprint',function(){document.documentElement.classList.remove('v48-printing');});
})();
</script>'''

p = os.path.join(SITE, "index.html")
t = open(p, encoding="utf-8").read()
if 'id="v48-src"' not in t:
    assert t.count(ANCHOR) == 1, "ancre absente"
    i = t.index(ANCHOR) + len(ANCHOR)
    j = t.index("</p>", i) + 4          # après le <p class="v22-cta">
    t = t[:j] + "\n" + BLOCK + t[j:]
if 'id="v48-css"' not in t:
    t = t.replace("</head>", CSS + "\n</head>", 1)
if 'id="v48-js"' not in t:              # juste après l'encadré : survit à redesign.py
    k = t.index('id="v48-src"'); k = t.index("</details>\n</div>", k) + len("</details>\n</div>")
    t = t[:k] + "\n" + JS + t[k:]
open(p, "w", encoding="utf-8").write(t)
print("index.html : calculateur v48 en place")
