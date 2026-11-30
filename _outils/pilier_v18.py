# -*- coding: utf-8 -*-
"""pilier_v18 : maillage contextuel vers les 3 pages piliers (idempotent, lancé par redesign.py).
Ajoute à la fin du bloc « L'essentiel » de chaque guide une phrase avec un lien vers :
  - kit-de-survie-72h.html            (« kit de survie 72h »)
  - ./ (accueil)                       (« kit d'urgence 72h »)
  - kit-urgence-72h-gouvernement.html  (« kit de survie du gouvernement »)
La cible et la formulation varient d'une page à l'autre (choix stable par page).
Usage : python3 pilier_v18.py /chemin/du/site"""
import os, re, sys, glob, hashlib

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
MARK = 'v18-pilier'
EXCLUS = {'index', 'kit-de-survie-72h', 'kit-urgence-72h-gouvernement', 'pourquoi', 'sources', 'charte-editoriale',
          'licence-visuels', 'mentions-legales', 'privacy', 'aide-application', '404', 'hors-ligne', 'offline'}

PHRASES = [
    ('kit-de-survie-72h.html', 'Pour ne pas être pris au dépourvu, préparez à l\'avance votre <a href="kit-de-survie-72h.html">kit de survie 72h</a> : eau, nourriture, lampe, radio et papiers, de quoi tenir trois jours.'),
    ('kit-de-survie-72h.html', 'Le plus efficace reste d\'avoir déjà chez soi <a href="kit-de-survie-72h.html">la liste complète du kit de survie 72h</a>, réunie dans un sac facile à attraper.'),
    ('./', 'Tout est plus simple avec un <a href="./">kit d\'urgence 72h</a> prêt à la maison : cochez la liste gratuite, même hors ligne.'),
    ('./', 'Avant la prochaine alerte, prenez dix minutes pour <a href="./">préparer votre kit d\'urgence 72h</a> avec la checklist gratuite.'),
    ('kit-urgence-72h-gouvernement.html', 'Le <a href="kit-urgence-72h-gouvernement.html">kit de survie recommandé par le gouvernement</a> sert justement à tenir 72 heures en autonomie.'),
    ('kit-urgence-72h-gouvernement.html', 'Les autorités conseillent à chaque foyer de préparer un <a href="kit-urgence-72h-gouvernement.html">kit d\'urgence 72h, comme le recommande le gouvernement</a>.'),
]


def choix(slug):
    return PHRASES[int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(PHRASES)]


def main():
    n = 0
    for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        slug = os.path.basename(p)[:-5]
        if slug in EXCLUS:
            continue
        s = open(p, encoding='utf-8').read()
        if 'noindex' in s[:4000]:
            continue
        cible, phrase = choix(slug)
        bloc = '<p class="%s">%s</p>' % (MARK, phrase)
        base = re.sub(r'\n?<p class="%s">.*?</p>' % MARK, '', s, flags=re.S)
        m = re.search(r'(<section class="essentiel"[^>]*>.*?)(</section>)', base, re.S)
        if m:
            t = base[:m.end(1)] + bloc + base[m.end(1):]
        else:
            m = re.search(r'<section id="faq"', base)
            if not m:
                continue
            t = base[:m.start()] + bloc + '\n' + base[m.start():]
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            n += 1
    print('pilier_v18 : %d pages reliées aux pages piliers' % n)


if __name__ == '__main__':
    main()
