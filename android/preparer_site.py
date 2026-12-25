"""Copie allégée du site dans l'appli Android : seulement ce qu'un écran de l'appli affiche, ouvre ou charge.
Usage : python3 android/preparer_site.py site-src android/app/src/main/assets/site      (Pillow 11.3 ou plus, avec AVIF)

- Toutes les pages .html sont gardées. Le reste n'entre que si une page, un style, un script ou un JSON embarqué le cite.
- Images en simple téléchargement (<a download> : infographies HD à imprimer, logos de presse) : laissées sur le site.
  L'appli ouvre alors le navigateur (MainActivity.handleUrl). Les PDF, eux, restent embarqués.
- Une seule version de chaque photo, 960 px. Santé, secours, enfants, personnes fragiles, feu et gaz : WebP, lisible par tous les
  téléphones. Autres guides : AVIF, moitié moins lourd à netteté égale (WebView 89, mars 2021, ou plus récent ; sinon la photo est
  remplacée par sa description).
- Retiré des pages : JSON-LD, balises de partage, statistiques, service worker. Le lien canonique reste : le bouton Partager s'en sert.
"""
import collections, html, io, json, os, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import unquote
from PIL import Image, features

SANTE = {'medical', 'blessures', 'secours', 'enfants', 'vulnerables'}  # rubriques de _outils/catalogue.json
DANGER = re.compile(r'\b(?:feu|feux|incendie|gaz|monoxyde|electrocution)\b')      # gestes de secours rangés dans d'autres rubriques
JAMAIS = {'sw.js', 'count.js', 'manifest.json', 'cache-manifest.json', 'favicon.ico'}
TEXTE = ('.html', '.css', '.js', '.json', '.svg')
CHEMIN = re.compile(r'[\w\-./%~]+\.(?:html|css|json|js|svg|webp|jpe?g|png|gif|avif|pdf|woff2?|csv)(?![\w])', re.I)
PHOTO = re.compile(r'img/photos/(?:\d+/)?([\w\-.]+)\.(?:webp|jpe?g)\b', re.I)
# Photo illisible par un vieux téléphone : sa description la remplace, sans cadre vide
SECOURS = ("<script>addEventListener('error',function(e){var i=e.target,f,p;if(!i||i.tagName!=='IMG')return;i.style.display='none';f=i.closest('figure');"
           "if(f&&i.alt){p=document.createElement('p');p.textContent='Photo : '+i.alt;f.parentNode.insertBefore(p,f);f.style.display='none'}},true)</script>")


def alleger(t):
    """Retire d'une page ce qui ne sert qu'au site public."""
    t = re.sub(r'<script[^>]*data-goatcounter=[^>]*></script>', '', t)
    if 'data-goatcounter=' in t: sys.exit('statistiques encore présentes')
    t = re.sub(r'<script[^>]*application/ld\+json[^>]*>.*?</script>\s*', '', t, flags=re.S)
    t = re.sub(r'<meta\s+(?:property="(?:og|article):|name="twitter:)[^>]*>\s*', '', t)
    t = re.sub(r'<link\s[^>]*rel="(?:manifest|icon|apple-touch-icon|alternate)"[^>]*>\s*', '', t)
    def une_image(m):                                                   # <picture> : une seule version, la source WebP pleine taille
        s = re.findall(r'srcset="([^"]+)"', m.group(0)); i = re.search(r'<img\b[^>]*>', m.group(0))
        if not s or not i: return m.group(0)
        f = s[0].split(',')[-1].strip().split()[0]
        return re.sub(r'\bsrc="[^"]*"', 'src="%s"' % f, i.group(0), count=1)
    t = re.sub(r'<picture\b[^>]*>.*?</picture>', une_image, t, flags=re.S)
    return t.replace('</head>', SECOURS + '</head>', 1)


def cites(t, f, S):
    """Fichiers du site cités par un texte."""
    t = html.unescape(t).replace('\\/', '/')
    if f.endswith('.html'):                                             # téléchargement d'image : reste en ligne
        t = re.sub(r'<a\b(?=[^>]*\sdownload\b)[^>]*href="[^"]+\.(?:png|jpe?g|webp|svg)"[^>]*>', '', t)
        t = re.sub(r'<link\s[^>]*rel="canonical"[^>]*>', '', t)
    out = set()
    for x in {m.group(0) for m in CHEMIN.finditer(t)}:
        u = unquote(x); k = u.find('tousprets.fr/')
        for c in ([u[k + 13:]] if k >= 0 else []) + [re.sub(r'^(?:\.?/)+', '', u), os.path.normpath(os.path.join(os.path.dirname(f), u))]:
            if c in S: out.add(c); break
    return out


def photo(a):
    src, base, sante = a
    j = os.path.join(src, 'img/photos', base)
    f = next(j + e for e in ('.jpg', '.jpeg', '.webp') if os.path.exists(j + e))   # la photo d'origine est la plus nette
    im = Image.open(f).convert('RGB')
    if im.width > 960: im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    if sante: im.save(b, 'WEBP', quality=60, method=6)
    else: im.save(b, 'AVIF', quality=44, speed=4)
    return base, 'webp' if sante else 'avif', b.getvalue()


def main(src, dst):
    if not features.check('avif'): sys.exit('Pillow sans AVIF : pip install "pillow>=11.3"')
    S = set()
    for d, ds, fs in os.walk(src):
        ds[:] = [x for x in ds if x[0] not in '._']
        S |= {os.path.relpath(os.path.join(d, x), src) for x in fs if x[0] not in '._'}
    S -= JAMAIS
    lire = lambda f: open(os.path.join(src, f), encoding='utf-8').read()
    pages = sorted(f for f in S if f.endswith('.html') and '/' not in f)
    T = {f: alleger(lire(f)) for f in pages}
    garde, file = set(pages) | {f for f in S if '/' not in f and f.endswith('LICENSE')}, collections.deque(pages)  # licences de jsQR et qrcode
    while file:                                                         # de proche en proche
        f = file.popleft()
        if f not in T and f.endswith(TEXTE): T[f] = lire(f)
        for c in cites(T.get(f, ''), f, S) - garde: garde.add(c); file.append(c)
    cat = json.load(open(os.path.join(src, '_outils/catalogue.json'), encoding='utf-8'))['pages']
    sante = {m.group(1) for f in pages if cat.get(f, {}).get('rubrique') in SANTE or DANGER.search(f.replace('-', ' '))
             for x in re.findall(r'<figure\b.*?</figure>', T[f], re.S) for m in PHOTO.finditer(x)}
    photos = {m.group(1) for f in garde if (m := PHOTO.fullmatch(f))}
    shutil.rmtree(dst, ignore_errors=True)
    def ecrire(f, d):
        p = os.path.join(dst, f); os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'wb') as h: h.write(d)
    fmt = {}
    with ProcessPoolExecutor() as ex:
        for base, e, d in ex.map(photo, [(src, b, b in sante) for b in sorted(photos)], chunksize=4): fmt[base] = e; ecrire('img/photos/%s.%s' % (base, e), d)
    for f in sorted(garde):
        if PHOTO.fullmatch(f): continue
        if f in T: ecrire(f, PHOTO.sub(lambda m: 'img/photos/%s.%s' % (m.group(1), fmt[m.group(1)]) if m.group(1) in fmt else m.group(0), T[f]).encode('utf-8'))
        else: ecrire(f, open(os.path.join(src, f), 'rb').read())
    manque = [(f, x) for f in pages for x in re.findall(r'<img[^>]+src="((?!https?:|data:)[^"\'+]+)"', open(os.path.join(dst, f), encoding='utf-8').read())
              if not os.path.exists(os.path.join(dst, x.split('?')[0]))]
    for f, x in manque[:20]: print('image absente', f, x)
    taille = lambda e='': sum(os.path.getsize(os.path.join(a, x)) for a, _, b in os.walk(dst) for x in b if x.endswith(e)) / 1e6
    print('%d pages, %.1f Mo dont %d photos : %d WebP de santé et de secours (%.1f Mo), %d AVIF (%.1f Mo) ; %d image(s) absente(s)'
          % (len(pages), taille(), len(photos), len(sante & photos), taille('.webp'), len(photos - sante), taille('.avif'), len(manque)))
    print('laissés sur le site :', ', '.join(sorted(f for f in S - garde if not f.startswith('img/') and '/' not in f))[:900])
    return 1 if manque or len(pages) < 400 else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:3]))
