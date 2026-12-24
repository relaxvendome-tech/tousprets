#!/usr/bin/env python3
"""liens_manuels.json (choix à la main) passe d'abord, puis le calcul complète. mailler.py [--poser] [MIN] : trouve les guides peu reliés (moins de MIN liens entrants, 4 par défaut, hors catalogue et accueil),
propose les pages les plus proches par le sens (TF-IDF des titres, descriptions, intertitres et questions) et, avec --poser, y ajoute le lien (lier.py)."""
import re, glob, json, math, html, collections, unicodedata, subprocess, sys
POSER = '--poser' in sys.argv; MIN = next((int(a) for a in sys.argv[1:] if a.isdigit()), 4)
plat = lambda s: ''.join(c for c in unicodedata.normalize('NFD', html.unescape(s).lower()) if unicodedata.category(c) != 'Mn')
VIDE = set('le la les un une des de du et ou en au aux a dans sur pour par que qui quoi comment faire faut il est ce son sa ses avec sans plus ne pas vous votre vos si se l d s qu n c y t quel quelle quels quelles danger urgence risque que-faire france guide gestes'.split())
P = json.load(open('_outils/catalogue.json', encoding='utf-8')); P = P.get('pages', P)
G = [k[:-5] for k, v in P.items() if isinstance(v, dict) and v.get('type') == 'guide' and not k.startswith('emergency')]
T, E, S = {}, collections.defaultdict(set), collections.Counter()
for g in G:
    t = open(g + '.html', encoding='utf-8').read(); m = re.search(r'<main.*?</main>', t, re.S).group(0)
    for u in set(re.findall(r'href="([a-z0-9-]+)\.html', m)):
        if u != g: E[u].add(g)
    d = re.search(r'name="description" content="([^"]*)', t).group(1); h1 = re.search(r'<h1[^>]*>(.*?)</h1>', m, re.S).group(1)
    x = ' '.join([(g.replace('-', ' ') + ' ' + h1 + ' ') * 3, d, ' '.join(re.findall(r'<h2[^>]*>(.*?)</h2>', m, re.S)), ' '.join(re.findall(r'<summary>(.*?)</summary>', m, re.S)), P[g + '.html'].get('rubrique', '') * 1])
    T[g] = collections.Counter(w for w in re.findall(r'[a-z0-9]{3,}', plat(re.sub(r'<[^>]+>', ' ', x))) if w not in VIDE)
df = collections.Counter(w for c in T.values() for w in c); N = len(G)
V = {g: {w: (1 + math.log(n)) * math.log(N / df[w]) for w, n in c.items() if df[w] < N * .4} for g, c in T.items()}
nr = {g: math.sqrt(sum(x * x for x in v.values())) or 1 for g, v in V.items()}
cos = lambda a, b: sum(x * V[b].get(w, 0) for w, x in V[a].items()) / nr[a] / nr[b]
MAIN = {k: v.split() for k, v in json.load(open('_outils/liens_manuels.json', encoding='utf-8')).items()}
EXCLU = {('torsion-testiculaire-douleur-urgence', 'perte-brutale-vision-urgence-ophtalmologique'), ('ischemie-aigue-jambe-pied-froid-urgence', 'appendicite-aigue-symptomes-urgence'), ('cyberattaque-dangers-vie-sante', 'groupe-electrogene-securite'), ('sapin-noel-guirlandes-risque-incendie', 'incendie-voiture-que-faire'), ('sapin-noel-guirlandes-risque-incendie', 'incendie-batterie-lithium-trottinette')}
titre = lambda g: html.unescape(re.search(r'<title>(.*?)</title>', open(g + '.html', encoding='utf-8').read(), re.S).group(1)).strip()
faibles = sorted((g for g in G if len(E[g]) < MIN or g in MAIN), key=lambda g: len(E[g])); ajout = collections.defaultdict(list)
for g, L in MAIN.items():
    for o in L:
        if o not in E[g] and g in T: ajout[g].append((o, 'main')); S[o] += 1
for g in faibles:
    c = sorted(((cos(g, o) * (1.25 if P[o + '.html'].get('rubrique') == P[g + '.html'].get('rubrique') else 1), o) for o in G if o != g and o not in E[g]), reverse=True)
    for s, o in c[:12]:
        if len(E[g]) + len(ajout[g]) >= MIN or s < .17: break
        if S[o] >= 3 or o in dict(ajout[g]) or (g, o) in EXCLU or (o, g) in EXCLU: continue
        ajout[g].append((o, round(s, 2))); S[o] += 1
    print('%-52s %d → %s' % (g, len(E[g]), ', '.join('%s (%s)' % x for x in ajout[g]) or 'RIEN'))
if POSER:
    for g, L in ajout.items():
        if L: subprocess.run([sys.executable, '_outils/lier.py', g, titre(g)] + [o for o, _ in L], check=True, stdout=subprocess.DEVNULL)
    print(sum(map(len, ajout.values())), 'lien(s) posé(s)')
