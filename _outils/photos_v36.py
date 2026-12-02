# -*- coding: utf-8 -*-
"""photos_v36 : remplace les dessins img/cards/<slug>.svg par des photos CC0 / domaine public pour 15 guides
(Wikimedia Commons, licences vérifiées par l'API Commons le 2/12/2026 ; aucune source américaine). Idempotent.
Sources : _outils/photos_v36/ (originaux 960 px + sel_v36.json). Alt : images_v17.json (« photos »), puis images_v17.py.
Usage : python3 photos_v36.py /chemin/du/site"""
import os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photos_v14 as base

ROOT = sys.argv[1] if len(sys.argv) > 1 else base.ROOT
base.ROOT = ROOT
base.P = os.path.join(ROOT, 'img', 'photos')
base.SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'photos_v36')
EXCLUS = set()  # les photos écartées (croix rouge, origine américaine, doublon) ont été retirées de sel_v36.json

def sel():
    s = json.load(open(os.path.join(base.SRC, 'sel_v36.json'), encoding='utf-8'))
    out = []
    for x in s:
        if x['k'] in EXCLUS:
            continue
        out.append({'k': x['k'], 'i': x['i'], 't': x['titre'], 'lic': x['licence'], 'ia': x.get('ia', False), 'by': re.sub(r'\s*\(talk.*$', '', (x.get('auteur') or '').strip()).strip()})
    return out

def pages(S):
    alts = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images_v17.json'), encoding='utf-8'))['photos']
    ks = [x['k'] for x in S]; n = 0
    for f in glob.glob(os.path.join(ROOT, '*.html')):
        s = open(f, encoding='utf-8').read(); u = s
        for k in ks:
            alt = alts.get(k, '').replace('"', '&quot;')
            u = re.sub(r'<figure class="hero-img"><img src="img/cards/%s\.svg" alt="[^"]*" width="960" height="540" fetchpriority="high"></figure>' % re.escape(k),
                       lambda m: '<figure class="hero-img">' + base.pic(k, ' alt="%s" width="960" height="540" fetchpriority="high"' % alt, '(min-width: 1000px) 960px, 100vw') + '</figure>', u)
            u = re.sub(r'<img src="img/cards/%s\.svg" alt="[^"]*"([^>]*)>' % re.escape(k),
                       lambda m: base.pic(k, ' alt=""' + m.group(1), '(min-width: 640px) 33vw, 50vw'), u)
        b = os.path.basename(f)[:-5]
        if b in ks:
            u = re.sub(r'(<meta (?:property|name)="(?:og|twitter):image" content=")https://tousprets\.fr/(?:og-image\.png|img/cards/[\w-]+\.svg)"',
                       r'\1https://tousprets.fr/img/photos/%s.jpg"' % b, u)
        if u != s:
            open(f, 'w', encoding='utf-8').write(u); n += 1
    return n

if __name__ == '__main__':
    S = sel()
    base.images(S); n = pages(S); base.credits([x for x in S if not x.get('ia')])
    p = os.path.join(base.P, 'credits.json'); c = json.load(open(p, encoding='utf-8')); have = {x['slug'] for x in c}
    for x in S:
        if x.get('ia'):
            c = [y for y in c if y['slug'] != x['k']]
            c.append({'slug': x['k'], 'titre': x['t'], 'auteur': x['by'], 'licence': x['lic'], 'source': 'illustration générée par IA', 'page': ''})
    json.dump(c, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('photos_v36 :', len(S), 'photos ;', n, 'pages modifiées')
