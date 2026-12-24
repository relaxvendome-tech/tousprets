#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gabarit_guide : fabrique la page HTML d'un nouveau guide au format du site (en-tête, essentiel, sommaire, sections, FAQ, sources).

Usage dans un fichier de contenu :
    from gabarit_guide import guide, tb, ul, L, P
    guide('mon-slug', rub='eau', fil=[('purifier-eau-pastilles-filtre.html', 'Purifier l’eau')], court='Mon sujet', emoji='💧',
          T='Titre (60 signes)', H='Question en h1', D='Description (155 signes)', LEAD='Réponse directe', ORG=['Anses', 'ARS'],
          DO=[...], NO=[...], SEC=[('ancre', 'Titre de section', html)], FAQ=[(question, réponse)], SRC=[(url, libellé)], REL=[(slug, libellé)], KW='mots, clés')
Puis suivre la procédure de LISEZMOI.md (metadonnees, balises_images, dates_editoriales, catalogue, controle, test_site).
N'écrit que la page du guide : les listes, compteurs, index et le plan du site sont calculés par catalogue.py."""
import datetime, html, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
MODELE = 'eau-pluie-recuperation-usages-sanitaires.html'
B = 'https://tousprets.fr/'
MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
LIMITE = ('<p class="limite-ed">Fiche d’information générale, rédigée à partir des sources citées et non relue par un professionnel de santé. '
          'Elle ne remplace ni un avis médical, ni une formation aux premiers secours. <a href="charte-editoriale.html#limites">Nos limites</a></p>')
NB = '\u00a0'

def tb(titre, tete, lignes, serre=None):
    """Tableau lisible au téléphone ; la première cellule de chaque ligne est un en-tête de ligne.
    serre=True : tient dans la largeur du téléphone (automatique jusqu'à 3 colonnes ; à demander pour 4 colonnes de chiffres courts)."""
    return ('<div class="tscroll" role="region" tabindex="0" aria-label="Tableau : %s"><table class="tbl%s"><caption>' % (re.sub(r'<[^>]+>|"', '', titre), ' tbl-fit' if (len(tete) < 4 if serre is None else serre) else '') + titre + '</caption><thead><tr>'
            + ''.join('<th scope="col">%s</th>' % h for h in tete) + '</tr></thead><tbody>'
            + ''.join('<tr><th scope="row">%s</th>' % r[0] + ''.join('<td>%s</td>' % c for c in r[1:]) + '</tr>' for r in lignes) + '</tbody></table></div>')
def ul(x, k='ul'): return '<%s>' % k + ''.join('<li>%s</li>' % i for i in x) + '</%s>' % k
def L(u, x): return '<a href="%s"%s>%s</a>' % (u, ' rel="noopener"' if u.startswith('http') else '', x)
def P(*a): return ''.join('<p>%s</p>' % x for x in a)
def images(titre, cartes):
    """Quatre images en tête de guide : (fichier de img/picto, mot fort, précision, '' | 'ok' | 'non' | 'att')."""
    return '<section class="im4" aria-label="%s"><h2 class="im4-t">%s</h2><ol>' % (html.escape(brut(titre), quote=True), titre) + ''.join(
        '<li%s><img src="img/picto/%s.webp" alt="" width="128" height="128" decoding="async"><strong>%s</strong><span>%s</span></li>' % (' class="%s"' % k if k else '', i, a, b) for i, a, b, k in cartes) + '</ol></section>\n'
def H3(x): return '<h3>%s</h3>' % x
def brut(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()

def typo(h):
    """Espaces insécables dans le texte visible, jamais dans les balises."""
    def f(s):
        s = re.sub(r' ([:;?!»])', NB + r'\1', s); s = s.replace('« ', '«' + NB)
        s = re.sub(r'(\d) (\d{3})(?!\d)', r'\1' + NB + r'\2', s)
        return re.sub(r'(\d) (%|€|°C|litres?\b|cm\b|mm\b|ml\b|kg\b|km\b|m\b|h\b|W\b|Wh\b|kWh\b|minutes?\b|heures?\b|jours?\b|j\b|semaines?\b|mois\b|ans\b|000\b)', r'\1' + NB + r'\2', s)
    return ''.join(x if x.startswith('<') else f(x) for x in re.split(r'(<[^>]+>)', h))

ANGLAIS = [("L'essentiel</h2>", 'The essentials</h2>'), ('<h3>Ce qu’il faut faire</h3>', '<h3>What to do</h3>'), ('<h3>Ce qu’il ne faut pas faire</h3>', '<h3>What not to do</h3>'),
           ('Résumé de cette fiche ; en danger immédiat, appelez le <a href="tel:112">112</a>. <a href="sources.html">Notre méthode</a>', 'In immediate danger, call <a href="tel:112">112</a>. <a href="sources.html">Our method (in French)</a>'),
           ('Questions fréquentes</h2>', 'Frequently asked questions</h2>'), ('À lire aussi</h2>', 'Read next (in French)</h2>'), ('<span>Mis à jour le ', '<span lang="fr">Mis à jour le '),
           ('<div class="share noprint">', '<div class="share noprint" lang="fr">'), ('<div class="cta-box noprint">', '<div class="cta-box noprint" lang="fr">')]


def photo(base, alt=''):
    c = next((x for x in json.load(open(os.path.join(ROOT, 'img/photos/credits.json'), encoding='utf-8')) if x['slug'] == base), {})
    n = 'img/photos/' + base
    return '<figure class="hero-img guide-photo"><picture><source srcset="%s.webp" type="image/webp"><img src="%s.jpg" alt="%s" width="960" height="540" decoding="async" loading="lazy"></picture><figcaption class="photo-credit"></figcaption></figure>\n' % (n, n, html.escape(c.get('titre', alt), quote=True))


def guide(slug, rub, fil, court, emoji, T, H, D, LEAD, ORG, DO, NO, SEC, FAQ, SRC, REL, KW, sante=False, figure='', note='', script='', jour=None, langue='fr'):
    j = jour or datetime.date.today().isoformat(); a, m_, d = j.split('-'); fr = '%s %s %s' % ('1er' if d == '01' else int(d), MOIS[int(m_) - 1], a)
    e = lambda x: html.escape(html.unescape(x), quote=True)
    mod = open(os.path.join(ROOT, MODELE), encoding='utf-8').read()
    avant = mod[mod.index('<body'):mod.index('<main')]; apres = mod[mod.index('</main>'):]
    boite = re.search(r'<div class="share noprint">.*?(?=<section id="voir-aussi")', mod, re.S).group(0)
    boite = re.sub(r'<section\b[^>]*>(?:(?!</section>).)*Sources officielles.*?</section>\s*', '', boite, flags=re.S)
    cta = re.search(r'<div class="cta-box noprint">.*?</div>', mod, re.S).group(0)
    i = mod.rfind('application/ld+json', 0, mod.index('</head>')); stat = mod[mod.index('</script>', i) + 9:mod.index('</head>') + 7].strip()
    U = B + slug + '.html'; img = B + 'img/og/' + slug + '.jpg'
    org = {"@type": "Organization", "@id": B + "#org", "name": "Tous prêts", "url": B}
    filj = [("Tous prêts", B)] + [(brut(x[1]), B + x[0]) for x in fil] + [(brut(H), U)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": brut(H), "description": D, "inLanguage": "fr-FR", "author": org, "publisher": org, "datePublished": j, "dateModified": j,
         "mainEntityOfPage": U, "isPartOf": {"@type": "WebSite", "@id": B + "#site", "name": "Tous prêts", "url": B},
         "image": {"@type": "ImageObject", "url": img, "contentUrl": img, "width": 1200, "height": 630},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".lead"]}, "isAccessibleForFree": True},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(filj)]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": brut(q), "acceptedAnswer": {"@type": "Answer", "text": brut(r)}} for q, r in FAQ]}]}
    alt = e('Tous prêts : ' + brut(H))
    head = ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>%s</title>\n<meta name="keywords" content="%s">\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n'
        '<meta name="robots" content="index, follow, max-image-preview:large">\n<meta name="author" content="Tous prêts">\n<meta name="tp:rubrique" content="%s">\n'
        '<meta property="og:type" content="article"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Tous prêts">\n'
        '<meta property="og:url" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s">\n'
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="%s">\n'
        '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s"><meta name="twitter:image:alt" content="%s">\n'
        '<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="theme-color" content="#0F2440">\n'
        '<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="style.css">\n'
        ) % (e(T), e(KW), e(D), U, rub, U, e(T), e(D), img, alt, e(T), e(D), img, alt)
    head += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>\n' + stat + '\n'
    fila = ''.join('<a href="%s">%s</a> › ' % x for x in [('./', 'Tous prêts')] + fil)
    m = ('<main id="contenu"><div class="hero"><div class="wrap">\n<div class="crumbs">%s%s</div>\n<span class="emoji" aria-hidden="true">%s</span>\n<h1>%s</h1>\n<p class="lead">%s</p>\n'
         '<div class="meta"><span>Mis à jour le %s</span><span>Sources : %s</span></div>\n</div></div>\n') % (fila, court, emoji, H, LEAD, fr, ' ; '.join(ORG))
    m += ('<div class="wrap">' + figure + '<section class="essentiel" aria-labelledby="ess-t"><h2 id="ess-t">L\'essentiel</h2><div class="v14-ess-g"><div class="v14-do"><h3>Ce qu’il faut faire</h3>%s</div>'
          '<div class="v14-no"><h3>Ce qu’il ne faut pas faire</h3>%s</div></div><p class="v14-src">Résumé de cette fiche ; en danger immédiat, appelez le <a href="tel:112">112</a>. '
          '<a href="sources.html">Notre méthode</a></p>%s</section>') % (ul(DO, 'ol'), ul(NO), LIMITE if sante else '')
    # photo du guide : SLUG-guide (posée par pose_image_guide.py), sinon photo du site prêtée par photos_provisoires.json
    ph = slug + '-guide'
    if not os.path.exists(os.path.join(ROOT, 'img/photos/%s.jpg' % ph)):
        ph = json.load(open(os.path.join(ROOT, '_outils/photos_provisoires.json'), encoding='utf-8')).get(slug)
    if ph: m += photo(ph, brut(H))
    m += ''.join('<section id="%s" aria-labelledby="%s-t"><h2 id="%s-t">%s</h2>%s</section>\n' % (a_, a_, a_, b_, c_) for a_, b_, c_ in SEC)
    m += '<section id="faq" class="faq" aria-labelledby="faq-t"><h2 id="faq-t">Questions fréquentes</h2>' + ''.join('<details><summary>%s</summary><p>%s</p></details>' % x for x in FAQ) + '</section>\n'
    m += '<section id="sources" aria-labelledby="sources-t"><h2 id="sources-t">Sources</h2>' + ul([L(u, x) for u, x in SRC]) + '</section>\n'
    m += '<p class="v14-src">%s</p>\n' % (note or 'Informations pratiques, à jour à la date indiquée. Suivez en priorité les consignes des autorités et des secours.') + boite
    m += '<section id="voir-aussi" aria-labelledby="voir-aussi-t"><h2 id="voir-aussi-t">À lire aussi</h2><ul>' + ''.join('<li><a href="%s.html">%s</a></li>' % x for x in REL) + '</ul></section>\n' + cta + '\n</div>'
    manque = [x for x in re.findall(r'href="([a-z0-9-]+\.html)', m) if not os.path.exists(os.path.join(ROOT, x)) and x != slug + '.html']
    if langue == 'en':  # contenu en anglais dans l'habillage français du site
        head = head.replace('<html lang="fr">', '<html lang="en">').replace('"inLanguage": "fr-FR"', '"inLanguage": "en"').replace('content="fr_FR"', 'content="en_GB"')
        for x in ('header', 'nav', 'footer'): avant = re.sub(r'<%s\b(?![^>]*\blang=)' % x, '<%s lang="fr"' % x, avant); apres = re.sub(r'<%s\b(?![^>]*\blang=)' % x, '<%s lang="fr"' % x, apres)
        m = m.replace('<main id="contenu">', '<main id="contenu" lang="en">')
        for x, y in ANGLAIS: m = m.replace(x, y)
    else: m = typo(m)
    open(os.path.join(ROOT, slug + '.html'), 'w', encoding='utf-8').write(head + avant + m + script + apres)
    print('%s : titre %d, description %d, %d mots%s' % (slug, len(T), len(D), len(brut(m).split()), ' ; LIENS ABSENTS ' + str(sorted(set(manque))) if manque else ''))
