# -*- coding: utf-8 -*-
"""landing_v24 : répertoire des aliments de A à Z + calculateur relié à l'appli (10 agents, idempotent).
1. Section « Les aliments de A à Z pour votre réserve » (HTML indexable, 164 aliments depuis aliments_az.json) :
   recherche instantanée, filtres, index alphabétique collant, vue compacte, « Ajouter » → localStorage tp_aliments_v1.
2. Calculateur (v22) : chaque besoin devient un lien vers l'écran utile de l'appli ; au clic, le foyer est écrit
   dans profiles_v1 (nombre de personnes) et tp_needs_v1 (bébé, enfants, animaux, fusion sans écrasement) AVANT le
   démarrage de l'appli (écouteurs en capture enregistrés avant le chargeur v19).
3. Appli (script placé après le script principal : app_v19 le range dans app-v19.json) : bloc « Ma liste (répertoire
   A à Z) » dans l'écran Stock, avec retrait, synchronisé avec l'accueil.
Lancé par redesign.py après landing_v23.py, avant app_v19.py.
Usage : python3 landing_v24.py /chemin/du/site"""
import os, re, sys, json, html, unicodedata

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(ROOT, 'index.html')
DATA = json.load(open(os.path.join(HERE, 'aliments_az.json'), encoding='utf-8'))
AZ_CSS = open(os.path.join(HERE, 'aliments_az.css'), encoding='utf-8').read()
AZ_JS = open(os.path.join(HERE, 'aliments_az.js'), encoding='utf-8').read()
COMPACT = 8


def norm(s):
    return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', norm(s)).strip('-')


def section():
    e = html.escape
    items = sorted(DATA, key=lambda x: norm(x['n']))
    letters = {}
    for it in items:
        letters.setdefault(norm(it['n'])[0].upper(), []).append(it)
    idx = ''.join(('<a class="az-l" href="#az-%s">%s</a>' % (L, L)) if L in letters else
                  '<span class="az-l az-off" aria-hidden="true">%s</span>' % L for L in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    rank, secs = 0, []
    for L in sorted(letters):
        lis, all_x = [], True
        for it in letters[L]:
            rank += 1
            x = rank > COMPACT
            all_x = all_x and x
            badge = ('<span class="az-b az-b-sans">Sans cuisson</span>' if it['k'] == 'sans'
                     else '<span class="az-b az-b-rechaud">Réchaud nécessaire</span>')
            lis.append('<li class="az-item%s" data-id="%s" data-c="%s" data-k="%s"><div class="az-txt"><span class="az-name">%s</span>'
                       '<span class="az-s">%s</span></div><div class="az-meta">%s<span class="az-b az-b-d">%s</span></div>'
                       '<button type="button" class="az-add" aria-pressed="false"><span class="az-add-t">Ajouter</span></button></li>'
                       % (' az-x' if x else '', slug(it['n']), it['c'], it['k'], e(it['n']), e(it['s']),
                          badge, e(it['d'])))
        secs.append('<section class="az-letter%s" id="az-%s" aria-labelledby="az-%s-t"><h3 id="az-%s-t" class="az-lt">%s</h3><ul class="az-ul" role="list">%s</ul></section>'
                    % (' az-x' if all_x else '', L, L, L, L, ''.join(lis)))
    return ('<section class="az" id="aliments" aria-labelledby="azT">'
            '<div class="az-head"><p class="az-kick">Répertoire</p><h2 id="azT">Les aliments de A à Z pour votre réserve</h2>'
            '<p class="az-sub">Des aliments du quotidien, faciles à trouver en supermarché et qui se consomment par rotation : '
            'mangez les plus anciens, rachetez-les au fur et à mesure. Ajoutez ceux que vous gardez chez vous à votre liste.</p>'
            '<p class="stock-warn" role="note" style="margin:12px 0 0;padding:12px 14px;border:3px solid #c62828;border-radius:10px;background:#fdecea;color:#b71c1c;font-weight:800;font-size:1.05em;text-align:center;line-height:1.4">⚠️ N’achetez que ce que vous aimez et avez l’habitude de manger !</p></div>'
            '<div class="az-tools" role="search"><label for="azQ" class="az-lab">Rechercher un aliment</label>'
            '<input id="azQ" class="az-q" type="search" placeholder="thon, compote, riz…" autocomplete="off" enterkeyhint="search">'
            '<div class="az-filters" role="group" aria-label="Filtrer les aliments">'
            '<button type="button" class="az-f" data-f="all" aria-pressed="true">Tous</button>'
            '<button type="button" class="az-f" data-f="sans" aria-pressed="false">Prêts à manger</button>'
            '<button type="button" class="az-f" data-f="petitdej" aria-pressed="false">Petit-déjeuner et goûter</button>'
            '<button type="button" class="az-f" data-f="proteines" aria-pressed="false">Protéines et plats</button></div></div>'
            '<nav class="az-index" aria-label="Index alphabétique">%s</nav><p class="az-count" aria-live="polite"></p>'
            '<div class="az-list az-compact" id="aliments-liste">%s</div>'
            '<button type="button" class="az-more" aria-expanded="false" aria-controls="aliments-liste">Voir les %d aliments de A à Z</button>'
            '<p class="az-note">Durées indicatives pour un produit non ouvert : fiez-vous toujours à la date imprimée sur l’emballage. '
            'Les aliments marqués « Réchaud nécessaire » demandent de l’eau chaude ou une cuisson.</p></section>'
            % (idx, ''.join(secs), len(items)))


GLUE_CSS = """.az .az-hide{display:none!important}
#aliments .az-index{display:grid!important;grid-template-columns:repeat(13,1fr);gap:2px;overflow:visible;flex-wrap:initial}
#aliments .az-index .az-l{min-width:0;min-height:30px;padding:0;display:flex;align-items:center;justify-content:center}
#aliments .az-lt:focus,#aliments .az-lt:focus-visible{outline:none}
.az-letter{scroll-margin-top:96px}
@media (min-width:760px){#aliments .az-index{grid-template-columns:repeat(26,1fr)}.az-letter{scroll-margin-top:72px}}
.v22-res a.v22-go{display:flex;align-items:center;gap:12px;color:inherit;text-decoration:none;width:100%}
.v22-res li:has(a.v22-go):hover{border-color:var(--teal)}
.v22-res a.v22-go:focus-visible{outline:3px solid var(--gold);outline-offset:4px;border-radius:12px}
.v22-res .v22-arrow{margin-left:auto;color:var(--teal);font-weight:800}
@media (min-width:900px){html:not(.in-app):has(#screen-home.active) #aliments{width:min(1120px,calc(100vw - 64px));margin-left:calc((100% - min(1120px,100vw - 64px))/2)!important;box-sizing:border-box}}"""

# Vitrine : synchronisation foyer → appli, et resynchronisation du répertoire quand l'appli retire un aliment
GLUE_JS = r"""(function(){
 function cnt(k){var o=document.querySelector('#v22-calc output.v22-v[data-k="'+k+'"]');return o?(+o.textContent||0):0;}
 function syncFoyer(){try{
  var a=cnt('a'),e=cnt('e'),b=cnt('b'),p=cnt('p'),n=Math.max(1,Math.min(50,a+e+b));
  var pr=[];try{pr=JSON.parse(localStorage.getItem('profiles_v1')||'[]');}catch(x){pr=[];}
  var vide=!Array.isArray(pr)||pr.every(function(o){return !o||typeof o!=='object'||!Object.keys(o).length;});
  if(vide)localStorage.setItem('profiles_v1',JSON.stringify(Array.from({length:n},function(){return {};})));
  var nd={};try{nd=JSON.parse(localStorage.getItem('tp_needs_v1')||'{}')||{};if(Array.isArray(nd))nd={};}catch(x){nd={};}
  if(e)nd.kids=true;if(b)nd.baby=true;if(p)nd.pets=true;
  localStorage.setItem('tp_needs_v1',JSON.stringify(nd));localStorage.setItem('tp_welcome_done','1');
  if(document.documentElement.classList.contains('tp-app-on')){var h=(this&&this.getAttribute&&this.getAttribute('href'))||'#screen-prep';location.replace(location.pathname+'?foyer='+Date.now()+h);return true;}
 }catch(x){}return false;}
 function hit(ev){var g=ev.target&&ev.target.closest&&ev.target.closest('.v22-go');if(!g)return;if(ev.type==='keydown'&&ev.key!=='Enter'&&ev.key!==' ')return;if(syncFoyer.call(g)){ev.preventDefault();ev.stopImmediatePropagation();}}
 ['pointerdown','keydown','click'].forEach(function(t){document.addEventListener(t,hit,true);});
 window.tpAzSync=function(list){try{document.dispatchEvent(new CustomEvent('tp-az',{detail:list}));}catch(x){}};
 document.addEventListener('tp-az-app',function(){var o={};try{o=JSON.parse(localStorage.getItem('tp_aliments_v1')||'{}')||{};}catch(x){}
  [].forEach.call(document.querySelectorAll('#aliments .az-item'),function(li){var b=li.querySelector('.az-add'),on=!!o[li.getAttribute('data-id')],t=b.querySelector('.az-add-t'),nm=li.querySelector('.az-name').textContent.trim().toLowerCase();
   b.setAttribute('aria-pressed',on);t.textContent=on?'Ajouté ✓':'Ajouter';b.setAttribute('aria-label','Ajouter '+nm+' à ma liste');});});
})();"""

# Appli : bloc « Ma liste » dans l'écran Stock (rangé dans app-v19.json par app_v19)
APP_JS = r"""<script id="v24-app">/* v24 : aliments ajoutés depuis le répertoire A à Z (_outils/landing_v24.py) */
(function(){
 var K='tp_aliments_v1';
 function load(){try{var o=JSON.parse(localStorage.getItem(K)||'{}');return o&&typeof o==='object'&&!Array.isArray(o)?o:{};}catch(e){return {};}}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
 function render(){
  var host=document.getElementById('screen-stock');if(!host)return;
  var box=document.getElementById('v24-mine');
  if(!box){box=document.createElement('section');box.id='v24-mine';box.className='v24-mine';box.setAttribute('aria-labelledby','v24-mine-t');
   var anchor=document.getElementById('foodCategories');if(anchor&&anchor.parentNode)anchor.parentNode.insertBefore(box,anchor);else host.appendChild(box);}
  var o=load(),ids=Object.keys(o).sort(function(a,b){return String(o[a].n).localeCompare(String(o[b].n),'fr');});
  box.innerHTML='<h3 id="v24-mine-t">Ma liste (répertoire A à Z)</h3>'+(ids.length?'<p class="v24-sub">'+ids.length+' aliment'+(ids.length>1?'s':'')+' choisi'+(ids.length>1?'s':'')+' sur l’accueil. Consommez-les par rotation.</p><ul class="v24-ul" role="list">'+
   ids.map(function(id){var x=o[id];return '<li><span class="v24-n">'+esc(x.n)+'</span><span class="v24-b">'+(x.k==='rechaud'?'Réchaud nécessaire':'Sans cuisson')+(x.d?' · '+esc(x.d):'')+'</span><button type="button" class="v24-rm" data-id="'+esc(id)+'" aria-label="Retirer '+esc(String(x.n).toLowerCase())+' de ma liste">Retirer</button></li>';}).join('')+'</ul>'
   :'<p class="v24-sub">Aucun aliment pour l’instant.</p>')+'<p><a class="v24-go" href="./#aliments">Parcourir les aliments de A à Z</a></p>';
 }
 document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('.v24-rm');
  if(b){var o=load();delete o[b.getAttribute('data-id')];try{localStorage.setItem(K,JSON.stringify(o));}catch(x){}render();try{document.dispatchEvent(new CustomEvent('tp-az-app'));}catch(x){}return;}
  var g=e.target.closest&&e.target.closest('.v24-go');
  if(g){e.preventDefault();try{if(typeof showScreen==='function')showScreen('home');}catch(x){}var s=document.getElementById('aliments');if(s){var az=s.querySelector('.az-more');if(az&&az.getAttribute('aria-expanded')!=='true')az.click();setTimeout(function(){s.scrollIntoView({block:'start'});},60);}}
 });
 document.addEventListener('tp-az',render);window.addEventListener('storage',function(e){if(e.key===K)render();});
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',render);else render();
})();
</script>"""
APP_CSS = """.v24-mine{margin:0 0 18px;padding:16px;border:1px solid var(--line);border-radius:12px;background:var(--bg-raised)}
.v24-mine h3{margin:0 0 4px;font-size:1.05rem}.v24-sub{margin:0 0 10px;color:var(--text-dim);font-size:.95rem}
.v24-ul{list-style:none;margin:0 0 10px;padding:0;display:grid;gap:6px}
.v24-ul li{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;padding:8px 10px;border:1px solid var(--line);border-radius:8px}
.v24-n{font-weight:700}.v24-b{color:var(--text-dim);font-size:.9rem}
.v24-rm{margin-left:auto;min-height:44px;padding:0 14px;border:1px solid var(--line);border-radius:8px;background:var(--bg-raised);color:var(--text);cursor:pointer}
.v24-rm:focus-visible,.v24-go:focus-visible{outline:3px solid var(--gold);outline-offset:2px}.v24-go{color:var(--teal);font-weight:700}"""

LINKS = {'eau': '#screen-stock', 'repas': '#screen-stock', 'med': '#screen-scenarios', 'radio': '#screen-scenarios', 'bb': '#screen-profils', 'pp': '#screen-profils'}


def link_calc(s):
    """Rend chaque ligne de résultat du calculateur cliquable (classe v22-go)."""
    a = s.find('<ul class="v22-res"'); e = s.find('</ul>', a)
    if a < 0 or 'v22-go' in s[a:e]:
        return s
    ul = s[a:e]
    keys = ['eau', 'repas', 'med', 'radio', 'bb', 'pp']
    out, i = [], 0
    for m in re.finditer(r'(<li[^>]*>)(.*?)(</li>)', ul, re.S):
        k = keys[i] if i < len(keys) else 'repas'; i += 1
        out.append(m.group(1) + '<a class="v22-go" href="%s">%s<span class="v22-arrow" aria-hidden="true">→</span></a>' % (LINKS[k], m.group(2)) + m.group(3))
    head = ul[:ul.find('<li')]
    return s[:a] + head + ''.join(out) + s[e:]


def main():
    s = open(F, encoding='utf-8').read()
    o = s
    # 1. section A-Z (régénérée à chaque passage) après le bloc « en bref »
    # tout le bloc (section, doublons éventuels, scripts v24/v25) jusqu'au marqueur
    s = re.sub(r'\n?<section class="az" id="aliments".*?<!--/az-->', '', s, flags=re.S)
    s = re.sub(r'<script id="v24-js">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('<!--/az-->', '')
    sec = section() + '<!--/az-->'
    i = s.find('<section class="v15-bref"')
    j = s.find('<div id="v30-home">')
    if i >= 0:
        e = s.find('</section>', i) + len('</section>')
        s = s[:e] + '\n' + sec + s[e:]
    elif j >= 0:  # v30 : accueil opérationnel ; accueil_v30.py retire la section A-Z et garde les scripts
        s = s[:j] + sec + '\n' + s[j:]
    else:
        sys.exit('landing_v24 : bloc en bref introuvable')
    # 2. calculateur cliquable (CTA compris)
    s = link_calc(s)
    s = s.replace('<a class="lp-btn lp-btn1" href="#app-start" data-v14go="prep">Créer ma checklist complète</a>',
                  '<a class="lp-btn lp-btn1 v22-go" href="#app-start" data-v14go="prep">Créer ma checklist complète</a>')
    # 3. CSS + JS vitrine (avant le chargeur v19, donc écouteurs en capture prioritaires)
    css = '<style id="v24-css">' + AZ_CSS + '\n' + GLUE_CSS + '\n' + APP_CSS + '</style>'
    s = re.sub(r'<style id="v24-css">.*?</style>\n?', '', s, flags=re.S).replace('</head>', css + '\n</head>', 1)
    js = '<script id="v24-js">' + AZ_JS + '\n' + GLUE_JS + '</script>'
    s = re.sub(r'<script id="v24-js">.*?</script>\n?', '', s, flags=re.S)
    k = s.find('<!--/az-->')
    s = s[:k] + js + s[k:]
    # 4. script appli juste avant </body> (après le script principal : rangé dans app-v19.json par app_v19)
    s = re.sub(r'<script id="v24-app">.*?</script>\n?', '', s, flags=re.S)
    b = s.rfind('</body>')
    s = s[:b] + APP_JS + '\n' + s[b:]
    if s != o:
        open(F, 'w', encoding='utf-8').write(s)
    print('landing_v24 : %d aliments, %s' % (len(DATA), 'mis à jour' if s != o else 'rien à faire'))


if __name__ == '__main__':
    main()
