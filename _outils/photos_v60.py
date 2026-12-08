# -*- coding: utf-8 -*-
"""photos_v60 : une vraie photo (Wikimedia Commons, licence libre vérifiée par l'API Commons le 8/12/2026,
aucune source institutionnelle américaine) pour chaque guide qui n'en avait pas, avec texte alternatif
descriptif + mot-clé, ImageObject dans le JSON-LD de l'article, og:image / twitter:image et crédit visible.
Les images sont servies par upload.wikimedia.org (miniature 960 px) ; le service worker les garde hors ligne.
Sélection et alt : photos_v60.tsv (slug, fichier Commons, hauteur, licence, auteur, alt). Idempotent.
Usage : python3 _outils/photos_v60.py"""
import os, re, json, hashlib, html
from urllib.parse import quote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'photos_v60.tsv')
LIC_URL = {
    'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/deed.fr',
    'Public domain': 'https://commons.wikimedia.org/wiki/Commons:Domaine_public',
}

def lic_url(l):
    if l in LIC_URL: return LIC_URL[l]
    m = re.match(r'CC (BY(?:-SA)?) ([\d.]+)', l)
    return 'https://creativecommons.org/licenses/%s/%s/deed.fr' % (m.group(1).lower(), m.group(2)) if m else ''

def thumb(title, w=960):
    name = title.replace(' ', '_')
    h = hashlib.md5(name.encode('utf-8')).hexdigest()
    q = quote(name, safe='')
    ext = '.png' if name.lower().endswith('.png') else ''
    return 'https://upload.wikimedia.org/wikipedia/commons/thumb/%s/%s/%s/%dpx-%s%s' % (h[0], h[:2], q, w, q, ext and '')

def page(title):
    return 'https://commons.wikimedia.org/wiki/File:' + quote(title.replace(' ', '_'), safe='')

def load():
    out = {}
    for l in open(TSV, encoding='utf-8').read().strip().split('\n'):
        s, t, hh, lic, by, alt = l.split('\t')
        out[s] = dict(t=t, h=int(hh), lic=lic, by=by, alt=alt, u=thumb(t), u480=thumb(t, 500), pg=page(t), lu=lic_url(lic))
    return out

def esc(x): return html.escape(x, quote=True)

def figure(p, hero=True):
    cred = 'Photo : %s, <a href="%s" rel="nofollow noopener">%s</a>, via <a href="%s" rel="nofollow noopener">Wikimedia Commons</a>' % (
        esc(p['by']), esc(p['lu']), esc(p['lic']), esc(p['pg']))
    return ('<figure class="hero-img guide-photo"><img src="%s" alt="%s" width="960" height="%d"%s decoding="async" referrerpolicy="no-referrer">'
            '<figcaption class="photo-credit">%s</figcaption></figure>') % (
        esc(p['u']), esc(p['alt']), p['h'], ' fetchpriority="high"' if hero else ' loading="lazy"', cred)

def imgobj(p):
    return {"@type": "ImageObject", "url": p['u'], "contentUrl": p['u'], "width": 960, "height": p['h'],
            "caption": p['alt'], "creditText": p['by'], "license": p['lu'], "acquireLicensePage": p['pg'],
            "creator": {"@type": "Person", "name": p['by']}, "copyrightNotice": p['by']}

def set_ld(t, p):
    def rep(m):
        try: d = json.loads(m.group(1))
        except Exception: return m.group(0)
        nodes = d.get('@graph', [d]) if isinstance(d, dict) else d
        ch = False
        for n in nodes:
            if isinstance(n, dict) and n.get('@type') in ('Article', 'MedicalWebPage', 'HowTo', 'WebPage', 'TechArticle'):
                n['image'] = imgobj(p); ch = True
        return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False) if ch else m.group(0)
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, t, count=1, flags=re.S)

def set_meta(t, p):
    u = esc(p['u'])
    t = re.sub(r'(<meta property="og:image" content=")[^"]*(")', r'\g<1>%s\2' % u, t)
    t = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")', r'\g<1>%s\2' % u, t)
    if 'property="og:image:alt"' not in t and 'property="og:image"' in t:
        t = re.sub(r'(<meta property="og:image" content="[^"]*">)', r'\1<meta property="og:image:alt" content="%s">' % esc(p['alt']), t, count=1)
    return t

def apply_guides(P):
    n = 0
    for s, p in P.items():
        if s.startswith('R-'): continue
        f = os.path.join(ROOT, s + '.html'); t = open(f, encoding='utf-8').read(); u = t
        fig = figure(p)
        if 'guide-photo' in t:
            t = re.sub(r'<figure class="hero-img guide-photo">.*?</figure>', lambda m: fig, t, count=1, flags=re.S)
        elif re.search(r'<figure class="hero-img"><img src="img/cards/[^"]+\.svg"[^>]*></figure>', t):
            t = re.sub(r'<figure class="hero-img"><img src="img/cards/[^"]+\.svg"[^>]*></figure>', lambda m: fig, t, count=1)
        else:
            i = t.find('<p class="lead">')
            m = re.compile(r'</div></div>\s*<div class="wrap">').search(t, i)
            t = t[:m.end()] + fig + t[m.end():]
        t = set_ld(t, p); t = set_meta(t, p)
        if t != u: open(f, 'w', encoding='utf-8').write(t); n += 1
    return n

if __name__ == '__main__':
    P = load()
    print('photos_v60 :', apply_guides(P), 'guides illustrés')

def apply_cards(P):
    """Cartes et vignettes des autres pages : le dessin img/cards/<slug>.svg devient la photo du guide."""
    import glob
    n = 0
    for f in glob.glob(os.path.join(ROOT, '*.html')):
        t = open(f, encoding='utf-8').read(); u = t
        def rep(m):
            k = m.group(1)
            if k not in P or k.startswith('R-'): return m.group(0)
            q = P[k]; attrs = re.sub(r'\s(?:width|height|alt|src)="[^"]*"', '', m.group(2))
            hero = 'fetchpriority' in attrs
            return '<img src="%s" alt="%s" width="%d" height="%d"%s referrerpolicy="no-referrer">' % (
                esc(q['u'] if hero else q['u480']), esc(q['alt']), 960 if hero else 500, q['h'] if hero else round(q['h'] * 500 / 960), attrs.rstrip())
        t = re.sub(r'<img src="img/cards/([\w-]+)\.svg"([^>]*)>', rep, t)
        if t != u: open(f, 'w', encoding='utf-8').write(t); n += 1
    return n

if __name__ == '__main__':
    print('cartes :', apply_cards(load()), 'pages')
