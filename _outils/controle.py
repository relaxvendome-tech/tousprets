#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controle : vérifie tout le site, hors ligne et sans dépendance (Pillow facultatif, pour les dimensions d'images).
Code de sortie 1 s'il reste une erreur. Usage : python3 _outils/controle.py [--json rapport.json]"""
import collections, glob, html, json, os, re, sys, urllib.robotparser, xml.dom.minidom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogue as C
import balises
import textes_abimes
from dates_editoriales import VISIBLE, iso, noeuds
os.chdir(C.ROOT); B = C.B
E, W = collections.defaultdict(list), collections.defaultdict(list)
T = {f: C.rd(f) for f in sorted(glob.glob('*.html'))}
ids = {f: set(re.findall(r'\bid="([^"]+)"', t)) for f, t in T.items()}
ech = html.unescape
plat = lambda s: re.sub(r'\W+', '', ech(re.sub(r'<[^>]+>', '', s)).lower())

# --- index générés ---------------------------------------------------------------------
S, cpt, notes = C.generer()
for f, s in S.items():
    if not os.path.exists(f) or C.rd(f) != s: E['index non régénéré (lancer catalogue.py)'].append(f)
for n in notes: W['catalogue'].append(n)
for x in ('sitemap.xml', 'flux.xml'):
    try: xml.dom.minidom.parse(x)
    except Exception as e: E['XML invalide'].append('%s : %s' % (x, e))
sm = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(r'<url><loc>([^<]+)</loc>(?:<lastmod>([^<]+)</lastmod>)?(.*?)</url>', C.rd('sitemap.xml'))}
titres, descs, entrants = collections.defaultdict(list), collections.defaultdict(list), collections.Counter()

for x in textes_abimes.verifier(): E['phrase abîmée ou répétée'].append(x)
# recherche du site : chaque mot courant doit mener au bon guide (test_recherche.mjs)
import shutil, subprocess
if shutil.which('node'):
    r = subprocess.run(['node', '_outils/test_recherche.mjs', '--detail'], capture_output=True, text=True)
    if r.returncode: E['recherche'] += [l.strip() for l in (r.stdout + r.stderr).splitlines() if l.strip().startswith('!')] or [(r.stdout + r.stderr).strip()[-300:]]

# notes de travail d'une IA oubliées dans le texte, adresse brute dans la ligne « Sources » du haut
NOTE = re.compile(r"contrôler avant publication|vérifier avant publication|confirmer avant publication|consultation web|source à (?:vérifier|confirmer)|en tant qu['’]IA|mes connaissances s['’]arrêtent|turn\d+(?:search|view)|oaicite|contentReference|\[à compléter\]|lorem ipsum", re.I)
for f, t in T.items():
    v = ech(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S)))
    for m in NOTE.finditer(v): E['note de travail oubliée'].append('%s : …%s…' % (f, re.sub(r'\s+', ' ', v[max(0, m.start() - 40):m.end() + 20])))
    m = re.search(r'<span[^>]*>\s*Sources\s*(?:&nbsp;|\xa0|\s)*:(.*?)</span>', t, re.S)
    if m and 'http' in m[1]: E['adresse brute dans la ligne Sources (lancer sources_affichees.py)'].append(f)

for f, t in T.items():
    tete = t[:t.find('</head>')]; url = B + ('' if f == 'index.html' else f)
    noindex = bool(re.search(r'<meta name="robots" content="[^"]*noindex', tete))
    for k, _ in balises.verifier(t): E['balise mal fermée'].append('%s : %s' % (f, k))
    # indexation
    if (url in sm) == noindex: E['sitemap et noindex contradictoires'].append(f)
    can = re.findall(r'<link rel="canonical" href="([^"]+)"', tete)
    if not noindex and can != [url]: E['canonical'].append('%s %s' % (f, can))
    if not noindex:
        titres[C.un(r'<title>(.*?)</title>', tete)].append(f); d = C.un(r'<meta name="description" content="([^"]*)"', tete); descs[d].append(f)
        if not 50 <= len(d) <= 165: W['description trop courte ou trop longue'].append('%s (%d)' % (f, len(d)))
        if f != 'index.html' and len(re.findall(r'<h1\b', t)) != 1: E['H1 absent ou multiple'].append(f)
    # liens
    for h in {ech(x) for x in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', t)}:
        if h.startswith(B): h = h[len(B):] or './'
        if re.match(r'(https?:|mailto:|tel:|sms:|data:|javascript:|geo:)', h) or "'" in h: continue
        if h.startswith('/'): E['lien absolu (casse l’appli Android)'].append('%s -> %s' % (f, h)); h = './' + h[1:]
        p, _, a = h.partition('#'); p = re.sub(r'^\./', '', p.split('?')[0]) or ('index.html' if not h.startswith('#') else f)
        if not os.path.exists(p): E['lien interne cassé'].append('%s -> %s' % (f, h)); continue
        if p != f: entrants[p] += 1
        if a and p in ids and p != 'index.html' and a not in ids[p]: E['ancre inexistante'].append('%s -> %s' % (f, h))
    # données structurées
    dm = set(); faq = []
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try: J = json.loads(j)
        except ValueError as e: E['JSON-LD invalide'].append('%s : %s' % (f, e)); continue
        for n in noeuds(J):
            y = n.get('@type')
            if n.get('dateModified'): dm.add(n['dateModified'][:10])
            if y == 'Article':
                for k in ('headline', 'image', 'author', 'publisher', 'datePublished', 'dateModified'):
                    if not n.get(k): E['Article incomplet'].append('%s : %s' % (f, k))
                for k in ('author', 'publisher'):
                    if (n.get(k) or {}).get('@id') != B + '#org': E['entité Organization'].append('%s : %s' % (f, k))
            if y == 'ImageObject' and str(n.get('url', '')).startswith(B) and not os.path.exists(n['url'][len(B):]): E['image manquante'].append('%s : %s' % (f, n['url']))
            if y == 'Question': faq.append((n.get('name', ''), (n.get('acceptedAnswer') or {}).get('text', '')))
    vis = plat(re.sub(r'<(script|style)\b.*?</\1>', '', t, flags=re.S))
    for q, a in faq:
        if plat(q) not in vis: E['FAQ balisée mais invisible'].append('%s : %s' % (f, q[:60]))
        elif plat(a)[:200] not in vis: W['réponse FAQ différente du texte visible'].append('%s : %s' % (f, q[:60]))
    # dates
    i = t.find('<main'); v = VISIBLE.search(t[i:]) if i >= 0 else None
    if v and not v.group(1).startswith('Dernière vérif'): dm.add(iso(v))
    if url in sm:
        if not sm[url][0]: E['sitemap sans lastmod'].append(f)
        if len(dm) > 1 or (dm and dm != {sm[url][0]}): E['dates divergentes'].append('%s : %s / sitemap %s' % (f, sorted(dm), sm[url][0]))
    # images
    for g in re.findall(r'<img\b[^>]*>', t):
        s = re.search(r'\bsrc="([^"]+)"', g); s = ech(s.group(1)).split('?')[0] if s else ''
        if "'" in s or not s: continue
        if 'alt=' not in g: E['image sans alt'].append('%s : %s' % (f, s))
        if 'width=' not in g or 'height=' not in g: E['image sans dimensions'].append('%s : %s' % (f, s))
        if s.startswith('http'): E['image externe'].append('%s : %s' % (f, s))
        elif not s.startswith('data:') and not os.path.exists(s.lstrip('/')): E['image manquante'].append('%s : %s' % (f, s))
    for ss in re.findall(r'\bsrcset="([^"]+)"', t):
        for s in ss.split(','):
            s = s.split()[0]
            if not os.path.exists(s): E['image manquante'].append('%s : %s' % (f, s))
for k, v in titres.items():
    if len(v) > 1: E['titre dupliqué'].append('%s : %s' % (k, v))
for k, v in descs.items():
    if len(v) > 1: E['description dupliquée'].append('%s' % v)
for u in sm:
    f = u[len(B):] or 'index.html'
    if f not in T: E['URL du sitemap sans fichier'].append(u)
    elif not entrants[f]: E['page orpheline'].append(f)

# --- compteurs, robots, hors ligne, familles --------------------------------------------
n = re.search(r'id="gf-n"[^>]*>(\d+) guides', T[C.HUB]); cartes = len(C.cartes(T[C.HUB]))
if not n or int(n.group(1)) != cartes or cartes != cpt['guides']: E['compteur de guides'].append('affiché %s, cartes %d, catalogue %d' % (n and n.group(1), cartes, cpt['guides']))
rp = urllib.robotparser.RobotFileParser(); rp.parse(C.rd('robots.txt').splitlines())
for ua in re.findall(r'User-agent: (.+)', C.rd('robots.txt')):
    if rp.can_fetch(ua, B + '_outils/x.py'): E['robots : /_outils/ ouvert'].append(ua)
    if not rp.can_fetch(ua, B + 'kit-de-survie-72h.html'): W['robots : site fermé à'].append(ua)
sw = C.rd('sw.js')
for u in re.findall(r"^\s+'\./([^']+)'", sw, re.M):
    if not os.path.exists(u): E['fichier précaché absent'].append(u)
r = subprocess.run([sys.executable, '_outils/hors_ligne.py', '--verifie'], capture_output=True, text=True)
if r.returncode: E['hors ligne : incrémenter CACHE_VERSION puis lancer _outils/hors_ligne.py'] += r.stderr.strip().split('\n')
fam = json.loads(C.rd('_outils/familles.json'))
for nom, x in fam.items():
    if nom[0] == '_': continue
    for s in x['satellites']:
        for a, b in ((x['centre'], s), (s, x['centre'])):
            if 'href="' + b not in C.principal(T[a]): E['famille : lien manquant'].append('%s -> %s' % (a, b))

if __name__ == '__main__':
    print('%(urls_publiques)d URL publiques · %(guides)d guides · %(hors_ligne)d pages hors ligne' % cpt)
    for nom, D in (('ERREUR', E), ('À VOIR', W)):
        for k, v in sorted(D.items()): print('%s · %s : %d' % (nom, k, len(v))); [print('    ', x) for x in v[:8]]
    ne = sum(map(len, E.values())); print(ne, 'erreur(s),', sum(map(len, W.values())), 'point(s) à voir')
    if '--json' in sys.argv: json.dump({'compteurs': cpt, 'erreurs': E, 'a_voir': W}, open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if ne else 0)
