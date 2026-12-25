#!/usr/bin/env python3
"""webp_picture.py : sert la version WebP des photos (environ 45 % plus légère) quand elle existe.
Enveloppe chaque <img src="img/photos/SLUG.jpg" …> qui n'est pas déjà dans un <picture> avec source WebP :
<picture><source srcset="img/photos/SLUG.webp" type="image/webp"><img …></picture>.
Le JPG reste en repli (vieux navigateurs, images de partage). Idempotent. Appelé par metadonnees.py.
Usage : python3 _outils/webp_picture.py [page.html …]"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
IMG = re.compile(r'<img src="img/photos/([^"/]+)\.jpg"[^>]*>')


def corriger(s):
    out, pos = [], 0
    for m in IMG.finditer(s):
        avant = s[max(0, m.start() - 160):m.start()]
        webp = os.path.join(ROOT, 'img', 'photos', m.group(1) + '.webp')
        deja = re.search(r'<source[^>]*\.webp"[^>]*>\s*$', avant)
        if deja or not os.path.exists(webp):
            continue
        out.append(s[pos:m.start()])
        out.append(f'<picture><source srcset="img/photos/{m.group(1)}.webp" type="image/webp">{m.group(0)}</picture>')
        pos = m.end()
    out.append(s[pos:])
    return ''.join(out)


if __name__ == '__main__':
    fichiers = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, '*.html')))
    n = 0
    for f in fichiers:
        t = open(f, encoding='utf-8').read()
        u = corriger(t)
        if u != t:
            open(f, 'w', encoding='utf-8').write(u)
            n += 1
    print(f'{n} page(s) modifiée(s)')
