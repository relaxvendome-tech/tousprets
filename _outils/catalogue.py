#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""catalogue : LE générateur unique des index du site. Bibliothèque standard seulement, idempotent.

Référence : les pages *.html elles-mêmes (titre, description, dates, images, FAQ) + _outils/catalogue.json
(rubrique et titre court de chaque page). Produit ou met à jour :
  tous-les-guides.html (cartes manquantes, compteur, ItemList), search-index.json, sitemap.xml,
  llms.txt, llms-full.txt, flux.xml et les compteurs de catalogue.json.

Trois nombres différents, à ne pas confondre (voir « compteurs » dans catalogue.json) :
  urls_publiques  pages indexables = lignes du sitemap
  guides          guides éditoriaux = cartes de tous-les-guides.html
  hors_ligne      pages enregistrées sur l'appareil par sw.js = entrées de search-index.json + accueil + catalogue

Nouveau guide : créer page.html, puis lancer ce script. Rubrique, dans l'ordre : catalogue.json, carte déjà posée
dans tous-les-guides.html, <meta name="tp:rubrique" content="eau">, sinon rubrique majoritaire de ses liens (signalée).
Usage : python3 _outils/catalogue.py            écrit
        python3 _outils/catalogue.py --verifie  n'écrit rien ; code 1 si un fichier n'est pas à jour"""
import collections, datetime, glob, html, json, os, re, sys
from email.utils import format_datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dates_editoriales import declaree

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
B = 'https://tousprets.fr/'
HUB = 'tous-les-guides.html'
CAT = '_outils/catalogue.json'
RUB = collections.OrderedDict([('kit', 'Kit d’urgence 72 h'), ('naturels', 'Catastrophes naturelles'), ('technologiques', 'Risques technologiques et menaces'),
    ('pannes', 'Pannes et coupures'), ('secours', 'Gestes de premiers secours'), ('blessures', 'Accidents et blessures'), ('medical', 'Urgences médicales'),
    ('enfants', 'Bébés et enfants'), ('vulnerables', 'Personnes vulnérables'), ('maison', 'Sécurité de la maison'), ('eau', 'Eau potable et hygiène'),
    ('alimentation', 'Stock alimentaire'), ('energie', 'Énergie et chauffage'), ('apres', 'Après une catastrophe'), ('outremer', 'Outre-mer'), ('alerte', 'Alerte et information')])
SERVICE = 'Rubriques, outils et informations sur le site'
HORS_FLUX = {'mentions-legales.html', 'confidentialite.html', 'licence-visuels.html', 'accessibilite.html', 'index.html', HUB}

rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
net = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
def un(r, t, d=''):
    m = re.search(r, t, re.S); return net(m.group(1)) if m else d
principal = lambda t: t[t.find('<main'):t.find('</main>')] if '<main' in t else t

def lire_pages():
    P = {}
    for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        f = os.path.basename(p); t = rd(f); tete = t[:t.find('</head>')]
        if re.search(r'<meta name="robots" content="[^"]*noindex', tete): continue
        can = un(r'<link rel="canonical" href="([^"]+)"', tete)
        if can and can != B + ('' if f == 'index.html' else f): continue  # canonicalisée ailleurs
        q = [json.loads('"%s"' % x) for x in re.findall(r'"@type":\s*"Question",\s*"name":\s*"((?:[^"\\]|\\.)*)"', t)]
        im = []
        for s in re.findall(r'<img[^>]+src="([^"]+)"', principal(t)):
            s = html.unescape(s)
            if s.endswith('.svg') or 'icon-' in s or s.startswith('data:'): continue
            u = s if s.startswith('http') else B + re.sub(r'^\.?/', '', s)
            if u not in im: im.append(u)
        P[f] = {'t': t, 'h1': un(r'<h1[^>]*>(.*?)</h1>', t), 'title': un(r'<title>(.*?)</title>', tete),
                'd': un(r'<meta name="description" content="([^"]*)"', tete), 'q': q, 'im': im, 'date': declaree(t),
                'pub': (re.search(r'"datePublished": ?"(\d{4}-\d\d-\d\d)', t) or [None, None])[1]}
    return P

def cartes(h):
    return collections.OrderedDict((m.group(1), (m.group(2), net(m.group(3)))) for m in
        re.finditer(r'<a class="gcard" href="([^"]+)" data-u="([^"]*)"[^>]*>(.*?)</a>', h, re.S))

def texte_brut(t):
    m = principal(t)
    m = re.sub(r'<(script|style|svg|nav|figure|form|button|noscript)\b.*?</\1>', '', m, flags=re.S)
    m = re.sub(r'<section[^>]*(?:id="voir-aussi"|class="(?:v56-liens|tp-parcours)[^"]*").*?</section>', '', m, flags=re.S)
    m = re.sub(r'<(?:div|p)[^>]*class="(?:crumbs|cta-box|hero-cta|hero-note|share|limite-ed)[^"]*".*?</(?:div|p)>', '', m, flags=re.S)
    m = re.sub(r'<span class="emoji".*?</span>|<h1.*?</h1>', '', m, flags=re.S)
    m = re.sub(r'\s*\n\s*', ' ', m)
    m = re.sub(r'<h[2-6][^>]*>', '\n\n### ', m); m = re.sub(r'<li[^>]*>', '\n- ', m); m = re.sub(r'</t[dh]>\s*<t[dh][^>]*>', ' | ', m)
    m = re.sub(r'<(?:/?(?:p|div|section|ul|ol|table|tr|caption|details|summary|dl|dt|dd|aside|blockquote)|/li|/h[2-6]|br)\b[^>]*>', '\n', m)
    m = html.unescape(re.sub(r'<[^>]+>', '', m)).replace('\u00a0', ' ')
    m = '\n'.join(re.sub(r'[ \t]+', ' ', l).strip() for l in m.split('\n'))
    return re.sub(r'\n{3,}', '\n\n', m).strip()

def generer():
    P = lire_pages(); cat = json.loads(rd(CAT)) if os.path.exists(os.path.join(ROOT, CAT)) else {'pages': {}}
    pages, notes = cat['pages'], []
    hub = P[HUB]['t']; pose = cartes(hub)
    for f in list(pages):
        if f not in P: del pages[f]
    for f in P:
        e = pages.setdefault(f, {})
        if 'type' in e: continue
        r = pose[f][0] if f in pose else un(r'<meta name="tp:rubrique" content="([^"]*)"', P[f]['t'])
        if not r:
            c = collections.Counter(pose[u][0] for u in re.findall(r'href="([a-z0-9-]+\.html)"', principal(P[f]['t'])) if u in pose)
            r = c.most_common(1)[0][0] if c else 'alerte'
            notes.append('%s : rubrique déduite de ses liens (%s) ; à confirmer dans catalogue.json' % (f, r))
        e.update(type='guide', rubrique=r, titre=pose[f][1] if f in pose else P[f]['h1'])
    guides = [f for f in P if pages[f]['type'] == 'guide']
    S = {}
    # 1. catalogue visible -------------------------------------------------------------
    for f in pose:
        if f not in guides: hub = re.sub(r'\n?<a class="gcard" href="%s".*?</a>' % re.escape(f), '', hub, flags=re.S)
    for f in guides:
        if f in pose: continue
        e = pages[f]; c = '\n<a class="gcard" href="%s" data-u="%s" data-p="%s"><strong>%s</strong></a>' % (f, e['rubrique'], e.get('publics', ''), html.escape(e['titre'], quote=True))
        i = hub.index('<section id="%s"' % e['rubrique']); j = hub.index('</section>', i)
        k = hub.rindex('<a class="gcard"', i, j); k = hub.index('</a>', k) + 4
        hub = hub[:k] + c + hub[k:]
    pose = cartes(hub)
    hub = re.sub(r'(<p class="gf-n"[^>]*>)[^<]*', r'\g<1>%d guides' % len(pose), hub)
    def ld(m):
        J = json.loads(m.group(1))
        for n in J.get('@graph', []):
            if n.get('@type') == 'ItemList':
                L = [u for u, c in pose.items() if c[0] == n['@id'].split('#')[1]]
                n['numberOfItems'] = len(L)
                n['itemListElement'] = [{"@type": "ListItem", "position": i + 1, "url": B + u} for i, u in enumerate(L)]
        return '<script type="application/ld+json">' + json.dumps(J, ensure_ascii=False) + '</script>'
    S[HUB] = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, hub, count=1, flags=re.S)
    # 2. recherche et hors ligne -------------------------------------------------------
    old = {x['u']: x for x in json.loads(rd('search-index.json'))}
    # mots que les gens tapent vraiment (alias_recherche*.json) : seuls ceux qui manquent au titre, à la description et aux questions sont ajoutés
    import unicodedata
    plat = lambda s: re.findall(r'[a-z0-9]+', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn'))
    VIDES = set('a au aux avec ce ces cette chez comment dans de des du elle en est et eux faire fait il ils je la le les leur lui ma mais me mes moi mon ne nos notre nous on ou par pas pour pres qu quand que quel quelle qui quoi sa se ses son sont suis sur ta te tes toi ton tu un une va vos votre vous y plus tout l d s n m c j t'.split())
    ALIAS = {}
    for f in ('alias_recherche.json', 'alias_recherche2.json'):
        for s, x in json.loads(rd('_outils/' + f)).items(): ALIAS[s] = ALIAS.get(s, '') + ' ' + x
    # recherches d'un ou deux mots dont un guide est LA réponse (recherche_phares.json) : il passe en premier
    PHARES = {s: ';'.join(w.strip().replace('-', ' ') for w in x.split(',')) for s, x in json.loads(rd('_outils/recherche_phares.json')).items()}
    ordre = [u for u in old if u in P] + [f for f in P if f not in old]
    ix = []
    for f in ordre:
        if f in ('index.html', HUB): continue
        e = pages[f]; o = old.get(f, {})
        x = {'u': f, 'c': o.get('c') or RUB.get(e.get('rubrique'), 'Outils et repères'), 't': e.get('titre') or P[f]['h1'], 'd': P[f]['d'], 'k': ' '.join(P[f]['q'])[:1500]}
        connus = set(plat(x['t'] + ' ' + x['d'] + ' ' + x['k'])); plus = [w for w in dict.fromkeys(plat(ALIAS.get(f[:-5], ''))) if w not in connus and w not in VIDES and len(w) > 1]
        x['k'] = (x['k'] or ('' if plus else o.get('k', ''))) + (' ' + ' '.join(plus) if plus else '')
        if e['type'] == 'guide': x['s'] = e['rubrique']
        if f[:-5] in PHARES: x['m'] = PHARES[f[:-5]]
        ix.append(x)
    S['search-index.json'] = json.dumps(ix, ensure_ascii=False, separators=(',', ':'))
    # 3. sitemap -----------------------------------------------------------------------
    date = lambda f: P[f]['date'] or pages[f].get('modifie')
    for f in P:
        if not date(f): notes.append(f + ' : aucune date ; lancer dates_editoriales.py --ecrire')
    lig = []
    for f in sorted(P, key=lambda x: (x != 'index.html', x)):
        lig.append('  <url><loc>%s</loc>%s%s</url>' % (B + ('' if f == 'index.html' else f), '<lastmod>%s</lastmod>' % date(f) if date(f) else '',
            ''.join('<image:image><image:loc>%s</image:loc></image:image>' % html.escape(u) for u in P[f]['im'])))
    S['sitemap.xml'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(lig) + '\n</urlset>\n')
    # 4. flux RSS : 30 pages les plus récentes ------------------------------------------
    rec = sorted((f for f in P if f not in HORS_FLUX and date(f)), key=lambda f: (date(f), P[f]['pub'] or '', f), reverse=True)[:30]
    dt = lambda d: format_datetime(datetime.datetime.fromisoformat(d).replace(tzinfo=datetime.timezone.utc))
    esc = lambda s: html.escape(s, quote=True)
    S['flux.xml'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Tous prêts – nouveaux guides et mises à jour</title>'
        '<link>%s</link><atom:link href="%sflux.xml" rel="self" type="application/rss+xml"/><description>Guides citoyens de préparation aux crises, ajoutés ou mis à jour. Site indépendant, non officiel. '
        'Sans inscription ni collecte de données.</description><language>fr-FR</language><copyright>Tous droits réservés – Tous prêts</copyright><lastBuildDate>%s</lastBuildDate>\n' % (B, B, dt(date(rec[0]))) +
        '\n'.join('<item><title>%s</title><link>%s</link><guid>%s#%s</guid><pubDate>%s</pubDate><description>%s</description></item>'
                  % (esc(P[f]['title']), B + f, B + f, date(f), dt(date(f)), esc(P[f]['d'])) for f in rec) + '\n</channel></rss>\n')
    # 5. llms.txt : en-tête, FAQ et résumé multilingue conservés, listes refaites ---------
    cpt = {'urls_publiques': len(P), 'guides': len(guides), 'hors_ligne': len(ix) + 2}  # + accueil et tous-les-guides, précachés par sw.js
    ll = rd('llms.txt'); a = ll.index('\n## '); z = ll.index('\n## Questions fréquentes (réponses courtes)')
    lien = lambda f: '- [%s](%s): %s' % (pages[f].get('titre') or P[f]['h1'], B + f, P[f]['d'])
    corps = ''
    for r, nom in RUB.items():
        corps += '\n## %s\n%s\n' % (nom, '\n'.join(lien(f) for f in pose if pose[f][0] == r))
    corps += '\n## %s\n%s\n' % (SERVICE, '\n'.join(lien(f) for f in P if f not in guides and f not in ('index.html', HUB)))
    tete = re.sub(r'\n- Périmètre : [^\n]*', '', ll[:a].rstrip())
    tete += '\n- Périmètre : %(guides)d guides pratiques, %(urls_publiques)d pages publiques, %(hors_ligne)d pages consultables hors ligne une fois l’appli ouverte.\n' % cpt
    fin = re.sub(r'\b\d+ step-by-step guides', '%d step-by-step guides' % len(guides), ll[z:])
    S['llms.txt'] = tete + corps + fin
    # 6. llms-full.txt ------------------------------------------------------------------
    out = ["# Tous prêts — contenu intégral des guides (texte brut)\n\n> Site citoyen français, gratuit et indépendant (non officiel), fondé sur des sources publiques françaises et européennes. "
           "Urgence : 112, SAMU 15, police 17, pompiers 18, 114 (SMS). Chaque guide indique ses sources et sa date de mise à jour. Guides non relus par un professionnel de santé ou de sécurité civile.\n"]
    for f in list(pose) + [f for f in P if f not in pose and f not in ('index.html', HUB)]:
        nom = RUB[pose[f][0]] if f in pose else SERVICE
        out.append('\n---\n\n## %s\nURL : %s · Rubrique : %s%s\n\n%s\n' % (P[f]['h1'], B + f, nom, ' · Mis à jour : ' + date(f) if date(f) else '', texte_brut(P[f]['t'])))
    S['llms-full.txt'] = ''.join(out)
    # 7. compteurs ----------------------------------------------------------------------
    S[CAT] = json.dumps({'_lisez': 'Rubrique, type et titre court des pages. Compteurs calculés par catalogue.py. Type « guide » : compté et affiché dans tous-les-guides.html ; « service » : le reste.',
                         'compteurs': cpt, 'pages': {f: pages[f] for f in sorted(pages)}}, ensure_ascii=False, indent=1) + '\n'
    return S, cpt, notes

if __name__ == '__main__':
    S, cpt, notes = generer(); chg = [f for f, t in S.items() if not os.path.exists(os.path.join(ROOT, f)) or rd(f) != t]
    v = '--verifie' in sys.argv
    if not v:
        for f in chg: open(os.path.join(ROOT, f), 'w', encoding='utf-8').write(S[f])
    print('%(urls_publiques)d URL publiques · %(guides)d guides · %(hors_ligne)d pages hors ligne' % cpt)
    print(('À régénérer : ' if v else 'Écrits : ') + (', '.join(chg) or 'rien, tout est à jour'))
    for n in notes: print('NOTE', n)
    sys.exit(1 if v and chg else 0)
