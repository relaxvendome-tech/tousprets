#!/usr/bin/env python3
"""grandes_images.py [DOSSIER_ORIGINAUX] : version 1280 × 720 de l'illustration de chaque guide, pour Google Discover et les partages.
Google recommande au moins 1 200 pixels de large (developers.google.com/search/docs/appearance/google-discover) ; les photos du site en font 960.
Cette version n'est pas affichée dans la page : le lecteur garde l'image légère, et l'appli Android ne l'embarque pas.
Part de l'original s'il est dans DOSSIER_ORIGINAUX (SLUG.jpg ou .png, 1 280 pixels au moins), sinon agrandit la photo du site. Idempotent.
Ensuite : balises_images.py, puis metadonnees.py (og:image, twitter:image et JSON-LD prennent img/large quand le fichier existe)."""
import glob, hashlib, json, os, re, sys
from PIL import Image, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
ETAT = '_outils/grandes_images.json'
HERO = re.compile(r'<figure[^>]*class="hero-img[^>]*>.*?</figure>', re.S)


def main():
    dos = sys.argv[1] if len(sys.argv) > 1 else None
    etat = json.load(open(ETAT, encoding='utf-8')) if os.path.exists(ETAT) else {}
    utiles = set(); n = natives = 0
    os.makedirs('img/large', exist_ok=True)
    for f in glob.glob('*.html'):
        t = open(f, encoding='utf-8').read(); h = HERO.search(t, max(t.find('<main'), 0))
        m = h and re.search(r'src="img/photos/([^"/]+)\.jpg"', h.group(0))
        if m: utiles.add(m.group(1))
    for s in sorted(utiles):
        im = Image.open('img/photos/%s.jpg' % s).convert('RGB'); cle = hashlib.sha1(im.tobytes()).hexdigest()[:16]
        o = dos and next((p for p in (os.path.join(dos, s.removesuffix('-guide') + e) for e in ('.jpg', '.png')) if os.path.exists(p)), None)
        out = 'img/large/%s.jpg' % s
        if etat.get(s, '').startswith(cle) and os.path.exists(out) and not (o and not etat[s].endswith('natif')): continue
        natif = False
        if o:
            g = Image.open(o).convert('RGB'); w, h = g.size; g = g.crop((8, 6, w - 8, h - 6)); w, h = g.size; k = int(w * 9 / 16)
            g = g.crop((0, (h - k) // 2, w, (h - k) // 2 + k)) if k < h else g.crop(((w - int(h * 16 / 9)) // 2, 0, (w - int(h * 16 / 9)) // 2 + int(h * 16 / 9), h))
            if g.size[0] >= 1280: im = g.resize((1280, 720), Image.LANCZOS); natif = True
        if not natif: im = im.resize((1280, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 55, 2))
        im.save(out, quality=80, optimize=True, progressive=True); etat[s] = cle + (' natif' if natif else ' agrandi'); n += 1; natives += natif
    for p in glob.glob('img/large/*.jpg'):
        s = os.path.basename(p)[:-4]
        if s not in utiles: os.remove(p); etat.pop(s, None)
    json.dump(etat, open(ETAT, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print('%d grande(s) image(s) créée(s), dont %d depuis un original ; %d au total' % (n, natives, len(utiles)))


main()
