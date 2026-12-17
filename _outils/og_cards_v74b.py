# -*- coding: utf-8 -*-
"""og_cards_v74b : branche la carte de partage sur les pages qui empruntaient l'image d'un autre guide.

Ne touche qu'aux pages dont l'image de partage est le disjoncteur (image d'un autre guide) ou
l'image générique du site. Les pages illustrées par une photo en rapport avec leur sujet sont
laissées telles quelles.

Usage : python3 _outils/og_cards_v74b.py
"""
import html as H, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BASE = 'https://tousprets.fr/'
EMPRUNTS = ('disjoncteur-saute-panne-electrique.jpg', 'og-image.png')
idx = {x['u'][:-5]: x for x in json.load(open(os.path.join(ROOT, 'search-index.json'), encoding='utf-8'))}

faits, ignores = [], []
for f in sorted(os.listdir(os.path.join(ROOT, 'img/og'))):
    slug = f[:-4]
    p = os.path.join(ROOT, slug + '.html')
    s = open(p, encoding='utf-8').read()
    m = re.search(r'property="og:image" content="([^"]+)"', s)
    if not m or m.group(1).rsplit('/', 1)[1] not in EMPRUNTS:
        ignores.append(slug); continue
    vieille = m.group(1)
    nom = vieille.rsplit('/', 1)[1]
    neuve = BASE + 'img/og/' + slug + '.jpg'
    titre = H.unescape(idx[slug]['t']).strip()
    # 1. toutes les URL de l'image empruntée (og:image, JSON-LD url et contentUrl)
    s = s.replace(vieille, neuve)
    # 2. l'image affichée dans la page, le cas échéant
    s = re.sub(r'<img src="(?:\./)?img/photos/(?:\d+/)?' + re.escape(nom.rsplit('.', 1)[0]) + r'\.\w+"[^>]*>',
               '<img src="img/og/%s.jpg" alt="%s" width="1200" height="630" fetchpriority="high" decoding="async">'
               % (slug, H.escape(titre, quote=True)), s)
    s = re.sub(r'(?:\./)?img/photos/(?:\d+/)?' + re.escape(nom.rsplit('.', 1)[0]) + r'\.webp',
               'img/og/%s.jpg' % slug, s)
    # 3. dimensions et crédits de l'ImageObject
    s = re.sub(r'("contentUrl": "[^"]*img/og/' + slug + r'\.jpg", )"width": \d+, "height": \d+',
               r'\g<1>"width": 1200, "height": 630', s)
    s = re.sub(r'("url": "[^"]*img/og/' + slug + r'\.jpg".{0,400}?)"caption": "[^"]*"',
               lambda mm: mm.group(1) + '"caption": "%s"' % H.escape(titre, quote=True), s, flags=re.S)
    s = s.replace('"creditText": "Tous prêts (illustration générée par IA)"', '"creditText": "Tous prêts"')
    open(p, 'w', encoding='utf-8').write(s)
    faits.append(slug)

for slug in ignores:
    os.remove(os.path.join(ROOT, 'img/og', slug + '.jpg'))
print('%d pages branchées sur leur carte ; %d laissées avec leur photo (%s)' % (len(faits), len(ignores), ', '.join(ignores)))
