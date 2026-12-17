# -*- coding: utf-8 -*-
"""v73 : la recherche de l'appli couvre tous les guides du site, hors ligne.

Avant : l'écran « Bons réflexes » de l'appli ne cherchait que dans ses fiches internes
(une trentaine de questions-réponses). Les ~380 guides du site, pourtant déjà enregistrés
sur l'appareil par le service worker (cache « tous-prets-guides »), étaient introuvables
depuis l'appli.

Après : la recherche interroge aussi search-index.json (lui-même hors ligne), affiche les
guides trouvés sous les fiches internes et propose un accès au catalogue complet.

Usage : python3 _outils/app_guides_v73.py [/chemin/du/site]
"""
import hashlib, json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
JSON_F = os.path.join(ROOT, 'app-v19.json')
INDEX_F = os.path.join(ROOT, 'index.html')
CSS_F = os.path.join(ROOT, 'accueil.css')
SW_F = os.path.join(ROOT, 'sw.js')
MARK = '/* === v73'

NEW_JS = r'''
/* === v73 : la recherche de l'appli couvre aussi tous les guides du site (hors ligne) === */
var TP73 = { list:null, loading:null, seq:0 };
function tp73Load(){
  if (TP73.list) return Promise.resolve(TP73.list);
  if (!TP73.loading) TP73.loading = fetch('search-index.json')
    .then(function(r){ return r.ok ? r.json() : []; })
    .then(function(j){
      TP73.list = (Array.isArray(j) ? j : [])
        .filter(function(p){ return p && p.u && /\.html$/.test(p.u); })
        .map(function(p){
          return { u:p.u, t:p.t || p.u, d:p.d || '', c:p.c || 'Guide',
                   h:normalizeSearch(' ' + [p.t, p.d, p.k, p.c].join(' ') + ' '),
                   ht:normalizeSearch(' ' + (p.t || '') + ' ') };
        });
      return TP73.list;
    })
    .catch(function(){ TP73.loading = null; return []; });
  return TP73.loading;
}
function tp73Card(href, title, sub){
  var a = document.createElement('a');
  a.className = 'guide-item tp73-link';
  a.href = href;
  var q = document.createElement('div'); q.className = 'guide-q';
  var box = document.createElement('div'); box.className = 'tp73-box';
  var t = document.createElement('span'); t.textContent = title;
  box.appendChild(t);
  var s = null;
  if (sub !== null){ s = document.createElement('div'); s.className = 'tp73-sub'; s.textContent = sub || ''; box.appendChild(s); }
  var ch = document.createElement('span'); ch.className = 'chevron'; ch.textContent = '\u203a';
  q.appendChild(box); q.appendChild(ch); a.appendChild(q);
  a._sub = s;
  return a;
}
function tp73Item(p){
  var a = tp73Card(p.u, p.t, p.d);
  var cat = document.createElement('div'); cat.className = 'search-hit-cat'; cat.textContent = p.c;
  var box = a.querySelector('.tp73-box');
  box.insertBefore(cat, box.firstChild);
  return a;
}
/* Carte permanente vers le catalogue complet, sous les fiches internes. */
function tp73All(el){
  var a = tp73Card('tous-les-guides.html', '\ud83d\udcda Tous les guides du site',
                   'Enregistr\u00e9s sur votre appareil : consultables m\u00eame sans r\u00e9seau.');
  a.className += ' tp73-all';
  el.appendChild(a);
  tp73Load().then(function(list){
    if (a._sub && list && list.length) a._sub.textContent = list.length + ' guides enregistr\u00e9s sur votre appareil, consultables m\u00eame sans r\u00e9seau.';
  });
}
/* Résultats du site, ajoutés sous les fiches internes. */
function tp73Render(holder, query, inAppHits){
  var toks = normalizeSearch(query).trim().split(/\s+/).filter(Boolean);
  if (!toks.length) return;
  tp73Load().then(function(list){
    if (holder.getAttribute('data-seq') !== String(TP73.seq)) return;
    var hit = function(p, pre){
      for (var i = 0; i < toks.length; i++) if (p.h.indexOf(pre + toks[i]) === -1) return false;
      return true;
    };
    /* d'abord les d\u00e9buts de mots (\u00ab tique \u00bb ne doit pas sortir \u00ab colique \u00bb), sinon repli sur le mot n'importe o\u00f9 */
    var found = list.filter(function(p){ return hit(p, ' '); });
    if (!found.length) found = list.filter(function(p){ return hit(p, ''); });
    /* classement : le plus de mots cherch\u00e9s dans le titre, puis le titre le plus court */
    var score = function(p){ var n = 0; for (var i = 0; i < toks.length; i++) if (p.ht.indexOf(' ' + toks[i]) !== -1) n++; return n; };
    found.sort(function(a, b){ return score(b) - score(a) || a.t.length - b.t.length; });
    if (!found.length){
      if (!inAppHits) holder.innerHTML = '<div class="no-results">Aucun r\u00e9sultat \u2014 essayez un autre mot-cl\u00e9 (eau, froid, incendie, coupure...).</div>';
      return;
    }
    var h = document.createElement('p');
    h.className = 'v14-hint';
    h.textContent = found.length > 12
      ? found.length + ' guides du site \u2014 les 12 plus proches, hors ligne'
      : found.length + ' guide' + (found.length > 1 ? 's' : '') + ' du site, hors ligne';
    holder.appendChild(h);
    found.slice(0, 12).forEach(function(p){ holder.appendChild(tp73Item(p)); });
    if (found.length > 12) holder.appendChild(tp73Card('tous-les-guides.html', 'Voir les ' + found.length + ' guides \u203a', null));
  });
}
'''

NEW_RUN = r'''function runGuideSearch(query){
  const el = document.getElementById('guideContent');
  el.innerHTML = '';
  const q = normalizeSearch(query.trim());
  let hits = 0;
  Object.keys(GUIDES).forEach(catKey=>{
    GUIDES[catKey].items.forEach(entry=>{
      const haystack = normalizeSearch(entry.q + ' ' + entry.a.join(' '));
      if(haystack.includes(q)){
        hits++;
        const node = buildGuideItemEl(entry, GUIDES[catKey].label);
        node.classList.add('open');
        el.appendChild(node);
      }
    });
  });
  const holder = document.createElement('div');
  holder.setAttribute('data-seq', String(++TP73.seq));
  el.appendChild(holder);
  tp73Render(holder, query, hits);
}'''

OLD_RUN_RE = re.compile(r'function runGuideSearch\(query\)\{.*?\n\}\n', re.S)

CSS = '''
/* ===== v73 : guides du site dans la recherche de l'appli (_outils/app_guides_v73.py) ===== */
.tp73-link{display:block;text-decoration:none;color:inherit;}
.tp73-link:hover{border-color:var(--teal);}
.tp73-link .guide-q{align-items:flex-start;}
.tp73-box{flex:1;min-width:0;}
.tp73-sub{font-size:14px;font-weight:400;color:var(--text-dim);line-height:1.5;margin-top:4px;}
.tp73-all{margin-top:14px;}
/* /v73 */
'''


def main():
    data = json.load(open(JSON_F, encoding='utf-8'))
    t = data['js'][0]['t']
    if MARK in t:
        print('app-v19.json : v73 déjà présent, on recalcule seulement le hash')
    else:
        if not OLD_RUN_RE.search(t):
            sys.exit('ERREUR : runGuideSearch introuvable dans app-v19.json')
        t = OLD_RUN_RE.sub(lambda m: NEW_JS + '\n' + NEW_RUN + '\n', t, count=1)
        # carte « tous les guides » sous la liste par défaut
        old = ("function renderGuideContent(){\n  const el = document.getElementById('guideContent');\n"
               "  el.innerHTML = '';\n  GUIDES[activeGuide].items.forEach(entry=>{\n"
               "    el.appendChild(buildGuideItemEl(entry, null));\n  });\n}")
        if old not in t:
            sys.exit('ERREUR : renderGuideContent introuvable (forme inattendue)')
        t = t.replace(old, old[:-1] + "  tp73All(el); /* v73 */\n}", 1)
        data['js'][0]['t'] = t

    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    h = hashlib.md5(payload.encode('utf-8')).hexdigest()[:10]
    open(JSON_F, 'w', encoding='utf-8').write(payload)

    s = open(INDEX_F, encoding='utf-8').read()
    s2 = re.sub(r"app-v19\.json\?v=[0-9a-f]+", 'app-v19.json?v=' + h, s)
    if s2 == s:
        sys.exit('ERREUR : hash app-v19.json introuvable dans index.html')
    open(INDEX_F, 'w', encoding='utf-8').write(s2)

    c = open(CSS_F, encoding='utf-8').read()
    if '.tp73-link' not in c:
        open(CSS_F, 'w', encoding='utf-8').write(c.rstrip('\n') + '\n' + CSS)

    w = open(SW_F, encoding='utf-8').read()
    m = re.search(r"CACHE_VERSION = 'tous-prets-v(\d+)'", w)
    if m:
        n = int(m.group(1)) + 1
        w = w.replace(m.group(0), "CACHE_VERSION = 'tous-prets-v%d'" % n, 1)
        open(SW_F, 'w', encoding='utf-8').write(w)
        print('service worker : cache v%d' % n)
    print('OK — app-v19.json?v=' + h)


if __name__ == '__main__':
    main()
