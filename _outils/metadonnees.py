#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""metadonnees : aligne les métadonnées de chaque page sur ce que la page affiche réellement. Idempotent, relançable.

- Article / CollectionPage : author et publisher = l'entité unique https://tousprets.fr/#org
- Article.image, og:image, twitter:image = l'illustration principale affichée (en grand format si img/large existe), avec sa vraie licence
  (img/photos/credits.json) : une image générée n'est jamais créditée à un photographe, et inversement
- mention visible sous l'illustration principale (« Illustration générée par IA » ou crédit photo)
- isBasedOn « Tous responsables » retiré quand la page ne cite pas ce guide
- pages de santé : limite éditoriale visible (pas de relecture par un professionnel de santé)
- liens internes relatifs (les liens « /page.html » ne marchent pas dans l'appli Android)
Usage : python3 _outils/metadonnees.py [--verifie]"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import espaces
import webp_picture

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
B = 'https://tousprets.fr/'
ORG = {"@type": "Organization", "@id": B + "#org", "name": "Tous prêts", "url": B}
PUB = dict(ORG, logo={"@type": "ImageObject", "url": B + "icon-512.png", "width": 512, "height": 512})
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
HERO = re.compile(r'<figure[^>]*class="hero-img[^>]*>.*?</figure>', re.S)
SANTE = {'secours', 'blessures', 'medical', 'enfants'}
SANTE_PLUS = {'monoxyde-de-carbone-detecteur.html', 'accident-nucleaire-iode.html', 'brulure-chimique-peau-yeux.html',
              'insuline-conservation-sans-refrigerateur.html', 'interruption-oxygene-medical-respirateur.html',
              'dialyse-interruption-soins-urgence.html', 'appareil-apnee-sommeil-ppc-coupure-courant.html',
              'rupture-traitement-maladie-chronique.html', 'medicaments-traitement-crise.html', 'grossesse-preparation-kit-urgence.html',
              'botulisme-conserves-maison-prevention.html', 'cueillette-plantes-champignons-intoxication.html',
              'leptospirose-inondation-outre-mer.html', 'paludisme-guyane-prevention-urgence.html', 'dengue-chikungunya-outre-mer.html',
              'ciguatera-intoxication-poisson-tropical.html', 'canicule-que-faire.html', 'cyberattaque-dangers-vie-sante.html'} | {x + '.html' for x in '''
anticoagulants-blessure-saignement alzheimer-desorientation-crise-domicile autisme-troubles-cognitifs-evacuation-crise chute-personne-agee-que-faire
escarres-prevention-personne-alitee medicaments-automedication-sans-medecin patient-haut-risque-vital-enedis-ars personne-agee-confusion-aigue-delirium
pharmacie-fermee-ordonnance-renouvellement sevrage-medicaments-alcool-risques stomie-materiel-soins-situation-crise temperature-logement-froid-personne-agee
aide-domicile-interruption-crise algues-vertes-danger-plage grippe-aviaire-oiseaux-morts-basse-cour fortes-chaleurs-travail
intoxication-alimentaire-rappel-produits reserves-alimentaires-allergies-regimes-specifiques alimentation-equilibree-reserves-longue-duree radon-maison-risque
amiante-debris-toiture-sinistre-que-faire rechaud-camping-barbecue-risques-interieur foule-mouvement-panique-ecrasement pollution-air-pic-pollution-que-faire
chlordecone-antilles-prevention sargasses-risques-sante crise-humanitaire-eau-hygiene-cholera cyanobacteries-baignade-chien-danger
eau-contamination-chimique-metaux legionelles-eau-chaude-apres-absence eau-puits-source-potabilite-risques protections-hygiene-menstruelle-crise
sante-sans-internet-ordonnances-ameli soutien-psychologique-apres-catastrophe'''.split()}  # guides de santé rangés dans une autre rubrique
LIMITE = ('<p class="limite-ed">Fiche d’information générale, rédigée à partir des sources citées et non relue par un professionnel de santé. '
          'Elle ne remplace ni un avis médical, ni une formation aux premiers secours. <a href="charte-editoriale.html#limites">Nos limites</a></p>')

credits = {c['slug']: c for c in json.load(open(os.path.join(ROOT, 'img/photos/credits.json'), encoding='utf-8'))}
catalogue = json.load(open(os.path.join(ROOT, '_outils/catalogue.json'), encoding='utf-8'))['pages']

def taille(p):
    from PIL import Image
    return Image.open(os.path.join(ROOT, p)).size

def credit(slug, page):
    """(est_ia, texte visible, champs schema.org)"""
    c = credits.get(slug)
    if c is None and page.get('visuel') == 'graphique': c = {'licence': 'graphique'}
    if c is None: return None
    if c['licence'] == 'graphique':
        return False, '', {"creditText": "Tous prêts", "creator": ORG, "copyrightNotice": "© Tous prêts", "license": B + "licence-visuels.html", "acquireLicensePage": B + "licence-visuels.html"}
    if 'IA' in c['licence']:
        return True, 'Illustration générée par IA. Tous droits réservés.', {
            "creditText": "Tous prêts (illustration générée par IA)", "creator": ORG, "copyrightNotice": "© Tous prêts", "license": B + "licence-visuels.html", "acquireLicensePage": B + "licence-visuels.html"}
    lic = {'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/', 'CC0 1.0': 'https://creativecommons.org/publicdomain/zero/1.0/',
           'Public domain': 'https://creativecommons.org/publicdomain/mark/1.0/'}[c['licence']]
    nom = 'domaine public' if c['licence'] == 'Public domain' else 'CC0'
    return False, 'Photo : %s (%s, %s).' % (c['auteur'], c['source'], nom), {
        "creditText": "%s (%s, %s)" % (c['auteur'], c['source'], nom), "creator": {"@type": "Organization", "name": c['source']} if c['auteur'] == 'auteur non précisé' else {"@type": "Person", "name": c['auteur']}, "license": lic, "acquireLicensePage": c['page']}

def noeuds(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from noeuds(v)
    elif isinstance(o, list):
        for v in o: yield from noeuds(v)

def texte(t):
    m = t[t.find('<main'):t.find('</main>')]
    return html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style|nav).*?</\1>', ' ', m, flags=re.S)))

def meta(t, attr, nom, val):
    v = html.escape(html.unescape(val), quote=True)
    return re.sub(r'(<meta %s="%s" content=")[^"]*' % (attr, nom), lambda m: m.group(1) + v, t)

def traiter(f, t, alertes):
    page = catalogue.get(f, {})
    t = t.replace('href="/#', 'href="./#')
    t = re.sub(r'(<a\b[^>]*\bhref=")/(?=[a-z0-9-]+\.html)', r'\1', t)
    main = t.find('<main'); h = HERO.search(t, main) if main >= 0 else None
    img = None
    if h:
        tag = re.search(r'<img[^>]*>', h.group(0)).group(0)
        src = re.search(r'src="([^"]+)"', tag).group(1); alt = html.unescape(re.search(r'alt="([^"]*)"', tag).group(1))
        if not src.endswith('.svg'):
            slug = os.path.splitext(os.path.basename(src))[0]
            c = credit(slug, page)
            if c is None: alertes.append('%s : illustration sans crédit dans credits.json (%s)' % (f, src))
            else:
                g = 'img/large/%s.jpg' % slug  # version 1280 × 720 pour Google Discover (grandes_images.py), si elle existe
                if os.path.exists(os.path.join(ROOT, g)): src = g
                w, hh = taille(src)
                img = dict({"@type": "ImageObject", "url": B + src, "contentUrl": B + src, "width": w, "height": hh, "caption": alt}, **c[2])
                fig = h.group(0)
                if c[1]:
                    cap = '<figcaption class="photo-credit">%s</figcaption>' % html.escape(c[1], quote=False)
                    fig = re.sub(r'<figcaption.*?</figcaption>', cap, fig, flags=re.S) if '<figcaption' in fig else fig.replace('</figure>', cap + '</figure>')
                t = t[:h.start()] + fig + t[h.end():]
                t = meta(t, 'property', 'og:image', B + src); t = meta(t, 'name', 'twitter:image', B + src)
                t = meta(t, 'property', 'og:image:alt', alt); t = meta(t, 'name', 'twitter:image:alt', alt)
                if 'property="og:image:width"' not in t:
                    t = re.sub(r'(<meta property="og:image" content="[^"]*">)', r'\1<meta property="og:image:width" content=""><meta property="og:image:height" content="">', t, count=1)
                t = meta(t, 'property', 'og:image:width', str(w)); t = meta(t, 'property', 'og:image:height', str(hh))
    corps = texte(t); cite = 'Tous responsables' in corps or 'SGDSN' in corps
    def ld(m):
        J = json.loads(m.group(1)); avant = json.dumps(J, ensure_ascii=False)
        for n in noeuds(J.get('@graph', J) if isinstance(J, dict) else J):
            if n.get('@type') == 'HowTo' and img and not re.search(r'"@type": ?"(Tech)?Article"', t): n['image'] = img  # page sans Article
            if n.get('@type') in ('Article', 'TechArticle', 'CollectionPage'):
                if 'datePublished' in n or n['@type'] == 'CollectionPage':
                    n['author'], n['publisher'] = ORG, PUB
                    if img: n['image'] = img
                    if n.get('isBasedOn') and not cite: del n['isBasedOn']
                if isinstance(n.get('hasPart'), list):
                    for p in n['hasPart']:
                        if p.get('@type') == 'Article' and 'datePublished' not in p:
                            p['@type'] = 'WebPage'; p['name'] = p.pop('headline', p.get('name'))
        apres = json.dumps(J, ensure_ascii=False)
        return m.group(0) if apres == avant else '<script type="application/ld+json">' + apres + '</script>'
    t = LD.sub(ld, t)
    if (page.get('rubrique') in SANTE or f in SANTE_PLUS) and 'class="limite-ed"' not in t:
        e = t.find('<section class="essentiel"'); i = t.find('</section>', e) if e >= 0 else -1
        if i >= 0: t = t[:i] + LIMITE + t[i:]
        else: alertes.append(f + ' : pas de bloc « essentiel », limite éditoriale à placer à la main')
    return t

def main(ecrire=True):
    n, alertes, chg = 0, [], []
    for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        f = os.path.basename(p); t = open(p, encoding='utf-8').read()
        u = webp_picture.corriger(espaces.corriger(traiter(f, t, alertes)))
        if u != t:
            chg.append(f)
            if ecrire: open(p, 'w', encoding='utf-8').write(u)
    return chg, alertes

if __name__ == '__main__':
    v = '--verifie' in sys.argv; chg, al = main(not v)
    print(len(chg), 'page(s)', 'à aligner' if v else 'alignée(s)'); [print('ALERTE', a) for a in al]
    sys.exit(1 if v and (chg or al) else 0)
