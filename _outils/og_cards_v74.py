# -*- coding: utf-8 -*-
"""og_cards_v74 : image de partage propre à chaque guide (1200x630, JPG).

Problème : les guides sans photo héritaient de l'image d'un autre guide. Partagé sur un
réseau ou dans une messagerie, un guide sur les tiques affichait un disjoncteur.

Solution : une carte sobre aux couleurs du site, portant le titre du guide et sa rubrique.
Aucune ressource extérieure, aucune photo sous licence.

Usage : python3 _outils/og_cards_v74.py [slug ...]   (sans argument : tous les guides sans image propre)
"""
import json, os, re, sys, html as H
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'img/og')
FD = '/usr/share/fonts/opentype/inter/'
W, Hh = 1200, 630
BLEU, FONCE = (30, 79, 140), (15, 36, 64)
CLAIR, OR = (158, 194, 240), (217, 168, 92)
RUBRIQUES = {'kit': "Kit d'urgence 72 h", 'naturels': 'Catastrophes naturelles',
             'technologiques': 'Risques technologiques', 'pannes': 'Pannes et coupures',
             'secours': 'Premiers secours', 'blessures': 'Accidents et blessures',
             'medical': 'Urgences médicales', 'enfants': 'Bébés et enfants',
             'vulnerables': 'Personnes vulnérables', 'maison': 'Sécurité de la maison',
             'eau': 'Eau et hygiène', 'alimentation': 'Stock alimentaire',
             'energie': 'Énergie et chauffage', 'apres': 'Après une catastrophe',
             'outremer': 'Outre-mer', 'alerte': 'Alerte et information'}


def police(nom, taille):
    return ImageFont.truetype(FD + nom, taille)


def fond():
    """Dégradé diagonal du bleu de marque, avec les cercles translucides de la charte."""
    im = Image.new('RGB', (W, Hh))
    px = im.load()
    for y in range(Hh):
        for x in range(0, W, 4):
            t = (x / W + y / Hh) / 2
            c = tuple(int(BLEU[i] + (FONCE[i] - BLEU[i]) * t) for i in range(3))
            for dx in range(4):
                if x + dx < W: px[x + dx, y] = c
    voile = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(voile)
    d.ellipse([W - 300, -260, W + 300, 340], fill=(255, 255, 255, 16))
    d.ellipse([-180, Hh - 200, 240, Hh + 220], fill=(255, 255, 255, 14))
    return Image.alpha_composite(im.convert('RGBA'), voile).convert('RGB')


def lignes(d, texte, fonte, large, maxi):
    mots, out, cur = texte.split(), [], ''
    for m in mots:
        essai = (cur + ' ' + m).strip()
        if d.textlength(essai, font=fonte) <= large or not cur:
            cur = essai
        else:
            out.append(cur); cur = m
        if len(out) == maxi: break
    if cur and len(out) < maxi: out.append(cur)
    if len(out) == maxi and len(' '.join(out)) < len(texte) - 1:
        while out and d.textlength(out[-1] + ' ...', font=fonte) > large:
            out[-1] = out[-1].rsplit(' ', 1)[0]
        out[-1] += ' ...'
    return out


def carte(titre, rubrique, chemin):
    im = fond()
    d = ImageDraw.Draw(im)
    # marque
    logo = Image.open(os.path.join(ROOT, 'icon-512.png')).convert('RGBA').resize((76, 76), Image.LANCZOS)
    im.paste(logo, (72, 62), logo)
    d.text((166, 72), 'TOUS PRÊTS', font=police('Inter-Bold.otf', 30), fill=(255, 255, 255))
    d.text((167, 110), 'tousprets.fr', font=police('Inter-Regular.otf', 24), fill=CLAIR)
    # rubrique
    y = 232
    if rubrique:
        f = police('Inter-SemiBold.otf', 25)
        d.rectangle([72, y + 4, 78, y + 32], fill=OR)
        d.text((98, y), rubrique.upper(), font=f, fill=OR)
        y += 54
    # titre : la taille s'adapte pour tenir en 3 lignes
    for taille, maxi in ((60, 3), (54, 3), (48, 4), (42, 4)):
        f = police('Inter-Bold.otf', taille)
        ls = lignes(d, titre, f, W - 144, maxi)
        if not any(l.endswith(' ...') for l in ls): break
    for l in ls:
        d.text((72, y), l, font=f, fill=(255, 255, 255))
        y += int(taille * 1.28)
    # pied
    d.text((72, Hh - 76), 'Guide gratuit · consultable hors ligne · sans compte',
           font=police('Inter-Regular.otf', 25), fill=CLAIR)
    im.save(chemin, 'JPEG', quality=86, optimize=True, progressive=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    idx = {x['u'][:-5]: x for x in json.load(open(os.path.join(ROOT, 'search-index.json'), encoding='utf-8'))}
    slugs = sys.argv[1:]
    if not slugs:
        slugs = []
        for s, e in idx.items():
            p = os.path.join(ROOT, s + '.html')
            if not os.path.exists(p): continue
            m = re.search(r'property="og:image" content="[^"]*/([^"/]+)"', open(p, encoding='utf-8').read(4000))
            nom = m.group(1).rsplit('.', 1)[0] if m else ''
            propre = nom in (s, s + '-illustration') or nom.startswith(s)
            if m and not propre and e.get('s'):
                slugs.append(s)
    for s in slugs:
        e = idx.get(s)
        if not e: print('inconnu :', s); continue
        titre = H.unescape(e['t']).strip()
        carte(titre, RUBRIQUES.get(e.get('s'), ''), os.path.join(OUT, s + '.jpg'))
    print('%d cartes dans img/og/' % len(slugs))
    return slugs


if __name__ == '__main__':
    main()
